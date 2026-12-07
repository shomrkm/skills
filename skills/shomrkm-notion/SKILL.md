---
name: shomrkm-notion
description: shomrkm の Notion ワークスペースを GTD の運用ルールに沿って操作する。Tasks DB、Projects DB、LifeLog、[GTD] Reveiw DB、Knowledge、Links、Books の 7 つの DB にページを追加、更新、検索する。「タスク追加して」「明日XX」「Today に入れて」「Daily Log」「週次レビュー」「Knowledge にまとめて」「未読のLinks」「読書記録」「ai-ready のチケット」「Notion に書いて」「Notion から探して」のように shomrkm の Notion を触る依頼では、必ずこのスキルを使う。DB ID、プロパティ名、GTD のステータス値は references/databases.md にあるので、推測せずに参照する。
---

# shomrkm-notion

shomrkm の Notion ワークスペースを操作するためのスキル。GTD の運用ルールに沿って、Tasks DB、Projects DB、LifeLog、[GTD] Reveiw DB、Knowledge、Links、Books の 7 つの DB を扱う。

## いつ使うか

shomrkm が次のような依頼をしたときに使う。

- 「タスク追加して」「明日XX」「Today に入れて」「Next Actions」「Wait for」
- 「Daily Log 書く」「今日の振り返り」「学んだこと記録」
- 「週次レビュー」「今週の振り返り」
- 「Knowledge にまとめて」「ナレッジ化」「Cornell Note」
- 「読んだ記事」「Links に追加」「後で読む」「未読の Links」
- 「読書記録」「本を追加」
- 「今日のタスクは？」「進行中のプロジェクトは？」「最近の Knowledge」「ai-ready のチケット」
- 「Notion に書いて」「Notion から探して」

## 最初に実行モードを判定する

Notion を触る前に、環境変数 `SHOMRKM_NOTION_USE_API` を確認する。

```bash
[ "${SHOMRKM_NOTION_USE_API:-}" = "true" ] && echo "API" || echo "MCP"
```

| 値 | 使う経路 |
|---|---|
| `true` | REST API。`references/api-mode.md` を読み、`scripts/notion_api.py` を使う |
| 未設定、またはそれ以外 | Notion MCP。このファイルの手順に従う |

会社 PC では、Notion MCP が会社のワークスペースに接続されている。そのため MCP からは個人の Notion を読み書きできない。会社 PC では `SHOMRKM_NOTION_USE_API=true` を設定し、API 経由に切り替える。

DB ID、プロパティ名、GTD の運用ルールはどちらのモードでも同じで、`references/databases.md` を正とする。

## 守ること

### 推測しない

- `task_type`、`due_date`、`labels`、`Tags`、`Status` は、ユーザーが指定しない限り推測で埋めない。
- わからない項目は AskUserQuestion で聞く。文章で質問しない。
- 1 回の依頼で聞くのは 2〜3 問を目安にし、多くても 4 問にする。AskUserQuestion は 1 回にまとめる。
- ユーザーがすでに指定した項目は聞き直さない。

### DB ID とプロパティ名は databases.md から写す

プロパティ名や選択肢は、typo も含めて完全に一致しないと書き込みが失敗する。記憶から書かずに `references/databases.md` を読んで写す。間違えやすいのは次の値だ。

- `Reveiw` (Review ではない)
- `Bisiness` (Business ではない)
- `Pratical Book` (Practical ではない)
- `Raad it again` (Read ではない)
- `is leaning note` (learning ではない)
- `種別 ` (末尾にスペースがある)

### 日付は今日を基準に決める

- 環境コンテキストの `currentDate` を今日として使う。
- 「明日」「今週中」のような相対的な日付は、具体的な日付に直してからユーザーに確認する。たとえば今日が 2026-05-11 なら「明日は 2026-05-12 でよいか」と聞く。
- 日付は `YYYY-MM-DD` で書く。MCP では `date:due_date:start` のように展開したプロパティ名を使う。

### GTD の値は完全一致で書く

`task_type` の値は `Today`、`Next Actions`、`Someday / Maybe`、`Wait for`、`Completed`、`Routin`、`Closed` の 7 つだけだ。`Someday / Maybe` はスラッシュの前後にスペースがある。`Routin` は Notion 側の表記のままで、Routine ではない。

### 作成・更新したページの URL を返す

ユーザーがクリックして開けるように、作成または更新したページの URL を報告に含める。

## 読む reference を決める

ユーザーの言葉から、次に読む reference を決める。

| ユーザーの言葉 | 読む reference | 対象の DB |
|---|---|---|
| タスク追加、明日、Today、Next Actions、Wait for、Someday、TODO | `references/tasks-workflow.md` | Tasks DB |
| タスクを完了、Closed に、Archive | `references/tasks-workflow.md` | Tasks DB |
| タスクにラベルを付ける・外す、ai-ready を付ける | `references/tasks-workflow.md` | Tasks DB |
| ai-ready のチケットを取る、AI に任せられるタスクは | `references/query-patterns.md` | Tasks DB |
| プロジェクト作成、Project 追加、プロジェクト化 | `references/tasks-workflow.md` | Projects DB |
| Project ページの本文を読む・書く、Progress Summary 更新 | `references/tasks-workflow.md` | Projects DB |
| Daily Log、今日の振り返り、学んだこと記録 | `references/lifelog-workflow.md` | LifeLog |
| 週次レビュー、今週の振り返り | `references/review-workflow.md` | [GTD] Reveiw DB |
| Knowledge にまとめる、ナレッジ化、Cornell Note | `references/knowledge-workflow.md` | Knowledge |
| 読んだ記事、Links に追加、後で読む、URL を保存 | `references/reading-workflow.md` | Links |
| 本を追加、読書記録、読了 | `references/reading-workflow.md` | Books |
| 今日のタスクは、未読は、進行中のプロジェクトは、最近の〜 | `references/query-patterns.md` | 複数の DB |

`SHOMRKM_NOTION_USE_API=true` のときは、上の reference に加えて `references/api-mode.md` も読む。どの reference にも当てはまらないときは、`references/databases.md` で全体を見てから決める。

## 作業の流れ

1. 上の表で、依頼に対応する reference を決める。
2. `references/databases.md` を読み、DB ID とプロパティ名を確認する。
3. 対応する reference を読み、手順と確認する項目を確認する。
4. わからない項目を AskUserQuestion で聞く。
5. Notion MCP のツールで読み書きする。
6. 結果を短く報告し、ページの URL を添える。

## Notion MCP のツール

ツール名の接頭辞は、MCP の接続方法によって変わる (例: `mcp__notion__notion-fetch`、`mcp__claude_ai_Notion__notion-fetch`)。このスキルでは接頭辞を省いて書く。

| ツール | 用途 |
|---|---|
| `notion-create-pages` | ページを作る。`parent` に `{"data_source_id": "collection://..."}` を渡す |
| `notion-update-page` | ページを更新する。プロパティは `command: "update_properties"`、本文の部分置換は `command: "update_content"` |
| `notion-query-data-sources` | DB を検索する。保存済みの view を使う `mode: "view"`、条件で絞る `mode: "rows"`、SQL の `mode: "sql"` がある |
| `notion-fetch` | ページ、DB、data source の中身を取得する |
| `notion-search` | ワークスペースをキーワードで検索する |

プロパティは次の形で書く。

- タイトル: DB ごとに名前が違う (`Name`、`name`、`名前`、`Title`)。`references/databases.md` で確認する。
- 日付: `date:<プロパティ名>:start` の形に展開する (例: `date:due_date:start`)。
- relation: 関連ページの URL の配列。
- select: 選択肢の値そのもの。
- multi_select: 値の配列。更新すると配列全体が置き換わる。

## 汎用の Notion スキルは使わない

`Notion:create-task`、`Notion:create-page`、`Notion:database-query` は使わない。汎用のスキルは shomrkm の DB ID も GTD の値も知らないので、typo を含むプロパティ名を正しく書けない。

## 報告の形

作成や更新の報告は短くする。

```
✓ Tasks DB に追加しました
  - Name: カフェテリアプランを考える
  - task_type: Today
  - due_date: 2026-05-12 (明日)
  - URL: https://www.notion.so/35bd...
```

検索の結果は、表か短いリストで示す。

## 環境コンテキスト

システムコンテキストに次の値があれば使う。

- `currentDate`: 今日の日付。相対的な日付を決める基準にする。
- `userEmail`: ユーザーを識別する。shomrkm の Notion アカウントのはずだ。
