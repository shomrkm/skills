# query-patterns.md: DB の検索

## 依頼ごとの検索方法

view を使う検索は `notion-query-data-sources` に `{"data": {"mode": "view", "view_url": "<URL>"}}` を渡す。view の URL は `databases.md` にある。

| 依頼 | 検索方法 |
|---|---|
| 今日のタスク | Tasks DB の In-Progress の view。結果から `task_type` が `Today` のものを選ぶ |
| Next Actions | Tasks DB の In-Progress の view。結果から `task_type` が `Next Actions` のものを選ぶ |
| ai-ready のチケット | 下の「ai-ready のチケットを日付の範囲で取る」 |
| 未読の Links | Links の Unread の view |
| 進行中のプロジェクト | Projects DB の In Progress の view |
| 最近の Knowledge | Knowledge の All の view |
| 今週の Daily Log | LifeLog の view (`https://www.notion.so/shomrkm/43772e6fc21c4755b5c37a6ed77955a2?v=41f4b0017edd40a8862ad6d3600377dc`)。結果から `Date` が今週のものを選ぶ |
| キーワード | `notion-search` に `query` を渡す。1 つの DB に絞るなら `data_source_url` も渡す |

検索では先に結果を出す。結果が 20 件を超えるとき、「最近」の範囲が決まらないとき、どの DB を探すかが決まらないときだけ、AskUserQuestion で絞り込みを聞く。

## ai-ready のチケットを日付の範囲で取る

環境変数 `NOTION_TOKEN` があれば、`SHOMRKM_NOTION_USE_API` の値にかかわらずスクリプトを使う。

```bash
scripts/notion_api.py ai-ready --from 2026-12-01 --to 2026-12-14 --content
```

| オプション | 意味 |
|---|---|
| `--from`、`--to` | 範囲の始まりと終わり (その日を含む)。省いた側は絞らない |
| `--date-prop` | 範囲を当てるプロパティ。既定は `due_date`。`working date`、`completed_at` も選べる |
| `--include-done` | `Completed`、`Closed`、archive 済みも含める |
| `--content` | 本文を markdown で付ける。AI に作業させるときに付ける |
| `--limit` | 件数の上限。既定は 50 |

結果は期限の早い順の JSON になる。範囲を指定すると、日付が空のチケットは入らない。

`NOTION_TOKEN` がなければ、`mode: "sql"` で次を実行し、`params` に `["2026-12-01", "2026-12-14"]` のように範囲を渡す。本文は作業するチケットだけ `notion-fetch` で取る。

```sql
SELECT url, "Name", "task_type", "date:due_date:start" AS due, "description", "project"
FROM "collection://b2b78cf4-0ad7-4bba-bfde-3f2691b3be25"
WHERE EXISTS (SELECT 1 FROM json_each("labels") WHERE value = 'ai-ready')
  AND "date:due_date:start" BETWEEN ? AND ?
  AND "task_type" NOT IN ('Completed', 'Closed')
  AND " is_archived" = '__NO__'
ORDER BY due
```

## 週次レビューのための集計

- 今週完了したタスク: `mode: "sql"` で、`task_type = 'Completed'` かつ `date:completed_at:start` が振り返る期間に入るものを取る。Tasks DB の view は完了したタスクを返さない。
- 進行中のプロジェクト: Projects DB の In Progress の view から、`progress` の値を見せる。
- 今週の Daily Log: LifeLog の view から、`Date` が振り返る期間に入るものを選ぶ。

## SQL (`mode: "sql"`) の書き方

- rollup と formula (`progress`、`is_completed`、`is_delayed`) は SELECT できない。完了は `task_type = 'Completed'` で、遅延は `date:due_date:start` と今日の比較で判定する。読める列は `SELECT * FROM "collection://..." LIMIT 1` で確かめる。
- 日付は `date:due_date:start` のように展開した列名で書く。
- スペースを含む列名 (`" is_archived"`、`"working date"`) はダブルクォートで囲む。
- checkbox は `'__YES__'`、`'__NO__'` と比べる。
- multi_select は `'["ai-ready"]'` のような文字列になる。`=` や `LIKE` ではなく、`EXISTS (SELECT 1 FROM json_each("labels") WHERE value = 'ai-ready')` で比べる。
- 完了したタスクは、ほぼすべて ` is_archived = '__YES__'` になっている。未完了の一覧は ` is_archived = '__NO__'` で絞ってよいが、完了数を含む集計や完了タスクの取得では archive で絞らない。

## 結果の見せ方

既定では 10 件ほどに絞り、主なプロパティと各行の Notion の URL を出す。

```
今日のタスク (task_type=Today, 4件):

| due | Name | project |
|---|---|---|
| 2026-05-11 | Claude Code わいわいウィークの録画を見る | - |
| 2026-05-16 | カフェテリアプラン考える | - |

URL: https://www.notion.so/shomrkm/66adfdd3961e48c8a533ec01dbf24478?v=259d4af9764f8067b2e8000c4d28c973
```

```
未読の Links (Top 10):
1. [Reading] Claude Code Hooks — Technology, claude code
   https://example.com/...
```
