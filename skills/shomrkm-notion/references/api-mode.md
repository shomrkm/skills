# api-mode.md: REST API で個人の Notion を操作する

## 目次

- API モードを使うとき
- セットアップ
- スクリプトの使い方
- MCP モードとの違い
- よくある失敗

## API モードを使うとき

環境変数 `SHOMRKM_NOTION_USE_API` が `true` のときは、MCP ではなく API モードを使う。

```bash
[ "${SHOMRKM_NOTION_USE_API:-}" = "true" ] && echo "API モード" || echo "MCP モード"
```

会社 PC では、Notion MCP が会社のワークスペースに接続されている。アカウントが別なので、ページを共有しても MCP から個人の Notion は読み書きできない。API のトークンは、トークンを発行したワークスペースに必ずつながる。

個人の Mac では MCP のほうが使いやすい。ページ本文の部分置換のように、API では実装が重い操作ができるからだ。そのため、環境変数が未設定なら MCP を使う。

## セットアップ

### 1. Integration を作る

1. 個人のアカウントで https://www.notion.so/my-integrations を開く。
2. [New integration] を選び、名前を付ける。名前は何でもよい (例: `shomrkm-cli`)。
3. [Capabilities] で、[Read content]、[Update content]、[Insert content] にチェックを入れる。
4. `ntn_` で始まる [Internal Integration Secret] をコピーする。

### 2. トークンを環境変数に置く

```bash
# ~/.claude/.env (chmod 600)
NOTION_TOKEN=ntn_...
SHOMRKM_NOTION_USE_API=true
```

### 3. 各 DB に Integration を接続する

この手順を忘れると、API は `object_not_found` を返す。トークンがあっても、Integration を接続していない DB は API から見えない。

Notion で対象の DB を開き、右上の [...] から [Connections] を選んで、作った Integration を追加する。

接続する DB は、Tasks DB、Projects DB、LifeLog、[GTD] Reveiw DB、Knowledge、Links、Books の 7 つだ。

Tasks DB、Projects DB、[GTD] Reveiw DB は、親ページ `Tasks` (`4e75992124e84369a2c9cb3c727521a8`) の下にある。親ページに接続すれば、この 3 つにまとめて接続できる。Knowledge と LifeLog は別のページの下にあるので、それぞれに接続する。

### 4. つながるかを確かめる

```bash
scripts/notion_api.py query tasks --limit 3
```

## スクリプトの使い方

`scripts/notion_api.py` は実行するだけでよく、中身を読む必要はない。DB は `tasks`、`projects`、`knowledge`、`lifelog`、`review`、`links`、`books` の名前で指定する。

### 検索する

```bash
# 今日のタスク
scripts/notion_api.py query tasks \
  --filter '{"property":"task_type","select":{"equals":"Today"}}'

# 進行中の Project を、作成日の新しい順に
scripts/notion_api.py query projects \
  --filter '{"property":"status","status":{"equals":"in-progress"}}' \
  --sort 'Created time:desc'

# 未読の Links
scripts/notion_api.py query links \
  --filter '{"property":"Status","select":{"does_not_equal":"Finished"}}'
```

`--filter` には、Notion API の filter オブジェクトをそのまま渡す。複数の条件は `and` か `or` で囲む。

```json
{"and":[{"property":"task_type","select":{"equals":"Next Actions"}},
        {"property":"due_date","date":{"on_or_before":"2026-07-31"}}]}
```

### ai-ready のチケットを日付の範囲で取る

```bash
scripts/notion_api.py ai-ready --from 2026-12-01 --to 2026-12-14 --content
```

`labels` に `ai-ready` がある未完了のタスクを、`due_date` の範囲で絞り、本文ごと返す。オプションは `query-patterns.md` の「ai-ready のチケットを日付の範囲で取る」にある。

### ページを取得する

```bash
scripts/notion_api.py get <page_id>              # プロパティだけ
scripts/notion_api.py get <page_id> --content    # 本文も markdown で
```

### ページを作る

`--props` には、人が読める形の値を渡す。スクリプトが Notion から最新のスキーマを読み、値を Notion の形式に変換する。

```bash
# タスクを追加する
scripts/notion_api.py create tasks --props '{
  "Name": "カフェテリアプランを考える",
  "task_type": "Today",
  "due_date": "2026-07-31"
}'

# Knowledge を本文つきで作る
scripts/notion_api.py create knowledge \
  --props '{"Title":"XX の仕組み","Tags":["AI","claude"],"Status":"completed","is leaning note":"__YES__"}' \
  --content-file /tmp/note.md
```

日付は `"2026-07-31"` のような文字列で渡す。`date:due_date:start` のように展開するのは MCP の書き方で、API モードでは要らない。multi_select は `"labels": ["ai-ready"]` のように配列で渡す。

### ページを更新する

```bash
# タスクを完了にする
scripts/notion_api.py update <page_id> --props '{
  "task_type": "Completed",
  "completed_at": "2026-07-26"
}'
```

multi_select を更新すると、配列全体が置き換わる。`labels` に値を足すときは、先に `get <page_id>` で今の値を読み、値を足した配列を渡す。

## MCP モードとの違い

| 操作 | MCP | API モード |
|---|---|---|
| DB の検索 | できる | できる |
| プロパティの取得と更新 | できる | できる |
| ページ本文の取得 | できる | できる (markdown に変換する) |
| 本文つきのページの作成 | できる | できる |
| ページ本文の部分置換 | できる | できない |
| ワークスペース全体の検索 | できる | できない |

API モードでは、Projects DB の `Progress Summary` を置き換えられない。置き換えるには、ブロックを特定して削除し、新しいブロックを挿入する必要がある。実装が重いので、スクリプトの対象から外した。`project-digest` の週次実行は、個人の Mac で MCP を使って動かす。

API モードで本文を更新する必要が出たら、更新できないことを報告し、MCP の環境で実行するよう伝える。ほかの方法で本文を書き換えない。

## よくある失敗

| 症状 | 原因と対処 |
|---|---|
| `object_not_found` | Integration が DB に接続されていない。DB の [...] から [Connections] を選び、Integration を追加する |
| `unauthorized` | `NOTION_TOKEN` が無効になっている。トークンを発行し直す |
| `validation_error` | プロパティ名か値が正しくない。`databases.md` の値 (typo を含む) と比べる |
| 警告「プロパティが存在しません」 | プロパティ名を打ち間違えている。`databases.md` から写す |
| 警告「書き込めません」 | rollup か formula に書こうとしている (`progress`、`is_completed`、`is_delayed`) |

プロパティ名は MCP モードと同じく、`databases.md` を正とする。` is_archived` (先頭のスペース)、`is leaning note`、`種別 ` (末尾のスペース) のような typo も、そのまま使う。
