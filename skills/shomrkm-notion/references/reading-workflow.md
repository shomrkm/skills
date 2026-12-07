# reading-workflow.md: Links と Books の操作

先に `references/databases.md` の Links と Books の節を読む。

## このワークフローを使う依頼

Links について、ユーザーが次のように言ったときに使う。

- 「この記事 Links に追加」「後で読む」「あとで読み」
- 「URL を保存」「ブックマーク」
- 「(Links の記事を) 読み終わった」「Finished にする」

Books について、ユーザーが次のように言ったときに使う。

- 「本を追加」「読書記録」「読了」
- 「(書名) 読んだ」

## ユーザーに確認する項目

### Links にリンクを追加するとき

1. `userDefined:URL`: ユーザーが渡した URL。複数あれば、すべて追加する。
2. `Name`: WebFetch で URL を開き、ページのタイトルを取る。取れなかったときは、AskUserQuestion でタイトルを聞く。
3. `Category`: `Technology`、`Design`、`Business`、`Document Writing`、`General`、`GIS`、`ai` のどれか。内容から候補を示す。
4. `Label`: 内容に合う既存の値を 1〜3 個示す (例: `React`、`TypeScript`)。
5. `Status`: まだ読んでいなければ `Ready to Start` にする。これが既定だ。読み終えていれば `Finished` にする。
6. `Read Date`: `Status` が `Reading` か `Finished` なら、今日でよいかを確認する。`Ready to Start` なら書かない。
7. `AI summary`: WebFetch で内容を取れたときは、AI が短い要約を書いて確認してもらう。ユーザーが要らないと言えば書かない。

### Links のステータスを変えるとき

「読み終わった」と言われたら、次の順で更新する。

1. `notion-search` か Unread の view で、対象のリンクを探す。
2. `Status` を `Finished` にし、`Read Date` を今日にする。

### Books に本を追加するとき

1. `Name`: ユーザーが言った書名。
2. `Author`: ユーザーが言っていなければ聞く。
3. `Category`: `Technical`、`Novel`、`Bisiness`、`Financial`、`Essays`、`Pratical Book`、`Other` のどれか。`Bisiness` と `Pratical Book` は Notion 側の typo のまま書く。
4. `Status`: `Ready to Start`、`Reading`、`Finished`、`Close` のどれか。
5. `Score /5`: `Finished` のときに聞く。値は ⭐ の絵文字だ。
6. `Finished Date`: `Finished` のときに、読み終えた日を聞く。
7. `Link`: 本の URL があれば入れる。

## 書き込みの手順

### Links に追加する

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
      "AI summary": "(AI が書いた短い要約)"
    }
  }]
}
```

### Books に追加する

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

### Links を読了にする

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

## URL を渡されたときの流れ

1. WebFetch で URL を開き、タイトルと要約を取る。取れなかったときは、AskUserQuestion でタイトルを聞く。
2. 内容から `Category` と `Label` の候補を決める。
3. AskUserQuestion で、すべての項目を 1 回で確認する。
4. `notion-create-pages` でページを作る。

ユーザーが要約は要らないと言ったら、`AI summary` は書かない。

## 例

### 「これ Links に追加: https://example.com/article」

1. WebFetch で記事を開き、タイトル「XX について」と内容の概要を取る。
2. AskUserQuestion で次の項目を確認する。
   - `Category`: `Technology` か `ai`。
   - `Label`: `LLM` と `Prompt Engineering`。
   - `Status`: `Ready to Start`。
   - `AI summary` を書くか。
3. 承認されたら `notion-create-pages` でページを作る。

### 「Clean Architecture 読了、5点」

1. `notion-search` で、Books にすでにこの本があるかを探す。
2. あれば `notion-update-page` で更新し、なければ `notion-create-pages` で作る。
3. AskUserQuestion で次の項目を確認する。
   - `Author`: Robert C. Martin でよいか。
   - `Category`: `Technical` で決まっている。
   - `Score /5`: `⭐️⭐️⭐️⭐️⭐️`。
   - `Finished Date`: 今日でよいか。
4. 書き込む。

## 避けること

- Books の `Category` を `Business` と書く。正しくは `Bisiness`。
- Books の `Category` を `Practical Book` と書く。正しくは `Pratical Book`。
- Books のプロパティ名を `Read it again` と書く。正しくは `Raad it again`。
- Books の `Status` を `Closed` と書く。正しくは `Close`。Tasks DB と Links の `Closed` とは違う。
- Links の URL のプロパティを `URL` と書く。MCP で書くときの名前は `userDefined:URL`。
- `Score /5` を `5` のような数字で書く。正しくは `⭐️⭐️⭐️⭐️⭐️`。
- 既存にない `Label` を作る。

## 報告の形

Links に追加したとき:

```
✓ Links に追加しました
  - Name: Claude Code Hooks
  - Category: Technology
  - Label: claude code, MCP
  - Status: Ready to Start
  - URL: https://www.notion.so/<page>
```

Books に追加したとき:

```
✓ Books に追加しました
  - Name: Clean Architecture
  - Author: Robert C. Martin
  - Category: Technical
  - Status: Finished
  - Score: ⭐️⭐️⭐️⭐️⭐️
  - URL: https://www.notion.so/<page>
```
