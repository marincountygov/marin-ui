# Plan: one card and one linked page for every MarinOS app

Status: decisions made 2026-12-08. Steps 1 to 7 (the rules, the shared code, Census, Jobs, Software, Emergency and Mentions) are built. Steps 8 to 10 are not. Marin Budget is left out until its hold ends.

## Goal

- Every card has the same parts, in the same order, and works the same way.
- A card never opens in place. Its name links to a page, and the page holds the rest.
- Every linked page has the same layout, based on a place's page in Marin Census.

## Where cards are today

The surface (border, corners, shadow) is already shared, and `audit-cards.py` passes in every app. What is inside a card is not: each app writes its own.

| Cards | Name is a link | Text on the card | Buttons | Icon | Opens in place | Compare |
|---|---|---|---|---|---|---|
| Census places | Yes | Population | None | No | No | In Reports only |
| Emergency vendors | Yes | Categories | None | No | No | No |
| Jobs classes | **No, there is no page** | Code, yearly pay, hourly pay, hours, steps | Copy, Share | No | **Yes, with a second one inside** | Yes, up to 3 |
| Software systems | **No, there is no page** | Vendor, purpose | Copy, Share | No | **Yes** | No |
| Mentions stories | Yes, to the story | Date, source, snippet, subject buttons | Copy, Share | No | No, but a Release menu appears when clipped | No; the checkbox clips |
| Pulse result cards | Most; services have no page | Badge, small lines, description | None | No | No | No |
| Pulse place, people and project cards | Yes | Name, sometimes a note | None | Yes | No | No |
| Learn courses | Yes | Description | None | Some | No | No |
| Home page cards (OS, Pulse, Docs, Chat, Emergency, Brand) | Yes | Description, badge on some | None | Yes; Brand has a logo | No | No |
| Docs set cards | No, a heading over a list of links | Links | None | No | No | No |

Four shared rules disagree, so fix them first:

- **Facts on a linked page.** The Cards section of `docs/components.md` and the app builder skill say `.facts` (a bordered box). "Facts about a thing" in `docs/components.md` says `dl.details` and never `.facts`. Emergency has its own copy of `.facts`.
- **Text on a card.** The web design skill says one description and nothing else. The app builder skill allows a small line and two figures.
- **Figures.** `docs/components.md` names `.capital-figures` as the shared style, but Marin UI does not have it. Census carries its own copy.
- **Compare.** The app builder skill says comparing belongs only in Reports. Jobs compares from its cards.

## The card

```
┌──────────────────────────────────────────────┐
│ [icon]                                       │
│ Linked name                         [status] │
│ Description, or one or two figures           │
│                     [compare] [copy] [share] │
└──────────────────────────────────────────────┘
```

| Part | Shows when | Rule |
|---|---|---|
| Name | Always | The only link to the page. No "Open" or "More" link. A thing with no page is a row in a list or table, not a card. |
| Description | The data has one | One plain-text description, up to two lines. Never made up. |
| Figures | There is no description, and a number identifies the thing | One or two, each a label and a value: "Population 14,214". They replace the description. |
| Small line | The name alone is not enough to tell two cards apart | One line: a date and source, a class code, a vendor. |
| Status | The data has a status | The shared status badge. No other badges. |
| Icon | The list mixes kinds, or the cards are ways into a section | One Lucide icon for each kind, from one shared list. All cards in a list have one, or none do. A list of one kind has none, because every icon would match. |
| Compare | See "Compare" | A toggle button, first in the row. |
| Copy | The card has a description | Copies the card's text. |
| Download | The thing is a file | Downloads the file. |
| Share | The thing has its own address | Shares the linked page, not a search for the name. |

- Buttons are icon-only, bottom right, in that order, from the shell's `<marin-actions>`. A button with nothing to act on is left out.
- Home page cards have no buttons.
- The whole card is not a link. Only the name and the buttons respond, so text can be selected and each target has one job.

### What goes away

- Accordions on cards (Jobs and Software) and on linked pages.
- Subject buttons on Mentions cards. They are already filters.
- Badges that are not a status (Pulse role types, and the same option in the shell's record list).
- App-only classes: `.job-card-*`, `.software-card__*`, `.course-card`, `.set-card`, `.directory-card`, `.facts`, `.capital-figures`.

The clip checkbox and Release menu stay on Mentions cards. The menu shows only on a clipped story, as now.

Accordions that are not on cards stay: the Docs side menu, the Census report form, the Learn quiz hint, and help in Links and CSV.

## Compare

- **Shows when** the app names at least two fields to compare and the list has at least two items. Off by default.
- **Pick** with the toggle on each card, up to three, the limit in Jobs today. The fourth says "Compare up to 3" and does nothing else.
- **Open** with one Compare button in the results toolbar, which appears at two picks. It is icon-only and named "Compare 2 job classes". This replaces the panel that pushes the list down in Jobs.
- **The comparison** is a linked page: one table, a column for each thing and a row for each field, with a link on each name and one Clear button.
- **The address holds the picks** (`?compare=0012,0345`), so Back, Share and Bookmark work. Filtering and sorting keep them.
- **Reports keeps the setup.** Choosing measures and building a document stays there. Compare is the quick look.
- **Start with** Jobs (has it) and Census (places). Software is mostly text, so it gets none. Mentions, Emergency, Pulse and Learn have nothing to compare.

## The linked page

Based on a place's page in Census. Top to bottom:

1. **Section tabs**, when the app has them, with the list's tab still current.
2. **Name**, the same words as on the card, as the page's one H1. The status sits beside it.
3. **One row of buttons:** Copy, Download, Share, Bookmark, Print, Expand. They act on the whole page.
4. **Facts**, if any: a `dl.details` list. Only rows that have a value.
5. **A section for each topic:** a heading, then its table or text. Tables have grid lines, and tables with the same columns line up.
6. **Related things**, if any, as the same cards.
7. **Source**, always last, as a plain section.

No filter column, breadcrumbs, accordions, or text that explains the page. A long record with several kinds of content (a Pulse department) may keep tabs under its name.

How it works:

- **Address.** One permanent address for each thing, made from the source's own ID, never its place in the list. Jobs uses the row number today, so it moves to the class code. Check that class codes are unique. Software needs an ID from its data; find one first.
- **A file or a query.** Records kept in the repo may be built as files, as in Pulse. Records loaded live (Jobs, Software, Census, Emergency) use `?job=0012` or a page with `?id=`.
- **Opening** moves focus to the name and sets the tab title to "Name | App name".
- **Back** returns to the same filters, sort and scroll, with focus on the card that was opened. Census restores the address today but not the focus.
- **Not found** says so and links to the list, as Emergency does.
- **Print** prints the page without buttons or tabs.

Census itself needs three fixes to be the reference: the name is an H2 today, Back does not return focus, and its card is missing the shared body part.

## How to build it

- **One function draws every card:** `marinCard(record)`, a plain file (`shared/card.js` in Marin UI, `vendor/marinos/card.js` in an app) that returns HTML. It runs in the browser and in Node, because Mentions and Pulse draw cards at build time.
- **One schema says what a card may hold:** `schemas/card.schema.json` in Marin UI. The home page builder (Python) follows it and passes the same test examples.
- **The conditions live in the function.** An app passes data; the shell decides which parts show. An app cannot pass HTML. The one exception is a named slot for Mentions' clip checkbox and Release menu.

```js
marinCard({
  id: "0012",
  name: "Accountant I",
  href: "?job=0012",
  detail: "Class code 0012",
  figures: [["Yearly pay", "$78,000–$94,000"]],
  compare: true
})
```

- **One helper runs linked pages drawn in place:** `marinRecordPage`, for the address, focus, title, Back and not-found.
- **One set of class names:** `.app-card` and its parts (`.app-card__title`, `.app-card__text`). The `.mm-card` names, left over from Mentions, go away.
- **`audit-cards.py` grows** to fail on a `details` in a card, a form control in a card (except Mentions' clip checkbox and Release menu), a name with no link, a hand-written card, an old class name, or an `.app-badge` in a card.

Panels that only borrow the card surface (forms in Links and Meeting Meter, chart boxes, logo previews in Brand) are not cards and do not change.

## Other suggestions

- **Two looks become one.** Drop `.app-card--secondary`, the smaller card. Columns already handle dense lists.
- **Same number of columns by kind of list.** One column for cards with descriptions, three for a name and a figure, so a list does not change shape between apps.
- **Cards or table stays a list choice.** Both show the same things and open the same linked page.
- **Search results use the same card,** with the icon on, since results mix kinds.

## Build order

1. **Rules.** Settle the four disagreements in `docs/components.md`, `marin-digital-standards` and `marin-skills`. Add the card and linked page standards.
2. **Shared code.** The schema and styles in Marin UI; `marinCard`, Compare, `marinRecordPage` and the audit in the App Shell. Remove the old classes in the same release. It is a major version, and apps stay on their pinned version until they move. Update the template.
3. **Census.** The reference for both card and linked page, with Compare.
4. **Jobs.** New linked page (pay steps, record, source), Compare moved to the shared one, accordions removed.
5. **Software.** New linked page, accordion removed.
6. **Emergency.** Facts moved to `dl.details`. Phone and email stay on the vendor's page, not the card.
7. **Mentions.** Subject buttons come off the card. The clip checkbox and Release menu stay.
8. **Pulse.** Its generator and its record lists. The most pages, so after the pattern is proven.
9. **Learn, Docs, Chat, OS and Brand.** Home and course cards.
10. **Remaining apps** take the release with no card work. Jobs and Census take it too, and Jobs drops its own `#job-more` rule, which App Shell 3.2.0 replaces. Run the sweep for old names, then delete this plan.

Each app is one pull request: take the release, move its cards, pass the audits.

## Done when

- `audit-cards.py --fail` passes in every app but Budget.
- The sweep finds none of the old class names outside Budget.
- In each app: the keyboard reaches every name and button, Back returns to the same card, and the list and linked page hold up at 320 px wide and 200% text.
- Jobs and Software show everything their accordions showed, on the linked page.

## Decisions (2026-12-08)

1. Each Jobs and Software record gets its own linked page.
2. Compare starts in Jobs and Census only.
3. Mentions: the subject buttons come off the card. The clip checkbox and Release menu stay.
4. The smaller secondary card goes away.
5. Emergency: Call and Email are on the vendor's page only, not on cards.
6. Copy shows only on a card with a description.
7. Compare stays at three.
