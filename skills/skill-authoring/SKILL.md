---
name: skill-authoring
description: スキル (SKILL.md、references/、scripts/) を作る・更新するときに使う。SKILL.md を 100 行以内に収め、行動を変えない理由を削り、手順をリストとスクリプトで決める。scripts/skill_lint.py で検査する。
---

# skill-authoring

## 規則

- 規則1（行動を変えない why を書かない）: 理由を消しても行動が変わらない文と節を消す。
  - lint: `why` (note)
- 規則2（文章より構造で制御する）: 手順は番号付きリスト、分岐は「条件: すること」の箇条書きにする。表は使わない。判定できることは「強制の段階」の上の段から試す。
  - lint: `script`、`split`、`table`
- 規則3（圧縮した語で書く）: 段落で説明している概念を既存の専門用語 1 語にする。定型句と重複を消す。
  - lint: `dup`
- 規則4（SKILL.md は 100 行以内）: 全分岐で要るものだけを SKILL.md に置き、残りは `references/` に出す。
  - lint: `lines`、`split`、`pointer`、`orphan`

## 手順

1. `references/rules.md` と、文章の規則として `../technical-writing/SKILL.md`、`../unslop/SKILL.md` を読む。
2. 修正指示や振り返りから追加するなら、`references/rules.md` の「追加する基準」で、追加するかどうかと強制の段階を決める。
3. 既存の文と追加する内容を 1 文ずつ見て、次のどれに当たるかで扱いを決める。
   - コード、設定ファイル、コマンドの `--help` の出力を読めば分かることの言い直し: 消す。
   - 機械的に判定できる: `references/rules.md` の「強制の段階」の上の段から試し、同じ内容の文は消す。
   - 判断が要る: 文で残す。
4. 書く。更新でも差分を追記せず、最初からその仕様だったとして全体を書き直す。
5. `scripts/skill_lint.py lint <skill-dir>` を実行する。更新なら `--base origin/main` を付け、増えた warn と note だけを見る。
6. error をすべて直す。warn は `references/rules.md` の「warn の直し方」で、直すか残すかを 1 件ずつ決める。note は「note の読み方」に沿って読み直す。
7. 検査やテストを追加したなら、本物の違反 (git の過去の版、既存のスキル) にかけ、違反として検出することを確かめる。
8. 更新なら `scripts/skill_lint.py tokens <skill-dir> --base origin/main` を実行する。消えた識別子、URL、ID のうち、意図して消したもの以外を戻す。
9. 完了条件を満たすまで、5〜8 を繰り返す。
10. スキルの変更だけを含む PR を作る。

## 完了条件

- `lint` の error が 0 件になった。
- 残した warn ごとに、`references/rules.md` の「残してよい」に当たる項目を指せる。
- 追加した検査とテストが、本物の違反を検出した。
- 更新なら、`tokens` が出した lost は、すべて意図して消したものだ。

## 報告

PR の説明に次を書く。

- 変更したスキル
- 変更前と変更後の、`lint` の error と warn の件数、SKILL.md の行数
- 残した warn とその理由
- 追加した検査
