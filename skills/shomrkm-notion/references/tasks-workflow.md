# tasks-workflow.md: Tasks DB と Projects DB

## タスクを追加する

ユーザーが指定していない項目を、AskUserQuestion 1 回で聞く。

1. `task_type`: `Today`、`Next Actions`、`Someday / Maybe`、`Wait for`、`Routin` のどれか。「明日やる」も `Today` か `Next Actions` かを聞く。
2. `due_date`: 相対的な日付は具体的な日付にして確認する (例: 今日が 2026-05-11 なら「`2026-05-12` でよいか」)。`Today` なら、ふつう期限も今日になる。
3. `project`: 紐付けるか。紐付けるなら Projects DB の In Progress の view から候補を出す。
4. `description`: タスクの中身を一言も聞いていないときだけ聞く。空でもよい。

`labels` は聞かない。ユーザーが「ai-ready で」のように指定したときだけ付ける。

```jsonc
// notion-create-pages
{
  "parent": { "data_source_id": "collection://b2b78cf4-0ad7-4bba-bfde-3f2691b3be25" },
  "pages": [{
    "properties": {
      "Name": "カフェテリアプランを考える",
      "task_type": "Today",
      "date:due_date:start": "2026-05-12",
      "date:due_date:is_datetime": 0,
      "description": "(指定されたときだけ)",
      "project": ["https://www.notion.so/<project-page-id>"],  // 紐付けるときだけ
      "labels": ["ai-ready"]  // 指定されたときだけ
    }
  }]
}
```

## タスクを更新する

`notion-update-page` を `command: "update_properties"` で使う。対象のタスクが 1 つに決まらなければ、`notion-search` か In-Progress の view で候補を出し、AskUserQuestion で選んでもらう。

| 依頼 | 書くプロパティ |
|---|---|
| 完了 | `task_type`: `Completed`、`date:completed_at:start`: 今日 |
| もうやらない、Closed | `task_type`: `Closed` |
| Today に上げる | `task_type`: `Today`、`date:due_date:start`: 今日 |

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

## labels を変える

1. `notion-fetch` で今の `labels` と本文を読む。
2. 今の配列に値を足すか、配列から値を除く。すべて外すなら `[]`。
3. できた配列全体を書く (例: `"labels": ["foo", "ai-ready"]`)。

`ai-ready` を付けるのは、次の 2 つを満たすときだけ。満たさなければ、足りないものを示し、「書き足してから付ける」か「このまま付ける」かを AskUserQuestion で選んでもらう。

- `description` が空でない。
- `## Goal` に完了条件があり、`{Task completion conditions 1}` のままではない。

タスクを作るときに `ai-ready` も付けるなら、本文を Task Template の構造 (`databases.md`) で書き、Goal はユーザーに聞く。

ai-ready のチケットを取り出す方法は `query-patterns.md` にある。

## プロジェクトを作る

Projects DB に作る。`status` (`Not started`、`planning`、`in-progress` のどれで始めるか) と `importance` (⭐ の数) を聞く。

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

## 例

「明日カフェテリアプラン考える、Today で」: 今日が `2026-05-11` なら `due_date` は `2026-05-12`。`task_type` は指定済みなので、`description` と `project` だけを聞いて作る。

「Claude Code 設定プロジェクトに『XX 試す』追加」: Projects DB から「Claude Code 設定」を探して `project` に入れ、`task_type` と `due_date` を聞いて作る。

## 報告の形

```
✓ Tasks DB に追加しました
  - Name: カフェテリアプランを考える
  - task_type: Today
  - due_date: 2026-05-12 (明日)
  - project: なし
  - URL: https://www.notion.so/35bd...
```

```
✓ 完了にしました
  - Name: XX を調べる
  - task_type: Next Actions → Completed
  - completed_at: 2026-05-11
  - URL: https://www.notion.so/...
```

## Projects DB のページ本文

| セクション | 扱い |
|---|---|
| `## Progress Summary` | AI が書く。全体を置き換えてよい |
| `## As-Is`、`## To-Be` | 人が書く。変えない |
| `## ToDos` | Tasks DB の inline database。変えない |
| `## References` | 追記だけする |

各見出しのすぐ下に `---` がある。見出しと `---` は消さない。`replace_content` は使わない。

### Progress Summary を更新する

`notion-update-page` を `command: "update_content"` で使う。まとめは必ず `> 🤖 自動更新: <YYYY-MM-DD>` の行から始める。`old_str` は、直前に `notion-fetch` で取得した本文から作る。

まとめがまだないとき: 空のセクションは `<empty-block/>` として返るので、Progress Summary の見出しではなく、次の `## As-Is` の見出しから始まる部分を `old_str` にし、その手前に挿入する。As-Is も空なら、`## Progress Summary\n---` を `old_str` にし、その直後に挿入する。

```jsonc
{
  "page_id": "https://www.notion.so/<project-page-url>",
  "command": "update_content",
  "content_updates": [{
    "old_str": "## As-Is\n---\n- (As-Is の最初の 1 行)",
    "new_str": "> 🤖 自動更新: 2026-07-25\n\n**進捗**: ...\n\n## As-Is\n---\n- (同じ 1 行)"
  }]
}
```

まとめがあるとき: `> 🤖 自動更新:` の行からまとめの最後の行までを `old_str` にして、新しいまとめに置き換える。追記はしない。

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
