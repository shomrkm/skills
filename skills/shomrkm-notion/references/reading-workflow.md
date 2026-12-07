# reading-workflow.md: Links と Books

## Links にリンクを追加する

1. URL を WebFetch で開き、タイトルと概要を取る。取れなければタイトルを聞く。URL が複数あれば、すべて追加する。
2. 次の項目を AskUserQuestion 1 回で確認する。
   - `Category`: 内容から候補を示す。
   - `Label`: 既存の値 (`databases.md`) から 1〜3 個を示す。新しい値は、ユーザーが望んだときだけ作る。
   - `Status`: 既定は `Ready to Start`。読み終えていれば `Finished`。
   - `Read Date`: `Status` が `Reading` か `Finished` なら、今日でよいか。
   - `AI summary`: 概要を取れたときに、短い要約を書くか。
3. `notion-create-pages` で作る。

```jsonc
{
  "parent": { "data_source_id": "collection://88bb9d19-d08f-4983-ba5a-1282c1044894" },
  "pages": [{
    "properties": {
      "Name": "Claude Code Hooks の公式ドキュメント",
      "userDefined:URL": "https://docs.anthropic.com/...",
      "Category": "Technology",
      "Label": ["claude code", "MCP"],
      "Status": "Ready to Start",
      "AI summary": "(短い要約)"
    }
  }]
}
```

「読み終わった」と言われたら、`notion-search` か Unread の view で対象を探し、`Status` を `Finished`、`Read Date` を今日にする。

```jsonc
{
  "page_id": "https://www.notion.so/<page-url>",
  "command": "update_properties",
  "properties": {
    "Status": "Finished",
    "date:Read Date:start": "2026-05-11",
    "date:Read Date:is_datetime": 0
  }
}
```

## Books に本を追加する

先に `notion-search` で同じ本があるかを探し、あれば更新、なければ作成する。`Name`、`Author`、`Category`、`Status` を確認し、`Finished` なら `Score /5` と `Finished Date` も聞く。`Link` は URL があれば入れる。

```jsonc
{
  "parent": { "data_source_id": "collection://138dca21-71f3-4736-a01c-19d26ec2bf92" },
  "pages": [{
    "properties": {
      "Name": "Clean Architecture",
      "Author": "Robert C. Martin",
      "Category": "Technical",
      "Status": "Finished",
      "Score /5": "⭐️⭐️⭐️⭐️⭐️",
      "date:Finished Date:start": "2026-05-11",
      "date:Finished Date:is_datetime": 0
    }
  }]
}
```

`Score /5` は数字ではなく ⭐️ の文字列で書く。

## 報告の形

```
✓ Links に追加しました
  - Name: Claude Code Hooks
  - Category: Technology
  - Label: claude code, MCP
  - Status: Ready to Start
  - URL: https://www.notion.so/<page>
```

```
✓ Books に追加しました
  - Name: Clean Architecture
  - Author: Robert C. Martin
  - Category: Technical
  - Status: Finished
  - Score: ⭐️⭐️⭐️⭐️⭐️
  - URL: https://www.notion.so/<page>
```
