# Contributing

Thank you for helping. Three things help most: a project, paper or post that belongs here; a correction; and the removal of something stale.

**The shortest path:** [open an issue](https://github.com/orangejustin/awesome-agentic-trading/issues/new/choose) with a link and one sentence on what it is for. Maintainers do the rest: verify, grade, translate and place it.

## Contents

- [What belongs here](#what-belongs-here)
- [Repositories](#repositories)
- [Official hosted MCPs](#official-hosted-mcps)
- [Papers](#papers)
- [Articles and posts](#articles-and-posts)
- [Components and recipes](#components-and-recipes)
- [Corrections and removals](#corrections-and-removals)
- [Opening a pull request](#opening-a-pull-request)
- [Maintenance](#maintenance)
- [Never commit](#never-commit)

## What belongs here

In scope: public repositories and published work where an LLM or agent researches, decides or trades, and the data, execution and harness infrastructure such systems are built on. Every entry has one primary layer:

| Layer | Belongs here when its main job is… |
|---|---|
| [1. Data](layers/data.md) | getting market, filing, news, social, options flow, macro or crypto data to an agent, or turning text into signals |
| [2. Agent](layers/agent.md) | how a decision is made: models, memory, multi-agent designs, learned policies |
| [3. Execution](layers/execution.md) | turning a decision into orders: broker and venue tools, engines, weight-to-order pipelines |
| [4. Harness](layers/harness.md) | running, testing and trusting agents: backtests, simulators, benchmarks, bias control, loops, evals, traces, durable state |
| [5. Application](layers/application.md) | an end-to-end job for a user: research desks, funds, alpha factories, prediction-market bots |

Out of scope: general quant libraries with no agent interface (send them to [awesome-quant](https://github.com/wilsonfreitas/awesome-quant)), closed products without an open repository (except official hosted MCPs from brokers, exchanges and data providers, below), signal or course selling, affiliate links. General-purpose agent tooling (evals, tracing, harnesses) is in only when it does a harness job a trading-agent builder needs; it is marked 🧰.

Stars, return claims and follower counts are never a reason to include something.

## Repositories

**Admission.** All of these, checked on a named date:

1. Public repository with **released code** (not only a README or a paper link). Announced-but-empty repositories go on the layer page's watchlist instead.
2. A README that says how to set it up.
3. A **license, read as text** from the root license file, not inferred from a badge. A repository without one is allowed but is marked ❓ (license unclear), and the home page counts it separately from open-source entries.
4. A **distinct use**: not a near-duplicate of an entry already listed. Forks are listed only when the original is abandoned; otherwise the fork is named in the original's limit line.
5. One **concrete limit**: setup needs, data or API keys, simulation-only behaviour, order authority, an unusual license, unverified claims.
6. **Used by someone else.** At least one sign of use by someone other than its authors, linked in the issue or pull request: a project that depends on it, an independent write-up or integration, a citation, or issues and pull requests from outside. A self-submission, an entry in a directory or another list, and stars do not count. For a provider's own tool, use of the service or API behind it counts, but the evidence still has to come from outside: the provider's own user numbers, testimonials and paid or affiliate posts do not count. Code released with a paper and evidence repositories (replications, negative results) are exempt. There is no minimum age.

A candidate that passes 1 to 5 but not 6 is not declined: it waits, and we read it again when someone links a sign of outside use. The same goes for a hosted service that lacks only this.

Disclose any affiliation with a project you suggest.

**Declined candidates** are recorded too, in [`catalog/excluded.toml`](catalog/excluded.toml), with the commit read and the reason: a repository tied to its own token, referral or partner links in the default path, a job already covered by a listed entry, snippets with no runnable code, or a new candidate with no commits for over a year. That keeps a popular repository from being re-proposed without new facts.

**Entry template.** Add a block to [`catalog/projects.toml`](catalog/projects.toml) and three short lines in both languages to [`catalog/briefs.toml`](catalog/briefs.toml). Layers and categories are listed in [`catalog/layers.toml`](catalog/layers.toml). Read the repository at one commit and record that commit: every fact in the entry is about it.

```toml
[[project]]
id = "short-id"
name = "Display name"
repo = "owner/name"
kind = "framework"            # framework | platform | library | model | tool | benchmark | simulator | backtester | data | execution | experiment
layer = "harness"             # data | agent | execution | harness | application
category = "harness-bench"    # one of that layer's categories
also = ["execution"]          # optional: other layers it ships working code for
orders = "paper"              # required: live | paper | none (see below)
general = true                # optional: general-purpose tool used for this job
maintenance = "unmaintained"  # optional, only when upstream says so: archived | deprecated | unmaintained
license = "MIT"               # the license name, from the license file's text
license_status = "open"       # open | mixed | restricted | declared | none (see below)
license_file = "LICENSE"      # root path of the file you read; "" if there is none
last_commit = "2026-10-26"    # committer date of that commit (US Pacific)
last_sha = "0123456789abcdef0123456789abcdef01234567"   # the full 40-character commit you read
checked = "2026-10-26"        # the day you read it
evidence = "n/a"              # see docs/02-evidence-ladder.md; leave "L0" if unsure
repro = "unverified"
read = "readme"
summary = "One or two sentences the README supports."
caveat = "The limit that would change a reader's decision."
sources = [                   # links to the lines that support orders, license and maintenance claims, at last_sha
  { what = "orders", url = "https://github.com/owner/name/blob/0123456789abcdef0123456789abcdef01234567/README.md?plain=1#L40-L52" },
]
```

- **`orders`** describes what the code can do, not what the README recommends. `live`: it can send orders to a real venue, even if that path is off or paper by default. `paper`: forward-running simulated orders on live data, with no path to a real venue. `none`: no order path, or only historical backtests and simulated markets. A read-only or DEMO mode is not paper trading. `live` and `paper` need an `orders` source; search the code as well as the README (`git grep -n "submit_order\|place_order\|create_order"`), because a README can understate it. In a new `live` entry, the caveat also says who approves or signs an order, any fee the code itself adds to a trade (a builder or interface fee, for example) and, when orders pass through a hosted service, who operates it.
- **`license_status`**: `open` (an open-source license file at the root), `mixed` (open core with parts under a non-open license), `restricted` (noncommercial, conflicting or otherwise non-open terms), `declared` (an open license is stated in a README, badge or manifest but there is no license file; add a `license` source), `none`.
- **Sources** are permalinks to a commit, never to a branch: on GitHub open the file, press `y` to switch to the commit URL, add `?plain=1` for Markdown and select the lines. CI rejects a source that is not pinned to `last_sha`.

```toml
[short-id]
tagline = "What it does, in under 20 words"
audience = "Who it suits"
limit = "Its key limit, in under 20 words"
tagline_zh = "…"
audience_zh = "…"
limit_zh = "…"
```

Write in your own words, keep lines short, and add no fact the project does not state. If you cannot write the Chinese lines, leave a note in the pull request and a maintainer will.

## Official hosted MCPs

A broker's, exchange's or data provider's own agent connection (an MCP server it runs) is listed as that service, not as code, so it is not a repository entry, even when the provider also publishes code for running it yourself. It goes in [`catalog/hosted.toml`](catalog/hosted.toml) and shows, marked 🏢, on the page of every layer it serves; the README lists it once, broker services under Execution and data services under Data. Admitted when the provider runs it and documents it on its own pages, it is open to the public, and it passes [rule 6](#repositories): at least one sign of use by someone outside the provider, of the MCP or of the service behind it. Each block says what the agent can read, a one-line brief for the README and one limit, in English and Chinese, each cited to the provider's pages; a number or feature we cannot find there is left out. Third-party wrappers of the same service stay ordinary repository entries.

A service that can place orders, or that prepares orders or transactions for the user to approve or sign, must also name on its own pages the company that operates it and what it charges. The entry then states who approves or signs an order (the user, each time, or the agent within preset limits) and says so when the pages describe no approval step. It also states the operator when the provider's name does not make it clear, any fee the service adds to a trade on top of the broker's or venue's own, and any referral program paid out of trading fees.

## Papers

A paper is in when it is about LLM or agentic trading, or is the paper of a listed repository. Link the arXiv abstract page (or the publisher's page), never a copied PDF. Record what you actually read: `full`, `partial`, `abstract`, or `card` (a machine-extracted [method card](docs/cards/index.md)). Collected is not read, and the label must say which.

```toml
[[paper]]
arxiv = "2412.20138"
title = "Exact title from arXiv"
first_author = "First Author"
n_authors = 7
published = "2024-12-28"      # arXiv v1 date
updated = "2025-06-03"        # latest version date
layer = "agent"
category = "agent-multi"
kind = "system"               # system | model | method | dataset | benchmark | study | survey | platform | library | infrastructure | simulator
read = "abstract"
summary = "One line: what it does and what it reports."
```

Papers marked `essential = true` get a ⭐ on their layer page and in the paper list, and need a `summary_zh`. A new essential paper should say, in the pull request, why it matters: what changed after it.

## Articles and posts

Blog posts, documentation pages, podcasts and X (Twitter) posts are welcome when they carry an idea a builder can use. Add a block to [`catalog/articles.toml`](catalog/articles.toml):

```toml
[[article]]
title = "Title as published"
author = "Person or organisation (@handle for X)"
url = "https://…"             # the canonical public URL
source = "x"                  # x | blog | docs | news | newsletter | podcast | talk | paper | tool-page
date = "2026-10-25"           # publication date; for an undated page use the check date and add date_note
layer = "data"
why = "One sentence: what a builder takes from it, and its main caveat."
checked = "2026-10-26"
```

Not accepted: private workspace links (Slack, Notion, Feishu and the like), posts behind a login wall, posts whose substance is an unverifiable profit claim or a referral link, and copies of paywalled text. A post that only points to a repository is better submitted as the repository.

## Components and recipes

The [component matrix](docs/components.md) is generated from [`catalog/components.toml`](catalog/components.toml). A component must already be a catalogued repository; language, runtime, install, interface, inputs and outputs, keys and cost, and order authority each need a source pinned to that repository's `last_sha` (the check fails without one), and its `orders` must match the catalog. `verification` says how far you went: `docs` (read at the pinned commit), `install` (installed and imported) or `run` (a documented example ran); the last two are refused unless `verify_cmd`, `verify_env`, `verify_date` and `verify_result` are all recorded. Only list an integration that an upstream file documents.

A recipe combines components across layers. Mark it `design` (your proposal, not run end to end), `upstream` (the pairing is documented by its authors; link the lines) or `run` (you ran it end to end). A `run` recipe is refused without a `run` record: `date`, `env`, `commits` (the versions of each component), `cmd`, `result` and `log` (a link to the output). Recipe links are pinned like every other source. Say what a builder still has to add.

## Corrections and removals

Open an issue with the page, the line and a source we can check (a commit, a file, an arXiv version, a table number). Archived projects, repositories with no commits for over a year and broken links are flagged automatically (⚪ dormant) or by the weekly check; propose removal when a project's setup no longer works.

## Opening a pull request

1. Edit the TOML files in [`catalog/`](catalog/). Do not edit the READMEs' directory sections, [`layers/`](layers/) or [`docs/catalog/`](docs/catalog/) by hand; they are generated.
2. Run the checks (Python 3.11+, standard library only):

   ```bash
   python tools/build.py tables    # regenerate README.md, README.zh-CN.md, layers/ and docs/catalog/
   python tools/make_assets.py     # regenerate the figures (counts change)
   python -m unittest discover -s tests -t .
   ```

3. Fill in the pull request template. CI runs the same checks plus a privacy lint.
4. Maintainers add one line per merged pull request to [`catalog/changelog.toml`](catalog/changelog.toml) (what a reader would notice, plus how many repositories, papers and articles it added). It feeds [docs/changelog.md](docs/changelog.md); the home page does not show it.

Commit messages carry no AI attribution trailers (`Co-Authored-By: Claude …`, `Claude-Session: …`). Run `git config core.hooksPath .githooks` once per clone and the `commit-msg` hook removes them. CI rejects any commit that still has one.

## Maintenance

- **Weekly:** the [verify-sources](.github/workflows/verify.yml) workflow runs `python tools/verify.py all --report report` and publishes the report in the job summary and as an artifact: failures (unreachable or newly archived repositories, changed license files, retitled papers, dead links) turn the job red; repositories whose HEAD moved are listed with both commits and a diff link for re-checking.
- **Each scouting round:** look for events that belong on the [timeline](docs/milestones.md) (see the header of [`catalog/milestones.toml`](catalog/milestones.toml) for the bar), and set `reviewed` in that file even when nothing qualified.
- **Each refresh:** a moved HEAD does not mean an entry is stale, and a green link does not mean it was re-read. Run `python tools/repin.py diff`: for every moved repository it reports whether the license file changed, writes the README diff to read, and says whether each cited line still reads the same at the new commit. Read the diffs, fix the summary, limit and any citation that changed, then `python tools/repin.py apply IDS --read YYYY-MM-DD` re-pins the links and sets `checked` to the day you read them. It refuses an entry that still has a changed citation. Never advance `checked` because a job passed. Activity (🟢 🟡 ⚪) is computed from those dates, so it never needs editing by hand, but it is only as fresh as the check date shown next to it.
- **Stars and renames:** `GITHUB_TOKEN=... python tools/stars.py --write` refreshes the star counts and lists any repository that was renamed or transferred. The weekly check also fails on a rename, because the old address keeps redirecting and nothing else would notice.
- **Three languages, one source.** English and Simplified Chinese come from the same catalog entries. The Traditional Chinese pages (`README.zh-TW.md`, `docs/milestones.zh-TW.md`, `docs/changelog.zh-TW.md`, `assets/stack.zh-TW.svg`) are converted from the Simplified ones by `tools/build.py` with OpenCC (`pip install -r tools/requirements.txt`); to change a word a Taiwan reader would not use, add a pair to [`catalog/zh-TW.toml`](catalog/zh-TW.toml). Never edit them by hand.
- **Neutral wording.** State what a source says and what you checked; separate quotation from inference; do not grade people.

## Never commit

API keys, tokens, credentials, personal paths, account identifiers, private chat or workspace links, real brokerage statements, or text copied wholesale from a paper. [`tools/privacy_lint.py`](tools/privacy_lint.py) runs in CI as a backstop.
