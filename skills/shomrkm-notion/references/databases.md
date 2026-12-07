# databases.md: shomrkm の Notion DB のリファレンス

各 DB の ID、プロパティ、選択肢を、Notion 側の表記のまま記録する。typo や前後のスペースも Notion のとおりに書いてある。書き込むときは、ここにある値を一字も変えずに使う。

## DB の一覧

| DB 名 | data source URL (書き込みに使う) | DB URL (view を開くのに使う) |
|---|---|---|
| Tasks DB | `collection://b2b78cf4-0ad7-4bba-bfde-3f2691b3be25` | `https://www.notion.so/66adfdd3961e48c8a533ec01dbf24478` |
| Projects DB | `collection://19b3bba9-342b-46c3-a3ce-c7b0b8ee468a` | `https://www.notion.so/85f41c09281a44cb8883aa6ec0309402` |
| LifeLog | `collection://3587b931-adde-44bb-bf56-4872c50a5ce8` | `https://www.notion.so/43772e6fc21c4755b5c37a6ed77955a2` |
| [GTD] Reveiw DB | `collection://2c90ee4d-a0dd-4c6a-a824-ab83cb73bb9f` | `https://www.notion.so/9ebb28df4099484aa27615fcbd6bbda7` |
| Knowledge | `collection://8288e3ed-6a64-4bc5-882c-04b78b775fc1` | `https://www.notion.so/20b5ffeef46347f6991d7648f07de698` |
| Links | `collection://88bb9d19-d08f-4983-ba5a-1282c1044894` | `https://www.notion.so/e628b52db7d04ebfbde8d94671e1af5c` |
| Books | `collection://138dca21-71f3-4736-a01c-19d26ec2bf92` | `https://www.notion.so/b55e8b632f9248d79d9617dc06c52df4` |

---

## Tasks DB

- data source URL: `collection://b2b78cf4-0ad7-4bba-bfde-3f2691b3be25`
- タイトルのプロパティ: `Name`

### プロパティ

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `Name` | title | タスク名 |
| `task_type` | select | GTD のステータス。選択肢は下にある |
| `due_date` | date | 期限。MCP では `date:due_date:start` で書く |
| `working date` | date | 作業日。MCP では `date:working date:start` で書く。名前にスペースがある |
| `completed_at` | date | 完了日。MCP では `date:completed_at:start` で書く |
| `description` | text | タスクの説明 |
| `labels` | multi_select | 状態とは別の属性。選択肢は下にある。複数形の `labels` で、`label` ではない |
| `estimate` | number | 見積もり。数値で書く |
| `project` | relation (Projects DB) | 所属するプロジェクト |
| `Knowledge` | relation (Knowledge) | 関連するナレッジ |
| `tasks` | relation (Knowledge) | 関連するナレッジ。`Knowledge` とは別の relation |
| `hidden` | checkbox | `"__YES__"` または `"__NO__"` |
| ` is_archived` | checkbox | 名前の先頭にスペースがある (`" is_archived"`)。値は `"__YES__"` または `"__NO__"` |
| `is_completed` | formula | 読み取り専用 |
| `is_delayed` | formula | 読み取り専用 |

### task_type の選択肢

値は完全に一致させる。

| 値 | 色 | 注意 |
|---|---|---|
| `Today` | 赤 | |
| `Next Actions` | 青 | |
| `Someday / Maybe` | 紫 | スラッシュの前後にスペースがある |
| `Wait for` | 黄 | |
| `Completed` | 緑 | |
| `Routin` | 灰 | Notion 側の表記のまま。Routine ではない |
| `Closed` | 茶 | |

### labels の選択肢

値は完全に一致させる。

| 値 | 色 | 意味 |
|---|---|---|
| `ai-ready` | ピンク | AI がチケット (プロパティと本文) を読むだけでタスクを実行できる |

`task_type` は GTD の進み具合を表し、`labels` はそれとは別の属性を表す。1 つのタスクに複数の値を付けられ、空でもよい。新しい選択肢は、ユーザーが指定したときだけ作る。

### view

| view 名 | URL | 表示するタスク |
|---|---|---|
| In-Progress | `https://www.notion.so/shomrkm/66adfdd3961e48c8a533ec01dbf24478?v=259d4af9764f8067b2e8000c4d28c973` | 未完了で、期限が 1 週間以内か `task_type` が `Today` のもの |
| Board | `https://www.notion.so/shomrkm/66adfdd3961e48c8a533ec01dbf24478?v=252d4af9764f80bc92ea000cf4a8c1e6` | `task_type` ごとのかんばん |
| By Project | `https://www.notion.so/shomrkm/66adfdd3961e48c8a533ec01dbf24478?v=259d4af9764f804b875d000ca1894a5b` | プロジェクトごと |
| All | `https://www.notion.so/shomrkm/66adfdd3961e48c8a533ec01dbf24478?v=243175a531f54dbea1a40e279b565eef` | 進行中のタスクすべて |

### テンプレート「Task Template」

DB の既定のテンプレート (`https://www.notion.so/b08ad0d5061147d4921a1e48b949f68e`) で、本文は次の構造になっている。タスクの説明は本文ではなく `description` プロパティに書く。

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

AI が `ai-ready` のチケットを実行するときは、`description` とこの 4 つのセクションを読んで、作業の内容と完了条件を決める。

---

## Projects DB

- data source URL: `collection://19b3bba9-342b-46c3-a3ce-c7b0b8ee468a`
- タイトルのプロパティ: `name` (小文字)

### プロパティ

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `name` | title | プロジェクト名 |
| `status` | status | 選択肢は下にある |
| `importance` | select | ⭐ の数。選択肢は下にある |
| `task` | relation (Tasks DB) | 配下のタスク |
| `🖥️ Knowledge` | relation (Knowledge) | 関連するナレッジ。名前に絵文字が入っている |
| `progress` | rollup | 読み取り専用。タスクの `is_completed` を集計する |
| `Created time` | created_time | 読み取り専用 |
| `Last edited time` | last_edited_time | 読み取り専用 |

### status の選択肢

値は完全に一致させる。

| 値 | グループ |
|---|---|
| `Not started` | To-do |
| `planning` | To-do |
| `in-progress` | In progress |
| `completed` | Complete |
| `closed` | Complete |

### importance の選択肢

- `⭐⭐⭐⭐⭐`
- `⭐⭐⭐⭐`
- `⭐⭐⭐`
- `⭐⭐`
- `⭐`

### view

| view 名 | URL | 表示するプロジェクト |
|---|---|---|
| In Progress | `https://www.notion.so/shomrkm/85f41c09281a44cb8883aa6ec0309402?v=bf395f58a7da4dc1ba7c83b0e01c7ea5` | To-do と In progress のグループ |
| Completed | `https://www.notion.so/shomrkm/85f41c09281a44cb8883aa6ec0309402?v=e66dd561edbb46c9ab715fc88ade6a6e` | 完了したもの |
| All | `https://www.notion.so/shomrkm/85f41c09281a44cb8883aa6ec0309402?v=5799690aa4f04916b12dfc90362e24dc` | すべて |

---

## LifeLog

- data source URL: `collection://3587b931-adde-44bb-bf56-4872c50a5ce8`
- タイトルのプロパティ: `Name`

### プロパティ

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `Name` | title | ログのタイトル |
| `Date` | date | 記録した日。MCP では `date:Date:start` で書く |
| `Tags` | multi_select | 既存の値は下にある |
| `userDefined:URL` | url | 外部の URL。Notion 上の表示名は `URL` |
| `AI summary` | text | AI が書いた要約 |
| `Created time` | created_time | 読み取り専用 |
| `Last edited time` | last_edited_time | 読み取り専用 |

### Tags の既存の値

`cook`、`Favorite`、`smarthr`、`Travel`、`AI`、`Prompt Engineering`、`CSS`、`メルマガ`、`週次まとめ`、`Memo`

新しい値も追加できるが、既存の値を優先する。

### テンプレート「@Today Daily Log」

本文は次の構造になっている。

```
> 全部埋めなくてOK。1行だけでもOK。

### 今日のハイライト
-
### 詰まった点 / 違和感
-
### 学び（Fact / Because / Next）
- **Fact**:
- **Because**:
- **Next**:
### 明日やる一手
-
```

---

## [GTD] Reveiw DB

DB 名は Notion 側の表記のまま `Reveiw` と書く。Review ではない。

- data source URL: `collection://2c90ee4d-a0dd-4c6a-a824-ab83cb73bb9f`
- タイトルのプロパティ: `名前`

### プロパティ

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `名前` | title | レビューの名前 |
| `種別 ` | select | 名前の末尾にスペースがある (`"種別 "`)。値は `週次レビュー` |
| `実施日` | date | レビューした日時。MCP では `date:実施日:start` で書く |
| `振り返り対象期間` | date (範囲) | 振り返る期間。MCP では `date:振り返り対象期間:start` と `date:振り返り対象期間:end` で書く |
| `今週の成長度` | number (0〜10) | バーで表示される |
| `今週の挑戦度` | number (0〜10) | バーで表示される |

### view

| view 名 | URL | 表示 |
|---|---|---|
| (既定) | `https://www.notion.so/shomrkm/9ebb28df4099484aa27615fcbd6bbda7?v=d4d10563ef1e4695a6d3c1c6a165be16` | `実施日` の新しい順 |

### テンプレート「2 0 2 3 週次レビュー 0 0」

本文は次の構造になっている。ページを作るときは、このテンプレートではなく `assets/templates/weekly-review.md` の構造を使う。

```
> 未来と現状のギャップを認識し、来週をより良い一週間にするためのレビューの時間

> 未来・理想の確認 {gray_bg}
(linked database)

> 現状の確認 {gray_bg}
(linked database)
```

---

## Knowledge

- data source URL: `collection://8288e3ed-6a64-4bc5-882c-04b78b775fc1`
- タイトルのプロパティ: `Title`

### プロパティ

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `Title` | title | ナレッジのタイトル |
| `description` | text | 説明 |
| `Tags` | multi_select | 130 個を超える。よく使う値は下にある |
| `Status` | select | 選択肢は下にある |
| `Archived` | checkbox | `"__YES__"` または `"__NO__"` |
| `Frequently Access` | checkbox | よく見るナレッジ |
| `is leaning note` | checkbox | 学習ノートかどうか。名前は Notion 側の typo のまま (learning ではない) |
| `userDefined:URL` | url | 外部の URL。Notion 上の表示名は `URL` |
| `Related Knowledge` | relation (Knowledge 自身) | 関連するナレッジ |
| `☑️ Tasks DB` | relation (Tasks DB) | 関連するタスク。名前に絵文字が入っている |
| `Created` | created_time | 読み取り専用 |
| `Updated` | last_edited_time | 読み取り専用 |

### Tags のよく使う値

すべての値は Notion で確認する。新しい値が必要なときは、追加する前にユーザーに確認する。

- 技術: `python`、`JavaScript`、`TypeScript`、`Ruby`、`Rails`、`React`、`Frontend`、`backend`、`DB`、`postgreSQL`、`mongodb`、`Big Query`、`Redshift`、`AWS`、`Docker`、`git`、`vim`、`vscode`、`Linux`、`mac`、`windows`、`HTML`、`CSS`、`tailwindcss`、`styled-components`、`emotion`、`Material-UI`、`mui`、`Prisma`、`GraphQL`、`Web Accessibility`、`a11y`、`OOP`、`Design Pattern`、`Clean Architecture`
- 業務と組織: `smarthr`、`Scrum`、`OKR`、`交渉術`、`360度評価・フィードバック`、`QA`、`CS`、`HR Analytics`、`New Relic`、`Incident`、`dashboard`、`monitoring`
- AI とツール: `AI`、`Prompt Engineering`、`ChatGPT`、`claude`、`MCP`、`Cursor`
- そのほか: `book`、`Favorite`、`read again`、`read it`、`bookmark`、`Like`、`template`、`Learning Notes`、`work_log`、`working log`、`wip`、`trouble-shooting`、`手順`、`Stock-doc`、`flow-doc`、`knowledge`、`memo`、`Memo`

### Status の選択肢

- `deprecated`
- `in-progress`
- `in-review`
- `completed`

### view

| view 名 | URL | 表示するナレッジ |
|---|---|---|
| All | `https://www.notion.so/shomrkm/20b5ffeef46347f6991d7648f07de698?v=a9c198d418be4495a4ecd6afa9a0c759` | `Archived` 以外のすべて |
| Learning Notes | `https://www.notion.so/shomrkm/20b5ffeef46347f6991d7648f07de698?v=ea132f5d391547ceb92ed14d93aa9452` | `is leaning note` が true の学習ノート |
| Frequently Access | `https://www.notion.so/shomrkm/20b5ffeef46347f6991d7648f07de698?v=32f3342a60044f4692e2ff73e009d45d` | `Frequently Access` が true のもの |
| SmartHR | `https://www.notion.so/shomrkm/20b5ffeef46347f6991d7648f07de698?v=317d4af9764f807cbc71000c6baffa94` | `Tags` に `smarthr` があるもの |
| Favorites | `https://www.notion.so/shomrkm/20b5ffeef46347f6991d7648f07de698?v=48a1ae0d7b3b4181b60508f5c00db84a` | `Tags` に `Favorite` があるもの |

### テンプレート「Cornell Note」

本文は 2 列のレイアウトになっている。

```
| Cue:                          | Note:                       |
| (Note が回答になる質問を書く)  | (学んだことを思い出して書く) |
|                               | - XX                        |
|                               | - XX                        |

## Summary
(何回か復習したら、ここにサマリを書く)
```

ページを作るときは `assets/templates/cornell-note.md` の構造を使う。Cornell Note を使わないときは、内容に合わせて markdown の構造を決めてよい。

---

## Links

- data source URL: `collection://88bb9d19-d08f-4983-ba5a-1282c1044894`
- タイトルのプロパティ: `Name`

### プロパティ

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `Name` | title | リンクのタイトル |
| `userDefined:URL` | url | 記事の URL。Notion 上の表示名は `URL` |
| `NotebookLM_URL` | url | NotebookLM の URL |
| `Category` | select | 選択肢は下にある |
| `Label` | multi_select | 値が多い。よく使う値は下にある |
| `Status` | select | 選択肢は下にある |
| `Read Date` | date | 読んだ日。MCP では `date:Read Date:start` で書く |
| `AI summary` | text | AI が書いた要約 |
| `Frequently Access` | checkbox | よく見るリンク |

### Category の選択肢

値は完全に一致させる。

- `Technology`
- `Design`
- `Business`
- `Document Writing`
- `General`
- `GIS`
- `ai`

### Label のよく使う値

新しい値も追加できるが、追加する前に既存の値にないかを確認する。

- 技術: `React`、`TypeScript`、`JavaScript`、`Frontend`、`Database`、`PostgreSQL`、`Docker`、`AWS`、`GCP`、`Google Cloud`、`Nextjs`、`Rails`、`Ruby`、`Python`、`git`、`eslint`、`vim`、`CSS`、`Tailwindcss`、`Vitest`、`Playwright`、`Cypress`、`Jest`、`Storybook`、`Prisma`、`GraphQL`、`tRPC`、`MongoDB`、`Redis`、`Cloud Run`、`Cloud SQL`、`turborepo`、`pnpm`、`MCP`、`claude code`、`Cursor`、`Cline`、`Devin`、`n8n`、`OpenAI`、`AI Agent`、`Context Engineering`、`LLM`、`Performance`、`Web Accessibility`
- ビジネス: `Product Owner`、`Product Manager`、`Career Design`、`Team Building`、`Facilitation`、`Leadership`、`Sales`、`Scrum`、`Agile`、`Retrospective`、`Mob Programming`、`Remote working`、`人事・労務`、`SmartHR`、`management`、`Stuff Engineer`、`CRE`
- 設計: `Design Pattern`、`Clean Architecture`、`DDD`、`CQRS`、`Event Sourcing`、`OOP`、`Functional Programming`、`Microservices`、`Architecture Design`、`Onion Architecture`、`Program Design`、`UI Design`、`Design doc`
- そのほか: `Favorite`、`Perfect`、`Habituation`、`Productivity`、`Podcast`、`youtube`、`news`、`link`、`週刊Life is beautiful`、`skills`

### Status の選択肢

| 値 | 色 | 意味 |
|---|---|---|
| `Ready to Start` | 黄 | まだ読んでいない |
| `Reading` | 赤 | 読んでいる |
| `Finished` | 青 | 読み終えた |
| `Closed` | 紫 | もう読まない |

### view

| view 名 | URL | 表示するリンク |
|---|---|---|
| Unread | `https://www.notion.so/shomrkm/e628b52db7d04ebfbde8d94671e1af5c?v=c0aa238bf08f4063803f9b0d3e48fd72` | `Status` が `Finished` でも `Closed` でもないもの |
| Favorites | `https://www.notion.so/shomrkm/e628b52db7d04ebfbde8d94671e1af5c?v=837e674fd53e43c69c02ce26ff59c154` | `Label` に `Favorite` があるもの |
| 2026 | `https://www.notion.so/shomrkm/e628b52db7d04ebfbde8d94671e1af5c?v=2e4d4af9764f809e9ee2000c4cadd050` | 2026 年に読んだもの |
| 2025 | `https://www.notion.so/shomrkm/e628b52db7d04ebfbde8d94671e1af5c?v=163e20ce86064eef9e7eb2b46746d45c` | 2025 年に読んだもの |

---

## Books

- data source URL: `collection://138dca21-71f3-4736-a01c-19d26ec2bf92`
- タイトルのプロパティ: `Name`

### プロパティ

| プロパティ名 | 型 | 説明 |
|---|---|---|
| `Name` | title | 書名 |
| `Author` | text | 著者 |
| `Category` | select | 選択肢は下にある。typo を含む |
| `Status` | select | 選択肢は下にある |
| `Score /5` | select | ⭐ の絵文字 1〜5 個。選択肢は下にある |
| `Raad it again` | select | 名前は Notion 側の typo のまま (Read ではない)。値は `✓` だけ |
| `Finished Date` | date | 読み終えた日。MCP では `date:Finished Date:start` で書く |
| `Link` | url | 本のリンク |

### Category の選択肢

値は完全に一致させる。2 つの値に typo がある。

| 値 | 注意 |
|---|---|
| `Technical` | |
| `Novel` | |
| `Bisiness` | Notion 側の表記のまま。Business ではない |
| `Financial` | |
| `Essays` | |
| `Pratical Book` | Notion 側の表記のまま。Practical ではない |
| `Other` | |

### Status の選択肢

- `Ready to Start`
- `Reading`
- `Finished`
- `Close` (Closed ではない)

### Score /5 の選択肢

- `⭐️⭐️⭐️⭐️⭐️`
- `⭐️⭐️⭐️⭐️`
- `⭐️⭐️⭐️`
- `⭐️⭐️`
- `⭐️`

### view

| view 名 | URL | 表示する本 |
|---|---|---|
| All | `https://www.notion.so/shomrkm/b55e8b632f9248d79d9617dc06c52df4?v=81e75fcca3ff4deeb94645c50063c97b` | すべて |
| Technical | `https://www.notion.so/shomrkm/b55e8b632f9248d79d9617dc06c52df4?v=4b21559374ce400585f68f5ff648cb22` | `Category` が `Technical` のもの |
| Novel | `https://www.notion.so/shomrkm/b55e8b632f9248d79d9617dc06c52df4?v=7744290a1eb74532bd8d382d23b3d438` | `Category` が `Novel` のもの |

---

## 間違えやすい値の一覧

次の値は Notion 側の表記どおりでないと書き込みが失敗する。正しい英語に直さない。

| DB | 値 | 注意 |
|---|---|---|
| Tasks DB | `Routin` | Routine ではない |
| Tasks DB | `Someday / Maybe` | スラッシュの前後にスペースがある |
| Tasks DB | ` is_archived` | 名前の先頭にスペースがある |
| Tasks DB | `labels` | 複数形。`label` ではない |
| [GTD] Reveiw DB | DB 名 `Reveiw` | Review ではない |
| [GTD] Reveiw DB | `種別 ` | 名前の末尾にスペースがある |
| Knowledge | `is leaning note` | learning ではない |
| Books | `Bisiness` | Business ではない |
| Books | `Pratical Book` | Practical ではない |
| Books | `Raad it again` | Read ではない |
| Books | `Close` | Status の値。Closed ではない |
| Projects DB | `🖥️ Knowledge` | 名前に絵文字が入っている |

## MCP でのプロパティの書き方

### 日付

`notion-create-pages` と `notion-update-page` では、日付のプロパティを 3 つに展開して書く。

```jsonc
{
  "parent": { "data_source_id": "collection://b2b78cf4-0ad7-4bba-bfde-3f2691b3be25" },
  "pages": [{
    "properties": {
      "Name": "カフェテリアプランを考える",
      "task_type": "Today",
      "date:due_date:start": "2026-05-12",
      "date:due_date:is_datetime": 0
    }
  }]
}
```

- `date:<プロパティ名>:start`: 開始日。`YYYY-MM-DD` で書く。
- `date:<プロパティ名>:end`: 終了日。範囲のときだけ書き、1 日だけのときは省く。
- `date:<プロパティ名>:is_datetime`: 日付だけなら `0`、時刻も含めるなら `1`。

### relation

関連ページの URL を配列で書く。

```jsonc
{
  "properties": {
    "project": ["https://www.notion.so/2f2d4af9764f807ea1e0d0d988c7587a"]
  }
}
```

### multi_select

値を配列で書く。

```jsonc
{
  "properties": {
    "Tags": ["AI", "claude", "Prompt Engineering"]
  }
}
```

更新すると、配列全体が置き換わる。既存のページに値を 1 つ足すときは、先に fetch して今の値を読み、そこに足した配列を書く。`["ai-ready"]` だけを書くと、ほかに付いていた値が消える。
