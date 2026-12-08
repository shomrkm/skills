---
name: skill-authoring
description: スキル (SKILL.md、references/、scripts/) を作る・更新するときに使う。SKILL.md を 100 行以内に収め、行動を変えない理由を削り、手順をリストとスクリプトで決める。scripts/skill_lint.py で検査する。
---

# skill-authoring

## 規則

- 規則1（行動を変えない why を書かない）: 理由を消しても行動が変わらない文と節を削除する。lint は `why` を note (読み直す候補) として出す。
- 規則2（文章より構造で制御する）: 手順は番号付きリストにし、条件で分かれる操作は「〜なら〜する」の文を並べた箇条書きにする。表は使わない。機械的に判定できるルールは、スクリプトやテストで守らせる。lint は `script`、`split`、`table` を出す。
- 規則3（圧縮した語で書く）: 段落で説明している概念を、既存の専門用語 1 語にする。定型句と重複を削除する。lint は `dup` を出す。
- 規則4（SKILL.md は 100 行以内）: 全分岐で要るものだけを SKILL.md に置き、残りは `references/` に出す。lint は `lines`、`split`、`pointer`、`orphan` を出す。

## 手順

1. `references/rules.md` と、文章の規則として `../technical-writing/SKILL.md`、`../unslop/SKILL.md` を読む。
2. 修正指示や振り返りからルールを追加するなら、`references/rules.md` の「追加する基準」で、追加するかどうかを決める。
3. 既存の文と追加する内容を、1 文ずつ次のように扱う。
   - コード、設定ファイル、コマンドの `--help` の出力を読めば分かることの言い直しは削除する。
   - 機械的に判定できるルールは、`references/rules.md` の「守らせ方の優先順」に沿ってスクリプトやテストに置き換え、置き換えた文は削除する。
   - 判断が要るルールは文で残す。
4. スキルを記述する。更新する場合は差分を追記せず、最初からその仕様だったとして全体を書き直す。
5. `scripts/skill_lint.py lint <skill-dir>` を実行する。lint の結果は、必ず直す error、直すか残すかを決める warn、読み直す候補の note の 3 つに分かれる。更新する場合は `--base origin/main` を付け、増えた warn と note だけを見る。
6. error をすべて直す。warn は `references/rules.md` の「warn（直すか残すかを決めるもの）の扱い」に沿って、直すか残すかを 1 件ずつ決める。note は「note（読み直す候補）の扱い」に沿って読み直す。
7. 検査やテストを追加したなら、本物の違反 (git の過去の版、既存のスキル) にかけ、違反として検出することを確かめる。
8. 更新する場合は `scripts/skill_lint.py tokens <skill-dir> --base origin/main` を実行する。base にはあって今のファイルにない、バッククォートで囲んだ文字列、URL、ID が一覧に出る。意図して削除したもの以外は戻す。
9. 完了条件を満たすまで、5〜8 を繰り返す。
10. スキルの変更だけを含む PR を作る。

## 完了条件

- `lint` の error が 0 件になった。
- 残した warn のそれぞれが、`references/rules.md` で残してよいとしている場合に当たる。
- 追加した検査とテストが、本物の違反を検出した。
- 更新する場合は、`tokens` が出した文字列がすべて、意図して削除したものだ。

## 報告

PR の説明に次を書く。

- 変更したスキル
- 変更前と変更後の、`lint` の error と warn の件数、SKILL.md の行数
- 残した warn とその理由
- 追加した検査
