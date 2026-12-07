---
name: shomrkm-notion
description: shomrkm の Notion ワークスペースを GTD の運用ルールに沿って操作する。Tasks DB、Projects DB、LifeLog、[GTD] Reveiw DB、Knowledge、Links、Books の 7 つの DB にページを追加、更新、検索する。「タスク追加して」「明日XX」「Today に入れて」「Daily Log」「週次レビュー」「Knowledge にまとめて」「未読のLinks」「読書記録」「ai-ready のチケット」「Notion に書いて」「Notion から探して」のように shomrkm の Notion を触る依頼では、必ずこのスキルを使う。DB ID、プロパティ名、GTD のステータス値は references/databases.md にあるので、推測せずに参照する。
---

# shomrkm-notion

## 実行モード

Notion を触る前に判定する。

```bash
[ "${SHOMRKM_NOTION_USE_API:-}" = "true" ] && echo "API" || echo "MCP"
```

- `API`: `references/api-mode.md` を読み、`scripts/notion_api.py` を使う。
- `MCP`: Notion MCP のツールを使う。

DB ID、プロパティ名、運用ルールはどちらのモードでも `references/databases.md` に従う。

## 手順

1. 下の表で読む reference を決め、`references/databases.md` とあわせて読む。
2. ユーザーが指定していない項目を AskUserQuestion で聞く。
3. Notion を読み書きする。
4. 結果を短く報告し、作成・更新したページの URL を添える。

| ユーザーの言葉 | 読む reference |
|---|---|
| タスク追加、明日、Today、Next Actions、Wait for、Someday、TODO、完了、Closed、Archive、ラベル、ai-ready を付ける | `references/tasks-workflow.md` |
| プロジェクト作成、Project ページの本文、Progress Summary | `references/tasks-workflow.md` |
| Daily Log、今日の振り返り、学んだこと記録 | `references/lifelog-workflow.md` |
| 週次レビュー、今週の振り返り | `references/review-workflow.md` |
| Knowledge にまとめる、ナレッジ化、Cornell Note | `references/knowledge-workflow.md` |
| 読んだ記事、Links に追加、後で読む、URL を保存、本を追加、読書記録、読了 | `references/reading-workflow.md` |
| 今日のタスクは、未読は、進行中のプロジェクトは、最近の〜、ai-ready のチケットを取る | `references/query-patterns.md` |

どれにも当てはまらなければ、`references/databases.md` を見て決める。

## ルール

- `task_type`、`due_date`、`labels`、`Tags`、`Status` は、ユーザーが指定しない限り推測で埋めない。
- 質問は AskUserQuestion 1 回にまとめ、2〜3 問を目安に、多くても 4 問にする。文章では質問しない。指定済みの項目は聞き直さない。
- プロパティ名と選択肢は `references/databases.md` から一字も変えずに写す。typo や前後のスペースを含む値がある。
- 今日は `currentDate` を使う。「明日」のような相対的な日付は `YYYY-MM-DD` に直し、ユーザーに確認する。
- `Notion:create-task`、`Notion:create-page`、`Notion:database-query` のような汎用の Notion スキルは使わない。

## Notion MCP のツール

ツール名の接頭辞 (例: `mcp__notion__`) は環境で変わるので、ここでは省いて書く。

| ツール | 用途 |
|---|---|
| `notion-create-pages` | ページを作る。`parent` に `{"data_source_id": "collection://..."}` を渡す |
| `notion-update-page` | プロパティは `command: "update_properties"`、本文の部分置換は `command: "update_content"` |
| `notion-query-data-sources` | DB を検索する。`mode` は `"view"`、`"rows"`、`"sql"` |
| `notion-fetch` | ページ、DB、data source を取得する |
| `notion-search` | キーワードで検索する |

プロパティの書き方:

- タイトル: DB ごとに名前が違う (`Name`、`name`、`名前`、`Title`)。
- 日付: `date:<プロパティ名>:start` に展開する。
- relation: ページの URL の配列。
- multi_select: 値の配列。更新すると配列全体が置き換わる。

## 報告の形

```
✓ Tasks DB に追加しました
  - Name: カフェテリアプランを考える
  - task_type: Today
  - due_date: 2026-05-12 (明日)
  - URL: https://www.notion.so/35bd...
```

検索の結果は表か短いリストで示す。
