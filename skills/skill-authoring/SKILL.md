---
name: skill-authoring
description: スキル (SKILL.md、references/、scripts/) を作る・更新するときに使う。SKILL.md を 100 行以内に収め、行動を変えない理由を削り、手順をリストとスクリプトで決める。scripts/skill_lint.py で検査する。
---

# skill-authoring

## 規則

- 規則1（行動を変えない why を書かない）: 理由を消しても行動が変わらない文と節を消す。lint: `why` (note)
- 規則2（文章より構造で制御する）: 手順は番号付きリスト、分岐は「条件: すること」の箇条書きにし、毎回同じ操作や判定は `scripts/` に置く。表は使わない。lint: `script`、`split`、`table`
- 規則3（圧縮した語で書く）: 段落で説明している概念を既存の専門用語 1 語にする。定型句と重複を消す。lint: `dup`
- 規則4（SKILL.md は 100 行以内）: 全分岐で要るものだけ SKILL.md に置き、残りは `references/` に出す。lint: `lines`、`split`、`pointer`、`orphan`

## 手順

1. 更新なら、書く前に `scripts/skill_lint.py lint <skill-dir>` を実行し、指摘を控える。
2. `references/rules.md` と、文章の規則として `../technical-writing/SKILL.md`、`../unslop/SKILL.md` を読む。
3. 書く。更新でも差分を追記せず、最初からその仕様だったとして全体を書き直す。
4. `scripts/skill_lint.py lint <skill-dir>` を実行する。
5. error をすべて直す。warn は `references/rules.md` の「warn の直し方」で、直すか残すかを 1 件ずつ決める。note は同じファイルの「note の読み方」で読み直す。
6. 更新なら `scripts/skill_lint.py tokens <skill-dir> --base origin/main` を実行する。消えた識別子、URL、ID のうち、意図して消したもの以外を戻す。
7. 4〜6 を、完了条件を満たすまで繰り返す。

## 完了条件

- `lint` の error が 0 件。
- 残した warn のそれぞれについて、`references/rules.md` の「残してよい」に当たる項目を指せる。
- 更新なら、`tokens` が出した lost がすべて意図して消したもの。
- PR の説明に、変更前と変更後の `lint` の error と warn の件数と、SKILL.md の行数を書いた。
