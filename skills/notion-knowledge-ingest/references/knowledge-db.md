# knowledge-db.md: Knowledge DB のスキーマとクエリ

- data source: `collection://8288e3ed-6a64-4bc5-882c-04b78b775fc1`
- DB: `https://www.notion.so/20b5ffeef46347f6991d7648f07de698`

プロパティ名と選択肢は、typo も含めて一字も変えずに写す。

## 重複を調べるクエリ

`notion-query-data-sources` の SQL モードで実行する。

当日の Daily Log:

```sql
SELECT url, "Title", "Wiki Stage"
FROM "collection://8288e3ed-6a64-4bc5-882c-04b78b775fc1"
WHERE "Title" = 'Daily Log YYYY-MM-DD'
```

直近7日の知見のページ:

```sql
SELECT url, "Title", "description", "Wiki Type", "Sources"
FROM "collection://8288e3ed-6a64-4bc5-882c-04b78b775fc1"
WHERE "Wiki Type" IN ('Concept', 'Learning Note')
  AND date("Created") >= date('now', '-7 days')
ORDER BY "Created" DESC
```

## Daily Log

```jsonc
{
  "Title": "Daily Log YYYY-MM-DD",
  "description": "(その日の要点を1行で)",
  "Wiki Type": "Source",
  "Wiki Stage": "Structured",
  "Source Type": "Conversation",
  "Status": "completed",
  "Tags": ["daily-log", "Work"],
  "date:Last Reviewed:start": "YYYY-MM-DD"
}
```

`Tags` には、その日の案件に合う既存のタグを足す。

## 知見のページ

```jsonc
{
  "Title": "(日付を含まない、内容を表す短いタイトル)",
  "description": "(1行の要約)",
  "Wiki Type": "Concept",
  "Wiki Stage": "Captured",
  "Status": "in-progress",
  "Confidence": "Medium",
  "Next Questions": "(次に確かめたい問い)",
  "Tags": ["(既存のタグ)"],
  "Sources": ["(当日の Daily Log の URL)"],
  "Related Knowledge": ["(関連するページの URL)"]
}
```

- `Wiki Type`: 学習の記録なら `Learning Note` にし、`"is leaning note": "__YES__"` を足す。learning ではない。
- `Wiki Stage`: 知見として残すか迷ったら `Needs Review` にする。
- `Confidence`: 議論が確定していれば `High`、推測が混じるなら `Low`、それ以外は `Medium` にする。
- `Related Knowledge`: `notion-search` を Knowledge DB に絞って探し、`Wiki Type` が設定済みのページを優先して5件まで入れる。関連が確かでなければ入れない。
- `Parent Concept`: 明確な上位概念があるときだけ、1件入れる。

## 値の書き方

- 日付は `date:<プロパティ名>:start` に書く。
- checkbox は `"__YES__"` か `"__NO__"` にする。
- relation はページの URL の配列にする。既存のページに足すときは、今の値をすべて含めた配列を渡す。
- `Created` と `Updated` は読み取り専用なので書かない。

## Tags

既存のタグだけを使う。合うタグがなければ、新しく作らずに `description` に書く。

- 運用: `daily-log`、`work_log`、`working log`、`memo`、`knowledge`、`Stock-doc`、`flow-doc`、`手順`、`trouble-shooting`、`wip`、`Learning Notes`、`cornell note`、`template`
- 業務: `Work`、`smarthr`、`utsuwa`、`評価`、`360度評価・フィードバック`、`HR Analytics`、`OKR`、`Scrum`、`QA`、`CS`、`Business`、`SaaS`、`Incident`
- 技術: `Ruby`、`ruby`、`Rails`、`React`、`TypeScript`、`JavaScript`、`Frontend`、`backend`、`DB`、`postgreSQL`、`GraphQL`、`AWS`、`Docker`、`git`、`github actions`、`CI`、`infra`、`cloud run`、`monitoring`、`New Relic`、`dashboard`、`security`、`a11y`、`Web Accessibility`、`playwright`、`unittest`、`Design Pattern`、`OOP`、`tailwindcss`、`styled-components`、`emotion`
- AI: `AI`、`claude`、`ChatGPT`、`devin`、`Prompt Engineering`、`machine_learning`
