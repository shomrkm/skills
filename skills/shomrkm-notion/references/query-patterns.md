# query-patterns.md: DB の検索

view の URL は `references/databases.md` にある。

## このパターンを使う依頼

ユーザーが次のように言ったときに使う。

- 「今日のタスクは?」「Today に何がある?」「今日やること」
- 「ai-ready のチケットは?」「今週 AI に任せられるタスクは?」
- 「未読の Links は?」「後で読む一覧」
- 「進行中のプロジェクトは?」「In Progress のプロジェクト」
- 「最近の Knowledge」「最近書いたメモ」
- 「今週の Daily Log」「先週の活動」
- 「(キーワード) で検索」「Notion から探して」

## 依頼ごとの検索方法

保存済みの view を使う検索は、`notion-query-data-sources` に `mode: "view"` と view の URL を渡す。

```jsonc
{
  "data": {
    "mode": "view",
    "view_url": "https://www.notion.so/shomrkm/66adfdd3961e48c8a533ec01dbf24478?v=259d4af9764f8067b2e8000c4d28c973"
  }
}
```

### 今日のタスク

Tasks DB の In-Progress の view を検索する。

```
view_url: https://www.notion.so/shomrkm/66adfdd3961e48c8a533ec01dbf24478?v=259d4af9764f8067b2e8000c4d28c973
```

この view は、未完了で、期限が 1 週間以内か `task_type` が `Today` のタスクを返す。結果から `task_type` が `Today` のものだけを選んで見せてもよい。

### Next Actions

In-Progress の view を検索し、結果から `task_type` が `Next Actions` のものを選ぶ。

### ai-ready のチケットを日付の範囲で取る

`ai-ready` は、AI がチケットを読むだけで実行できるタスクを表す (`databases.md` を参照)。取り出し方は、環境変数 `NOTION_TOKEN` があるかどうかで決める。`SHOMRKM_NOTION_USE_API` の値には関係しない。

`NOTION_TOKEN` があるときは、スクリプトを 1 回実行する。

```bash
# 期限が 12/1〜12/14 の未完了の ai-ready チケットを、本文つきで取る
scripts/notion_api.py ai-ready --from 2026-12-01 --to 2026-12-14 --content
```

| オプション | 意味 |
|---|---|
| `--from`、`--to` | 範囲の始まりと終わり。その日も含む。片方だけでもよく、両方省くと期間で絞らない |
| `--date-prop` | 範囲を当てる日付のプロパティ。既定は `due_date`。`working date` と `completed_at` も選べる |
| `--include-done` | `Completed`、`Closed`、archive 済みのタスクも含める。既定では除く |
| `--content` | 各チケットの本文 (Goal、Constraints、Context、References) を markdown で付ける |
| `--limit` | 返す件数の上限。既定は 50 |

スクリプトは、各チケットの `url`、プロパティ、本文 (`--content` を付けたとき) を JSON で返す。並び順は期限の早い順だ。AI に作業させるときは `--content` を付ける。チケットごとに fetch し直さずに済む。範囲を指定すると、日付が空のチケットは結果に入らない。

`NOTION_TOKEN` がないときは、`notion-query-data-sources` の `mode: "sql"` で次の SQL を実行する。`params` に `["2026-12-01", "2026-12-14"]` のように範囲を渡す。

```sql
SELECT url, "Name", "task_type", "date:due_date:start" AS due, "description", "project"
FROM "collection://b2b78cf4-0ad7-4bba-bfde-3f2691b3be25"
WHERE EXISTS (SELECT 1 FROM json_each("labels") WHERE value = 'ai-ready')
  AND "date:due_date:start" BETWEEN ? AND ?
  AND "task_type" NOT IN ('Completed', 'Closed')
  AND " is_archived" = '__NO__'
ORDER BY due
```

SQL では本文を取れない。作業に入るチケットだけを `notion-fetch` で開く。

### 未読の Links

Links の Unread の view を検索する。`Status` が `Finished` でも `Closed` でもないリンクが返る。

```
view_url: https://www.notion.so/shomrkm/e628b52db7d04ebfbde8d94671e1af5c?v=c0aa238bf08f4063803f9b0d3e48fd72
```

### 進行中のプロジェクト

Projects DB の In Progress の view を検索する。

```
view_url: https://www.notion.so/shomrkm/85f41c09281a44cb8883aa6ec0309402?v=bf395f58a7da4dc1ba7c83b0e01c7ea5
```

### 最近の Knowledge

Knowledge の All の view を検索する。`Archived` のナレッジを除き、作成日の新しい順に返る。

```
view_url: https://www.notion.so/shomrkm/20b5ffeef46347f6991d7648f07de698?v=a9c198d418be4495a4ecd6afa9a0c759
```

### 今週の Daily Log

LifeLog の table の view を検索する。結果から、`Date` が今週 (例: 2026-05-04〜2026-05-10) のものだけを選ぶ。

```
view_url: https://www.notion.so/shomrkm/43772e6fc21c4755b5c37a6ed77955a2?v=41f4b0017edd40a8862ad6d3600377dc
```

### キーワードで探す

ワークスペース全体から探すときは、`notion-search` に `query` を渡す。1 つの DB の中だけを探すときは、`data_source_url` も渡す。

```jsonc
{
  "query": "Claude Code hooks",
  "data_source_url": "collection://8288e3ed-6a64-4bc5-882c-04b78b775fc1",  // Knowledge の中だけを探す
  "page_size": 10
}
```

## 結果の見せ方

タスクは表で見せる。

```
| task_type | due_date | Name | project |
|---|---|---|---|
| Today | 2026-05-11 | Claude Code わいわいウィークの録画を見る | - |
| Today | 2026-05-11 | バグバッシュで出たバグを分析する | (m2) claude code... |
```

Links は短いリストで見せる。

```
未読の Links (Top 10):
1. [Reading] Claude Code Hooks — Technology, claude code
   https://example.com/...
2. [Ready to Start] AI Agent パターン — ai, AI Agent
   https://example.com/...
```

## 検索で AskUserQuestion を使う場面

検索では、まず結果を出す。絞り込みが要るときだけ、結果を見せたあとに提案する。次の場合は先に聞く。

- 結果が 20 件を超える。`Tags` や期間で絞るかを聞く。
- 「最近」の範囲が決まらない。1 週間か 1 か月かを聞く。
- どの DB を探すかが決まらない。候補の DB を示す。

## 週次レビューのための集計

週次レビューのときに、次の情報を集める。

### 今週完了したタスク

`task_type` が `Completed` で、`completed_at` が振り返る期間に入るタスクを集める。Tasks DB の All の view は `Today`、`Next Actions`、`Someday / Maybe`、`Wait for`、`Routin` のタスクしか返さないので、完了したタスクは取れない。`mode: "sql"` で `date:completed_at:start` の範囲を指定して取る。

### 進行中のプロジェクトの進み具合

Projects DB の In Progress の view を検索し、`progress` の値を見せる。

### 今週の Daily Log の件数と内容

LifeLog の table の view を検索し、`Date` が振り返る期間に入るものを選ぶ。

## SQL (`mode: "sql"`) の注意点

`notion-query-data-sources` の `mode: "sql"` には、Notion のプロパティの型から来る制約がある。

### rollup と formula は SQL から読めない

rollup と formula の列は、SQL のテーブルにない。SELECT すると `no such column` のエラーになる。

| 読めない列 | 型 | 代わりの方法 |
|---|---|---|
| Projects DB の `progress` | rollup | Tasks DB から `task_type` を数えて集計する |
| Tasks DB の `is_completed` | formula | `task_type = 'Completed'` で判定する |
| Tasks DB の `is_delayed` | formula | `date:due_date:start` を今日と比べる |

SQL から読める列は、`SELECT * FROM "collection://..." LIMIT 1` の結果で確かめられる。結果にない列は SELECT できない。クエリを推測で書く前に、これで確かめる。

### 日付の列は展開した名前で書く

`due_date` ではなく `date:due_date:start` と書く。書き込むときと同じ規則だ。

```sql
SELECT "Name", "date:due_date:start" AS due
FROM "collection://b2b78cf4-0ad7-4bba-bfde-3f2691b3be25"
WHERE "date:due_date:start" < '2026-07-25'
```

### スペースを含む列名はダブルクォートで囲む

` is_archived` (先頭にスペースがある) や `working date` は、必ずダブルクォートで囲む。

```sql
WHERE " is_archived" = '__NO__'
```

### checkbox は文字列で比べる

`true` と `false` ではなく、`'__YES__'` と `'__NO__'` で比べる。

### multi_select は JSON 配列の文字列として返る

Tasks DB の `labels` は、SQL では `'["ai-ready"]'` という文字列になる。`"labels" = 'ai-ready'` では一致しない。`json_each` で配列を展開して比べる。

```sql
SELECT "Name", "task_type", "labels"
FROM "collection://b2b78cf4-0ad7-4bba-bfde-3f2691b3be25"
WHERE EXISTS (SELECT 1 FROM json_each("labels") WHERE value = 'ai-ready')
  AND " is_archived" = '__NO__'
```

`LIKE '%ai-ready%'` は使わない。`ai-ready` を含む別の値にも一致する。

### 完了したタスクは archive されている

集計でいちばん間違えやすい点だ。運用上、`task_type = 'Completed'` のタスクは、ほぼすべて ` is_archived = '__YES__'` になっている。実測では、`Completed` の 1654 件がすべて archive されていた。

そのため、` is_archived = '__NO__'` で絞ると、完了したタスクが 1 件も取れない。

| 目的 | 条件 |
|---|---|
| 未完了のタスクを一覧にする | ` is_archived = '__NO__'` |
| 完了数を含めて集計する | archive では絞らない。`task_type` で分ける |
| ある期間に完了したタスクを取る | archive では絞らない。`date:completed_at:start` の範囲で絞る |

進捗率 (全 M 件のうち完了 N 件) を出すときに archive で絞ると、N が必ず 0 になる。

## 避けること

- 結果を大量に返す。既定では 10 件ほどに絞る。
- すべてのプロパティを出す。`Name`、`status`、`due_date` のような主なものだけを出す。
- ユーザーに URL を渡し忘れる。各行に Notion の URL を含める。
- view の URL を間違える。`v=` のあとの ID を `databases.md` から写す。
- rollup と formula を SELECT する。`progress`、`is_completed`、`is_delayed` は読めない。
- 日付をそのままの列名で SELECT する。`due_date` ではなく `date:due_date:start` と書く。
- multi_select を `=` で比べる。`labels` は JSON 配列の文字列なので、`json_each` を使う。

## 報告の例

```
今日のタスク (task_type=Today, 4件):

| due | Name | project |
|---|---|---|
| 2026-05-11 | Claude Code わいわいウィークの録画を見る | - |
| 2026-05-11 | バグバッシュで出たバグを分析し skills を更新する | (m2) claude code... |
| 2026-05-11 | hooks を使って skill や rule を自動でアップデート | (m2) claude code... |
| 2026-05-16 | カフェテリアプラン考える | - |

URL: https://www.notion.so/shomrkm/66adfdd3961e48c8a533ec01dbf24478?v=259d4af9764f8067b2e8000c4d28c973
```
