# knowledge-workflow.md: Knowledge にまとめる

Knowledge にはあとで読み返す知識を書く。その日の出来事は `lifelog-workflow.md` で LifeLog に書く。

## 確認する項目

1. `Title`: 指定がなければ、内容を短く要約した案を出す。ユーザーの発言をそのままタイトルにしない。
2. `Tags`: 既存のタグ (`databases.md`) から 3〜5 個を示して選んでもらう。新しいタグは、ユーザーが望んだときだけ作る。
3. `description`: 1 行の要約を下書きして確認してもらう。
4. 本文の形: 内容に合わせて提案する。Cornell Note はユーザーが望んだときだけ使う。
   - 手順: 箇条書き
   - 概念の理解: Cornell Note
   - トラブルシューティング: 問題、原因、解決
5. `is leaning note`: 学習ノートにするか。
6. `Status`: 既定は `in-progress`。完成していれば `completed`。

関連しそうな既存の Knowledge を `notion-search` で探し、`Related Knowledge` に入れるかを聞いてもよい。

## 書き込み

```jsonc
{
  "parent": { "data_source_id": "collection://8288e3ed-6a64-4bc5-882c-04b78b775fc1" },
  "pages": [{
    "properties": {
      "Title": "Claude Code Hooks の基本",
      "description": "PostToolUse など各イベントで実行する hook の書き方",
      "Tags": ["claude", "AI", "手順"],
      "Status": "in-progress",
      "is leaning note": "__YES__"
    },
    "content": "(内容に合わせた markdown)"
  }]
}
```

Cornell Note にするときは、本文に `assets/templates/cornell-note.md` の構造を入れ、会話から次を下書きする。書き込む前に下書きを見せて承認をもらう。

- Cue: 内容を思い出すための問いを 2〜3 個
- Note: 学んだことの箇条書き
- Summary: 1 段落の要約

## 例

「Notion API の prompt caching まとめておきたい」: `Title` (例: 「Anthropic Prompt Caching」)、`Tags` (`AI`、`claude`、`Stock-doc`、`Prompt Engineering` から)、本文の形、`is leaning note`、`Status` を 1 回で聞いて作る。

## 報告の形

```
✓ Knowledge に追加しました
  - Title: Claude Code Hooks の基本
  - Tags: claude, AI, 手順
  - Status: in-progress
  - is leaning note: true
  - URL: https://www.notion.so/...
```
