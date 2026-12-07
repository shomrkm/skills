# tasks-workflow.md: Tasks DB と Projects DB の操作

先に `references/databases.md` の Tasks DB と Projects DB の節を読む。

## このワークフローを使う依頼

ユーザーが次のように言ったときに使う。

- 「タスク追加」「タスクを作る」「TODO に追加」
- 「明日 XX やる」「今日 XX やる」「来週 XX やる」
- 「Today に」「Next Actions に」「Wait for に」「Someday に」
- 「Routin に」(ルーティン)
- 「完了にする」「Completed」「Closed にする」「Archive」
- 「ラベル付けて」「ai-ready にして」「ラベル外して」
- 「ai-ready のチケット取って」「今週 AI に任せられるタスクは?」
- 「プロジェクト作成」「Project に追加」「プロジェクト化」

## ユーザーに確認する項目

### タスクを追加するとき

ユーザーが指定していない次の項目を、AskUserQuestion 1 回でまとめて聞く。指定済みの項目は聞き直さない。

1. `task_type`: `Today`、`Next Actions`、`Someday / Maybe`、`Wait for`、`Routin` のどれにするか。「明日やる」は `Today` とも `Next Actions` とも取れるので、必ず聞く。
2. `due_date`: 「明日」「来週中」のような言い方は、今日を基準に日付に直して確認する。たとえば `currentDate` が 2026-05-11 なら、「`2026-05-12` でよいか」と聞く。
3. `project`: 既存のプロジェクトに紐付けるか、どこにも紐付けないか。紐付けるときは、先に Projects DB の In Progress の view を検索し、候補を示す。
4. `description`: ユーザーがタスクの中身を一言も説明していないときだけ聞く。空でもよい。

`labels` は確認する項目に入れない。ユーザーが「ai-ready で」のように指定したときだけ付け、それ以外は空のまま作る。タスクの内容から推測して付けない。

### ステータスを変えるとき

- 「完了」と言われたら、`task_type` を `Completed` にし、`date:completed_at:start` に今日の日付を書く。
- 「もうやらない」「Closed」と言われたら、`task_type` を `Closed` にする。
- 対象のタスクが 1 つに決まらないときは、タイトルの語や In-Progress の view から候補を出し、AskUserQuestion で選んでもらう。

## 書き込みの手順

### タスクを作る

`notion-create-pages` を使う。

```jsonc
{
  "parent": { "data_source_id": "collection://b2b78cf4-0ad7-4bba-bfde-3f2691b3be25" },
  "pages": [{
    "properties": {
      "Name": "カフェテリアプランを考える",
      "task_type": "Today",
      "date:due_date:start": "2026-05-12",
      "date:due_date:is_datetime": 0,
      "description": "(ユーザーが指定したときだけ)"
      // プロジェクトに紐付けるとき: "project": ["https://www.notion.so/<project-page-id>"]
      // ユーザーが指定したときだけ: "labels": ["ai-ready"]
    }
  }]
}
```

### ステータスを変える

`notion-update-page` を `command: "update_properties"` で使う。

```jsonc
{
  "page_id": "https://www.notion.so/<task-page-url>",
  "command": "update_properties",
  "properties": {
    "task_type": "Completed",
    "date:completed_at:start": "2026-05-11",
    "date:completed_at:is_datetime": 0
  }
}
```

### タスクを Today に上げる

`task_type` を `Today` にし、`due_date` を今日にする。

```jsonc
{
  "page_id": "https://www.notion.so/<task-page-url>",
  "command": "update_properties",
  "properties": {
    "task_type": "Today",
    "date:due_date:start": "2026-05-11",
    "date:due_date:is_datetime": 0
  }
}
```

### labels を付ける、外す

`labels` は multi_select なので、書き込んだ配列で値全体が置き換わる。既存のタスクの `labels` は、次の順で変える。

1. `notion-fetch` で、対象のタスクの今の `labels` と本文を読む。
2. 付けるときは今の配列に値を足す。外すときは今の配列から値を除く。
3. できた配列全体を `notion-update-page` で書く。

```jsonc
// 今の labels が ["foo"] のタスクに ai-ready を足す
{
  "page_id": "https://www.notion.so/<task-page-url>",
  "command": "update_properties",
  "properties": {
    "labels": ["foo", "ai-ready"]
  }
}
```

すべて外すときは、空の配列 `[]` を書く。

### ai-ready を付ける前に中身を確かめる

`ai-ready` を付けると、そのチケットは AI がプロパティと本文を読むだけで実行できる、という意味になる。付ける前に、手順 1 で読んだ内容が次を満たすかを確かめる。

- `description` にタスクの説明がある。
- `## Goal` に完了条件があり、テンプレートの `{Task completion conditions 1}` のままになっていない。

満たさないときは `ai-ready` を付けない。何が足りないかを示し、「書き足してから付ける」か「このまま付ける」かを AskUserQuestion で選んでもらう。

タスクを作るときに `ai-ready` も付けるなら、本文を Task Template の構造 (`databases.md` を参照) で書く。完了条件 (Goal) はユーザーに聞く。

### ai-ready のチケットを取り出す

日付の範囲で取り出すときは `scripts/notion_api.py ai-ready` を使う。使い方は `query-patterns.md` の「ai-ready のチケットを日付の範囲で取る」にある。

## プロジェクトを作る

ユーザーが「プロジェクトを作る」と言ったら、Tasks DB ではなく Projects DB にページを作る。タイトルのプロパティは小文字の `name` だ。

```jsonc
{
  "parent": { "data_source_id": "collection://19b3bba9-342b-46c3-a3ce-c7b0b8ee468a" },
  "pages": [{
    "properties": {
      "name": "(プロジェクト名)",
      "status": "planning",
      "importance": "⭐⭐⭐"
    }
  }]
}
```

AskUserQuestion で次の 2 つを聞く。

- `status`: `Not started`、`planning`、`in-progress` のどれで始めるか。
- `importance`: ⭐ をいくつ付けるか。

## 例

### 「明日カフェテリアプラン考える、Today で」

1. `currentDate` が `2026-05-11` なので、明日は `2026-05-12` になる。
2. `task_type` はユーザーが `Today` と指定している。
3. `description` を書くかと、`project` に紐付けるかを AskUserQuestion で聞く。
4. `notion-create-pages` でタスクを作る。

### 「『XX を調べる』完了にして」

1. `notion-search` か、In-Progress の view を `notion-query-data-sources` (`mode: "view"`) で検索し、対象のタスクを探す。
2. 候補が複数あれば、AskUserQuestion で選んでもらう。
3. `notion-update-page` で、`task_type` を `Completed` に、`completed_at` を今日にする。

### 「Claude Code 設定プロジェクトに『XX 試す』追加」

1. Projects DB から「Claude Code 設定」を探す。`notion-search` か、In Progress の view を使う。
2. ユーザーは既存のプロジェクトを指しているので、`project` に relation を張る。
3. `task_type` と `due_date` を AskUserQuestion で聞く。
4. `notion-create-pages` で、`project` を含めてタスクを作る。

## 避けること

- `task_type` を推測で決める。
- `Routin` を `Routine` と書く。
- `Someday / Maybe` をスペースなしの `Someday/Maybe` と書く。
- Tasks DB のタイトルを小文字の `name` と書く。正しくは `Name`。
- Projects DB のタイトルを `Name` と書く。正しくは小文字の `name`。
- 日付を `"due_date": "2026-05-12"` と書く。MCP では `date:due_date:start` に展開する。
- ユーザーが「Today」と言ったのに `due_date` を確かめない。`Today` のタスクは、ふつう期限も今日になる。
- 完了にするときに `completed_at` を書き忘れる。
- プロパティ名を単数形の `label` と書く。正しくは `labels`。
- タスクの内容から推測して `labels` を付ける。
- 既存のタスクの `labels` を、fetch せずに上書きする。ほかの値が消える。
- Goal が空のチケットに、ユーザーに確かめずに `ai-ready` を付ける。AI が完了条件を判断できない。
- `databases.md` にない `labels` の選択肢を作る。

## 報告の形

タスクを作ったとき:

```
✓ Tasks DB に追加しました
  - Name: カフェテリアプランを考える
  - task_type: Today
  - due_date: 2026-05-12 (明日)
  - project: なし
  - URL: https://www.notion.so/35bd...
```

ステータスを変えたとき:

```
✓ 完了にしました
  - Name: XX を調べる
  - task_type: Next Actions → Completed
  - completed_at: 2026-05-11
  - URL: https://www.notion.so/...
```

## Projects DB のページ本文

Projects DB の各ページの本文は、次のセクションでできている。セクションごとに書く人が決まっているので、担当していないセクションには触らない。

| セクション | 書く人 | 内容 |
|---|---|---|
| `## Progress Summary` | AI が自動で更新する | 進み具合のまとめ。全体を置き換えてよいのはこのセクションだけ |
| `## As-Is` | 人 | 今の状態 |
| `## To-Be` | 人 | 目指す状態 |
| `## ToDos` | inline database | Tasks DB の view。直接は編集しない |
| `## References` | 人と AI | 参考リンク。追記だけする |

各見出しのすぐ下には、区切り線 `---` がある。

### Progress Summary を更新する

`notion-update-page` を `command: "update_content"` で使い、まとめの本文だけを置き換える。

まとめの本文は、必ず `> 🤖 自動更新: <YYYY-MM-DD>` の引用行から始める。2 回目以降の更新では、この行を置き換える位置の目印にする。

置き換える前に、必ず `notion-fetch` で今の本文を取得し、そこから `old_str` を作る。記憶や前回書いた内容から作ると、実際の本文と 1 文字でも違えば一致せず、更新が失敗する。

#### 1 回目 (Progress Summary が空のとき)

空のセクションは空行ではなく `<empty-block/>` として返る。そのため、`## Progress Summary\n---\n\n## As-Is` のような文字列は一致しない。次のセクションの見出し行を目印にして、その手前に挿入する。

```jsonc
{
  "page_id": "https://www.notion.so/<project-page-url>",
  "command": "update_content",
  "content_updates": [{
    "old_str": "## As-Is\n---\n- (As-Is の最初の 1 行をそのまま書く)",
    "new_str": "> 🤖 自動更新: 2026-07-25\n\n**進捗**: ...\n\n## As-Is\n---\n- (同じ 1 行)"
  }]
}
```

As-Is も空のプロジェクトでは、`## Progress Summary\n---` を目印にして、その直後に挿入する。

#### 2 回目以降 (まとめがすでにあるとき)

`> 🤖 自動更新:` の行からまとめの最後の行までを、そのまま `old_str` に入れて置き換える。何度実行しても、まとめは 1 つのまま中身だけが入れ替わる。

```jsonc
{
  "page_id": "https://www.notion.so/<project-page-url>",
  "command": "update_content",
  "content_updates": [{
    "old_str": "> 🤖 自動更新: 2026-07-25\n**進捗**: ...(今のまとめの全文)",
    "new_str": "> 🤖 自動更新: 2026-08-01\n**進捗**: ...(新しいまとめの全文)"
  }]
}
```

追記せずに置き換えるのは、まとめには最新の状態だけを残すためだ。古いまとめを積み上げると、ページが長くなって読まれなくなる。

### Projects DB の本文で避けること

- `As-Is`、`To-Be`、`ToDos` を書き換える。人が書くセクションだ。
- Progress Summary に追記する。実行するたびにまとめが積み上がる。
- セクションの見出しや `---` を消す。テンプレートの構造が壊れる。
- `replace_content` で本文全体を置き換える。ほかのセクションが消える。
- `## Progress Summary\n---\n\n## As-Is` を目印にする。空のセクションは `<empty-block/>` なので一致しない。
- fetch せずに `old_str` を作る。
