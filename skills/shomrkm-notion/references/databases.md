# databases.md

各 DB の ID、プロパティ、選択肢。値は typo や前後のスペースも含めて Notion の表記どおりなので、一字も変えずに使う。

## DB の一覧

| DB 名 | data source URL (書き込み用) | DB URL |
|---|---|---|
| Tasks DB | `collection://b2b78cf4-0ad7-4bba-bfde-3f2691b3be25` | `https://www.notion.so/66adfdd3961e48c8a533ec01dbf24478` |
| Projects DB | `collection://19b3bba9-342b-46c3-a3ce-c7b0b8ee468a` | `https://www.notion.so/85f41c09281a44cb8883aa6ec0309402` |
| LifeLog | `collection://3587b931-adde-44bb-bf56-4872c50a5ce8` | `https://www.notion.so/43772e6fc21c4755b5c37a6ed77955a2` |
| [GTD] Reveiw DB | `collection://2c90ee4d-a0dd-4c6a-a824-ab83cb73bb9f` | `https://www.notion.so/9ebb28df4099484aa27615fcbd6bbda7` |
| Knowledge | `collection://8288e3ed-6a64-4bc5-882c-04b78b775fc1` | `https://www.notion.so/20b5ffeef46347f6991d7648f07de698` |
| Links | `collection://88bb9d19-d08f-4983-ba5a-1282c1044894` | `https://www.notion.so/e628b52db7d04ebfbde8d94671e1af5c` |
| Books | `collection://138dca21-71f3-4736-a01c-19d26ec2bf92` | `https://www.notion.so/b55e8b632f9248d79d9617dc06c52df4` |

## Tasks DB

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `Name` | title | タスク名 |
| `task_type` | select | GTD のステータス |
| `due_date` | date | 期限 |
| `working date` | date | 作業日。名前にスペースがある |
| `completed_at` | date | 完了日 |
| `description` | text | タスクの説明 |
| `labels` | multi_select | 複数形。`label` ではない |
| `estimate` | number | 見積もり |
| `project` | relation (Projects DB) | 所属するプロジェクト |
| `Knowledge` | relation (Knowledge) | 関連するナレッジ |
| `tasks` | relation (Knowledge) | 関連するナレッジ。`Knowledge` とは別の relation |
| `hidden` | checkbox | |
| ` is_archived` | checkbox | 名前の先頭にスペースがある |
| `is_completed` | formula | 読み取り専用 |
| `is_delayed` | formula | 読み取り専用 |

`task_type` の選択肢:

- `Today`
- `Next Actions`
- `Someday / Maybe` (スラッシュの前後にスペースがある)
- `Wait for`
- `Completed`
- `Routin` (Routine ではない)
- `Closed`

`labels` の選択肢:

- `ai-ready`: AI がチケット (プロパティと本文) を読むだけでタスクを実行できる。

`labels` は複数付けてよく、空でもよい。新しい選択肢はユーザーが指定したときだけ作る。

| view | URL | 表示するタスク |
|---|---|---|
| In-Progress | `https://www.notion.so/shomrkm/66adfdd3961e48c8a533ec01dbf24478?v=259d4af9764f8067b2e8000c4d28c973` | 未完了で、期限が 1 週間以内か `task_type` が `Today` |
| Board | `https://www.notion.so/shomrkm/66adfdd3961e48c8a533ec01dbf24478?v=252d4af9764f80bc92ea000cf4a8c1e6` | `task_type` ごとのかんばん |
| By Project | `https://www.notion.so/shomrkm/66adfdd3961e48c8a533ec01dbf24478?v=259d4af9764f804b875d000ca1894a5b` | プロジェクトごと |
| All | `https://www.notion.so/shomrkm/66adfdd3961e48c8a533ec01dbf24478?v=243175a531f54dbea1a40e279b565eef` | `Completed` と `Closed` 以外 |

既定のテンプレート「Task Template」(`https://www.notion.so/b08ad0d5061147d4921a1e48b949f68e`) の本文。タスクの説明は本文ではなく `description` に書く。

```
## Goal
---
- [ ] {完了条件 1}
- [ ] {完了条件 2}
※ 検証できる条件で書く

## Constraints
---
{実行時の制約}

## Context
---

## References
---
```

`ai-ready` のチケットを実行するときは、`description` とこの 4 つのセクションから作業の内容と完了条件を決める。

## Projects DB

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `name` | title | プロジェクト名。小文字 |
| `status` | status | |
| `importance` | select | |
| `task` | relation (Tasks DB) | 配下のタスク |
| `🖥️ Knowledge` | relation (Knowledge) | 名前に絵文字が入っている |
| `progress` | rollup | 読み取り専用 |
| `Created time` | created_time | 読み取り専用 |
| `Last edited time` | last_edited_time | 読み取り専用 |

`status` の選択肢: `Not started`、`planning`、`in-progress`、`completed`、`closed`

`importance` の選択肢: `⭐⭐⭐⭐⭐`、`⭐⭐⭐⭐`、`⭐⭐⭐`、`⭐⭐`、`⭐`

| view | URL | 表示するプロジェクト |
|---|---|---|
| In Progress | `https://www.notion.so/shomrkm/85f41c09281a44cb8883aa6ec0309402?v=bf395f58a7da4dc1ba7c83b0e01c7ea5` | `Not started`、`planning`、`in-progress` |
| Completed | `https://www.notion.so/shomrkm/85f41c09281a44cb8883aa6ec0309402?v=e66dd561edbb46c9ab715fc88ade6a6e` | `completed`、`closed` |
| All | `https://www.notion.so/shomrkm/85f41c09281a44cb8883aa6ec0309402?v=5799690aa4f04916b12dfc90362e24dc` | すべて |

## LifeLog

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `Name` | title | ログのタイトル |
| `Date` | date | 記録した日 |
| `Tags` | multi_select | |
| `userDefined:URL` | url | 外部の URL |
| `AI summary` | text | AI が書いた要約 |
| `Created time` | created_time | 読み取り専用 |
| `Last edited time` | last_edited_time | 読み取り専用 |

`Tags` の既存の値: `cook`、`Favorite`、`smarthr`、`Travel`、`AI`、`Prompt Engineering`、`CSS`、`メルマガ`、`週次まとめ`、`Memo`

## [GTD] Reveiw DB

DB 名は `Reveiw` (Review ではない)。

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `名前` | title | レビューの名前 |
| `種別 ` | select | 名前の末尾にスペースがある。値は `週次レビュー` だけ |
| `実施日` | date | レビューした日 |
| `振り返り対象期間` | date (範囲) | `start` と `end` の両方を書く |
| `今週の成長度` | number | 0〜10 |
| `今週の挑戦度` | number | 0〜10 |

| view | URL | 表示 |
|---|---|---|
| (既定) | `https://www.notion.so/shomrkm/9ebb28df4099484aa27615fcbd6bbda7?v=d4d10563ef1e4695a6d3c1c6a165be16` | `実施日` の新しい順 |

## Knowledge

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `Title` | title | ナレッジのタイトル |
| `description` | text | 説明 |
| `Tags` | multi_select | |
| `Status` | select | |
| `Archived` | checkbox | |
| `Frequently Access` | checkbox | よく見るナレッジ |
| `is leaning note` | checkbox | 学習ノートかどうか。learning ではない |
| `userDefined:URL` | url | 外部の URL |
| `Related Knowledge` | relation (Knowledge) | 関連するナレッジ |
| `☑️ Tasks DB` | relation (Tasks DB) | 名前に絵文字が入っている |
| `Created` | created_time | 読み取り専用 |
| `Updated` | last_edited_time | 読み取り専用 |

`Status` の選択肢: `deprecated`、`in-progress`、`in-review`、`completed`

`Tags` のよく使う値 (全部で 130 個を超える):

- 技術: `python`、`JavaScript`、`TypeScript`、`Ruby`、`Rails`、`React`、`Frontend`、`backend`、`DB`、`postgreSQL`、`mongodb`、`Big Query`、`Redshift`、`AWS`、`Docker`、`git`、`vim`、`vscode`、`Linux`、`mac`、`windows`、`HTML`、`CSS`、`tailwindcss`、`styled-components`、`emotion`、`Material-UI`、`mui`、`Prisma`、`GraphQL`、`Web Accessibility`、`a11y`、`OOP`、`Design Pattern`、`Clean Architecture`
- 業務と組織: `smarthr`、`Scrum`、`OKR`、`交渉術`、`360度評価・フィードバック`、`QA`、`CS`、`HR Analytics`、`New Relic`、`Incident`、`dashboard`、`monitoring`
- AI とツール: `AI`、`Prompt Engineering`、`ChatGPT`、`claude`、`MCP`、`Cursor`
- そのほか: `book`、`Favorite`、`read again`、`read it`、`bookmark`、`Like`、`template`、`Learning Notes`、`work_log`、`working log`、`wip`、`trouble-shooting`、`手順`、`Stock-doc`、`flow-doc`、`knowledge`、`memo`、`Memo`

| view | URL | 表示するナレッジ |
|---|---|---|
| All | `https://www.notion.so/shomrkm/20b5ffeef46347f6991d7648f07de698?v=a9c198d418be4495a4ecd6afa9a0c759` | `Archived` 以外、作成日の新しい順 |
| Learning Notes | `https://www.notion.so/shomrkm/20b5ffeef46347f6991d7648f07de698?v=ea132f5d391547ceb92ed14d93aa9452` | `is leaning note` が true |
| Frequently Access | `https://www.notion.so/shomrkm/20b5ffeef46347f6991d7648f07de698?v=32f3342a60044f4692e2ff73e009d45d` | `Frequently Access` が true |
| SmartHR | `https://www.notion.so/shomrkm/20b5ffeef46347f6991d7648f07de698?v=317d4af9764f807cbc71000c6baffa94` | `Tags` に `smarthr` |
| Favorites | `https://www.notion.so/shomrkm/20b5ffeef46347f6991d7648f07de698?v=48a1ae0d7b3b4181b60508f5c00db84a` | `Tags` に `Favorite` |

## Links

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `Name` | title | リンクのタイトル |
| `userDefined:URL` | url | 記事の URL |
| `NotebookLM_URL` | url | NotebookLM の URL |
| `Category` | select | |
| `Label` | multi_select | |
| `Status` | select | |
| `Read Date` | date | 読んだ日 |
| `AI summary` | text | AI が書いた要約 |
| `Frequently Access` | checkbox | よく見るリンク |

`Category` の選択肢: `Technology`、`Design`、`Business`、`Document Writing`、`General`、`GIS`、`ai`

`Status` の選択肢:

- `Ready to Start`: まだ読んでいない
- `Reading`: 読んでいる
- `Finished`: 読み終えた
- `Closed`: もう読まない

`Label` のよく使う値:

- 技術: `React`、`TypeScript`、`JavaScript`、`Frontend`、`Database`、`PostgreSQL`、`Docker`、`AWS`、`GCP`、`Google Cloud`、`Nextjs`、`Rails`、`Ruby`、`Python`、`git`、`eslint`、`vim`、`CSS`、`Tailwindcss`、`Vitest`、`Playwright`、`Cypress`、`Jest`、`Storybook`、`Prisma`、`GraphQL`、`tRPC`、`MongoDB`、`Redis`、`Cloud Run`、`Cloud SQL`、`turborepo`、`pnpm`、`MCP`、`claude code`、`Cursor`、`Cline`、`Devin`、`n8n`、`OpenAI`、`AI Agent`、`Context Engineering`、`LLM`、`Performance`、`Web Accessibility`
- ビジネス: `Product Owner`、`Product Manager`、`Career Design`、`Team Building`、`Facilitation`、`Leadership`、`Sales`、`Scrum`、`Agile`、`Retrospective`、`Mob Programming`、`Remote working`、`人事・労務`、`SmartHR`、`management`、`Stuff Engineer`、`CRE`
- 設計: `Design Pattern`、`Clean Architecture`、`DDD`、`CQRS`、`Event Sourcing`、`OOP`、`Functional Programming`、`Microservices`、`Architecture Design`、`Onion Architecture`、`Program Design`、`UI Design`、`Design doc`
- そのほか: `Favorite`、`Perfect`、`Habituation`、`Productivity`、`Podcast`、`youtube`、`news`、`link`、`週刊Life is beautiful`、`skills`

| view | URL | 表示するリンク |
|---|---|---|
| Unread | `https://www.notion.so/shomrkm/e628b52db7d04ebfbde8d94671e1af5c?v=c0aa238bf08f4063803f9b0d3e48fd72` | `Status` が `Finished`、`Closed` 以外 |
| Favorites | `https://www.notion.so/shomrkm/e628b52db7d04ebfbde8d94671e1af5c?v=837e674fd53e43c69c02ce26ff59c154` | `Label` に `Favorite` |
| 2026 | `https://www.notion.so/shomrkm/e628b52db7d04ebfbde8d94671e1af5c?v=2e4d4af9764f809e9ee2000c4cadd050` | 2026 年に読んだもの |
| 2025 | `https://www.notion.so/shomrkm/e628b52db7d04ebfbde8d94671e1af5c?v=163e20ce86064eef9e7eb2b46746d45c` | 2025 年に読んだもの |

## Books

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `Name` | title | 書名 |
| `Author` | text | 著者 |
| `Category` | select | |
| `Status` | select | |
| `Score /5` | select | |
| `Raad it again` | select | Read ではない。値は `✓` だけ |
| `Finished Date` | date | 読み終えた日 |
| `Link` | url | 本のリンク |

`Category` の選択肢: `Technical`、`Novel`、`Bisiness` (Business ではない)、`Financial`、`Essays`、`Pratical Book` (Practical ではない)、`Other`

`Status` の選択肢: `Ready to Start`、`Reading`、`Finished`、`Close` (Closed ではない)

`Score /5` の選択肢: `⭐️⭐️⭐️⭐️⭐️`、`⭐️⭐️⭐️⭐️`、`⭐️⭐️⭐️`、`⭐️⭐️`、`⭐️`

| view | URL | 表示する本 |
|---|---|---|
| All | `https://www.notion.so/shomrkm/b55e8b632f9248d79d9617dc06c52df4?v=81e75fcca3ff4deeb94645c50063c97b` | すべて |
| Technical | `https://www.notion.so/shomrkm/b55e8b632f9248d79d9617dc06c52df4?v=4b21559374ce400585f68f5ff648cb22` | `Category` が `Technical` |
| Novel | `https://www.notion.so/shomrkm/b55e8b632f9248d79d9617dc06c52df4?v=7744290a1eb74532bd8d382d23b3d438` | `Category` が `Novel` |

## MCP でのプロパティの書き方

日付は 3 つに展開する。`end` は範囲のときだけ書く。`is_datetime` は日付だけなら `0`、時刻を含むなら `1`。

```jsonc
"date:due_date:start": "2026-05-12",
"date:due_date:end": "2026-05-14",
"date:due_date:is_datetime": 0
```

checkbox は `"__YES__"` か `"__NO__"`、relation はページの URL の配列、multi_select は値の配列で書く。

```jsonc
"project": ["https://www.notion.so/2f2d4af9764f807ea1e0d0d988c7587a"],
"Tags": ["AI", "claude", "Prompt Engineering"]
```

multi_select は更新すると配列全体が置き換わる。値を足すときは、先に fetch して今の値を読み、足した配列を書く。
