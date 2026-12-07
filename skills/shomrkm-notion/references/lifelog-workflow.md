# lifelog-workflow.md: LifeLog に Daily Log を書く

先に `references/databases.md` の LifeLog の節を読む。

## このワークフローを使う依頼

ユーザーが次のように言ったときに使う。

- 「Daily Log」「今日のログ」「今日の振り返り」
- 「今日学んだこと」「今日の気づき」「ライフログ」
- 「メモを残す」「LifeLog に書く」
- 「(出来事を) 記録しておきたい」

LifeLog には、その日の出来事や気づきを手軽に書く。あとで読み返したい技術的な知識を整理したいときは、`knowledge-workflow.md` を使う。

## ユーザーに確認する項目

1. `Date`: 今日 (`currentDate`) でよいかを確認する。過去の日の分をあとから書くときは、その日にする。
2. `Tags`: 内容に合う既存のタグを 1〜3 個示し、選んでもらう。
   - 既存のタグは `cook`、`Favorite`、`smarthr`、`Travel`、`AI`、`Prompt Engineering`、`CSS`、`メルマガ`、`週次まとめ`、`Memo` だ。
   - 「内容からは `AI` と `Memo` が合いそうです。どれを付けますか?」のように選択肢で聞く。
3. `userDefined:URL`: 引用元の記事や URL があるか。ユーザーが URL を渡していれば、聞かずにそれを入れる。
4. 本文の形: Daily Log のテンプレート (ハイライト、詰まった点、学び、明日の一手) で書くか、自由な形で書くか。

### 短い記録はすぐ作る

ユーザーが「これ Daily Log に書いて」とだけ言い、内容が短いときは、`Tags` と `Date` だけを確認してすぐにページを作る。内容は `Name` か本文に入れる。

## 書き込みの手順

### テンプレートで書く

本文に `assets/templates/daily-log.md` の構造を入れ、ユーザーの話を各セクションに振り分ける。

```jsonc
{
  "parent": { "data_source_id": "collection://3587b931-adde-44bb-bf56-4872c50a5ce8" },
  "pages": [{
    "properties": {
      "Name": "Daily Log",  // "Daily Log 2026-05-11" のように日付を入れてもよい
      "date:Date:start": "2026-05-11",
      "date:Date:is_datetime": 0,
      "Tags": ["AI", "Memo"],
      "userDefined:URL": "(あれば)"
    },
    "content": "(daily-log.md の構造に沿った markdown)"
  }]
}
```

### 自由な形で書く

`Name` に話題を表す短いタイトルを付け、本文にユーザーの話を整えて書く。

### 「学び」を Fact、Because、Next に分ける

ユーザーが「XX について学んだ」と言ったら、次のように分ける。

- Fact: 何が起きたか、何がわかったか。
- Because: なぜそれが起きたか、なぜそれが大事か。
- Next: 明日以降にどうするか。

ユーザーの話から書ける欄だけを埋め、書けない欄は空のままにする。テンプレートにも「全部埋めなくてOK。1行だけでもOK。」とある。

## 例

### 「Claude Code の hooks の使い方を学んだ。Daily Log に書いて」

AskUserQuestion で次の 3 つを聞く。

- `Date` は 2026-05-11 でよいか。
- `Tags` は `AI` と `Memo` でよいか。`claude` は LifeLog のタグにないので候補にしない。
- テンプレートの構造で書くか。

承認されたらページを作り、Fact に「Claude Code の hooks の使い方を学んだ」と書く。

### 「今日の出来事ささっと: 同僚と昼飯食べた、夕方に Cline 試した」

AskUserQuestion で次の 2 つだけを聞く。

- `Date` は今日でよいか。
- `Tags` は `Memo` と `AI` (Cline のため) でよいか。

承認されたらページを作り、本文にユーザーの話を箇条書きで書く。

```
- 同僚と昼飯食べた
- 夕方に Cline 試した
```

## 避けること

- `Date` を `"Date": "2026-05-11"` と書く。MCP では `date:Date:start` に展開する。
- 既存にないタグを作る。既存のタグから選び、新しいタグが要るときはユーザーに確認する。
- いつもテンプレートの構造で書こうとする。ユーザーは短い記録を望むことがあるので、形を確認する。
- あとで読み返す技術的な知識を LifeLog に書く。それは Knowledge に書く。

## 報告の形

```
✓ LifeLog に追加しました
  - Name: Daily Log
  - Date: 2026-05-11
  - Tags: AI, Memo
  - URL: https://www.notion.so/...
```
