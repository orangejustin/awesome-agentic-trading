<h1 align="center">Awesome Agentic Trading</h1>

<h3 align="center">Check a trading agent before you trust it.</h3>

<p align="center">
  <b>Repositories, papers and posts on LLM agents that research markets, decide and place trades.</b><br>
  Each repository is read at a pinned commit and marked with its license, whether it can send real orders, and its main limit.<br>
  Entries sit in five layers, from data to application. It is a map, not a ranking of what makes money.
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/ci.yml"><img src="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml"><img src="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml/badge.svg" alt="Source check"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/commits/main"><img src="https://img.shields.io/github/last-commit/orangejustin/awesome-agentic-trading?label=updated&color=dfe6da&labelColor=5e5c56" alt="Last updated"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-dfe6da?labelColor=5e5c56" alt="MIT license"></a>
</p>

<p align="center"><sub><!-- gen:headline -->96 repositories (82 open source · 7 mixed or restricted license · 7 license unclear) · 79 papers · 49 articles and posts · 5 deep dives<!-- /gen:headline --> · <a href="#how-this-list-is-curated">how entries are checked</a></sub></p>

<p align="center">
  <b><a href="#start-here">Start here</a></b> &nbsp;·&nbsp;
  <b><a href="#the-stack">The stack</a></b> &nbsp;·&nbsp;
  <b><a href="#directory">Directory</a></b> &nbsp;·&nbsp;
  <b><a href="#lab">Lab</a></b> &nbsp;·&nbsp;
  <b><a href="CONTRIBUTING.md">Contribute</a></b>
  <br>
  <b>English</b> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a>
</p>

<table>
  <tr>
    <td width="33%" valign="top"><b>🔎 Find a tool</b><br>Pick by the job you have in <a href="#start-here">Start here</a>, browse every repository and its limit in the <a href="#directory">directory</a>, or pick parts that fit together in the <a href="docs/components.md">component matrix</a>.</td>
    <td width="33%" valign="top"><b>🧭 Understand the field</b><br><a href="#the-stack">The stack</a> explains what each of the five layers does, and the <a href="#timeline">timeline</a> shows how the field got here. <a href="docs/00-first-principles.md">First principles</a> and the <a href="#guides-and-deep-dives">deep dives</a> go further.</td>
    <td width="33%" valign="top"><b>🧪 Check a claim</b><br>Read <a href="#what-the-evidence-shows">four findings</a> with sources, test a number with <a href="docs/06-reading-a-backtest.md">reading a backtest</a> and the <a href="#lab">evaluation kit</a>, or check where papers and code disagree in the <a href="docs/05-claim-audit.md">claim audit</a>.</td>
  </tr>
</table>

> [!WARNING]
> Research and education only, not financial advice. Tools marked ⚡ can place real orders; start them read-only or on a paper account where one exists. Being listed does not mean a project is profitable or production-ready.


## Contents

- [Start here](#start-here)
- [The stack](#the-stack)
- [What the evidence shows](#what-the-evidence-shows)
- [Directory](#directory): [Data](#1-data-layer-what-the-agent-sees) · [Agent](#2-agent-layer-how-it-thinks) · [Execution](#3-execution-layer-how-it-acts) · [Harness](#4-harness-layer-how-you-run-test-and-trust-it) · [Application](#5-application-layer-what-you-build-with-it)
- [Surveys](#surveys)
- [Guides and deep dives](#guides-and-deep-dives)
- [Lab](#lab)
- [Timeline](#timeline)
- [Related lists](#related-lists)
- [How this list is curated](#how-this-list-is-curated)
- [Contributing](#contributing)

## Start here

| You want to | Start with | Layer |
|---|---|---|
| Research a company and write a report whose numbers come from code | [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) | Application |
| Study a multi-agent "trading firm" that debates a stock | [TradingAgents](https://github.com/TauricResearch/TradingAgents), [ContestTrade](https://github.com/FinStep-AI/ContestTrade) | Agent |
| Experiment with investor agents in a simulated fund | [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund) | Application |
| Automate factor and model research | [RD-Agent](https://github.com/microsoft/RD-Agent) on [Qlib](https://github.com/microsoft/qlib) | Application, Harness |
| Give an agent market data | [OpenBB](https://github.com/openbq-org/OpenBB), [Yahoo Finance MCP](https://github.com/Alex2Yang97/yahoo-finance-mcp), [Massive MCP Server](https://github.com/massive-com/mcp_massive) | Data |
| Let an agent place orders, safely first | [Alpaca MCP Server](https://github.com/alpacahq/alpaca-mcp-server) (paper by default), [tastytrade MCP](https://github.com/tastytrade/tastytrade-mcp) (read-only or sandbox mode), [CCXT](https://github.com/ccxt/ccxt) (ccxt-mcp: trading tiers off until you enable them) | Execution |
| Pick parts that fit together for your own build | [Component matrix](docs/components.md): language, runtime, interface, inputs and outputs, keys and cost, order authority | All |
| Backtest and trade with a mature engine | [LEAN](https://github.com/QuantConnect/Lean), [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) | Execution |
| Benchmark or stress-test a trading agent | [DeepFund](https://github.com/HKUSTDial/DeepFund), [Live Trade Bench](https://github.com/ulab-uiuc/live-trade-bench), [TradeTrap](https://github.com/Yanlewen/TradeTrap) | Harness |
| See a real forward record, good or bad | [Kalshi AI Trading Bot](https://github.com/ryanfrigo/kalshi-ai-trading-bot) (publishes its own "no measured edge" verdict), [LLM Trading Lab](https://github.com/LuckyOne7777/LLM-Trading-Lab) | Harness |
| Judge a backtest someone shows you | [Reading a backtest](docs/06-reading-a-backtest.md) and the [evaluation kit](#lab) | Harness |

## The stack

<p align="center"><img src="assets/stack.svg" alt="The five layers of an agentic trading stack" width="100%"></p>

Data, Agent and Execution form the pipeline (see, think, act). The Harness wraps all three and is how you run, test and trust them. Applications sit on top. Each layer has its own page with every repository, paper, article and post, the evidence behind each mark, the failure modes to watch, and builder notes. [How entries are placed →](layers/README.md#how-entries-are-placed)

<!-- gen:stack -->
| Layer | The question it answers | Repos | Papers | Articles |
|---|---|---|---|---|
| [1. Data layer](layers/data.md) | What did the agent know, and when did it know it? | 22 | 6 | 7 |
| [2. Agent layer](layers/agent.md) | Given the signals, what is the call, and how is it argued? | 12 | 25 | 3 |
| [3. Execution layer](layers/execution.md) | How does a decision become a fill, safely? | 18 | 3 | 13 |
| [4. Harness layer](layers/harness.md) | Is the result real, and would we notice if it stopped being real? | 24 | 30 | 16 |
| [5. Application layer](layers/application.md) | What end-to-end job does it do for a user? | 20 | 8 | 10 |
<!-- /gen:stack -->

## What the evidence shows

- **We could not regenerate any headline trading result.** At the commits we inspected, the three agentic systems we read that publish a trading table (TradingAgents, FinMem, ContestTrade) do not ship the complete code and data needed to reproduce it. That describes those repositories at those commits, not everything anyone has tried: the one independent rerun we know of, FINSABER's of FinMem, found much lower returns ([claim audit](docs/05-claim-audit.md)).
- **Headline Sharpe ratios come from a few months.** Three months of data leaves a standard error of about 2 on a Sharpe ratio, so a 95% interval roughly ±4 wide. An observed Sharpe of 1 needs about 2.7 years just to clear a 95% test against zero, and detecting a true Sharpe of 1 with 80% probability takes about six years ([reading a backtest](docs/06-reading-a-backtest.md)).
- **Architecture comparisons rarely control for spend.** TradingAgents makes eleven or more model calls per decision and is compared with rule-based baselines, not with one call to the same model ([fair evaluation](docs/04-fair-evaluation.md)).
- **The popular lists barely overlap.** Four of them link 584 repositories between them, and none appears in all four ([lists compared](docs/03-lists-compared.md)).

## Directory

Every listed repository, by layer. One line each: what it is, then ⚠️ the limit most likely to change your decision. The commit we checked, the check date and the license evidence for each entry are on its layer page.

**Legend:** ⚡ can place real orders · 📝 paper trading only (both link to the lines that show it) · 🟡 slowing · ⚪ dormant: last commit more than 90 days, or more than a year, before the check date · 💤 the authors say it is no longer maintained · 🧩 open core with proprietary parts · 🔒 source-available, restricted · ❓ license unclear · 🧰 general-purpose tool used for this job · 🏢 official broker service, hosted and closed source (listed apart from repositories) · 🔬 our deep dive. No mark means active and openly licensed. Within a category, finance-specific projects come first and general-purpose tools (🧰) last; each group is ordered by GitHub stars where we recorded them, a popularity signal, not a quality score.

<!-- gen:directory -->
### 1. Data layer: what the agent sees

> What did the agent know, and when did it know it?

**22 repos · 6 papers · 7 articles** · [Layer page: evidence links, check dates, every paper →](layers/data.md)

#### Market and fundamental data

- [OpenBB](https://github.com/openbq-org/OpenBB) — Open data-integration platform serving market and economic data to Python and agents. ⚠️ Data access only; point-in-time correctness is up to you.
- [dbn-go (Databento MCP servers)](https://github.com/NimbleMarkets/dbn-go) — Go tools for Databento with two MCP servers: metadata and cost lookups, and market data cached for SQL. ⚠️ Databento bills per byte fetched (default caps $1 a query, $10 a session); Go binaries; unofficial.
- [AKShare](https://github.com/akfamily/akshare) 🧰 — Public Chinese and global market, macro and news data into pandas, with an llms.txt for LLMs. ⚠️ Scraped endpoints break when sites change; current data, not point-in-time; MCP and HTTP access come from the separate AKTools project.

#### News and web text

- [Agent-Reach](https://github.com/Panniantong/Agent-Reach) 🧰 — CLI that gives a coding agent read access to X, Reddit, Xiaohongshu, Xueqiu, video subtitles and more. ⚠️ Reuses browser login cookies (use a secondary account); platform-terms risk; health check is not proof of correct data.
- [OpenCLI](https://github.com/jackwener/OpenCLI) 🧰 — Browser-automation CLI that turns websites into JSON commands for agents, through your logged-in Chrome. ⚠️ Runs with your logged-in account's privileges; adapters break when sites change; whitelist read-only commands.
- [Trafilatura](https://github.com/adbar/trafilatura) 🧰 — Extracts the main text and metadata (title, author, date) from news and filing pages. ⚠️ Extraction only: no login or JavaScript rendering; site terms still apply.

#### Filings, insider and congress trades

- [edgartools](https://github.com/dgunning/edgartools) — SEC EDGAR filings as typed Python objects and DataFrames, with an MCP server for agents. ⚠️ US SEC filers only; requests need a contact identity and respect SEC rate limits.
- [Financial Modeling Prep MCP Server](https://github.com/imbenrabi/Financial-Modeling-Prep-MCP-Server) — Community MCP server for Financial Modeling Prep: 267 tools, including insider, Senate and House trades. ⚠️ FMP's free tier is end of day only, with just the latest 25 congressional disclosures; the hosted instance takes your key in the URL.

#### Options flow and positioning

- [Unusual Whales MCP (official)](https://github.com/unusual-whales/unusual-whales-official-mcp) — Unusual Whales' official MCP server: options flow, dark pool, Greek exposure, congress and insider trades. ⚠️ Paid API plans only, no free tier; no streaming through MCP; premium tools off by default.

#### Macro and rates

- [fred-mcp-server](https://github.com/stefanoamorelli/fred-mcp-server) 🟡 — MCP server for the 800,000+ FRED economic series, with ALFRED vintage options. ⚠️ Returns revised values unless vintages are requested; AGPL-3.0; needs a free FRED key.

#### Crypto and on-chain

- [CoinGecko MCP Server](https://github.com/coingecko/coingecko-typescript) — CoinGecko's official MCP server: crypto prices, markets and on-chain DEX data through SDK code the agent writes. ⚠️ Needs a Demo or Pro key; agent-written code runs in a local Deno sandbox; point-in-time not checked.

#### Data servers for agents (MCP)

- [TradingMCP](https://github.com/atilaahmettaner/tradingmcp) — Headless MCP server for quotes, options, smart-money reads, walk-forward backtests and news sentiment from Yahoo Finance, CoinGecko and Marketaux. ⚠️ Yahoo and CoinGecko data may be delayed; README promotes paid hosted tiers; backtests unaudited.
- [Financial Datasets MCP Server](https://github.com/financial-datasets/mcp-server) ⚪ — MCP server exposing Financial Datasets API financials, prices and company news. ⚠️ Requires a Financial Datasets API key; last commit 2025-06-05.
- [Massive MCP Server](https://github.com/massive-com/mcp_massive) — First-party MCP server exposing the Massive (formerly Polygon.io) market-data API. ⚠️ Marked experimental by its authors and requires a Massive API key.
- [Yahoo Finance MCP](https://github.com/Alex2Yang97/yahoo-finance-mcp) — MCP server giving LLM clients Yahoo Finance prices, statements, options and news. ⚠️ Wraps yfinance current data, not point-in-time; unsuitable for backtesting.
- [EODHD MCP Server](https://github.com/EodHistoricalData/EODHD-MCP-Server) — EODHD's MCP server: 88 tools for global EOD, intraday and tick prices, fundamentals, news and macro. ⚠️ Needs an EODHD key; many tools require a specific paid plan; three tools trigger emailed reports.
- [Alpha Vantage MCP Server](https://github.com/alphavantage/alpha_vantage_mcp) — Alpha Vantage's official MCP server: its market, fundamental, macro and indicator APIs as agent tools. ⚠️ API key required; free keys are tightly rate limited and some functions are premium; not point-in-time.
- [MaverickMCP](https://github.com/wshobson/maverick-mcp) — Local stock-analysis MCP server: quotes, indicators, screens, portfolio journal, optional backtests. ⚠️ yfinance data, possibly delayed or wrong; no orders.
- [TradingView MCP (Desktop), iliaal fork](https://github.com/iliaal/tradingview-mcp) — MCP server that lets an agent read and drive your local TradingView Desktop: charts, indicators, Pine Script, alerts. ⚠️ Drives the desktop app through undocumented APIs (ToS risk); no read-only mode; the original repository is gone.

#### Datasets

- [FNSPID](https://github.com/Zdong104/FNSPID_Financial_News_Dataset) [💤](https://github.com/Zdong104/FNSPID_Financial_News_Dataset/blob/4054842ec476953b30ee874d4b7e8eea786a21fa/README.md?plain=1#L3) 🔒 `CC-BY-NC-4.0` — Time-aligned financial news and prices for 4,775 S&P 500 companies, 1999-2023. ⚠️ Data ends in 2023; license file (CC BY-NC) conflicts with a README note; no longer maintained.

#### Data validation and evidence records

- [macro-time-machine (pitfred)](https://github.com/Nadimul96/macro-time-machine) 🧩 `MIT code; bundled ALFRED data under FRED terms` — Point-in-time FRED/ALFRED store: query a macro series exactly as it was published on a given day. ⚠️ Four macro series, day-level timing only; bundled ALFRED data vs FRED terms on caching unresolved.
- [pandera](https://github.com/unionai-oss/pandera) 🧰 — Schema and statistical checks for dataframes: fail fast on missing bars, bad types or out-of-range prices. ⚠️ Checks structure and values only; it cannot detect look-ahead, survivorship or stale data by itself.

#### Official broker MCPs (hosted, closed source)

- [IBKR AI Integration (official MCP)](https://www.interactivebrokers.com/support/faq/content/connecting-ibkr-account-ai-platform-1437187133) 🏢 — Positions, balances, open orders, trade history, margin and market data for one authorized account, through certified connectors (Claude, ChatGPT and others) or any MCP client as a custom connector. ⚠️ Closed, hosted service. Autonomous Trading is only for individual non-margin accounts that pass a qualification test, and switching it off does not cancel pending orders.
- [Robinhood Trading MCP](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/) 🏢 — All of the user's Robinhood accounts, account numbers included, with positions, balances, transactions, order history and market data. ⚠️ Closed, hosted service. It reads every Robinhood account while trading only in the Agentic one, and needs a primary individual account in good standing.

#### Essential reading

- [Can ChatGPT Forecast Stock Price Movements? Return Predictability and Large Language Models](https://arxiv.org/abs/2304.07619) — Alejandro Lopez-Lira et al., 2023 · 🗂️ method card. Scores news headlines with ChatGPT/GPT-4 and tests the scores against next-day returns, using post-cutoff headlines; reports predictability that fades as LLM adoption rises.
- [FNSPID: A Comprehensive Financial News Dataset in Time Series](https://arxiv.org/abs/2402.06698) — Zihan Dong et al., 2024 · 🗂️ method card. FNSPID: financial news dataset aligned in time with stock prices, for text-plus-numbers prediction.
- 📘 [TradingView MCP Server FAQ](https://www.tradingview.com/support/solutions/43000795700-mcp-server-faq/) — TradingView, undated (checked 2026-12-06). Read before wiring it into an agent: unattended or scheduled use without a person is not supported, trial plans get no access, and it is for personal use, not a team or a bot. Some answers lag the docs (it still says Pine is not in the beta, which the 2026-11-16 update changed). It suits interactive research, not an unattended data feed.

### 2. Agent layer: how it thinks

> Given the signals, what is the call, and how is it argued?

**12 repos · 25 papers · 3 articles** · [Layer page: evidence links, check dates, every paper →](layers/agent.md)

#### Finance foundation and reasoning models

- [FinGPT](https://github.com/AI4Finance-Foundation/FinGPT) — Open financial LLM project with data pipelines and LoRA fine-tuning recipes. ⚠️ A model and data project; no trading-performance claim checked.
- [Qwen DianJin](https://github.com/aliyun/qwen-dianjin) — Alibaba Cloud hub for finance reasoning models, datasets and benchmarks. ⚠️ A research hub, not a trading system; sub-projects have separate READMEs and licenses.

#### Multi-agent decision architectures

- [TradingAgents v0.7 (the paper's LangGraph framework)](https://github.com/TauricResearch/TradingAgents/tree/0.7.x) [🔬](docs/teardowns/tradingagents.md) — The paper's LangGraph trading firm: analyst and risk debates that end in five-tier ratings (0.7.x branch) ⚠️ Evaluates decision quality only; no portfolio simulator or paper harness; upstream main is now a different product.
- [QuantAgent / QuantHarness](https://github.com/Y-Research-SBU/QuantHarness) — LangGraph multi-agent technical-analysis system for short-horizon trading with web UI. ⚠️ Paper backtest not rerun; short-horizon results need long records.
- [ContestTrade](https://github.com/FinStep-AI/ContestTrade) 🟡 [🔬](docs/teardowns/contesttrade.md) — Multi-agent framework where competing teams build text factors and trades, weighted by predicted Sharpe. ⚠️ Repo lacks backtest code, so the paper's Table 1 cannot be regenerated.

#### Single agents, memory and reflection

- [FinMem](https://github.com/pipiku915/FinMem-LLM-StockTrading) ⚪ [🔬](docs/teardowns/finmem.md) — Single LLM trading agent with risk persona and three-layer decaying memory. ⚠️ Repo ships no market data, only placeholders and a fake sample zip.

#### Reinforcement learning and learned policies

- [FinRL](https://github.com/AI4Finance-Foundation/FinRL) [⚡](https://github.com/AI4Finance-Foundation/FinRL/blob/d08e638dc7cafd374a631d48573ad354b37687ad/README.md?plain=1#L55) — Deep reinforcement learning library and tutorials for stock trading environments. ⚠️ Teaching-oriented RL environments with basic Alpaca live trading; FinRL-X is the production successor.

#### Trade decisions and signals

- [quant-agent](https://github.com/yebof/quant-agent) [⚡](https://github.com/yebof/quant-agent/blob/8508d3901baca04b5c88f81a664a66135cabdf01/config/settings.yaml#L9-L11) — Scheduled multi-agent US-equity trader whose entry stops and share counts are computed in code, with code limits on the LLM's exits. ⚠️ Sends Alpaca orders (paper by default); no backtest code in the repo; a note in its own config shows it trailing SPY.

#### Risk and sizing

- [TradeMemory Protocol](https://github.com/mnemox-ai/tradememory-protocol) [⚡](https://github.com/mnemox-ai/tradememory-protocol/blob/cb599bd3614560435670a7afaee44d1bb62ec507/src/tradememory/proxy/cli.py#L80-L93) — Trade memory plus a pre-trade brake that refuses agent orders breaking your own limits before Alpaca sees them. ⚠️ The brake is a preview for Alpaca only, needs the AGPL Mnemox Control engine, and forwards real orders on a live account.

#### Forecasting tools

- [FinCast](https://github.com/vincent05r/FinCast-fts) 🟡 — Finance time-series foundation model (mixture-of-experts decoder) with zero-shot point and quantile forecasts. ⚠️ Research-only forecasts; weights live on Hugging Face; the README says fine-tuning is still untested.
- [Kronos](https://github.com/shiyu-coder/Kronos) 🟡 — Foundation model for candlestick (OHLCV) sequences, with released checkpoints and fine-tuning scripts. ⚠️ Research-grade forecasts; compare out of sample against simple baselines and a random walk before use.
- [TimeCopilot](https://github.com/TimeCopilot/timecopilot) 🧰 — LLM agent that cross-validates, picks and explains forecasts from statistical and foundation time-series models. ⚠️ Not finance-specific; several foundation-model weights are noncommercial; needs a tool-use LLM key.

#### Essential reading

- [FinMem: A Performance-Enhanced LLM Trading Agent with Layered Memory and Character Design](https://arxiv.org/abs/2311.13743) — Yangyang Yu et al., 2023 · 📖 read in full. Single trading agent with three decaying memory tiers (news / 10-Q / 10-K) and risk-persona prompts. Tests five tickers over roughly six months.
- [FinCon: A Synthesized LLM Multi-Agent System with Conceptual Verbal Reinforcement for Enhanced Financial Decision Making](https://arxiv.org/abs/2407.06567) — Yangyang Yu et al., 2024 · 🗂️ method card. Manager-analyst hierarchy plus a risk-control component whose episodic self-critique is fed back as 'conceptual verbal reinforcement'.
- [TradingAgents: Multi-Agents LLM Financial Trading Framework](https://arxiv.org/abs/2412.20138) — Yijia Xiao et al., 2024 · 📖 read in full. Role-based LLM 'trading firm': analysts, bull/bear debate, trader, risk debate, portfolio manager. Reports a Jan-Mar 2024 backtest on a few US tech stocks.
- 🎤 [How Bridgewater's AIA Labs Built PAT: The AI Pocket Analyst Tool](https://www.bridgewater.com/aia-labs/how-bridgewaters-aia-labs-built-pat-the-ai-pocket-analyst-tool) — Brendan McManus, Michael Ran, Santi Weight (Bridgewater AIA Labs), 2026-05. A rare engineering talk from a large macro fund on combining codified investment knowledge with agentic LLM workflows and investor feedback loops.

### 3. Execution layer: how it acts

> How does a decision become a fill, safely?

**18 repos · 3 papers · 13 articles** · [Layer page: evidence links, check dates, every paper →](layers/execution.md)

#### Broker and venue tools for agents

- [CCXT (with ccxt-mcp)](https://github.com/ccxt/ccxt) [⚡](https://github.com/ccxt/ccxt/blob/c8ac0b4547f98559a626166f50b9fe24c0e18ad9/mcp/README.md?plain=1#L16-L22) — Unified API for 100+ crypto exchanges, now with an official MCP server built around guardrails. ⚠️ MCP server is early; trading tiers live in a local config that also holds API keys.
- [AgentKit](https://github.com/coinbase/agentkit) [⚡](https://github.com/coinbase/agentkit/blob/7fdeb737b1c584db84fe368005b7f6630d114e3c/README.md?plain=1#L200-L204) — Gives an AI agent a crypto wallet and onchain actions: transfers, swaps, payments. ⚠️ No built-in approval, spend cap or allowlist: a prompt injection can move funds; add guardrails first.
- [Alpaca MCP Server](https://github.com/alpacahq/alpaca-mcp-server) [⚡](https://github.com/alpacahq/alpaca-mcp-server/blob/9daa38cc41d2327467b8dd83cceb06b457074cbc/README.md?plain=1#L245-L258) — MCP server letting LLM clients query market data and place Alpaca orders. ⚠️ Paper by default, but one flag switches to live orders; all toolsets on unless restricted.
- [Kraken CLI](https://github.com/krakenfx/kraken-cli) [⚡](https://github.com/krakenfx/kraken-cli/blob/671cdd7f1483409f7b45554725f2a07ac5abd33f/README.md?plain=1#L314-L317) — Kraken's CLI and MCP server: live orders, funding and a built-in paper engine at live prices. ⚠️ Live CLI orders have no confirmation prompt; the MCP approval gate depends on the client and can be switched off.
- [Polymarket MCP Server](https://github.com/caiovicentino/polymarket-mcp-server) [⚡](https://github.com/caiovicentino/polymarket-mcp-server/blob/c81ac99980b2afab21a2d739614bebc56c6f0532/README.md?plain=1#L184-L195) — MCP server exposing 45 tools for Polymarket discovery, trading and monitoring. ⚠️ Full mode trades real funds from a wallet; DEMO mode is read-only; Polymarket has no paper account.
- [OKX Agent Trade Kit](https://github.com/okx/agent-trade-kit) [⚡](https://github.com/okx/agent-trade-kit/blob/ad9eef484761859ed9f54be40dd42c4d3a227b78/packages/core/src/tools/spot-trade.ts#L30-L36) — OKX's MCP server and CLI: market data, orders, transfers, earn and bots as agent tools. ⚠️ Write tools hit the real account unless the profile is demo or --read-only is set; no built-in confirmation.
- [fintool](https://github.com/second-state/fintool) [⚡](https://github.com/second-state/fintool/blob/177a9b8e3a09e507cdb2c8458f2be4b9574abaaf/README.md?plain=1#L86-L97) 🟡 ❓ `MIT` — Rust CLI suite giving agents per-venue trading binaries plus market data. ⚠️ Holds order authority on live venues; start with small size or testnet.
- [Condor](https://github.com/hummingbot/condor) [⚡](https://github.com/hummingbot/condor/blob/2d8f563667eaa1dcadc7ed7848a29a10d095df54/README.md?plain=1#L29-L31) — Telegram bot and dashboard with LLM agents that monitor and trade through a Hummingbot API deployment. ⚠️ Places real crypto orders and stores exchange keys; needs Hummingbot API; usage telemetry on by default.
- [Schwab MCP](https://github.com/jkoelker/schwab-mcp) [⚡](https://github.com/jkoelker/schwab-mcp/blob/95ab0d45907a12b93ba0008a2072ec282a0644c2/README.md?plain=1#L144-L162) — Community MCP server for Charles Schwab: quotes, option chains, positions and orders with human approval. ⚠️ Unofficial; real-account orders once approved; needs a Schwab developer app.
- [Bybit MCP Server](https://github.com/bybit-exchange/trading-mcp) [⚡](https://github.com/bybit-exchange/trading-mcp/blob/a8388ef6c950f2cb12f6622c463e757a9098ec6a/src/tools/trade/createOrder.ts#L46-L51) — Bybit's own MCP server: about 400 V5 API tools from market data to orders, loans and earn. ⚠️ Mainnet unless BYBIT_TESTNET=true; high-risk tools need a client that can show an approval form; no read-only flag.
- [tastytrade MCP](https://github.com/tastytrade/tastytrade-mcp) [⚡](https://github.com/tastytrade/tastytrade-mcp/blob/140dcb046127c45faa4f250ce8a049aa11d7248a/README.md?plain=1#L10-L19) — tastytrade's official MCP server: quotes, option chains, positions and order entry. ⚠️ Defaults to production (real money); start in read-only or sandbox mode.
- [Longbridge MCP Server](https://github.com/longbridge/longbridge-mcp) [⚡](https://github.com/longbridge/longbridge-mcp/blob/e2a432bbc73b900365274e7e9a87beb43eece76d/README.md?plain=1#L140) — Longbridge's official MCP server: 203 tools for US and HK quotes, research, orders, funds, DCA and grid trading. ⚠️ Real account by default; writes need a confirmation form or a code from a dry run; paper mode is opt-in.
- [Interactive Brokers MCP](https://github.com/code-rabi/interactive-brokers-mcp) [⚡](https://github.com/code-rabi/interactive-brokers-mcp/blob/3caecfc5072dab09b832728085636fa4fd90e9fc/README.md?plain=1#L225) 🟡 🧩 `MIT` — Community MCP server for Interactive Brokers: positions, market data, Flex Queries and orders. ⚠️ Unofficial alpha; order tools on unless read-only mode is set; bundles IB's proprietary gateway.
- [Kite MCP Server](https://github.com/zerodha/kite-mcp-server) [⚡](https://github.com/zerodha/kite-mcp-server/blob/5e044dc11c0846794af1a3f1e74bf50701cf44e3/README.md?plain=1#L203-L218) 🟡 — Zerodha's official MCP server for Kite: holdings, quotes, orders and GTT orders in India. ⚠️ Real orders only when self-hosted with your own Kite Connect keys; the hosted server excludes trading tools.
- [TickWire](https://github.com/Mathieu2301/tickwire) [⚡](https://github.com/Mathieu2301/tickwire/blob/1e3019970e563934db46ee1c1a34785de4eff78f/docs/agents.md?plain=1#L307-L311) — TypeScript market toolkit for coding agents on official exchange and broker APIs: candles, watchers, backtests and guarded paper or live orders. ⚠️ Live orders reach real accounts once the trader opts in with limits; no per-order confirmation by default.

#### Trading engines (same code in backtest and live)

- [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) [⚡](https://github.com/nautechsystems/nautilus_trader/blob/49125fa070b5e48cf0663fc917f8be3024ea010d/README.md?plain=1#L61) — Event-driven engine running the same strategy code in backtest and live. ⚠️ General engine, not LLM-specific; agent integration is up to you.
- [LEAN](https://github.com/QuantConnect/Lean) [⚡](https://github.com/QuantConnect/Lean/blob/5871a1d2832b2e604d65060abce3ecd5d9a14c6a/readme.md?plain=1#L97) — Event-driven algorithmic trading engine for research, backtesting and live trading. ⚠️ General engine, not LLM-specific; agent integration is up to you.

#### From target weights to orders

- [FinRL-X (FinRL-Trading)](https://github.com/AI4Finance-Foundation/FinRL-Trading) [⚡](https://github.com/AI4Finance-Foundation/FinRL-Trading/blob/4409abe925c904e570be78ebfb5e77ac3491dff8/README.md?plain=1#L61) [🔬](docs/teardowns/finrl-x.md) — Weight-centric pipeline that backtests target weights and sends them to a broker. ⚠️ RL allocator barely beats equal-weight; both trail QQQ without timing overlay.

#### Official broker MCPs (hosted, closed source)

- [IBKR AI Integration (official MCP)](https://www.interactivebrokers.com/support/faq/content/connecting-ibkr-account-ai-platform-1437187133) 🏢 [⚡](https://www.interactivebrokers.com/support/faq/content/connecting-ibkr-account-ai-platform-1437187133) — Two modes. Review & Approve: the agent only drafts instructions and the account holder submits each order. Autonomous Trading: the agent places orders without per-order approval inside an AI Partition funded with at most 10% of equity (a cap never below $1,000 or above $25,000, lifetime across all partitions), with optional limits on order value, orders per hour and a value floor. ⚠️ Closed, hosted service. Autonomous Trading is only for individual non-margin accounts that pass a qualification test, and switching it off does not cancel pending orders.
- [Robinhood Trading MCP](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/) 🏢 [⚡](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/) — Tools for equities, options and crypto, used only in a separate Agentic account and only with money deposited there. The user can review an action first; an agent told not to ask can place trades without confirmation. ⚠️ Closed, hosted service. It reads every Robinhood account while trading only in the Agentic one, and needs a primary individual account in good standing.

#### Essential reading

- [FinRL-X: An AI-Native Modular Infrastructure for Quantitative Trading](https://arxiv.org/abs/2603.21330) — Hongyang Yang et al., 2026 · 📖 read in full. FinRL-X: weight-centric pipeline (selection, allocation, timing, risk overlay) shared by backtest and broker execution; 2018-2025 backtest plus 4.5-month paper trading.
- 📝 [Robinhood is Now Open to Agents](https://robinhood.com/newsroom/robinhood-is-now-open-to-agents/) — Robinhood, 2026-05. A large US retail broker gives third-party agents live trading through official MCP servers, using a ring-fenced agentic account, trade previews and kill switches: a reference design for order authority.

### 4. Harness layer: how you run, test and trust it

> Is the result real, and would we notice if it stopped being real?

**24 repos · 30 papers · 16 articles** · [Layer page: evidence links, check dates, every paper →](layers/harness.md)

#### Research and backtest environments

- [Qlib](https://github.com/microsoft/qlib) — Quant research platform with data layer, ML model zoo and backtest tooling. ⚠️ General quant platform; the LLM agent layer is up to you.
- [Agentic Trading Lab](https://github.com/Open-Finance-Lab/AgenticTrading) [⚡](https://github.com/Open-Finance-Lab/AgenticTrading/blob/03f948ccebc6dfdcaa3a7a0a914b31ce92b07694/dashboard/backend/api/routers/robinhood_live.py#L1-L5) — Research platform to build, backtest and paper-trade LLM trading agents. ⚠️ Real-money Robinhood path ships switched off; uncommon OpenMDW-1.0 license.

#### Simulators and paper-trading gyms

- [FinRL-Meta](https://github.com/AI4Finance-Foundation/FinRL-Meta) [⚡](https://github.com/AI4Finance-Foundation/FinRL-Meta/blob/fabd0077c1b6cb07d52d6de04315859705884696/README.md?plain=1#L132) — Gym-style market environments and benchmarks for financial reinforcement learning. ⚠️ Built for RL, not LLM agents; paper-trading envs hit Alpaca's paper endpoint by default.
- [StockAgent](https://github.com/MingyuJ666/Stockagent) 🟡 ❓ no license — Simulated stock exchange where LLM investors trade under external factors. ⚠️ No LICENSE file in the repo, so reuse terms are unclear.
- [polymarket-paper-trader](https://github.com/agent-next/polymarket-paper-trader) [📝](https://github.com/agent-next/polymarket-paper-trader/blob/55bb35b7956815c71f5fb58292b2d1e859abff05/README.md?plain=1#L13) — Paper-trading gym for agents on live Polymarket order books with MCP server. ⚠️ Prediction markets only, not equities; fill-fidelity claim is the author's own.
- [MarS](https://github.com/microsoft/MarS) — Order-level market simulator driven by a generative order model, from Microsoft. ⚠️ Only 2M to 10M order models released; needs GPUs and a privileged Docker container.
- [TwinMarket](https://github.com/FreedomIntelligence/TwinMarket) 🟡 — LLM multi-agent stock market simulation with behavioral biases, a forum and social graph. ⚠️ By default every investor calls the LLM every simulated day, so cost scales with population; idle since March 2026.

#### Benchmarks, arenas and forward records

- [AI-Trader](https://github.com/HKUDS/AI-Trader) [📝](https://github.com/HKUDS/AI-Trader/blob/d03ff6c056b32ced735adf7c19ed8175adb1c8df/README.md?plain=1#L119) 🟡 ❓ `MIT` — Agent-native trading platform and live leaderboard where outside AI agents trade. ⚠️ No LICENSE file at repo root; MIT stated only in README badge.
- [LLM Trading Lab](https://github.com/LuckyOne7777/LLM-Trading-Lab) 🟡 ❓ no license — Logged six-month live experiment of ChatGPT managing a real-money micro-cap portfolio. ⚠️ One six-month run, author-evaluated; no broker integration in the code; no license file.
- [PIXIU / FinBen](https://github.com/The-FinAI/PIXIU) — Open financial LLM FinMA with instruction data and FinBen evaluation suite. ⚠️ High scores on these tasks say little about trading performance.
- [DeepFund](https://github.com/HKUSTDial/DeepFund) 🟡 — Live arena benchmarking LLM fund managers on post-cutoff market data. ⚠️ Does not trade (decisions are scored on live data); results depend on a short live window.
- [StockBench](https://github.com/ChenYXxxx/stockbench) ⚪ — Backtest benchmark: an LLM agent runs a 20-stock Dow portfolio for months on post-2024 data. ⚠️ 20 stocks and a four-month default window; backtest only; newer models may have seen the test period.
- [Vals Finance Agent benchmark harness](https://github.com/vals-ai/finance-agent) — Harness for Vals AI's Finance Agent benchmark: tool-using LLMs answer SEC filing research questions. ⚠️ Full suites need approved access to the gated Vals platform; only 50 public questions; paid search keys.
- [Live Trade Bench](https://github.com/ulab-uiuc/live-trade-bench) [📝](https://github.com/ulab-uiuc/live-trade-bench/blob/05fbfec8df76c2c309201e6b4b7c26aff7e6d0f9/README.md?plain=1#L64-L71) 🟡 🔒 `PolyForm-Noncommercial-1.0.0` — FastAPI platform that runs and monitors LLM trading agents on live stock and Polymarket data, with simulated portfolios. ⚠️ Simulated portfolios on live data, not real capital; noncommercial license.
- [FAB: Finance Agents Benchmark](https://github.com/SecondState-ai/finance-agents-benchmark) — Due-diligence benchmark: 50 rubric-graded tasks in a synthetic company data room, with 600 published runs. ⚠️ One fictional company, due diligence rather than trading; an LLM judge grades every criterion.

#### Robustness and bias control

- [TradeTrap](https://github.com/Yanlewen/TradeTrap) 🟡 — Fault-injection toolkit testing LLM trading agents against attacks and data manipulation. ⚠️ Measures robustness, not profitability.
- [FINSABER](https://github.com/waylonli/FINSABER) [⚡](https://github.com/waylonli/FINSABER/blob/e72c26206d08de2ffeab736b96878109f144040f/rl_traders/finrl/config.py#L75) — Bias-aware backtester for testing LLM investing strategies over decades and many symbols. ⚠️ Backtester only; vendored FinRL Alpaca code defaults to paper but can trade live; replication needs the reproduce branch.

#### Agent harness: loops, evals, traces and state

- [Harbor](https://github.com/harbor-framework/harbor) 🧰 — Containerized agent evaluation: tasks, independent verifiers that write rewards, benchmarks and RL rollouts. ⚠️ Market data and simulators must be packaged as container tasks; cloud sandboxes cost money.
- [Harness²](https://github.com/google-research/harness2) 🧰 — Research framework that tunes an agent's harness (prompts, tools, memory, skills) per task with weights fixed. ⚠️ Research code evaluated on non-trading benchmarks; keep a held-out set the loop never sees.
- [Langfuse](https://github.com/langfuse/langfuse) 🧩 `MIT + proprietary ee/` 🧰 — Self-hostable tracing, prompt management and evals for LLM apps and agents. ⚠️ ee/ directories are under a separate license; self-hosting needs several services.
- [learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) 🧰 — Step-by-step tutorial that builds a small coding-agent harness from scratch in Python. ⚠️ Teaching code, not production; not affiliated with Anthropic.
- [Pi (with Pi Durable)](https://github.com/earendil-works/pi) 🧰 — Minimal, hackable TypeScript agent harness; Pi Durable checkpoints each step so runs resume after a crash. ⚠️ Durable package is experimental; resuming a step is not reconciliation of real side effects.
- [promptfoo](https://github.com/promptfoo/promptfoo) 🧰 — Declarative evals and red-teaming for prompts and agents, run in CI. ⚠️ Generic LLM evals: trading graders, market fixtures and P&L-aware metrics are yours to write.
- [Single Agent Loop Kit](https://github.com/anthropics/single-agent-loop-kit) [💤](https://github.com/anthropics/single-agent-loop-kit/blob/c43796287b83bec847db923f07131d1cc8de750d/README.md?plain=1#L11) 🧰 — Reference kit for measuring a multi-agent system and folding subagents into one loop under evals. ⚠️ Unmaintained reference implementation; the example is customer support, not trading.

#### Essential reading

- [Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?](https://arxiv.org/abs/2505.07078) — Weixian Waylon Li et al., 2025 · 📖 read in part. FINSABER: bias-aware backtester (survivorship, look-ahead, data snooping) run over two decades and 100+ symbols; earlier LLM advantages shrink.
- [Time Travel is Cheating: Going Live with DeepFund for Real-Time Fund Investment Benchmarking](https://arxiv.org/abs/2505.11065) — Changlun Li et al., 2025 · 🗂️ method card. DeepFund: live fund arena using only data published after each model's cutoff; reports that even strong models (DeepSeek-V3, Claude-3.7-Sonnet) lose money in its live run.
- [Detecting Lookahead Bias in LLM Forecasts](https://arxiv.org/abs/2512.23847) — Zhenyu Gao et al., 2025 · 🗂️ method card. Lookahead Propensity (LAP): date-only recall query that estimates how much an LLM has memorized an outcome; used to test forecast contamination.
- 𝕏 [Season 1 of Alpha Arena has officially ended](https://x.com/jay_azhang/status/1985481491078328621) — Jay A. Zhang (@jay_azhang, Nof1), 2025-11. Results post that names the design limits shaping the outcome: numeric time-series-only context, a narrow asset universe, a limited action space, persistent model "personalities". Two weeks of one run cannot separate skill from luck.
- 📝 [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) — Justin Young (Anthropic), 2025-11. An initializer agent sets up the scaffolding; a worker agent does one unit per session, tests end to end, and leaves git history and progress notes for the next session. The same pattern fits multi-day research and strategy builds.
- 📝 [Your LLM's Alpha Might Be Mere Memorization](https://hedgefundalpha.com/education/your-llms-alpha-might-be-mere-memorization/) — Greg Kapoustin (Hedge Fund Alpha), 2026-04. Practitioner essay: LLM backtest edges often vanish after the training cutoff, so point-in-time integrity has to cover the model as well as the data.
- 📝 [Building agents: When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop) — Diane Sarkis (Anthropic), 2026-10. Many agents do better as one loop with skills loaded on demand than as a coordinator with many subagents. Keep subagents for context isolation, parallel independent work or conflicting instructions, and migrate under evals. Directly relevant to analyst/risk/trader agent teams.

### 5. Application layer: what you build with it

> What end-to-end job does it do for a user?

**20 repos · 8 papers · 10 articles** · [Layer page: evidence links, check dates, every paper →](layers/application.md)

#### Research desks and reports

- [daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis) — Scheduled LLM stock reports for a multi-market watchlist, pushed to chat or email. ⚠️ Report only, no orders; needs an LLM key; free data feeds are rate-limited; no forward record for its calls.
- [Claude for Financial Services](https://github.com/anthropics/financial-services) — Anthropic's reference agents, skills and data connectors for research, banking and fund work. ⚠️ Drafts analyst work for human sign-off, no trading; needs Claude plus paid vendor data subscriptions.
- [Dexter](https://github.com/virattt/dexter) ❓ `MIT` — Autonomous research agent that plans, calls financial-data tools, checks its own work and iterates. ⚠️ Research only; needs a paid data API; no LICENSE file although the README says MIT.
- [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) [🔬](docs/teardowns/finrobot.md) — Equity-research agent platform where code computes figures and LLMs write narrative. ⚠️ Research workstation, not a trading system; no trading-performance claim to test.
- [OpenAlice](https://github.com/TraderAlice/OpenAlice) [⚡](https://github.com/TraderAlice/OpenAlice/blob/91a316db2da9c6e4d15a9911c3d66e97af07fd24/README.md?plain=1#L98-L101) — Local workspace that gives Claude Code, Codex and other agents market tools and an approved order path. ⚠️ Trading execution is beta and can reach real accounts once enabled; AGPL-3.0; needs your own agent and model access.
- [Claude Trading Skills](https://github.com/tradermonty/claude-trading-skills) — Claude Skills for market-regime checks, screening, position sizing, journaling and backtest review. ⚠️ Decision support, no orders; many screeners need an FMP key or paid FINVIZ Elite; no performance record.
- [Trading-R1](https://github.com/TauricResearch/Trading-R1) — Terminal research agent with market-data, web and valuation tools, PDF reports and scheduled briefs. ⚠️ Data tools need a Tauric key and sessions sync to Tauric by default; no weights, training code or backtest for the paper's model.
- [LangAlpha](https://github.com/ginlix-ai/langalpha) [⚡](https://github.com/ginlix-ai/langalpha/blob/0c44b3bde05932f842783390f1aeea57a1f03cf8/README.md?plain=1#L7-L10) — Self-hostable agent workspace that researches markets and trades your brokerage account through one governed order path. ⚠️ Places live orders; per-order approval is a default you can switch off; hosted beta has paid plans.
- [OpenTerminalUI](https://github.com/Hitheshkaranth/OpenTerminalUI) [📝](https://github.com/Hitheshkaranth/OpenTerminalUI/blob/6800518578528e28a1849773d079f7ae5406662a/README.md?plain=1#L209) — Self-hosted research terminal with an AI analyst that cites filings and labels where each number came from. ⚠️ Small single-maintainer project; free data may be delayed or synthetic (labelled); paper actions only.
- [TradingAgents v1 (research terminal)](https://github.com/TauricResearch/TradingAgents) — TradingAgents v1: a terminal research agent with specialist agents, data tools and skills. ⚠️ Most data needs a Tauric key; places no trades; not the paper's framework.

#### AI funds and portfolio managers

- [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund) [📝](https://github.com/virattt/ai-hedge-fund/blob/5c553b5222044f6a5527bd377b4104c50ee0ad28/README.md?plain=1#L57) — LLM investor agents run paper funds on real market days, with historical backtest replay. ⚠️ Educational per its own disclaimer; paper funds only, no real orders; results not rerun.
- [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) [⚡](https://github.com/HKUDS/Vibe-Trading/blob/bd7b97d2cfba43e4675c153cef7ecc3479b5a79e/guides/capabilities.md?plain=1#L196-L198) — Personal trading-agent stack (CLI, MCP, web): research, backtests with run cards and validation, paper accounts and a reconciling live runner. ⚠️ Live broker connectors carry real execution risk; no performance claim checked; beware impostor community servers and wallet-signing scams.
- [TradingAgents-CN](https://github.com/hsliuping/TradingAgents-CN) [📝](https://github.com/hsliuping/TradingAgents-CN/blob/7f7afac61695d599edb7b579af004c236d940aa2/README.md?plain=1#L106) 🧩 `Apache-2.0 + proprietary` — Chinese A-share derivative of TradingAgents with web app, screening and paper trading. ⚠️ Hybrid license: application layer is source-available, not open source.
- [QuantDinger](https://github.com/OpenByteInc/QuantDinger) [⚡](https://github.com/OpenByteInc/QuantDinger/blob/08da2f48bcc63e82d22f8a1c95fee007ef9318e4/README.md?plain=1#L124-L127) 🧩 `Apache-2.0 + source-available clients` — Self-hosted AI research, backtest and live-trading backend with an agent gateway and MCP server. ⚠️ Can send real orders; agents are paper-only by default. Web and mobile clients are source-available, not Apache-2.0.

#### Alpha factories (automated quant research)

- [RD-Agent](https://github.com/microsoft/RD-Agent) — Agent loop that proposes, implements and evaluates quant factor and model ideas. ⚠️ No headline result checked; factor gains need held-out testing.
- [QuantaAlpha](https://github.com/QuantaAlpha/QuantaAlpha) 🟡 ❓ `MIT` — LLM-driven evolutionary factor mining from research direction to backtested factors. ⚠️ No LICENSE file; MIT appears only on a README badge and a pyproject classifier.
- [AlphaGen](https://github.com/ICT-FinD-Lab/alphagen) 🟡 ❓ no license — RL agent generating formulaic alpha factor sets on Qlib, with LLM module. ⚠️ No LICENSE file in the repository; reinforcement learning core, LLM module added later.

#### Prediction markets

- [Kalshi AI Trading Bot](https://github.com/ryanfrigo/kalshi-ai-trading-bot) [⚡](https://github.com/ryanfrigo/kalshi-ai-trading-bot/blob/5d7b70addcc61a1cc1f64f1025f3386888a210b7/README.md?plain=1#L212-L215) — Kalshi trading toolkit with an edge audit, MCP server and agent tools. ⚠️ Own forward verdict over 55 trades reports no measured edge.
- [Oracle3](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent) [⚡](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent/blob/8b2aa9901eeeb2ef5e4f349fbbe5e39b3e43eecb/README.md?plain=1#L24-L27) — Prediction-market agent toolkit for Kalshi and Polymarket with paper and live execution. ⚠️ Claims only; no backtest or record disclosed.
- [Kalshi Trading Bot CLI](https://github.com/OctagonAI/kalshi-trading-bot-cli) [⚡](https://github.com/OctagonAI/kalshi-trading-bot-cli/blob/fcba2ff115de7cf736b51a0b5611ee7ef709142e/README.md?plain=1#L189-L191) — CLI that estimates Kalshi market probabilities and sizes trades with fractional Kelly. ⚠️ Places real Kalshi orders; start with its paper ledger or Kalshi's demo environment; no performance record.

#### Essential reading

- [FinRobot: An Open-Source AI Agent Platform for Financial Applications using Large Language Models](https://arxiv.org/abs/2405.14767) — Hongyang Yang et al., 2024 · 📖 read in full. FinRobot whitepaper: layered platform for financial LLM agents (Smart Scheduler, financial chain-of-thought). Section 5 shows two applications with sample outputs, no return metrics.
- [R&D-Agent-Quant: A Multi-Agent Framework for Data-Centric Factors and Model Joint Optimization](https://arxiv.org/abs/2505.15155) — Yuante Li et al., 2025 · 🗂️ method card. RD-Agent(Q): multi-agent loop that proposes, implements and evaluates factors and models for quant research.
- 𝕏 [AI Hedge Fund 2.0 is now live](https://x.com/virattt/status/2075666117293658374) — Virat Singh (@virattt), 2026-07. The redesign of a popular repository: investor agents do the research, quant models make the trades, and every call is explained. A practitioner moving away from letting the LLM size or execute trades.
<!-- /gen:directory -->

## Surveys

<!-- gen:surveys -->
- [Large Language Models in Finance: A Survey](https://arxiv.org/abs/2311.10723) — Yinheng Li et al., 2023 · 🗂️ method card. Practical survey of LLMs in finance: zero-shot use, fine-tuning, custom training.
- [A Survey of Large Language Models for Financial Applications: Progress, Prospects and Challenges](https://arxiv.org/abs/2406.11903) — Yuqi Nie et al., 2024 · 🔖 abstract only. Survey of LLM applications in finance with prospects and challenges.
- [From Deep Learning to LLMs: A survey of AI in Quantitative Investment](https://arxiv.org/abs/2503.21422) — Bokai Cao et al., 2025 · 🔖 abstract only. Survey of AI in quantitative investment from hand-crafted features through deep learning to LLM agents, using alpha strategies as the running example.
- [The New Quant: A Survey of Large Language Models in Financial Prediction and Trading](https://arxiv.org/abs/2510.05533) — Weilong Fu, 2025 · 🔖 abstract only. Task-centered taxonomy of LLMs for return prediction and trading, built on 50+ primary studies.
- [Agentic Trading: When LLM Agents Meet Financial Markets](https://arxiv.org/abs/2605.19337) — Yihan Xia et al., 2026 · 🗂️ method card. Survey organizing agentic trading by architecture, capability and adaptation.
- [Agentic Quantitative Trading: A Survey of Workflows, Systems, and Evaluation](https://arxiv.org/abs/2608.31041) — Fengrui Hua et al., 2026 · 🔖 abstract only. Survey of agentic quantitative trading across five stages (factor mining, signal discovery, portfolio construction, order execution, risk management), covering system architecture, coordination and adaptation, and comparing benchmarks for strategy construction, offline trading, live evaluation and reliability. Limit: Finds that systems remain concentrated on signal discovery, and that strong model or forecasting capability does not reliably translate into trading performance under live conditions and reliability controls.
- [Artificial Intelligence in Equity and Crypto Markets: Progress, Profitability Evidence, and the Limits of Automated Investing](https://arxiv.org/abs/2609.04917) — Linsen Zhu et al., 2026 · 🔖 abstract only. Critical review of public research through 31 August 2026 on AI in listed equities, ETFs and crypto markets, organized as an alpha-translation chain from point-in-time information to risk-adjusted returns after costs. Limit: Concludes that within the public evidence examined, no general AI architecture is shown to deliver persistent, cross-regime, capacity-aware net alpha, and that audited live-capital records are few.
<!-- /gen:surveys -->

## Guides and deep dives

| Page | One line |
|---|---|
| [First principles](docs/00-first-principles.md) | Seven statements any trading system, LLM or not, has to satisfy. |
| [The stack](layers/README.md) | Five layers, the question each answers, and how entries are placed. |
| [Evidence ladder](docs/02-evidence-ladder.md) | L0 to L4: how far someone else can inspect a claim. |
| [Lists compared](docs/03-lists-compared.md) | What four popular lists cover, and what they miss. |
| [Fair evaluation](docs/04-fair-evaluation.md) | Same data, same model, same budget, a single-call baseline. |
| [Claim audit](docs/05-claim-audit.md) | Where papers and repositories did not line up, with versions. |
| [Reading a backtest](docs/06-reading-a-backtest.md) | Error bars, record length, selection bias. |
| [Methodology](docs/07-methodology.md) | How the catalog was built and what a program checks. |
| Deep dives | [TradingAgents](docs/teardowns/tradingagents.md) · [FinRobot](docs/teardowns/finrobot.md) · [FinMem](docs/teardowns/finmem.md) · [ContestTrade](docs/teardowns/contesttrade.md) · [FinRL-X](docs/teardowns/finrl-x.md), each read down to the code at a named commit. |
| [Component matrix](docs/components.md) | 16 common components side by side: runtime, interface, inputs and outputs, keys, order authority, with cross-layer recipes. |
| [Full catalog](docs/catalog/projects.md) · [All papers](docs/catalog/papers.md) | Flat tables with stars, evidence grades and longer notes. |
| [Method cards](docs/cards/index.md) | Machine-extracted paper summaries; every field is backed by a quote a program found in the paper. |

## Lab

Tools for checking claims yourself. Python 3.11 or newer; everything except the card extraction uses only the standard library.

```bash
python -m tools.evalkit se --sr 5.6 --years 0.25            # standard error of a reported Sharpe
python -m tools.evalkit min-record --sr 1.0                 # years of record before a Sharpe separates from zero
python -m tools.evalkit diff-years --delta 0.5 --sr-low 0.5 --rho 0.9   # years to tell two agents apart
python -m tools.evalkit card-template                       # the report card an evaluation should publish
python tools/verify.py all                                  # re-resolve every arXiv id and repository (needs network)
```

- [`tools/evalkit`](tools/evalkit/): Sharpe error bars, minimum record length, deflated Sharpe, paired bootstrap, budget ledger.
- [`tools/extract`](tools/extract/): makes the method cards, one Claude API call per paper; a program drops any field whose quote is not in the paper.

## Timeline

The timeline records events that changed how people build or judge agentic trading systems: papers, protocols, benchmarks, regulation and broker access, not only order execution. The newest three are below.

<!-- gen:recent -->
- **2026-10** · [Interactive Brokers lets agents trade without per-order approval](https://www.interactivebrokers.com/en/general/about/mediaRelations/10-21-26.php): A global broker let connected AI place orders without per-trade approval, inside a separately funded AI Partition, under the client's instructions and the broker's funding, account and eligibility limits. Approval moved from each order to instructions and limits fixed before trading starts.
- **2026-10** · [Alpaca brings paper trading to ChatGPT](https://alpaca.markets/blog/paper-trading-and-live-portfolio-monitoring-now-available-in-chatgpt-with-alpaca/): A broker offered paper orders and read-only live accounts inside a general chat app. Order authority is split by mode: the live plugin cannot submit, modify or cancel orders.
- **2026-07** · [Interactive Brokers opens its MCP server to any MCP client](https://www.interactivebrokers.com/en/general/about/mediaRelations/7-28-26.php): A global broker let any MCP-compatible agent connect to a client's account once the client authorizes it on the broker's own login screen. Each trade instruction still needs the client's review before it becomes an order.

Last checked for new events 2026-12-09.
<!-- /gen:recent -->

[Full timeline, from FinRL (2020) to today →](docs/milestones.md)

## Related lists

Lists this one was built from and compared against ([comparison](docs/03-lists-compared.md)). For general quant tooling without an agent component, see [awesome-quant](https://github.com/wilsonfreitas/awesome-quant).

<!-- gen:related -->
- [LLMQuant awesome-trading-agents](https://github.com/LLMQuant/awesome-trading-agents) — Link list of trading-agent repos and tooling (116 distinct GitHub repos besides itself and 3 arXiv links, by our link count).
- [Awesome-LLM-Quantitative-Trading-Papers](https://github.com/Tom-roujiang/Awesome-LLM-Quantitative-Trading-Papers) — Paper list for LLM quant trading (37 arXiv links and 12 GitHub repos, by our link count).
- [awesome-open-source-trading](https://github.com/WallStreetPete/awesome-open-source-trading) — Largest list: 470 distinct GitHub repos and 94 arXiv links by our link count, including its JSON data files.
- [trading-agents (formerly awesome-llm-trading-agents)](https://github.com/bettyguo/trading-agents) — Mixed list of repos and papers with per-entry files (37 GitHub repos and 33 arXiv links, by our link count).
<!-- /gen:related -->

## How this list is curated

- **A source check, not a performance check.** Each repository was read at a named commit, including its README, its license file and the lines that decide whether it can place orders. That says what a repository contains, not that its strategy works or that any return is real. Installing a project and running it end to end are stronger claims, made only where a page says so ([component matrix](docs/components.md)).
- **Clear boundary.** In scope: public repositories and published work where an LLM or agent researches, decides or trades, and the data, execution and harness infrastructure such systems are built on. Out of scope: general quant libraries with no agent interface (see [awesome-quant](https://github.com/wilsonfreitas/awesome-quant)), closed products, and signal-selling.
- **Admission.** A repository needs released code, a readable README and a distinct use. Announced-but-empty repositories wait on the layer page's watchlist; archived or deprecated ones move to an archive section.
- **Licenses are classified, not assumed.** The license file is read as text and every repository is marked open, mixed (🧩), restricted (🔒) or unclear (❓); the headline counts them separately, and this list never calls the whole collection open source: "repository" means the code is public, nothing more.
- **Every entry carries its limit.** The one line that would change your decision: setup needs, simulation-only behaviour, order authority, missing data, an unusual license.
- **Collected is not read.** Papers are marked by read depth (📖 read in full, 🗂️ method card, 🔖 abstract only); repositories by read depth too (🔬 deep dive or README and code skim).
- **Evidence you can click.** On the layer pages, each entry links the commit it was checked at (🔍). Order authority (⚡ 📝), unclear or restricted licenses and maintenance declarations link to the exact lines at that commit; DEMO or read-only modes are not called paper trading.
- **Dated and re-checked.** Two different dates, kept apart. A weekly job re-resolves every paper, repository, article and evidence link and publishes what moved ([latest report](https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml), also the *Source check* badge above). The check date on an entry is the day a person last read that repository at the linked commit; a passing job never advances it. Activity is computed from the last commit as of that date, so a stale check looks stale.
- **Data first.** Everything above is generated from [`catalog/`](catalog/) by [`tools/build.py`](tools/build.py), in English and Chinese from the same entries, and CI fails when a page is stale. Details: [methodology](docs/07-methodology.md).

## Contributing

Suggestions and corrections are welcome. The shortest path is an [issue](https://github.com/orangejustin/awesome-agentic-trading/issues/new/choose) with a link and one sentence; see [CONTRIBUTING.md](CONTRIBUTING.md) for the entry template and admission rules.

## License

[MIT](LICENSE) for the text and tools in this repository. Linked papers and repositories keep their own licenses.
