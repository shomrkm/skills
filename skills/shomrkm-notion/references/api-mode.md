# api-mode.md: REST API で操作する

`SHOMRKM_NOTION_USE_API` が `true` のときに使う。

## スクリプトの使い方

`scripts/notion_api.py` を実行する。DB は `tasks`、`projects`、`knowledge`、`lifelog`、`review`、`links`、`books` で指定する。

```bash
# 検索。--filter には Notion API の filter オブジェクトを渡す。複数の条件は and か or で囲む
scripts/notion_api.py query tasks \
  --filter '{"property":"task_type","select":{"equals":"Today"}}'
scripts/notion_api.py query projects \
  --filter '{"property":"status","status":{"equals":"in-progress"}}' \
  --sort 'Created time:desc'

# ai-ready のチケット。オプションは query-patterns.md にある
scripts/notion_api.py ai-ready --from 2026-12-01 --to 2026-12-14 --content

# 取得。--content で本文も markdown で返す
scripts/notion_api.py get <page_id> --content

# 作成
scripts/notion_api.py create tasks --props '{
  "Name": "カフェテリアプランを考える",
  "task_type": "Today",
  "due_date": "2026-07-31"
}'
scripts/notion_api.py create knowledge \
  --props '{"Title":"XX の仕組み","Tags":["AI","claude"],"Status":"completed","is leaning note":"__YES__"}' \
  --content-file /tmp/note.md

# 更新
scripts/notion_api.py update <page_id> --props '{
  "task_type": "Completed",
  "completed_at": "2026-07-26"
}'
```

`--props` の値は、MCP と違って展開しない。日付は `"due_date": "2026-07-31"`、multi_select は `"labels": ["ai-ready"]` と書く。プロパティ名は `databases.md` のとおりに書く。

multi_select の更新は配列全体の置き換えになる。値を足すときは、先に `get` で今の値を読む。

## できないこと

- ページ本文の部分置換 (Projects DB の `Progress Summary` の更新を含む)
- ワークスペース全体の検索

本文の更新が必要になったら、ほかの方法で書き換えず、API モードではできないことを報告して MCP の環境での実行を勧める。

## セットアップとエラー

| 症状 | 対処 |
|---|---|
| `NOTION_TOKEN が未設定です` | 個人のアカウントで https://www.notion.so/my-integrations から Integration を作り ([Read content]、[Update content]、[Insert content] にチェック)、`ntn_` で始まるトークンを `~/.claude/.env` に `NOTION_TOKEN=ntn_...` と書いてもらう |
| `object_not_found` | Integration が DB に接続されていない。Notion で DB を開き、[...] の [Connections] から追加してもらう。Tasks DB、Projects DB、[GTD] Reveiw DB は親ページ `Tasks` (`4e75992124e84369a2c9cb3c727521a8`) に接続すればまとめて通る。Knowledge と LifeLog は個別に接続する |
| `unauthorized` | `NOTION_TOKEN` が無効。発行し直してもらう |
| `validation_error`、警告「プロパティが存在しません」 | プロパティ名か値が違う。`databases.md` と比べる |
| 警告「書き込めません」 | rollup か formula (`progress`、`is_completed`、`is_delayed`) に書こうとしている |

接続を確かめるには `scripts/notion_api.py query tasks --limit 3` を実行する。
