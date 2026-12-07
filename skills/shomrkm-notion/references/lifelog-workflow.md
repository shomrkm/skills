# lifelog-workflow.md: LifeLog に Daily Log を書く

LifeLog にはその日の出来事や気づきを書く。あとで読み返す技術的な知識は `knowledge-workflow.md` で Knowledge に書く。

## 確認する項目

1. `Date`: 今日でよいか。過去の日の分なら、その日にする。
2. `Tags`: 既存のタグ (`databases.md`) から内容に合うものを 1〜3 個示して選んでもらう。新しいタグは、ユーザーが望んだときだけ作る。
3. `userDefined:URL`: 引用元があるか。ユーザーが URL を渡していれば聞かずに入れる。
4. 本文の形: `assets/templates/daily-log.md` の構造で書くか、自由な形で書くか。

「これ Daily Log に書いて」とだけ言われ、内容が短いときは、`Date` と `Tags` だけを確認して作る。内容は `Name` か本文に入れる。

## 書き込み

```jsonc
{
  "parent": { "data_source_id": "collection://3587b931-adde-44bb-bf56-4872c50a5ce8" },
  "pages": [{
    "properties": {
      "Name": "Daily Log",  // 自由な形なら話題を表す短いタイトル
      "date:Date:start": "2026-05-11",
      "date:Date:is_datetime": 0,
      "Tags": ["AI", "Memo"],
      "userDefined:URL": "(あれば)"
    },
    "content": "(daily-log.md の構造か、ユーザーの話を整えた markdown)"
  }]
}
```

テンプレートの「学び」には、ユーザーの話から書ける欄だけを埋める。空の欄は残してよい。

- Fact: 何が起きたか、何がわかったか
- Because: なぜ起きたか、なぜ大事か
- Next: 次にどうするか

## 例

「Claude Code の hooks の使い方を学んだ。Daily Log に書いて」: `Date`、`Tags` (`AI` と `Memo`。`claude` は LifeLog のタグにない)、テンプレートを使うかを聞く。承認されたら、Fact に「Claude Code の hooks の使い方を学んだ」と書く。

「今日の出来事ささっと: 同僚と昼飯食べた、夕方に Cline 試した」: `Date` と `Tags` (`Memo`、`AI`) だけを聞き、本文に箇条書きで書く。

## 報告の形

```
✓ LifeLog に追加しました
  - Name: Daily Log
  - Date: 2026-05-11
  - Tags: AI, Memo
  - URL: https://www.notion.so/...
```
