import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "skill_lint.py"

FRONT = "---\nname: demo\ndescription: デモのスキル。\n---\n\n# demo\n"


def run(*args, cwd=None):
    p = subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, cwd=cwd)
    return p.returncode, p.stdout


class LintTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.skill = Path(self.tmp.name) / "demo"
        self.skill.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text):
        path = self.skill / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def lint(self):
        return run("lint", str(self.skill))

    def test_clean_skill_passes(self):
        self.write("SKILL.md", FRONT + "\n1. `scripts/run.sh` を実行する。\n")
        self.write("scripts/run.sh", "echo ok\n")
        code, out = self.lint()
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s), 0 warning(s), 0 note(s)", out)

    def test_over_100_lines_is_error(self):
        self.write("SKILL.md", FRONT + "行。\n" * 100)
        code, out = self.lint()
        self.assertEqual(code, 1)
        self.assertIn("error lines", out)

    def test_name_must_match_directory(self):
        self.write("SKILL.md", FRONT.replace("name: demo", "name: other"))
        code, out = self.lint()
        self.assertEqual(code, 1)
        self.assertIn("ディレクトリ名と違う", out)

    def test_missing_pointer_target_is_error(self):
        self.write("SKILL.md", FRONT + "\n`references/none.md` を読む。\n")
        code, out = self.lint()
        self.assertEqual(code, 1)
        self.assertIn("error pointer: references/none.md", out)

    def test_unreferenced_file_is_orphan(self):
        self.write("SKILL.md", FRONT)
        self.write("references/lonely.md", "# lonely\n")
        _, out = self.lint()
        self.assertIn("references/lonely.md:1: warn orphan", out)

    def test_why_is_note_and_does_not_fail(self):
        self.write("SKILL.md", FRONT + "\nAPI は遅いためだ。\n設定は消えるので、先に保存する。\n")
        code, out = self.lint()
        self.assertEqual(code, 0, out)
        self.assertIn("note why: 理由の文: API は遅いためだ。", out)
        self.assertIn("note why: 理由の節: 設定は消えるので、先に保存する。", out)
        self.assertIn("0 warning(s), 2 note(s)", out)

    def test_why_skips_mentions_examples_and_templates(self):
        self.write("SKILL.md", FRONT + "\n"
                   "「〜が、〜し、〜ので、〜」と読点でつなぎ続けない。\n"
                   "NG: 将来の拡張性を考慮したためです。\n"
                   "> 詰まった。だから\n"
                   "- Because: なぜ起きたか\n")
        _, out = self.lint()
        self.assertNotIn("why", out)

    def test_set_phrases_are_not_linted(self):
        self.write("SKILL.md", FRONT + "\n設定することができる。ここでは手順を説明する。\n")
        _, out = self.lint()
        self.assertIn("0 error(s), 0 warning(s), 0 note(s)", out)

    def test_long_bash_block_is_script_candidate(self):
        self.write("SKILL.md", FRONT + "\n```bash\na\nb\nc\nd\n```\n")
        _, out = self.lint()
        self.assertIn("warn script", out)

    def test_size_checks_skip_references(self):
        self.write("SKILL.md", FRONT + "\n`references/big.md` を読む。\n")
        self.write("references/big.md", "## 大きい節\n" + "行\n" * 40 + "```bash\na\nb\nc\nd\n```\n")
        _, out = self.lint()
        self.assertNotIn("warn split", out)
        self.assertNotIn("warn script", out)

    def test_duplicate_line_across_files(self):
        line = "プロパティ名は databases.md から一字も変えずに写す。\n"
        self.write("SKILL.md", FRONT + "\n`references/a.md` を読む。\n" + line)
        self.write("references/a.md", line)
        _, out = self.lint()
        self.assertIn("references/a.md:1: warn dup", out)

    def test_space_around_digits(self):
        self.write("SKILL.md", FRONT + "\n100 行以内にする。\n上限は 100。\n既定で18:00 から09:00 まで。\n")
        _, out = self.lint()
        self.assertIn("SKILL.md:8: warn space", out)
        self.assertIn("SKILL.md:9: warn space", out)
        self.assertIn("SKILL.md:10: warn space", out)

    def test_space_check_skips_code_words_and_quotes(self):
        self.write("SKILL.md", FRONT + "\n`3 行` を見る。h1 は1つ。Python 3.9 で動く。SKILL.md:12 と同じ。「100 行」ではなく「100行」と書く。\n"
                   "1. 手順を書く。\n")
        _, out = self.lint()
        self.assertNotIn("warn space", out)

    def test_table_is_warned_in_any_doc(self):
        table = "| a | b |\n|---|---|\n| 1 | 2 |\n"
        self.write("SKILL.md", FRONT + "\n`references/a.md` を読む。\n\n" + table)
        self.write("references/a.md", table)
        _, out = self.lint()
        self.assertIn("SKILL.md:10: warn table", out)
        self.assertIn("references/a.md:1: warn table", out)

    def test_trigger_heading_in_body(self):
        self.write("SKILL.md", FRONT + "\n## いつ使うか\n")
        _, out = self.lint()
        self.assertIn("description に書く", out)


def commit_skill(repo, text):
    skill = repo / "skills" / "demo"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text(text, encoding="utf-8")
    git = ["git", "-C", str(repo), "-c", "user.email=t@example.com", "-c", "user.name=t"]
    subprocess.run(git[:3] + ["init", "-q"], check=True)
    subprocess.run(git + ["add", "."], check=True)
    subprocess.run(git + ["commit", "-qm", "init"], check=True)
    return skill


TABLE = "| a | b |\n|---|---|\n| 1 | 2 |\n"


class BaseTest(unittest.TestCase):
    def test_only_new_warnings_are_shown(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = commit_skill(Path(tmp), FRONT + "\n" + TABLE)
            (skill / "SKILL.md").write_text(FRONT + "\n" + TABLE + "\n本文。\n\n" + TABLE, encoding="utf-8")
            _, out = run("lint", str(skill), "--base", "HEAD")
            self.assertEqual(out.count("warn table"), 1, out)
            self.assertIn("SKILL.md:14: warn table", out)
            self.assertIn("base にもあった warn と note 1件は省いた", out)

    def test_errors_are_always_shown(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = commit_skill(Path(tmp), FRONT + "行。\n" * 100)
            code, out = run("lint", str(skill), "--base", "HEAD")
            self.assertEqual(code, 1)
            self.assertIn("error lines", out)

    def test_new_skill_has_no_base(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = commit_skill(Path(tmp), FRONT)
            new = skill.parent / "fresh"
            new.mkdir()
            (new / "SKILL.md").write_text(FRONT.replace("demo", "fresh") + "\n" + TABLE, encoding="utf-8")
            _, out = run("lint", str(new), "--base", "HEAD")
            self.assertIn("warn table", out)


class TokensTest(unittest.TestCase):
    def test_reports_lost_tokens(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = commit_skill(Path(tmp), FRONT + "`keep_me` と `drop_me`、https://example.com/x\n")
            (skill / "SKILL.md").write_text(FRONT + "`keep_me`\n", encoding="utf-8")
            (skill / "scripts").mkdir()
            (skill / "scripts" / "run.sh").write_text("echo https://example.com/x\n", encoding="utf-8")
            code, out = run("tokens", str(skill), "--base", "HEAD")
            self.assertEqual(code, 1)
            self.assertIn("lost: drop_me", out)
            self.assertNotIn("lost: https://example.com/x", out)
            self.assertNotIn("lost: keep_me", out)


if __name__ == "__main__":
    unittest.main()
