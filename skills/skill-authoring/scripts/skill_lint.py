#!/usr/bin/env python3
"""Lint a skill directory against the skill-authoring rules.

Usage:
  skill_lint.py lint <skill-dir> [--base <git-ref>]
  skill_lint.py tokens <skill-dir> [--base <git-ref>]

Output lines: <file>:<line>: <error|warn|note> <rule>: <message>
note is a place to reread, not a finding to resolve.
With --base, warn and note that already existed at <git-ref> are omitted.
Exit status: 1 if any error, else 0.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

MAX_LINES = 100
MAX_DESC = 1024
WARN_DESC = 300
MAX_SECTION = 25
MAX_BLOCK = 12
MIN_SCRIPT_CMDS = 4
MIN_DUP_LEN = 20
SUPPORT_DIRS = ("references", "scripts", "assets")
IGNORED_PARTS = {"__pycache__", "tests", "evals"}

WHY_SENTENCE = [
    re.compile(r"(ため|ので|から)(だ|である|です)?[。.]?$"),
    re.compile(r"(なぜなら|理由は|理由[:：]|背景として|経緯として|という事情|原因になる|リスクになる)"),
    re.compile(r"(ため|ので|から)[)）]"),
    re.compile(r"\b(because(?!\s*[:：])|the reason|this is why|this ensures|so that)\b", re.I),
]
WHY_CLAUSE = re.compile(r"(ので|ため)、")
QUOTED = re.compile(r"「[^」]*」|『[^』]*』|\"[^\"]*\"|“[^”]*”")
JP_CHAR = r"[\u3040-\u30ff\u3400-\u9fff\uff01-\uff60、。「」『』（）〜]"
DIGIT_SPACE = re.compile(rf"{JP_CHAR} +\d|(?<![A-Za-z_\d.:])(?<![A-Za-z] )\d(?:[\d.,:]*\d)? +{JP_CHAR}")
EXAMPLE_LINE = re.compile(r"^(NG|OK|例|悪い例|良い例|Bad|Good|Before|After)\s*[:：]", re.I)
RESTATE_HEADING = re.compile(r"^#{1,6}\s*(避ける|やってはいけない|してはいけない|禁止事項|アンチパターン|NG|よくある間違い|anti-?patterns?|don'?ts?|pitfalls)", re.I)
TRIGGER_HEADING = re.compile(r"^#{1,6}\s*(いつ使う|使うとき|使う場面|トリガー|when to use)", re.I)
POINTER = re.compile(r"(?<![\w/.-])((?:references|scripts|assets)/[\w./-]*[\w-])")
TOKEN_PATTERNS = [
    re.compile(r"`([^`\n]+)`"),
    re.compile(r"https?://[^\s)>\]`'\"「」『』、。（）\\]+"),
    re.compile(r"\b[0-9a-f]{32}\b"),
    re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b"),
]


class Report:
    def __init__(self) -> None:
        self.items: list[tuple[str, int, str, str, str]] = []

    def add(self, path: str, line: int, level: str, rule: str, msg: str) -> None:
        self.items.append((path, line, level, rule, msg))

    def emit(self, omitted: int = 0) -> int:
        order = sorted(self.items, key=lambda i: (i[0] != "SKILL.md", i[0], i[1]))
        for path, line, level, rule, msg in order:
            print(f"{path}:{line}: {level} {rule}: {msg}")
        count = {lv: sum(1 for i in self.items if i[2] == lv) for lv in ("error", "warn", "note")}
        print(f"-- {count['error']} error(s), {count['warn']} warning(s), {count['note']} note(s)")
        if omitted:
            print(f"-- base にもあった warn と note {omitted}件は省いた")
        errors = count["error"]
        return 1 if errors else 0


def doc_files(skill: Path) -> list[Path]:
    files = [skill / "SKILL.md"]
    ref = skill / "references"
    if ref.is_dir():
        files += sorted(p for p in ref.rglob("*.md") if not IGNORED_PARTS & set(p.relative_to(skill).parts))
    return [f for f in files if f.is_file()]


def support_files(skill: Path) -> list[Path]:
    out = []
    for d in SUPPORT_DIRS:
        base = skill / d
        if base.is_dir():
            out += [p for p in base.rglob("*") if p.is_file() and not IGNORED_PARTS & set(p.relative_to(skill).parts)]
    return sorted(out)


def split_frontmatter(lines: list[str]) -> tuple[dict, int]:
    if not lines or lines[0].strip() != "---":
        return {}, 0
    meta = {}
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return meta, i + 1
        m = re.match(r"^([\w-]+):\s*(.*)$", line)
        if m:
            meta[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return meta, 0


def check_frontmatter(skill: Path, lines: list[str], rep: Report) -> int:
    meta, body_start = split_frontmatter(lines)
    if not body_start:
        rep.add("SKILL.md", 1, "error", "frontmatter", "frontmatter (--- ... ---) がない")
        return 0
    for key in ("name", "description"):
        if not meta.get(key):
            rep.add("SKILL.md", 1, "error", "frontmatter", f"{key} がない")
    if meta.get("name") and meta["name"] != skill.resolve().name:
        rep.add("SKILL.md", 2, "error", "frontmatter", f"name {meta['name']!r} がディレクトリ名と違う")
    desc = meta.get("description", "")
    if len(desc) > MAX_DESC:
        rep.add("SKILL.md", 3, "error", "desc", f"description が{len(desc)}文字 (上限{MAX_DESC})")
    elif len(desc) > WARN_DESC:
        rep.add("SKILL.md", 3, "warn", "desc", f"description が{len(desc)}文字。トリガーの言い換えを1つにまとめる")
    return body_start


def sentences(line: str) -> list[str]:
    parts = re.split(r"(?<=[。])|(?<=\.)\s+", line)
    return [p.strip() for p in parts if p.strip()]


def strip_markup(line: str) -> str:
    line = re.sub(r"`([^`]*)`", r"\1", line)
    line = re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", line)
    return line.strip()


def check_body(rel: str, lines: list[str], start: int, rep: Report, top: bool) -> None:
    in_code = False
    block_start = 0
    block_lang = ""
    block_lines: list[str] = []
    table_start = 0
    table_rows = 0
    section_start = start
    section_title = ""

    def close_section(end: int) -> None:
        size = end - section_start
        if top and section_title and size > MAX_SECTION:
            rep.add(rel, section_start + 1, "warn", "split",
                    f"節「{section_title}」が{size}行。全分岐で要らないなら references/ に出す")

    def close_table(end: int) -> None:
        rep.add(rel, table_start, "warn", "table", "表は使わない。「見出し: 値」の箇条書きにする")

    for idx in range(start, len(lines)):
        lineno = idx + 1
        line = lines[idx]
        if line.lstrip().startswith("```"):
            if not in_code:
                in_code, block_start, block_lang, block_lines = True, lineno, line.strip()[3:].strip(), []
            else:
                in_code = False
                cmds = [b for b in block_lines if b.strip() and not b.strip().startswith("#")]
                if not top:
                    pass
                elif block_lang in ("bash", "sh", "shell", "zsh") and len(cmds) >= MIN_SCRIPT_CMDS:
                    rep.add(rel, block_start, "warn", "script",
                            f"コマンドが{len(cmds)}行続く。scripts/ に置いて1行で呼ぶ")
                elif len(block_lines) > MAX_BLOCK:
                    rep.add(rel, block_start, "warn", "split",
                            f"コードブロックが{len(block_lines)}行。references/ か scripts/ に出す")
            continue
        if in_code:
            block_lines.append(line)
            continue

        if line.startswith("|"):
            if not table_rows:
                table_start = lineno
            if not re.match(r"^\|[\s:|-]+\|?\s*$", line):
                table_rows += 1
        elif table_rows:
            close_table(lineno)
            table_rows = 0

        if re.match(r"^#{1,3}\s", line):
            close_section(idx)
            section_start, section_title = idx, line.lstrip("#").strip()
            if TRIGGER_HEADING.match(line):
                rep.add(rel, lineno, "warn", "dup", "いつ使うかは description に書く。本文の一覧は消す")
            elif RESTATE_HEADING.match(line):
                rep.add(rel, lineno, "warn", "dup", "禁止の一覧は本文の言い直しになりやすい。本文にない項目だけを規則に移し、一覧は消す")
            continue

        text = strip_markup(line)
        m = DIGIT_SPACE.search(QUOTED.sub("「…」", re.sub(r"`[^`]*`", "code", re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", line))))
        if m:
            rep.add(rel, lineno, "warn", "space", f"数字と和文のあいだの半角スペースを削除する: {m.group(0)}")
        if line.lstrip().startswith(">") or EXAMPLE_LINE.match(text):
            continue
        for sent in sentences(QUOTED.sub("「…」", line.strip())):
            sent = strip_markup(sent)
            if any(p.search(sent) for p in WHY_SENTENCE):
                rep.add(rel, lineno, "note", "why", f"理由の文: {sent[:60]}")
            elif WHY_CLAUSE.search(sent):
                rep.add(rel, lineno, "note", "why", f"理由の節: {sent[:60]}")
    if table_rows:
        close_table(len(lines))
    close_section(len(lines))


def check_pointers(skill: Path, docs: list[Path], rep: Report) -> None:
    mentioned: set[str] = set()
    for doc in docs:
        rel = str(doc.relative_to(skill))
        for lineno, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), start=1):
            for m in POINTER.finditer(line):
                target = m.group(1)
                mentioned.add(target)
                if "*" in target or "<" in target:
                    continue
                if not (skill / target).exists():
                    rep.add(rel, lineno, "error", "pointer", f"{target} が存在しない")
    for f in support_files(skill):
        r = str(f.relative_to(skill))
        if not any(r == m or r.startswith(m.rstrip("/") + "/") for m in mentioned):
            rep.add(r, 1, "warn", "orphan", "SKILL.md と references/ のどこからも参照されていない")


def check_duplicates(skill: Path, docs: list[Path], rep: Report) -> None:
    seen: dict[str, tuple[str, int]] = {}
    for doc in docs:
        rel = str(doc.relative_to(skill))
        in_code = False
        for lineno, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), start=1):
            if line.lstrip().startswith("```"):
                in_code = not in_code
                continue
            norm = re.sub(r"\s+", "", strip_markup(line))
            if in_code or len(norm) < MIN_DUP_LEN or norm.startswith("|"):
                continue
            if norm in seen:
                prev = seen[norm]
                rep.add(rel, lineno, "warn", "dup", f"{prev[0]}:{prev[1]} と同じ文。1か所に寄せる")
            else:
                seen[norm] = (rel, lineno)


def collect(skill: Path) -> Report:
    rep = Report()
    skill_md = skill / "SKILL.md"
    if not skill_md.is_file():
        rep.add(str(skill), 0, "error", "missing", "SKILL.md がない")
        return rep
    lines = skill_md.read_text(encoding="utf-8").splitlines()
    if len(lines) > MAX_LINES:
        rep.add("SKILL.md", len(lines), "error", "lines", f"{len(lines)}行 (上限{MAX_LINES})")
    body_start = check_frontmatter(skill, lines, rep)
    docs = doc_files(skill)
    for doc in docs:
        doc_lines = doc.read_text(encoding="utf-8").splitlines()
        top = doc == skill_md
        check_body(str(doc.relative_to(skill)), doc_lines, body_start if top else 0, rep, top)
    check_pointers(skill, docs, rep)
    check_duplicates(skill, docs, rep)
    return rep


def issue_key(item: tuple[str, int, str, str, str]) -> tuple[str, str, str, str]:
    path, _, level, rule, msg = item
    return path, level, rule, re.sub(r"\d+", "N", msg)


def base_issues(skill: Path, base: str) -> Counter:
    root = Path(git(skill, "rev-parse", "--show-toplevel").strip())
    prefix = git(skill, "rev-parse", "--show-prefix").strip().rstrip("/")
    exists = subprocess.run(["git", "-C", str(root), "cat-file", "-e", f"{base}:{prefix}"], capture_output=True)
    if exists.returncode != 0:
        return Counter()
    with tempfile.TemporaryDirectory() as tmp:
        archive = subprocess.run(["git", "-C", str(root), "archive", base, prefix], check=True, capture_output=True)
        subprocess.run(["tar", "-x", "-C", tmp], input=archive.stdout, check=True)
        return Counter(issue_key(i) for i in collect(Path(tmp) / prefix).items)


def lint(skill: Path, base: str | None = None) -> int:
    rep = collect(skill)
    if not base:
        return rep.emit()
    known = base_issues(skill, base)
    kept, omitted = [], 0
    for item in rep.items:
        key = issue_key(item)
        if item[2] != "error" and known[key] > 0:
            known[key] -= 1
            omitted += 1
        else:
            kept.append(item)
    rep.items = kept
    return rep.emit(omitted)


def extract_tokens(text: str) -> set[str]:
    out: set[str] = set()
    for pat in TOKEN_PATTERNS:
        for m in pat.finditer(text):
            out.add((m.group(1) if pat.groups else m.group(0)).strip())
    return {t for t in out if t}


def git(skill: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(skill), *args], check=True,
                          capture_output=True, text=True).stdout


def tokens(skill: Path, base: str) -> int:
    prefix = git(skill, "rev-parse", "--show-prefix").strip()
    names = git(skill, "ls-tree", "-r", "--name-only", "--full-name", base, "--", ".").split()
    before: dict[str, str] = {}
    for name in names:
        if not name.endswith((".md", ".json", ".yml", ".yaml")):
            continue
        rel = name[len(prefix):] if name.startswith(prefix) else name
        for t in extract_tokens(git(skill, "show", f"{base}:{name}")):
            before.setdefault(t, rel)
    now_text = "\n".join(
        f.read_text(encoding="utf-8", errors="ignore")
        for f in skill.rglob("*")
        if f.is_file() and f.suffix in (".md", ".json", ".yml", ".yaml", ".py", ".sh")
    )
    lost = sorted(t for t in before if t not in now_text)
    for t in lost:
        print(f"{before[t]}: lost: {t}")
    print(f"-- {len(lost)} token(s) lost since {base}")
    return 1 if lost else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_lint = sub.add_parser("lint")
    p_lint.add_argument("skill_dir", type=Path)
    p_lint.add_argument("--base")
    p_tok = sub.add_parser("tokens")
    p_tok.add_argument("skill_dir", type=Path)
    p_tok.add_argument("--base", default="origin/main")
    args = ap.parse_args()
    if not args.skill_dir.is_dir():
        print(f"{args.skill_dir}: ディレクトリがない", file=sys.stderr)
        return 2
    if args.cmd == "lint":
        return lint(args.skill_dir, args.base)
    return tokens(args.skill_dir, args.base)


if __name__ == "__main__":
    sys.exit(main())
