# Cross-Border Trade & Tariff Explorer: team guide

**Live site:** https://pnwer-trade-tariffs.vercel.app
**Repo:** https://github.com/vatsalp2008/PNWER_Trade-Tariffs

This guide explains everything on the website: what each part shows, where the numbers come from, how it stays up to date, and how to make common changes. Two other docs go deeper:
- [`docs/DECISIONS.md`](DECISIONS.md) explains *why* things are done this way: every decision, tradeoff and limitation.
- [`README.md`](../README.md) covers setting up the code on your laptop.

---

## 1. What the site is

The site shows how trade between the U.S. and Canada, tariffs, and the USMCA trade agreement affect PNWER's 10 jurisdictions. It also turns any view into a printable **2-page fact sheet**.

It answers three questions, for any sector or business in any of the 10 places:
1. **How tied together are the two sides?** Trade, dependence, cross-border partners.
2. **How are today's tariffs hurting?** Trade changes since tariffs began, tariffs being paid, prices.
3. **What would be lost if USMCA ended?** Extra tariffs, and the place's risk level.

It's the **tool** half of the project. The written assessment for PNWER is a separate document that uses the site's numbers and charts.

**Data status:**
- **Official public data:** every number comes from a U.S. or Canadian government source: Census Bureau, BLS, BEA, Statistics Canada, Bank of Canada.
- **Currency:** every dollar amount is in **U.S. dollars (US$)**. Canadian figures are converted at Bank of Canada rates.
- **Dates:** every page shows when the site was last updated and the latest month of trade data (currently **August 2026**). Other figures show their own year.
- **Placeholders:** only the "What businesses are saying" quotes, until PNWER supplies real stakeholder input.

### The pages

| Page | Address | What it's for |
|---|---|---|
| **Dashboard** | `/` | Explore. Pick a sector, business and place; see the map, four headline numbers, the businesses table, the tariff timeline and the latest news. |
| **Fact sheet** | `/factsheet/<jurisdiction>/<scope>` | Share. A 2-page US Letter document for one place and one sector or business, with a PDF download and image downloads. |
| **Corridor fact sheet** | `/corridor/<province>/<state>` | Share. A 2-page document on the trade between one province and one state (e.g. `/corridor/BC/WA`), for corridors with at least US$250M of trade a year. |
| **Trade & tariff updates** | `/news` | Keep current. Recent official announcements, PNWER statements and articles picked by the team. |
| **Data & verification** | `/data` | Check. Washington and Idaho trade by industry and border crossings; B.C. and Alberta exports by product group; cross-border corridors; Canada's counter-tariff costs; the checks behind them and CSV downloads (see section 4.1). |
| **What the terms mean** | `/glossary` | Plain-language definitions of every term on the site. |

### The 10 jurisdictions

| Code | Jurisdiction | Trades with | In-depth? |
|---|---|---|---|
| WA | Washington | Canada | ★ yes |
| OR | Oregon | Canada | |
| ID | Idaho | Canada | ★ yes |
| MT | Montana | Canada | |
| AK | Alaska | Canada | |
| BC | British Columbia | the U.S. | ★ yes |
| AB | Alberta | the U.S. | ★ yes |
| SK | Saskatchewan | the U.S. | |
| YT | Yukon | the U.S. | |
| NT | Northwest Territories | the U.S. | |

★ marks the four places our written assessment covers in depth. The website treats all 10 the same.

U.S. states are always measured on trade **with Canada**; provinces and territories on trade **with the U.S.** The site calls the other country the **partner**.

### Sectors and businesses

There are 7 sectors containing 28 "businesses" (industries). The ● marks the three focus sectors named in PNWER's brief.

| Sector | Businesses |
|---|---|
| ● Agriculture & Food | Livestock & meat · Grains & oilseeds · Fruits & vegetables · Seafood · Dairy · Beverages · Other food & farm products |
| ● Energy | Crude oil & fuels · Natural gas · Electricity · Coal & other energy |
| ● Manufacturing | Aerospace · Machinery & farm equipment · Autos & trucks · Electronics & instruments · Ships, rail & other manufacturing |
| Forest Products | Lumber & logs · Wood products & furniture · Pulp & paper |
| Minerals & Metals | Steel · Aluminum · Critical minerals & precious metals · Stone, glass & metal goods |
| Chemicals & Fertilizers | Fertilizer & potash · Plastics & rubber · Chemicals & pharmaceuticals |
| Other Goods | Clothing & consumer goods · Special & returned goods |

**How products and industries are assigned:**
- Every traded product is assigned to exactly one business using its HS product code, so the sectors always add up to the total.
- Jobs and GDP are matched to businesses using official industry codes (NAICS).
- Both mappings live in one file, `prototype/src/data/sectors.json`, which the website and the data pipeline share.

A **scope** is either "All traded goods", one sector, or one business.

---

## 2. Dashboard tour (top to bottom)

```
┌────────────────────────────────────────────────────────────────────┐
│ Cross-Border Trade & Tariff Explorer      [Official public data]   │
│ Dashboard · Updates · Terms   [Updated Nov 4 · trade through Aug 2026]│
├────────────────────────────────────────────────────────────────────┤
│ [All sectors] [Agriculture & Food ●] [Energy ●] [Manufacturing ●] …│
│ Business ▾   Jurisdiction ▾   Colour map by ▾   (Today | If USMCA ends)│
├───────────────────────────────────┬────────────────────────────────┤
│              MAP                  │  SIDE PANEL                    │
│   10 jurisdictions, coloured      │  All PNWER summary, or the     │
│   by the chosen measure           │  selected place's 4 lens tiles │
├───────────────────────────────────┴────────────────────────────────┤
│ BUSINESSES TABLE: trade, change, tariffs, trend, fact sheet link   │
├────────────────────────────────────────────────────────────────────┤
│ TARIFF & POLICY TIMELINE: one card per tariff action               │
├────────────────────────────────────────────────────────────────────┤
│ LATEST TRADE & TARIFF UPDATES: 6 headlines + "See all updates"     │
├────────────────────────────────────────────────────────────────────┤
│ Footer: data notes and the full list of sources                    │
└────────────────────────────────────────────────────────────────────┘
```

### 2.1 Header
- **Title and tagline.** Click the title to return to the dashboard from any page.
- **Credit line** under the tagline: "A student project for PNWER by Northeastern University, Seattle" (links to the Seattle campus site). It's kept short and near the top so it shows inside PNWER's embed.
- **Navigation:** *Dashboard*, *Trade & tariff updates*, *Data & verification* (`/data`), and *What the terms mean* (a plain-language glossary page, `/glossary`).
- **Badges:**
  - **Official public data:** every section uses real data. If a section ever falls back to placeholders, this changes to a warning badge.
  - **Updated [date] · trade data through Aug 2026:** the last date the site's content changed (it checks daily), and the latest month of trade data both countries have published, usually 5–6 weeks behind today.

### 2.2 Sector tabs
- One round button for **All sectors**, plus one for each of the 7 sectors.
- The **small dot** marks the brief's focus sectors.
- Clicking a tab filters the map, panel, businesses table, timeline and news to that sector.

### 2.3 Controls

| Control | What it does |
|---|---|
| **Business** | Narrows everything to one business, e.g. Dairy. Its row is highlighted in the table. |
| **Jurisdiction** | Picks one of the 10 places, the same as clicking it on the map. "All PNWER" shows the region summary. |
| **Colour map by** | Chooses what the map colours mean (see below). |
| **Today's tariffs / If USMCA ends** | The scenario switch. *Today's tariffs* shows the current situation. *If USMCA ends* swaps the lens tiles and map to the "agreement ends" estimates. |

**"Colour map by" options:**

| Option | Meaning | How to read the colours |
|---|---|---|
| Total trade, exports + imports (last 12 months) | Exports + imports with the partner over the latest 12 months | Darker blue = more trade (log scale, so small places still show differences) |
| Change since 2024 (tariff era) | Last 12 months vs. calendar 2024, the last full year before tariffs | Clay/red = fell, blue = grew |
| Share of exports to partner | How much of the place's exports in this scope go to the partner | Darker = more dependent |
| Jobs in sector | Jobs in the industries that make up the scope | Darker = more jobs |
| Canadian counter-tariffs (a year at today's rates) | Estimated Canadian surtax a year: on goods from a state, or paid by a province's importers on U.S. goods (decision D36) | Darker = more (log scale) |
| Extra U.S. tariffs if USMCA ends (% of trade) | Extra tariffs as a share of the trade U.S. tariffs apply to | Darker = higher risk |

**Grey means "no data"**, for example a territory with no trade in that business in 2024.

### 2.4 Map
- Shows the 10 jurisdictions as one region. ★ marks the in-depth places.
- **Hover** shows the place's value in the line under the map.
- **Click** selects it. Click again (or "Back to all PNWER") to deselect. The keyboard works too: Tab to a place, then press Enter.
- The legend shows the colour scale with its lowest and highest values.
- **PNG** (top right) saves the map as an image for slides.

### 2.5 Side panel

**When no place is selected ("All PNWER"):**
- Two boxes:
  - **U.S. states ↔ Canada:** exports, imports and change since 2024 for the 5 states combined.
  - **Provinces & territories ↔ U.S.:** the same for the 5 Canadian jurisdictions.
- **Why the sides are separate:** a truck from Washington to B.C. counts as a Washington export *and* a B.C. import, so adding the two sides would count it twice.
- **Biggest declines since 2024:** the places whose trade fell most in this scope. Click one to select it.

**When a place is selected**, the panel shows its name, partner, an *In-depth* tag if relevant, and **four lens tiles**, one per question PNWER asked us to answer:

| Lens | *Today's tariffs* view | *If USMCA ends* view |
|---|---|---|
| **Integration** | % of exports in this scope that go to the partner | % of the U.S.-bound trade that crosses tariff-free today |
| **Competitiveness** | Export growth to the partner under USMCA, 2019→2024 | Average U.S. tariff this trade would face without USMCA |
| **Affordability** | Estimated U.S. tariffs paid over the last 12 months | Extra U.S. tariffs per year if USMCA ended |
| **Employment** | Jobs in the industry (with year) | Same jobs, shown as the workforce exposed |

"U.S.-bound trade" means what U.S. tariffs apply to: a **state's imports from Canada**, or a **province's exports to the U.S.**

Below the tiles:
- **A mini chart:** trade from 2018 to 2026. The blue line is exports to the partner, the amber line imports, and the shading marks the tariff era.
- **Open 2-page fact sheet:** goes to the fact sheet for this place and scope.
- **Back to all PNWER**.

### 2.6 Businesses table

One row per business in the chosen sector (or all 28 under "All sectors").

| Column | With a place selected | With "All PNWER" |
|---|---|---|
| Business | Name (and sector, when showing all) | same |
| Trade | **Total trade**, last 12 months | Two columns: **U.S. states ↔ Canada** and **Provinces ↔ U.S.**, each with its change since 2024 |
| Since 2024 | % change vs. 2024 (red = down). "—" means there was no trade in 2024 to compare. | (inside the trade columns) |
| Tariffs today | Coloured tags (below) | same |
| Trend | Tiny chart of trade over time; the shaded end is the tariff era | same |
| Fact sheet → | Opens that business's fact sheet | (needs a place selected) |

**Tariff tags** come from the curated tariff timeline:
- **U.S. tariff:** a U.S. tariff that USMCA does *not* exempt currently applies (e.g. Section 232 steel, Section 338 dairy).
- **U.S. tariff · USMCA-exempt:** a U.S. tariff exists, but goods that meet USMCA's rules are exempt. This is the agreement protecting the trade.
- **Canadian counter-tariff:** Canada currently taxes this U.S. product in return.
- **No tariff:** nothing currently applies.

### 2.7 Tariff & policy timeline
A scrolling row of cards, one per tariff or policy action affecting the chosen scope. Each card shows:
- **Date** and **who acted** (U.S. or Canada).
- **Rate**, e.g. "50%", "25% (10% energy & potash)", or "Ban".
- **What it was**, e.g. "Section 338 tariffs on Canadian alcohol, dairy & motor vehicles".
- **Status:** *In effect*, *Ended*, *Relief* (good news, such as a tariff lifted) or *Policy* (a rule change, such as the USMCA review).
- **Official source ↗:** link to the Federal Register, USTR or Finance Canada document.
- **"unverified"**, until a teammate has checked the event against its source.

A long row of cards is itself the point: frequent changes make it hard for businesses to plan.

### 2.8 Latest trade & tariff updates
- **What it shows:** six recent headlines. Items tagged with the chosen sector or place come first.
- **What each item has:** a source type tag (**Official**, **PNWER** or **Team pick**), the source, the date, and a headline linking to the original.
- **Not team-verified:** unlike the timeline above, these headlines haven't been checked by the team.
- **See all updates →** opens the full `/news` page.

### 2.9 Footer
A plain-language data note, the full list of data sources with required credits (including Statistics Canada's "Adapted from…" wording), a reminder that the policy timeline is still being verified, and the team credit (team, university and student names). The *What the terms mean*, *Trade & tariff updates* and *Data & verification* pages end with the same credit.

### 2.10 Shareable links
The dashboard remembers your choices in the address bar, so you can copy the URL and send someone exactly what you're looking at.

| Part of the URL | Meaning | Values |
|---|---|---|
| `s=` | sector | `ag`, `energy`, `mfg`, `forest`, `metals`, `chem`, `other` |
| `b=` | business | e.g. `dairy`, `lumber`, `aerospace`, `crude` (ids are in `sectors.json`) |
| `j=` | jurisdiction | `WA`, `OR`, `ID`, `MT`, `AK`, `BC`, `AB`, `SK`, `YT`, `NT` |
| `mode=noUsmca` | scenario switch on "If USMCA ends" | |
| `m=` | map colouring | `trade`, `change`, `dependence`, `jobs`, `risk` |

Examples:
- `/?s=forest&j=BC`: forest products in British Columbia.
- `/?s=ag&b=dairy&j=WA&mode=noUsmca`: Washington dairy, if USMCA ends.

---

## 3. Fact sheet tour

### 3.1 Opening and using a fact sheet
- **To open one:**
  - Click **Open 2-page fact sheet** in the side panel, or **Fact sheet →** in the businesses table.
  - Or go straight to `/factsheet/<jurisdiction>/<scope>`. Examples:
    - `/factsheet/WA/ag`: Agriculture & Food in Washington.
    - `/factsheet/BC/lumber`: Lumber & logs in British Columbia.
    - `/factsheet/ID/all`: all traded goods in Idaho.
- **The bar at the top** (it doesn't print):
  - **← Dashboard** goes back, keeping your selection.
  - Two dropdowns switch the **jurisdiction** and the **scope** (all goods, a whole sector, or one business).
  - **Download PDF** opens your browser's print dialog. Choose **Save as PDF**. If it ever prints more than 2 pages, set paper to **Letter**, margins to **None**, and turn on **Background graphics**.
- **PNG** buttons on the charts save that chart as an image for slides.
- **On a phone**, the pages shrink to fit the screen. Printing always uses full size.

Every number on the sheet names its source, and its year where sources differ.

### 3.2 Page 1: "How closely is it tied to [partner]?"

| Section | What it shows | Source |
|---|---|---|
| **Header** | "[Scope] in [Jurisdiction]", the date the site was last updated, an *Official data* badge, and tags: *Focus sector*, *In-depth jurisdiction*, *Trade data through Aug 2026 (latest published)*, *All amounts in US$* | |
| **Four headline numbers** | Exports to the partner (last 12 months, in US$); imports from the partner; change in total trade vs. the previous 12 months; the partner's rank among this place's export markets (e.g. Canada is **#2** for Washington) | Census / Statistics Canada |
| **Trade across three eras** | Trade with the partner over the previous 12 months, quarterly from Dec 2017, in three shaded periods (see notes below) | Census / Statistics Canada |
| **Economic integration** | Share of exports going to the partner and share of imports coming from it, plus a bar chart of the **main trading partners across the border** (e.g. WA's top provinces: B.C., Alberta, Ontario…) | Census / Statistics Canada; Statistics Canada CIMT for province ↔ state |
| **Competitiveness** | Export growth to the partner under USMCA (2019→2024) vs. growth to the rest of the world; this place's share of the partner's imports in the scope; a one-line summary | Census / Statistics Canada |
| **Top products, last 12 months** | Top 5 exports to and top 5 imports from the partner, with HS codes and values | Census / Statistics Canada |
| **Footer** | Page number, last-updated date and source credits | |

**Notes on the three-eras chart:**
- The three periods are:
  - **Before USMCA:** to June 2020.
  - **USMCA:** from July 1, 2020, when it entered into force.
  - **Tariff era:** from March 4, 2025, the first U.S. tariffs.
- **Numbered lines** mark key tariff actions. The numbers match the table on page 2.
- The **dashed line** is the latest month of data.
- The chart shows **when** trade changed, not **why**. Oil prices, COVID and exchange rates also move these lines.

### 3.3 Page 2: "Why it matters and what's at risk"

| Section | What it shows | Source |
|---|---|---|
| **Employment** | Jobs in the industry (with year); jobs at partner-owned companies; employment rate with a small trend line (see below) | BLS QCEW and LAUS; BEA; Statistics Canada |
| **Economic output** | GDP of the sector (with year), its share of the economy, GDP per person with a trend line, and the total economy. A business sheet shows its **whole sector's** GDP, labelled as such. | BEA; Statistics Canada |
| **Affordability · today's tariffs** | Food, fuel & farm inputs imported from the partner; estimated U.S. tariffs paid, with tariffs per household or the average tariff rate beside it; estimated Canadian counter-tariffs per year; prices (see below) | Census; BLS; Statistics Canada; Canada Gazette |
| **Tariff actions since January 2025** | Numbered table: date, action (linked to its official source), who, rate, whether USMCA goods are exempt, status. It shows the 10 most relevant actions, and the subtitle says how many touched the scope and how many are still in effect. | Curated timeline |
| **If USMCA ends (estimate)** | Share crossing tariff-free today; average U.S. tariff if USMCA ends; extra U.S. tariffs per year (and % of the trade); an upper-bound Section 301 line; a **risk level** with its key (see below) | Census duty data |
| **What businesses are saying** | A quote box. **Currently a placeholder**, to be replaced with stakeholder input from PNWER. On **Washington and Idaho** sheets it's replaced by **Across the border**: Canadians driving home through the nearby B.C. crossings (vs. the same month in 2024), and an energy link: Canada's share of the foreign crude run by Washington refineries, or Eastport's share of all Canadian gas piped into the U.S. | Statistics Canada 24-10-0053; EIA |
| **About these numbers** | Three short method notes for that jurisdiction, plus where to find the glossary | |

**Employment details:**
- **Jobs in the industry:**
  - Job counts are rounded to the nearest hundred.
  - "**minimum (part not published)**" next to a number means some detailed industries are confidential, so the number is a lower bound.
  - "**Not available** · not published for this industry" means the source doesn't publish the figure at all. We never show a missing figure as 0.
  - "**0** · none reported" means the source really reports zero jobs (common in the territories).
- **Partner-owned companies:**
  - U.S. states show jobs at **Canadian-owned** companies.
  - Provinces show jobs at **all foreign-owned** multinationals, because no U.S.-only figure exists by province. The territories are reported together, so YT and NT show "Not available · Statistics Canada combines the territories".

**Affordability details:**
- **Food, fuel & farm inputs:** imports in Agriculture & Food, Energy and Fertilizer, all sectors combined.
- **Estimated U.S. tariffs paid** over the last 12 months, on a state's imports from Canada or a province's exports to the U.S.
- **Tariffs per household** for states, or the **average tariff rate** for provinces, in small print beside it.
- **Estimated Canadian counter-tariffs per year:** what Canada's surtaxes in force today would cost over a year on this trade: on goods from the state, or paid by the province's importers on U.S. goods. An upper bound (before relief Canada grants some importers); vehicles aren't costed. Details on `/data` → Canada's counter-tariffs.
- **Prices:** U.S. import prices from Canada for states, or consumer prices for provinces (Whitehorse and Yellowknife for the territories), 12-month change.

**"If USMCA ends (estimate)" details:**
- **Section 301 line:** "Plus, if the 10% Section 301 tariff also applied" is an upper bound. It depends on future policy.
- **Risk level** (called "Exposure" before Nov 2026): how hard this trade would be hit if USMCA ends. *High* when extra tariffs are ≥ 2.5% of the trade, *Moderate* when ≥ 1%, otherwise *Low*. The key is printed under the box.

### 3.4 Every number, explained

| Number | What it means | How it's worked out | Source (year) |
|---|---|---|---|
| Exports / imports with partner | Value of goods crossing the border in the latest 12 months | Sum of monthly values, Sep 2025–Aug 2026. Provinces converted to USD at each month's Bank of Canada rate. | Census; Statistics Canada CIMT; Bank of Canada |
| Change in total trade | Latest 12 months vs. the 12 before | (exports + imports) ÷ previous (exports + imports) − 1 | same |
| Change since 2024 | Latest 12 months vs. calendar 2024 | Same formula against 2024 | same |
| Partner's export-market rank | Where the partner ranks among all destinations | All countries, last full year (2025), no regional groups | Census; Statistics Canada |
| Share of exports to partner | Dependence on the partner | Exports to partner ÷ exports to the world, last 12 months | same |
| Main trading partners across the border | Which provinces (for states) or states (for provinces) trade most with this place | Share of total trade, last 12 months | Statistics Canada CIMT |
| Export growth under USMCA | How sales to the partner grew while USMCA was in force | 2024 ÷ 2019 − 1, to the partner and to the world | Census; Statistics Canada |
| Share of partner's imports | This place's slice of the partner's total imports in the scope | States: Canada's imports from the state ÷ Canada's total. Provinces: exports to U.S. ÷ U.S. total imports. | Statistics Canada; Census |
| Top products | Biggest 4-digit HS products each way | Last 12 months | Census; Statistics Canada |
| Jobs | Jobs in the matching industries | U.S.: private payroll jobs. Canada: all jobs incl. self-employed. Not directly comparable across the border. | BLS QCEW (2025); Statistics Canada 36-10-0489 (2024) |
| Jobs at partner-owned companies | Employment at companies owned from the partner country | U.S.: majority-owned affiliates with a Canadian owner. Canada: all foreign-owned multinationals. | BEA Table II.G 8 (2024); Statistics Canada 36-10-0620 (2024) |
| Employment rate | % of working-age people with a job | U.S.: annual average of monthly ratio. Canada: annual rate. | BLS LAUS (2025); Statistics Canada 14-10-0464 (2025) |
| GDP of sector, share of economy | Value added by the sector, as a share of the whole economy | Sum of matching industries ÷ total GDP | BEA SAGDP2 (2025); Statistics Canada 36-10-0711 (2023) |
| GDP per person, total economy | Size of the economy per resident | GDP ÷ population | BEA (2025); Statistics Canada 36-10-0222 and 17-10-0005 (2024) |
| Estimated U.S. tariffs paid | What U.S. tariffs cost on this trade | For each product: national duty actually collected on Canadian goods ÷ their value, × this place's trade in that product | Census imports from Canada with calculated duty, last 12 months |
| Tariffs per household | The tariffs spread across the state's households | Estimated tariffs ÷ households | Census ACS (2024) |
| Est. Canadian counter-tariffs per year | Canada's surtaxes in force today, on a year of this trade | For each Canadian tariff item on a surtax list: imports over the last 12 months × its surtax rate | Canada Gazette surtax orders; Statistics Canada CIMT imports by tariff item |
| Price change | How prices moved over 12 months | U.S.: import prices for goods from Canada. Canada: consumer prices. | BLS; Statistics Canada 18-10-0004 |
| Share crossing tariff-free | Trade that pays no U.S. tariff today | (value − dutiable value) ÷ value, by product | Census, last 12 months |
| Average U.S. tariff without USMCA | Standard rate this trade would face | What the U.S. collected on the same products from the EU and Japan in 2024, before the new tariffs, weighted by this trade | Census (2024) |
| Extra U.S. tariffs if USMCA ends | Added yearly cost | Duty-free value × standard rate, by product | Census |
| Section 301 upper bound | Further cost if the 10% Section 301 tariff hit all goods now exempt | Duty-free value × 10% | Census |
| Risk level | How hard the trade would be hit | High ≥ 2.5%, Moderate ≥ 1% of the trade, otherwise Low | Team threshold |

**Caveats to repeat whenever you quote these numbers:**
- **Duty estimates leave out anti-dumping and countervailing duties**, so softwood lumber's real duties are higher than shown.
- **Canadian counter-tariff estimates are upper bounds**: they're before the relief Canada grants some importers, and vehicles aren't costed (decision D36).
- **U.S. exports are counted by "state of origin of movement"**, which isn't always where goods were made.
- **Canadian imports are counted by province of clearance.**
- More detail is in [`DECISIONS.md`](DECISIONS.md), sections D14–D22.

---

## 4. Trade & tariff updates page (`/news`)

- **Filters:**
  - **Source:** All, *Official (U.S. & Canada)*, *PNWER*, or *Team picks*.
  - **Jurisdiction** and **Sector:** show only items tagged with them.
  - **Search:** words in the headline or source, e.g. *lumber*, *dairy*, *Section 232*.
- **Each item:** a source type tag, the source, the date, the headline (opens the original in a new tab), and jurisdiction and sector tags guessed from the text.
- **Sources:**

  | Source type | Where it comes from |
  |---|---|
  | **Official (automatic)** | Federal Register (presidential tariff documents, USTR notices); USTR press releases; Government of Canada news (Finance Canada, Global Affairs Canada); U.S. Customs and Border Protection trade messages |
  | **PNWER** | PNWER's blog, plus its letters and statements (hand-kept list) |
  | **Team pick** | Media articles teammates add (see section 6) |
- **Refresh:** daily. Items stay for 120 days; PNWER's own statements stay longer.
- **Relevance filter:** an item is only included if it mentions both a trade term (tariff, duties, USMCA/CUSMA, Section 232/301/338…) and Canada.
- **Updates vs. timeline:** the updates page is **automatic and not verified**. The **tariff timeline** on the dashboard and fact sheets is **curated and linked to official sources**, and it's what the site's tariff tags use.

### 4.1 Data & verification page (`/data`)
Added by a teammate in Nov 2026 for B.C. and Alberta (PR #6); Washington and Idaho added later in Nov 2026 (decision D31). Full details: [PROVINCIAL_DATA.md](PROVINCIAL_DATA.md). Pick the place from the **Jurisdiction** menu.

**Washington and Idaho:**
- **Trade by industry:** exports to or imports from Canada by Census NAICS industry group, 12/24/36 months: 12-month total (matches the dashboard exactly for all industries), latest month, change from a year earlier, Canada's share; a trend chart, the largest industries, a table and CSV download.
- **At the border:** crossings into the state at each port (personal vehicles and trucks vs. 2024), Canadians driving home through the B.C. crossings facing the state, and travellers in WA- or ID-plated vehicles entering B.C.
- **Energy links:** Canadian natural gas entering at Sumas or Eastport (volume, price, share of all Canadian pipeline gas), Canada's share of the foreign crude run by Washington refineries, electricity trade with Canada, and gas prices for utilities and homes.
- **Border communities:** jobs and wages in retail, accommodation and food services in the six border counties, vs. one and two years earlier.
- **Canadian investment:** property, plant and equipment, jobs and manufacturing jobs of Canadian-owned companies.
- **Sources:** U.S. Census Bureau, Bureau of Transportation Statistics, Statistics Canada tables 24-10-0053 and 24-10-0057, EIA, Canada Energy Regulator, BLS, BEA; refreshed daily by `refresh.yml` with 16 automatic checks.
- **On the dashboard:** select Washington or Idaho and the side panel shows three "Across the border" numbers.

**Canada's counter-tariffs** (the third switch, `/data?view=counter-tariffs`):
- **Every PNWER member:** the estimated Canadian surtax a year at today's rates, the listed goods it applies to, and their share of the trade.
- **One place:** the most affected products, where it's paid (province of clearance for a state; state of origin for a province), and the split by list.
- **Canada's lists:** each surtax order with its dates, rates, number of tariff items, Canada-wide imports, whether it's in the estimate, and a link to the order. Measures say "not yet verified by the team" until someone checks them.
- **Source:** Canada Gazette surtax orders and Statistics Canada CIMT imports by tariff item, refreshed daily by `pipeline/counter_tariffs.py` with 4 checks (decision D36).

**Cross-border corridors** (the second switch at the top, `/data?view=corridors`):
- **Unusual moves:** up to 5 product flows that changed far more than usual this month (3 months vs. a year earlier). Under each, a line names the products behind it and says whether the province's trade in them with all countries moved too: if not, the trade most likely switched routes or partners (another port, state or country) rather than being lost or gained. Each month's flags also become a `trade-alert` issue on GitHub (see section 6).
- **All PNWER corridors:** two-way trade between every province or territory and every state over the last 12 months, the change from two years earlier, and an integration score. Click one to explore it.
- **One corridor:** trade each way (and vs. two years earlier), a chart since 1990 with NAFTA, USMCA and tariff-era bands, the integration score by year, trade by HS product section, and a CSV download (original C$ and US$).
- **Did a tariff change trade?** For each targeted tariff action, how the products it hit changed compared with the corridor's other trade. It's an *indicative effect*, not proof; rows marked "read with care" were already drifting before the action (decision D34).
- **Where the province's exports go:** PNWER states, the rest of the U.S., the rest of the world, and the shares since 1997.
- **Corridor fact sheet:** the "Open 2-page corridor fact sheet" link (corridors with at least US$250M of trade a year) opens `/corridor/<province>/<state>`, ready to save as PDF (decision D33).
- **Source:** Statistics Canada table 12-10-0099 (built on the team's cleaning notebook), refreshed daily with 5 checks (decisions D32–D35).

**B.C. and Alberta:**
- **What it shows:** British Columbia's and Alberta's monthly exports to the U.S. and the world over 36 months, for all goods and 12 Statistics Canada product groups (energy, forestry, vehicles…). Pick a province, product group and time range.
- **Numbers:** 12-month total, latest month, change from a year earlier and U.S. share; a trend chart; a ranking of product groups; a table of every month; CSV downloads.
- **Same as the dashboard:** amounts are in **US$** at the dashboard's exchange rates, and the page stops at the dashboard's latest month. For all goods, the 12-month total shows the matching dashboard figure next to it; they agree within 0.1%.
- **Different from the dashboard:** the **product groups** are Statistics Canada's, not our sectors, so "Energy products" here won't equal "Energy" on a fact sheet.
- **Source:** Statistics Canada table 12-10-0175-01, refreshed daily by its own workflow (`provincial-data.yml`) with 9 automatic checks.

---

## 5. How the site stays up to date

**Every day at 7:23 a.m. Pacific**, a GitHub Actions job (`.github/workflows/refresh.yml`) does the following:
1. **Refreshes the news feed** (`news.json`).
2. **Checks the Federal Register** for new U.S. presidential tariff actions on Canada. For each new one, it **opens a GitHub issue** labelled `tariff-watch` so a teammate can review it.
3. **Checks whether a new month of trade data is out.** If it is, it rebuilds all the data: trade, jobs, GDP, duties and the scenario (`real.json`). The build runs its checks first and won't publish if any fail. If Statistics Canada or Census is down that day, it keeps the current data, shows a warning on the run, and tries again tomorrow.
4. **Refreshes the `/data` datasets** (Washington/Idaho indicators, the cross-border corridors and the counter-tariff estimate). When a new month shows unusual corridor moves, it **opens a GitHub issue** labelled `trade-alert`.
5. **Makes sure the website still builds.**
6. **Commits any changes.** Vercel then redeploys the live site automatically, within a couple of minutes.

**Running it by hand:** GitHub → **Actions** → *Refresh data and news* → **Run workflow**. Tick *Rebuild trade data* to force a full rebuild; it takes 30–60 minutes.

**Preview links:** every pull request gets its own preview link from Vercel, posted as a comment on the PR. Anyone can open it.

**What the build checks before publishing:**
- Product rows add up to the official totals.
- Washington's 2025 trade with Canada is within 3% of the Embassy of Canada fact sheet. We get $7.12B / $15.8B; the Embassy has $7.0B / $16.1B.
- B.C. → Washington exports match Statistics Canada's published table.
- Sectors add up to totals.
- Jobs, GDP shares, duty rates and shares are in range.
- Sanity checks hold, e.g. WA aerospace jobs and WA GDP are the right order of magnitude.

---

## 6. Common tasks

### View the site on your laptop
```bash
git clone https://github.com/vatsalp2008/PNWER_Trade-Tariffs.git
cd PNWER_Trade-Tariffs/prototype
npm install
npm run dev        # open http://localhost:5173
```
You need Node.js 20.19+ or 22.12+ (22 LTS recommended). Full setup is in the [README](../README.md).

### Make any change
1. Create a branch: `git checkout -b your-name/what-you-are-changing`.
2. Edit, then run `npm run test:data`, `npm run lint` and `npm run build` inside `prototype/` (and `python -m unittest discover -s pipeline/tests` if you changed the pipeline). They must pass.
3. Push and open a pull request. GitHub runs **Check pipeline and site** (all tests, lint and the build) on it; it must be green. Check the Vercel preview link on the PR.
4. Merge when someone has reviewed it. If something goes wrong after merging, see *If something breaks* below.

**Never commit API keys or anyone's personal details. The repo is public.**

### If something breaks (rolling back)

**First, what can't break the live site:** if the daily job fails (a source is down, a check fails, the tests or the build fail), it doesn't commit anything, so the live site keeps the last good version. If a Vercel build fails, Vercel never puts it live. Either way you just get a red X (and an email to the repo owner).

**The daily job failed (red X on *Refresh data and news*):**
1. Open the run (GitHub → **Actions**) and read the failed step. A source being down shows as a warning, not a failure, and fixes itself the next day.
2. A failed **check** means the new data looked wrong: read the message, compare with the source, and fix the pipeline or wait for the source to correct itself.
3. To stop it running while you fix things: **Actions** → *Refresh data and news* → **⋯** → **Disable workflow**. Turn it back on (**Enable workflow**) when you're done.

**The live site is broken or shows wrong numbers after a deploy:**
1. **Fastest, seconds:** Vercel → the project → **Deployments** → the last good **Production** deployment → **⋯** → **Instant Rollback**. On the free plan you can only go back to the deployment just before the current one; for anything older, use `git revert` below.
2. **Don't forget:** after a rollback, Vercel **stops putting new pushes live** until you promote a deployment again. When the fix is pushed and its deployment looks right, **Promote** it; that turns automatic deploys back on.
3. Then undo the cause with `git revert` (next), so the bad change isn't deployed again.

**Undo a bad change (code or data), however old:**
```bash
git pull
git log --oneline                # find the commit that caused it
git revert <commit>              # makes a new commit that undoes it
git push                         # Vercel redeploys in a couple of minutes
```
- Every day's data is a *Refresh data and news* commit, so reverting one restores the previous day's data. If the source still has the bad figures, the next daily run will bring them back; disable the workflow first (above) until the source is fixed.
- To see the site at an older commit before reverting: open that commit on GitHub; Vercel's **Deployments** list also has a preview link for every past deployment.
- **Never** `git push --force` to `main`, and never rewrite history: other people and the daily job build on it.

**Before merging any change:** the pull request's **Check pipeline and site** must be green (all tests, lint, build), and the Vercel preview link should look right. For layout changes, also run the 2-page checks below.

### Add a media article ("Team pick")
Edit `prototype/src/data/news-curated.json` and add an entry to `items`:
```json
{
  "title": "Headline exactly as published",
  "url": "https://publisher.com/the-article",
  "date": "2026-10-09",
  "source": "Reuters",
  "jurisdictions": ["WA", "BC"],
  "sectors": ["forest"]
}
```
- `jurisdictions` and `sectors` are optional. They're guessed from the title if left out.
- Use the publisher's own link, never a Google News link.
- It appears after the next daily refresh, or immediately if you run the workflow by hand.

### Review a `tariff-watch` issue
1. Open the issue and read the linked Federal Register document.
2. If it changes tariffs on Canadian goods, add an event to `prototype/src/data/tariff-events.json` (next task).
3. Close the issue, saying what you did. Close it without changes if it doesn't affect the timeline.

### Update Canada's counter-tariff lists
1. When Canada changes a surtax order (Canada Gazette, Part II, or a CBSA customs notice), edit `prototype/src/data/canada-countermeasures.json`: the tariff items (`"7208.10.00"` style) under each rate, the start date, or an `end` date if it's repealed.
2. After checking a measure against its order, set `"verified": true`.
3. The daily job recomputes the estimate the next morning, or run `python pipeline/counter_tariffs.py` yourself (about 15 seconds, no key).

### Review a `trade-alert` issue
1. Read the flagged moves and the line under each: which products, and whether the province's total for them moved too. "Switching routes or partners" usually means a port, terminal or buyer changed, not that trade was lost (the first alert, Saskatchewan potash through Portland, was one). Open the corridor on `/data?view=corridors`.
2. Look for a reason: a tariff action on the timeline, news, a plant closure, a terminal outage, a one-off shipment (aircraft, ships).
3. If it's a new tariff action, add it to the timeline (next task). Close the issue with a one-line note on what explains the move.

### Add or verify a tariff event
Each event in `prototype/src/data/tariff-events.json` looks like this:
```json
{
  "id": "us-338",
  "date": "2026-08-22",
  "imposedBy": "US",
  "kind": "tariff",
  "measure": "Section 338 tariffs on Canadian alcohol, dairy & motor vehicles",
  "rate": "50%",
  "rateNum": 0.5,
  "usmcaExempt": "no",
  "businesses": ["beverages", "dairy", "autos"],
  "verified": false,
  "sourceUrl": "https://www.federalregister.gov/documents/…"
}
```

| Field | What to put |
|---|---|
| `id` | A short unique name |
| `date` | The date it takes effect |
| `end` | Optional: the date it stopped |
| `imposedBy` | `US` or `CA` |
| `kind` | `tariff`, `counter-tariff`, `relief` or `policy` |
| `rate` | Text as you'd say it |
| `rateNum` | The rate as a fraction |
| `usmcaExempt` | `yes`, `no`, `partial` or `n/a` |
| `businesses` | Business ids from `sectors.json`, or `"all"` |

**To verify an event:** open its `sourceUrl`, check the date, rate and products against the official text, then set `"verified": true`. **Never add an event without an official source.**

### Add a PNWER statement
Copy it from https://www.pnwer.org/trade-and-tariffs.html into `prototype/src/data/pnwer-engagement.json`, using the same fields as a team pick.

### Change or remove the team credit
All the credit text is in `prototype/src/config.ts`: the team name (`SITE_CREDIT_TEAM`), the university name and link (`SITE_CREDIT_SCHOOL`), the student names (`TEAM_MEMBERS`) and the line on page 2 of every fact sheet (`SHEET_CREDIT`). Set `SITE_CREDIT_SHOW_HEADER` to `false` to hide the header line, set `SHEET_CREDIT` to `''` to hide the fact-sheet line, or empty the `TEAM_MEMBERS` list to drop the names. Run the fit check after changing `SHEET_CREDIT`.

### Change the business list
1. Edit `prototype/src/data/sectors.json`. Each business has:
   - an `id` and `name`;
   - `hs` (product code prefixes; the longest match wins);
   - `naics` (industry codes for jobs, separate lists for `US` and `CA`).
   Each sector also has `bea` (BEA GDP line codes).
2. Rerun the pipeline (next task) so the data matches.
3. Run the fit check, since new names can make a fact sheet spill onto a third page.

### Run the data pipeline yourself
```bash
pip install -r pipeline/requirements.txt
python pipeline/fetch_news.py
python pipeline/watch_federal_register.py   # prints new tariff actions; opens no issues locally
python pipeline/build.py                    # needs CENSUS_API_KEY in prototype/.env.local
```
- The first `build.py` run downloads about 400 MB and can take 30–60 minutes. Later runs use a cache.
- More detail is in [pipeline/README.md](../pipeline/README.md).

### Check every fact sheet still fits on 2 pages
```bash
cd prototype
npm run build && npm run preview          # in one terminal
scripts/check-factsheets.sh "WA OR ID MT AK BC AB SK YT NT" "all ag energy mfg forest metals chem other"
```
Any line starting with `FAIL` names the sheet and how many pixels it spills over. For the corridor sheets:
```bash
BASE=http://localhost:4173 scripts/check-corridor-sheets.sh
```

---

## 7. Where things live

```
.github/workflows/refresh.yml   daily refresh job
.github/workflows/check.yml     tests, lint and build on every pull request
docs/
  WEBSITE_GUIDE.md              this guide
  DECISIONS.md                  every decision, tradeoff and limitation
pipeline/                       Python scripts that fetch and check the data
  build.py                      builds real.json (trade, economy, duties, scenario) + checks
  fetch_census.py, fetch_cimt.py, fetch_boc.py, fetch_economy.py, fetch_tariffs.py
  sections.py                   jobs, GDP, affordability and scenario calculations
  fetch_news.py                 builds news.json
  watch_federal_register.py     opens tariff-watch issues
  regional_indicators.py        Washington & Idaho data for /data
  corridors.py                  province <-> state corridors, tariff effects, trade-alert issues
  counter_tariffs.py            Canada's counter-tariff costs by state and province
  provincial_trade.py           B.C. & Alberta exports for /data
  names.py                      readable product names
prototype/                      the website (Vite + React + TypeScript)
  src/pages/                    Dashboard.tsx, FactSheet.tsx, News.tsx
  src/components/               map, charts, tables, tiles, news list, watermark, PNG export
  src/data/
    sectors.json                sectors → businesses → product & industry codes (shared)
    tariff-events.json          curated tariff timeline (edit by hand)
    canada-countermeasures.json Canada's surtax lists by tariff item (edit by hand)
    counter-tariffs.json        counter-tariff estimate (written by the pipeline; don't edit)
    news-curated.json           team picks (edit by hand)
    pnwer-engagement.json       PNWER statements (edit by hand)
    real.json                   real data (written by the pipeline; don't edit)
    news.json                   updates feed (written by the pipeline; don't edit)
    mock.json                   sample data, only used if a real section is missing
    types.ts                    the exact shape of the data
    index.ts                    the one place the pages read data from
  src/index.css                 all styling (minimal, PNWER blue palette)
  scripts/check-factsheets.sh   2-page fit check
  scripts/check-corridor-sheets.sh   2-page fit check for corridor sheets
```

---

## 8. FAQ

**Why does a job count say "minimum"?**
Some detailed industries are confidential, so the total is a lower bound.

**Why do some figures say "Not available"?**
The source doesn't publish them, usually to protect one company's confidential numbers or because it doesn't break the figure down that far. Statistics Canada also reports some figures for the three territories together. We show "Not available" with the reason rather than guessing, and never show a missing figure as 0.

**Why don't our Washington numbers exactly match the Embassy of Canada fact sheet?**
They're within 2%. The Embassy used Census's February release; Census revises the previous year each June, and we use the latest release.

**Why is Canadian GDP by industry from 2023 when U.S. GDP is 2025?**
Statistics Canada publishes current-dollar GDP by detailed industry about three years late. The sheet always shows the year.

**Why do provinces show "foreign-owned" jobs instead of U.S.-owned?**
Statistics Canada doesn't publish a U.S.-only figure by province.

**Can I compare a state's job count with a province's?**
Not directly. U.S. figures count private payroll jobs; Canadian figures count all jobs, including self-employed.

**Is there any sample or fake data left?**
Only the "What businesses are saying" quotes. Everything else is official data. If a real section ever fails to load, the site falls back to sample data and clearly tags it "Sample".

**Where did the old "jobs supported by exports" number go?**
We removed it. Every way to estimate it relied on paid models or assumptions we couldn't defend. See `DECISIONS.md` D19.

**Who decides what goes on the tariff timeline?**
The team, through pull requests. The automatic watcher only *flags* new actions as issues.

---

## 9. Glossary

| Term | Meaning |
|---|---|
| **USMCA / CUSMA** | The U.S.–Mexico–Canada Agreement (called CUSMA in Canada), in force since July 1, 2020. It lets most goods that meet its rules cross duty-free. In July 2026 the U.S. declined to extend it, so it's now reviewed every year. |
| **Tariff / duty** | A tax on goods when they cross the border. |
| **Counter-tariff** | A tariff one country imposes in response to another's. Canada's are surtaxes on listed U.S. goods, paid by Canadian importers. |
| **Section 232 / 301 / 338 / 122** | U.S. laws used to impose tariffs: 232 (national security, e.g. steel, aluminum, lumber), 301 (unfair trade practices), 338 (discrimination against U.S. commerce), 122 (temporary balance-of-payments surcharge). |
| **IEEPA tariffs** | The 2025 "border" tariffs on Canadian goods under an emergency-powers law. The Supreme Court struck them down in February 2026. |
| **AD/CVD** | Anti-dumping and countervailing duties: special duties on specific products such as softwood lumber, collected separately from regular tariffs. |
| **MFN rate** | The standard ("most-favoured-nation") tariff a country charges trading partners without a trade deal. |
| **HS code** | The international product classification. 2 digits = chapter (e.g. 44 = wood); 4 digits = product group (e.g. 4407 = sawn lumber). |
| **NAICS** | The North American industry classification used for jobs and GDP (e.g. 3364 = aerospace manufacturing). |
| **Total trade** | Exports plus imports (called "two-way trade" before Nov 2026). |
| **Last 12 months** | The latest 12 months both countries have published (currently Sep 2025–Aug 2026). |
| **State of origin of movement** | How the U.S. assigns exports to states: where goods begin their journey to the border. |
| **Province of clearance** | How Canada assigns imports to provinces: where goods clear customs. |
| **Tariff-free share** | The part of trade that paid no U.S. tariff. |
| **Risk level** | Our rating of how hard a place's trade would be hit by extra U.S. tariffs if USMCA ended: Low (< 1% of the trade), Moderate (1–2.5%), High (≥ 2.5%). Called "Exposure" before Nov 2026. |
| **Today's tariffs vs. If USMCA ends** | *Today's tariffs* is what is actually paid now, with USMCA in place. *If USMCA ends* is our estimate if goods lost USMCA's tariff-free access; a scenario, not a forecast. |
| **US$** | Every dollar amount on the site. Canadian figures are converted at Bank of Canada rates. |
| **Corridor** | The trade between one province or territory and one state, both ways (e.g. B.C. ↔ Washington). |
| **Integration score** | How much of a corridor's trade is the same kinds of products going both ways: 0 = one way only, 1 = perfectly two-way. |
| **Indicative effect** | How much the products a tariff hit changed compared with the corridor's other trade, after vs. before. A pointer, not proof. |
| **Unusual move** | A product flow that changed far more than it usually does (beyond 2.5 standard deviations of its own history). |

---

*Questions about how a number is calculated: see [`DECISIONS.md`](DECISIONS.md). Something wrong or confusing in this guide: open an issue or a pull request.*
