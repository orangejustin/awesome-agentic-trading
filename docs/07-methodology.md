# Methodology

How the catalog was built, what each label means, what is checked by a program and what by a person, and where the limits are. The first snapshot is **2026-10-21 (US Pacific time)**; entries checked later carry their own `checked` date.

## Scope and limits

- **Where the candidates come from.** Two sources. (1) The first catalog, built for the *Agentic Trading Atlas* (merged into this repository), started from four public lists: [LLMQuant/awesome-trading-agents](https://github.com/LLMQuant/awesome-trading-agents), [Tom-roujiang/Awesome-LLM-Quantitative-Trading-Papers](https://github.com/Tom-roujiang/Awesome-LLM-Quantitative-Trading-Papers), [bettyguo/trading-agents](https://github.com/bettyguo/trading-agents) and [WallStreetPete/awesome-open-source-trading](https://github.com/WallStreetPete/awesome-open-source-trading), compared in [the list audit](03-lists-compared.md). Every entry checked on 2026-10-21 is linked by at least one of the four lists or is the paper of a catalogued repository; `tools/list_audit.py --catalog` checks the multi-list floor described below. (2) Since then, maintainers' source packs and contributions: entries added this way carry their own `checked` date (2026-10-26 onward) and are verified the same way, but are not tied to the four lists.
- **Curated, not exhaustive.** The four lists alone link 584 repositories and 151 arXiv papers. A field this size has more than a page of notable work, and a project missing here is not a verdict on it.
- **What we did not do.** We did not rerun any system, and we did not contact the authors. The [claim audit](05-claim-audit.md) is a reading of papers and code at named versions.
- **Authorship.** The text was drafted with an AI assistant and then checked against the sources, by script wherever a script could do it and by reading otherwise. The method cards are machine-extracted and labelled as such.

## Inclusion rule

1. **Papers.** Every arXiv paper that two or more of the four lists link is included (13 papers; the TradingAgents paper is in all four). Others are included because a catalogued repository names them as its paper, or by the judgment in point 3.
2. **Repositories.** Every repository that two or more of the four lists link is included unless it is general quant tooling or a general list, which are named with a reason in [`catalog/excluded.toml`](../catalog/excluded.toml).
3. **Above the floor, judgment.** Further entries were chosen to give each layer of the [stack](../layers/README.md) its best-known examples, with a bias toward evaluation and harness work, because trust is the point of this list. We did not score candidates with a formula, and a different curator would choose differently. The rules above, and the admission rules in [CONTRIBUTING](../CONTRIBUTING.md#repositories), are the part you can audit.
4. **General-purpose tools** (evals, tracing, agent harnesses, data validation) are included only for a job a trading-agent builder needs, and are marked 🧰.
5. **Five deep dives.** [TradingAgents](teardowns/tradingagents.md), [FinRobot](teardowns/finrobot.md), [FinMem](teardowns/finmem.md) and [ContestTrade](teardowns/contesttrade.md) were chosen because they are widely cited and represent different decision designs (role-based firm, document-generation platform, layered-memory agent, tournament); [FinRL-X](teardowns/finrl-x.md) was added as the infrastructure counterpart, the one that owns the weights-to-orders back half the others lack.

## What a catalog entry records

| Field | Where it comes from |
|---|---|
| Paper title, first author, v1 and latest dates | arXiv API, re-checked weekly by `tools/verify.py papers` |
| Repository stars | The GitHub page, read by hand on the date in `stars_asof` |
| Checked commit (`last_sha`), its date and `checked` | A blob-less clone of the default branch on the check date; the full 40-character hash is recorded and every other repository fact is about that commit |
| License and license status | The root license file read as text (`license_file`), classified `open`, `mixed`, `restricted`, `declared` (stated in a README, badge or manifest with no license file) or `none`; anything other than `open` links to its source lines |
| Order authority (`orders`) | The README **and the code** at the checked commit, searched for broker and exchange order calls: `live`, `paper` or `none`, with links to the lines for `live` and `paper`. A read-only or DEMO mode is not paper trading |
| Maintenance | Only what upstream declares (`archived`, `deprecated`, `unmaintained`), with a link to the declaration; commit activity is computed separately from `last_commit` and `checked` |
| Layer | Working code for the job, not a README mention ([how we tag layers](01-domain-map.md#how-we-tag-layers)) |
| Evidence rung and repro | [The evidence ladder](02-evidence-ladder.md): the highest rung a third party can inspect for the headline claim |
| Read depth | What we actually read: `teardown` (paper in full plus code at a named commit), `readme` (README, license file and commit log, plus a code search for order paths), `card` (a [method card](#method-cards)); for papers `full`, `partial`, `abstract` or `card` |

Stars and activity are context, not evidence. They are dated because they go stale in weeks; the activity mark is computed from the last commit as of the check date, so an old check shows as old rather than as current.

The 2026-10-26 re-check of every repository found labels the first pass had wrong, which is why the code is now searched as well as the README: a Kalshi CLI with real buy, sell and cancel commands was unmarked; a Polymarket server's read-only DEMO mode had been described as paper trading; FinRL, FinRL-Meta and a research lab with a switched-off Robinhood path can send real orders; DeepFund states that it does not trade; one repository recorded as MIT has no license file; and QuantConnect's MCP repository had been reduced to a README for a hosted service.

## How a teardown was done

1. Read the paper in full, noting the version (arXiv v-number and date).
2. Clone the repository at a named commit; read the code that implements each claimed component; search the tree for the code that would produce each table (backtest, metrics, data loading).
3. For every number in the headline table, ask whether the repository can regenerate it, and write down what is missing.
4. Compare the paper's tables with each other and with its prose, and list internal inconsistencies with the table and section they sit in.
5. Record what to take from the design and how to test it fairly under the [same-budget protocol](04-fair-evaluation.md).

Each teardown carries a "what we checked" table so that a reader can see which statements are quotations, which are readings of code and which are inferences.

## What is checked by program

| Check | Command | Runs |
|---|---|---|
| Schema and cross-references in the catalog, including that every evidence link is pinned to the checked commit, that each component cites its core facts, and that "installed" or "run" carries a dated record | `python tools/build.py check` | every push |
| Generated pages, both READMEs and the figures are current | `python tools/build.py tables --check`, `python tools/make_assets.py --check` | every push |
| Statistics code against simulation; the source checker's decisions against recorded observations | `python -m unittest discover -s tests -t .` | every push |
| arXiv titles and dates; repositories reachable, HEAD moved, license file changed, archived upstream; articles, milestones and every evidence link alive: project sources, component-matrix sources, documented integrations and recipe links | `python tools/verify.py all --report DIR` | weekly, with the report in the job summary and as an artifact |
| What changed in each repository whose HEAD moved: license file, README, every cited line | `python tools/repin.py diff` | by hand, before a refresh |
| Catalog against the inclusion rule | `python tools/list_audit.py --src DIR --catalog` | by hand (needs the four clones) |
| Method cards' quotes against the paper text | `python -m tools.extract verify` | by hand |

A green weekly run means nothing changed in a way a program can see. It does not mean that every source still says what the catalog says, and it never means that two listed projects work together: the [component matrix](components.md) says, per component, whether anything was installed or run.

Numbers in the prose that come from the catalog (counts by rung, by layer) are generated into the documents between `<!-- gen:... -->` markers (including the directory sections of both READMEs) and fail the check when stale. Numbers that come from papers are quoted with the table or section they come from.

## Method cards

[Method cards](cards/index.md) are the machine-assisted way to deepen coverage beyond the abstract. For a paper we have only read in abstract, [`tools/extract`](../tools/extract/) fetches the full text from arXiv and asks a language model (`claude-opus-5-5`, effort medium) to fill twelve fixed fields: task, architecture, data, window, models, baselines, headline result, costs, uncertainty, leakage controls, limitations and release.

Three design choices decide what a card is worth:

- **Quote-anchored.** Every field must carry a passage copied from the paper. A program then checks that the passage occurs in the fetched text, after normalising whitespace, quotation marks and hyphenation (a looser match that ignores punctuation is recorded as such). A field whose quote is not found is withheld from the card, however plausible its gloss.
- **Absence is not a finding.** "Not found" means the model did not find the item in the text it was given. The paper may state it in a figure or appendix that the text conversion dropped. A card never supports the sentence "the paper does not state X"; only a person reading the paper does.
- **The gloss is the model's.** A verified quote shows that the paper says something; it does not show that the one-line gloss is the right reading of it. Cards are therefore labelled as machine-extracted, and a card is a lead for a teardown, not a substitute for one.

The cards store short quotes, hashes of the source text and the token counts of the run; the source text itself is not stored or redistributed.

The first run (2026-10-23, PT) covered 49 papers in 49 calls: 1.63 million input and 77 thousand output tokens, $8.08. 46 cards passed and their papers moved from `abstract` to `card`; the three that did not are surveys, for which most of the twelve fields (window, baselines, headline result) do not apply.

## Home-page lines

The short lines (what a project does, who it suits, its key limit, in English and Chinese) are in [`catalog/briefs.toml`](../catalog/briefs.toml). They were drafted by [`tools/extract/briefs.py`](../tools/extract/briefs.py), one Claude API call per project that sees only the catalog entry and is told to add no facts, and then reviewed by hand; twelve of the limit lines were rewritten. The maintenance label is computed from the last commit date. The README shows up to five picks per topic with the first line only, finance-specific projects before general-purpose tools; the layer pages show every entry with its limit, the commit checked and the evidence for each mark. Topics with one or two entries share a README heading (`layer.group` in [`catalog/layers.toml`](../catalog/layers.toml)).

## Statistics

The numbers in [reading a backtest](06-reading-a-backtest.md) come from [`tools/evalkit`](../tools/evalkit/). The closed forms assume independent, roughly normal returns and are lower bounds on the data you need; the tests check them against simulation (standard-error formulas, the Sharpe-difference variance, the bootstrap) rather than against the formulas' own output.

## Dates and corrections

Everything is dated in US Pacific time. A repository snapshot names a commit; a paper names its version. If a later version or commit changes a finding in the [claim audit](05-claim-audit.md), the audit should change with a new date, not a silent edit. To report an error, open an issue with the page, the line and a source.
