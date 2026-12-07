# knowledge-workflow.md: Knowledge に知識をまとめる

先に `references/databases.md` の Knowledge の節を読む。

ユーザーは、内容に合わせて自由な形で記録することを好む。Cornell Note の形は、ユーザーが望んだときだけ使う。

## このワークフローを使う依頼

ユーザーが次のように言ったときに使う。

- 「Knowledge にまとめる」「Knowledge に追加」「ナレッジ化」
- 「学習ノート」「Cornell Note」「Learning Note」
- 「(技術の話題) について整理しておきたい」
- 「(知見) をストックしたい」

あとで読み返す、整理された知識は Knowledge に書く。「ささっと記録」「Daily Log」「今日の気づき」のような出来事の記録は、`lifelog-workflow.md` を使う。

## ユーザーに確認する項目

1. `Title`: ユーザーが指定していなければ、内容からタイトルの案を出す。
2. `Tags`: 内容に合う既存のタグを 3〜5 個示し、選んでもらう。たとえば「Claude Code の hooks」なら、`claude`、`AI`、`Productivity`、`手順` を示す。
3. `description`: 1 行の要約。AI が下書きし、ユーザーに確認してもらう。
4. 本文の形: Cornell Note を使うか、内容に合わせた形にするか。目安は次のとおり。
   - 手順を書くなら箇条書きにする。
   - 概念を理解するためなら Cornell Note (Cue、Note、Summary) にする。
   - トラブルシューティングなら、問題、原因、解決の順に書く。
5. `is leaning note`: 学習ノートとして印を付けるか。プロパティ名は Notion 側の typo のまま書く。
6. `Status`: 既定は `in-progress`。内容が完成していれば `completed` にする。

### 関連する Knowledge を提案する

内容に関係のありそうな既存の Knowledge を `notion-search` で探し、`Related Knowledge` に relation を張るかを聞く。この提案は省いてよい。ユーザーが要らないと言えば何もしない。

## 書き込みの手順

### 自由な形で書く

```jsonc
{
  "parent": { "data_source_id": "collection://8288e3ed-6a64-4bc5-882c-04b78b775fc1" },
  "pages": [{
    "properties": {
      "Title": "Claude Code Hooks の基本",
      "description": "PostToolUse など各イベントで実行する hook の書き方",
      "Tags": ["claude", "AI", "手順"],
      "Status": "in-progress",
      "is leaning note": "__YES__"  // typo のまま書く
    },
    "content": "(内容に合わせた markdown)"
  }]
}
```

### Cornell Note で書く

本文に `assets/templates/cornell-note.md` の構造を入れ、会話の内容から次の 3 つを埋める。書き込む前に、できた本文をユーザーに見せて確認してもらう。

- Cue: 内容を思い出すための問いを 2〜3 個書く。
- Note: 学んだことを箇条書きで整理する。
- Summary: 内容を 1 段落で要約する。

## Tags の選び方

`references/databases.md` にある Knowledge の `Tags` から選ぶ。新しいタグはできるだけ作らない。よく使うのは次のタグだ。

- 技術: `python`、`JavaScript`、`TypeScript`、`React`、`Ruby`、`Rails`、`Frontend`、`backend`、`AWS`、`Docker`、`git`
- AI とツール: `AI`、`claude`、`MCP`、`Prompt Engineering`、`ChatGPT`、`Cursor`
- 業務: `smarthr`、`Scrum`、`OKR`、`QA`、`CS`
- 用途: `book`、`Learning Notes`、`wip`、`trouble-shooting`、`手順`、`Stock-doc`、`flow-doc`、`Favorite`、`Like`

どうしても新しいタグが要るときは、「既存のタグにありません。新しく追加しますか?」と AskUserQuestion で確認する。

## 例

### 「Notion API の prompt caching まとめておきたい」

AskUserQuestion で次の項目を聞き、承認されたら `notion-create-pages` でページを作る。

- `Title`: 「Notion API の Prompt Caching」と「Anthropic Prompt Caching」のどちらか、またはほかのタイトル。
- `Tags`: `AI`、`claude`、`Stock-doc`、`Prompt Engineering` の候補から選んでもらう。
- 本文の形: Cornell Note、箇条書き、トラブルシューティングのどれにするか。
- `is leaning note` を true にするか。
- `Status` を `in-progress` にするか。

### 「Cornell Note で Notion API のページ作成ルール」

1. AskUserQuestion で `Title`、`Tags`、`Status` を確認する。
2. 本文に `cornell-note.md` の構造を入れ、会話から Cue、Note、Summary を下書きする。
3. 下書きをユーザーに見せ、承認されたら書き込む。

## 避けること

- プロパティ名を `is learning note` と書く。正しくは `is leaning note`。
- 既存にないタグを作る。
- 時系列の出来事を Knowledge に書く。それは LifeLog に書く。
- いつも Cornell Note で書こうとする。ユーザーは内容に合わせた自由な形を好む。
- ユーザーの発言をそのままタイトルにする。短く要約したタイトルを提案する。

## 報告の形

```
✓ Knowledge に追加しました
  - Title: Claude Code Hooks の基本
  - Tags: claude, AI, 手順
  - Status: in-progress
  - is leaning note: true
  - URL: https://www.notion.so/...
```
