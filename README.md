<h1 align="center">Awesome Agentic Trading</h1>

<h3 align="center">Check a trading agent before you trust it.</h3>

<p align="center">Repositories, papers and posts on LLM agents that research markets, decide and trade, each repository read at a pinned commit and marked with its license, whether it can send real orders, and its main limit.</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/ci.yml"><img src="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml"><img src="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml/badge.svg" alt="Source check"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/commits/main"><img src="https://img.shields.io/github/last-commit/orangejustin/awesome-agentic-trading?label=updated&color=dfe6da&labelColor=5e5c56" alt="Last updated"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-dfe6da?labelColor=5e5c56" alt="MIT license"></a>
</p>

<p align="center"><sub><!-- gen:headline -->117 repositories (99 open source · 7 mixed or restricted license · 11 license unclear) · 89 papers · 49 articles and posts · 5 deep dives<!-- /gen:headline --> · <a href="#how-this-list-is-curated">how entries are checked</a></sub></p>

<p align="center">
  <b><a href="#start-here">Start here</a></b> &nbsp;·&nbsp;
  <b><a href="#directory">Directory</a></b> &nbsp;·&nbsp;
  <b><a href="#guides-and-deep-dives">Guides</a></b> &nbsp;·&nbsp;
  <b><a href="CONTRIBUTING.md">Contribute</a></b>
  <br>
  <b>English</b> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a>
</p>

> [!WARNING]
> Research and education only, not financial advice. Tools marked ⚡ can place real orders; start them read-only or on a paper account where one exists. Being listed does not mean a project is profitable or production-ready.

## Contents

- [Start here](#start-here)
- [What the evidence shows](#what-the-evidence-shows)
- [Directory](#directory): [Data](#1-data-layer-what-the-agent-sees) · [Agent](#2-agent-layer-how-it-thinks) · [Execution](#3-execution-layer-how-it-acts) · [Harness](#4-harness-layer-how-you-run-test-and-trust-it) · [Application](#5-application-layer-what-you-build-with-it)
- [Guides and deep dives](#guides-and-deep-dives)
- [Timeline](#timeline)
- [Surveys](#surveys)
- [Related lists](#related-lists)
- [How this list is curated](#how-this-list-is-curated)
- [Contributing](#contributing)

## Start here

| You want to | Start with | Layer |
|---|---|---|
| Study a multi-agent "trading firm" that debates a stock | [TradingAgents v0.7](https://github.com/TauricResearch/TradingAgents/tree/0.7.x), [ContestTrade](https://github.com/FinStep-AI/ContestTrade) | Agent |
| Research a company and write a report whose numbers come from code | [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) | Application |
| Give an agent market data | [OpenBB](https://github.com/openbq-org/OpenBB), [Yahoo Finance MCP](https://github.com/Alex2Yang97/yahoo-finance-mcp), [Massive MCP Server](https://github.com/massive-com/mcp_massive) | Data |
| Let an agent place orders, safely first | [Alpaca MCP Server](https://github.com/alpacahq/alpaca-mcp-server) (paper by default), [tastytrade MCP](https://github.com/tastytrade/tastytrade-mcp) (read-only or sandbox mode) | Execution |
| Benchmark or stress-test a trading agent | [DeepFund](https://github.com/HKUSTDial/DeepFund), [Live Trade Bench](https://github.com/ulab-uiuc/live-trade-bench), [TradeTrap](https://github.com/Yanlewen/TradeTrap) | Harness |
| Judge a backtest someone shows you | [Reading a backtest](docs/06-reading-a-backtest.md) and the [Lab tools](docs/lab.md) | Harness |

## What the evidence shows

- **We could not regenerate any headline trading result.** At the commits we inspected, the three agentic systems we read that publish a trading table (TradingAgents, FinMem, ContestTrade) do not ship the complete code and data needed to reproduce it. That describes those repositories at those commits, not everything anyone has tried: the one independent rerun we know of, FINSABER's of FinMem, found much lower returns ([claim audit](docs/05-claim-audit.md)).
- **Headline Sharpe ratios come from a few months.** Three months of data leaves a standard error of about 2 on a Sharpe ratio, so a 95% interval roughly ±4 wide. An observed Sharpe of 1 needs about 2.7 years just to clear a 95% test against zero, and detecting a true Sharpe of 1 with 80% probability takes about six years ([reading a backtest](docs/06-reading-a-backtest.md)).
- **Architecture comparisons rarely control for spend.** TradingAgents makes eleven or more model calls per decision and is compared with rule-based baselines, not with one call to the same model ([fair evaluation](docs/04-fair-evaluation.md)).
- **The popular lists barely overlap.** Four of them link 584 repositories between them, and none appears in all four ([lists compared](docs/03-lists-compared.md)).

## Directory

<p align="center"><img src="assets/stack.svg" alt="The five layers of an agentic trading stack" width="100%"></p>

Data, Agent and Execution form the pipeline (see, think, act). The Harness wraps all three and is how you run, test and trust them. Applications sit on top. [How entries are placed →](layers/README.md#how-entries-are-placed)

<!-- gen:stack -->
| Layer | The question it answers | Repos | Papers | Articles |
|---|---|---|---|---|
| [1. Data layer](layers/data.md) | What did the agent know, and when did it know it? | 26 | 6 | 7 |
| [2. Agent layer](layers/agent.md) | Given the signals, what is the call, and how is it argued? | 12 | 26 | 3 |
| [3. Execution layer](layers/execution.md) | How does a decision become a fill, safely? | 27 | 3 | 13 |
| [4. Harness layer](layers/harness.md) | Is the result real, and would we notice if it stopped being real? | 28 | 35 | 16 |
| [5. Application layer](layers/application.md) | What end-to-end job does it do for a user? | 24 | 12 | 10 |
<!-- /gen:stack -->

Each topic below shows up to five picks, one line each. Every repository, its main limit, the commit we checked and the lines behind each mark are on the layer pages. General quant libraries with no agent interface are out of scope; [awesome-quant](https://github.com/wilsonfreitas/awesome-quant) covers them.

**Legend:** ⚡ can place real orders · 📝 paper trading only · ⚪ dormant or no longer maintained · ❓ license unclear, mixed or restricted · 🔬 our deep dive. The layer pages carry the full legend.

<!-- gen:directory -->
### 1. Data layer: what the agent sees

[All 26 repositories, with limits and evidence →](layers/data.md)

#### Market, macro and crypto data

- [OpenBB](https://github.com/openbq-org/OpenBB) — Open data-integration platform serving market and economic data to Python and agents.
- [CoinGecko MCP Server](https://github.com/coingecko/coingecko-typescript) — CoinGecko's official MCP server: crypto prices, markets and on-chain DEX data through SDK code the agent writes.
- [dbn-go (Databento MCP servers)](https://github.com/NimbleMarkets/dbn-go) — Go tools for Databento with two MCP servers: metadata and cost lookups, and market data cached for SQL.
- [fred-mcp-server](https://github.com/stefanoamorelli/fred-mcp-server) — MCP server for the 800,000+ FRED economic series, with ALFRED vintage options.
- [AKShare](https://github.com/akfamily/akshare) — Public Chinese and global market, macro and news data into pandas, with an llms.txt for LLMs.

#### News, filings and options flow

- [edgartools](https://github.com/dgunning/edgartools) — SEC EDGAR filings as typed Python objects and DataFrames, with an MCP server for agents.
- [FinBERT](https://github.com/ProsusAI/finBERT) [❓](https://github.com/ProsusAI/finBERT/blob/3b4bfed383a8bb6b013db2f1ce9c766ff5100d24/LICENSE) — BERT fine-tuned to label financial sentences positive, negative or neutral.
- [Unusual Whales MCP (official)](https://github.com/unusual-whales/unusual-whales-official-mcp) — Unusual Whales' official MCP server: options flow, dark pool, Greek exposure, congress and insider trades.
- [Agent-Reach](https://github.com/Panniantong/Agent-Reach) — CLI that gives a coding agent read access to X, Reddit, Xiaohongshu, Xueqiu, video subtitles and more.
- [OpenCLI](https://github.com/jackwener/OpenCLI) — Browser-automation CLI that turns websites into JSON commands for agents, through your logged-in Chrome.
- [3 more →](layers/data.md#news-and-web-text)

#### Data servers for agents (MCP)

- [TradingMCP](https://github.com/atilaahmettaner/tradingmcp) — Headless MCP server for quotes, options, smart-money reads, walk-forward backtests and news sentiment from Yahoo Finance, CoinGecko and Marketaux.
- [Financial Datasets MCP Server](https://github.com/financial-datasets/mcp-server) ⚪ — MCP server exposing Financial Datasets API financials, prices and company news.
- [Massive MCP Server](https://github.com/massive-com/mcp_massive) — First-party MCP server exposing the Massive (formerly Polygon.io) market-data API.
- [Yahoo Finance MCP](https://github.com/Alex2Yang97/yahoo-finance-mcp) — MCP server giving LLM clients Yahoo Finance prices, statements, options and news.
- [EODHD MCP Server](https://github.com/EodHistoricalData/EODHD-MCP-Server) — EODHD's MCP server: 88 tools for global EOD, intraday and tick prices, fundamentals, news and macro.
- [5 more →](layers/data.md#data-servers-for-agents-mcp)

#### Datasets and data validation

- [FNSPID](https://github.com/Zdong104/FNSPID_Financial_News_Dataset) [⚪](https://github.com/Zdong104/FNSPID_Financial_News_Dataset/blob/4054842ec476953b30ee874d4b7e8eea786a21fa/README.md?plain=1#L3) [❓](https://github.com/Zdong104/FNSPID_Financial_News_Dataset/blob/4054842ec476953b30ee874d4b7e8eea786a21fa/LICENSE) — Time-aligned financial news and prices for 4,775 S&P 500 companies, 1999-2023.
- [macro-time-machine (pitfred)](https://github.com/Nadimul96/macro-time-machine) [❓](https://github.com/Nadimul96/macro-time-machine/blob/cfd4fad55210da244f0ad67d40bfcc3b701bb3be/LICENSE) — Point-in-time FRED/ALFRED store: query a macro series exactly as it was published on a given day.
- [pandera](https://github.com/unionai-oss/pandera) — Schema and statistical checks for dataframes: fail fast on missing bars, bad types or out-of-range prices.

#### Official data MCPs (hosted, closed source)

- [aikstockdata MCP](https://aikstockdata.com/en/mcp) — aikstockdata's hosted MCP: Korean stocks' daily closes, DART filings with receipt times, earnings, and price moves after filings by filing type, with no account or key.
- [CoinMarketCap MCP](https://coinmarketcap.com/api/documentation/ai-agent-hub/mcp) — CoinMarketCap's hosted MCP: crypto quotes, market metrics, technical analysis, news and trending narratives, with an API key.
- [Dune MCP](https://docs.dune.com/docs/agents/mcp) — Dune's hosted MCP: find tables, then write and run DuneSQL over decoded on-chain data, paid for in API credits.
- [Equibles MCP (hosted)](https://equibles.com/docs/mcp) — Equibles' hosted MCP: searchable SEC filings and earnings-call transcripts, fundamentals, 13F, insider and congressional trades and prices for US and international listings.
- [Glassnode MCP Server](https://docs.glassnode.com/integrations-and-tools/glassnode-mcp-server) — Glassnode's hosted MCP, in beta: on-chain metrics for crypto assets, with 30 days of history when used without a key.
- [Kalshi MCP Server](https://docs.kalshi.com/getting_started/mcp) — Kalshi's hosted MCP: prediction-market prices, rules and order books, plus your positions once signed in; it places no orders.
- [Quiver Quantitative MCP](https://api.quiverquant.com/mcp-server/) — Quiver Quantitative's hosted MCP: congressional trades, lobbying, government contracts and Polymarket odds; insider and 13F data on the higher plan.
- [Twelve Data MCP Server (hosted)](https://twelvedata.com/docs/ai/mcp-server) — Twelve Data's hosted MCP: prices, technical indicators, fundamentals, ETFs, news and filings, signed in with a Twelve Data account.
- [Upstox MCP](https://upstox.com/developer/api-documentation/mcp-integration) — Upstox's hosted MCP: read-only access to holdings, orders, positions, mutual funds and funds; it cannot trade.

IBKR AI Integration (official MCP), Public MCP (hosted), Robinhood Trading MCP, Tradier MCP and Webull Cloud MCP belong here too and are listed under [Execution layer](#3-execution-layer-how-it-acts).
IBKR AI Integration (official MCP), OursMeme Perpetual DEX MCP and Robinhood Trading MCP belong here too and are listed under [Execution layer](#3-execution-layer-how-it-acts).

### 2. Agent layer: how it thinks

[All 12 repositories, with limits and evidence →](layers/agent.md)

#### Models and forecasting tools

- [FinGPT](https://github.com/AI4Finance-Foundation/FinGPT) — Open financial LLM project with data pipelines and LoRA fine-tuning recipes.
- [Qwen DianJin](https://github.com/aliyun/qwen-dianjin) — Alibaba Cloud hub for finance reasoning models, datasets and benchmarks.
- [FinCast](https://github.com/vincent05r/FinCast-fts) — Finance time-series foundation model (mixture-of-experts decoder) with zero-shot point and quantile forecasts.
- [Kronos](https://github.com/shiyu-coder/Kronos) — Foundation model for candlestick (OHLCV) sequences, with released checkpoints and fine-tuning scripts.
- [TimeCopilot](https://github.com/TimeCopilot/timecopilot) — LLM agent that cross-validates, picks and explains forecasts from statistical and foundation time-series models.

#### Multi-agent and single-agent designs

- [TradingAgents v0.7 (the paper's LangGraph framework)](https://github.com/TauricResearch/TradingAgents/tree/0.7.x) [🔬](docs/teardowns/tradingagents.md) — The paper's LangGraph trading firm on the 0.7.x branch: analyst and risk debates that end in five-tier ratings; the main branch is now a separate v1 research terminal.
- [QuantAgent / QuantHarness](https://github.com/Y-Research-SBU/QuantHarness) — LangGraph multi-agent technical-analysis system for short-horizon trading with web UI.
- [FinMem](https://github.com/pipiku915/FinMem-LLM-StockTrading) ⚪ [🔬](docs/teardowns/finmem.md) — Single LLM trading agent with risk persona and three-layer decaying memory.
- [ContestTrade](https://github.com/FinStep-AI/ContestTrade) [🔬](docs/teardowns/contesttrade.md) — Multi-agent framework where competing teams build text factors and trades, weighted by predicted Sharpe.

#### Decisions, risk and learned policies

- [FinRL](https://github.com/AI4Finance-Foundation/FinRL) [⚡](https://github.com/AI4Finance-Foundation/FinRL/blob/f99a934d06d30f4816c2d06b4fcf79ce76081f60/README.md?plain=1#L64) — Deep reinforcement learning library and tutorials for stock trading environments.
- [quant-agent](https://github.com/yebof/quant-agent) [⚡](https://github.com/yebof/quant-agent/blob/beb4f6b4ea3e843e83b3016a702d629251dc2dd9/config/settings.yaml#L9-L11) — Scheduled multi-agent US-equity trader whose entry stops and share counts are computed in code, with code limits on the LLM's exits.
- [TradeMemory Protocol](https://github.com/mnemox-ai/tradememory-protocol) [⚡](https://github.com/mnemox-ai/tradememory-protocol/blob/cb599bd3614560435670a7afaee44d1bb62ec507/src/tradememory/proxy/cli.py#L80-L93) — Trade memory plus a pre-trade brake that refuses agent orders breaking your own limits before Alpaca sees them.

### 3. Execution layer: how it acts

[All 27 repositories, with limits and evidence →](layers/execution.md)

#### Broker and venue tools for agents

- [CCXT (with ccxt-mcp)](https://github.com/ccxt/ccxt) [⚡](https://github.com/ccxt/ccxt/blob/4c78eaf0e4c209b75e55f2b173ebc772331b4148/mcp/README.md?plain=1#L19-L25) — Unified API for 100+ crypto exchanges, now with an official MCP server built around guardrails.
- [AgentKit](https://github.com/coinbase/agentkit) [⚡](https://github.com/coinbase/agentkit/blob/0d52c8da0e55102e6159892a92876d36ba61d76d/README.md?plain=1#L200-L204) — Gives an AI agent a crypto wallet and onchain actions: transfers, swaps, payments.
- [Alpaca MCP Server](https://github.com/alpacahq/alpaca-mcp-server) [⚡](https://github.com/alpacahq/alpaca-mcp-server/blob/9daa38cc41d2327467b8dd83cceb06b457074cbc/README.md?plain=1#L245-L258) — MCP server letting LLM clients query market data and place Alpaca orders.
- [Kraken CLI](https://github.com/krakenfx/kraken-cli) [⚡](https://github.com/krakenfx/kraken-cli/blob/981418e32c40f523628d0f359af729194fe936c7/README.md?plain=1#L116-L118) — Kraken's CLI and MCP server: live orders, funding and a built-in paper engine at live prices.
- [Polymarket MCP Server](https://github.com/caiovicentino/polymarket-mcp-server) [⚡](https://github.com/caiovicentino/polymarket-mcp-server/blob/c81ac99980b2afab21a2d739614bebc56c6f0532/README.md?plain=1#L184-L195) — MCP server exposing 45 tools for Polymarket discovery, trading and monitoring.
- [17 more →](layers/execution.md#broker-and-venue-tools-for-agents)

#### Trading engines and order pipelines

- [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) [⚡](https://github.com/nautechsystems/nautilus_trader/blob/32da20f640e4b52829265c56e9db6e7b46fa488f/README.md?plain=1#L61) — Event-driven engine running the same strategy code in backtest and live.
- [LEAN](https://github.com/QuantConnect/Lean) [⚡](https://github.com/QuantConnect/Lean/blob/2f0b9b5529c817569d452e5ccac4b1aee046e0e4/readme.md?plain=1#L97) — Event-driven algorithmic trading engine for research, backtesting and live trading.
- [FinRL-X (FinRL-Trading)](https://github.com/AI4Finance-Foundation/FinRL-Trading) [⚡](https://github.com/AI4Finance-Foundation/FinRL-Trading/blob/4409abe925c904e570be78ebfb5e77ac3491dff8/README.md?plain=1#L61) [🔬](docs/teardowns/finrl-x.md) — Weight-centric pipeline that backtests target weights and sends them to a broker.
- [Freqtrade](https://github.com/freqtrade/freqtrade) [⚡](https://github.com/freqtrade/freqtrade/blob/61ae2c7b71dd0fd681f2c6aef2e348e9e8504607/freqtrade/exchange/exchange.py#L1515) — Crypto trading bot with backtests, dry-run, REST API and Telegram control, and FreqAI including RL agents.
- [Monte](https://github.com/monad-xyz/monte) [⚡](https://github.com/monad-xyz/monte/blob/27607c6af3d07debf141205c92759735472234e0/README.md?plain=1#L204) — Rust and Python market-making framework: the same strategy loop in replay, simulation and live trading, with skills for coding agents.

#### Official broker MCPs (hosted, closed source)

- [IBKR AI Integration (official MCP)](https://www.interactivebrokers.com/support/faq/content/connecting-ibkr-account-ai-platform-1437187133) [⚡](https://www.interactivebrokers.com/support/faq/content/connecting-ibkr-account-ai-platform-1437187133) — Interactive Brokers' hosted MCP: approve each order yourself, or let the agent trade inside a capped AI Partition.
- [Public MCP (hosted)](https://public.com/mcp-trading) [⚡](https://public.com/mcp-trading) — Public's hosted MCP at mcp.public.com: live trades in US stocks, ETFs, options, crypto and bonds, not always confirmed one by one; separate from Public's open-source server that you run yourself.
- [OursMeme Perpetual DEX MCP](https://ours.meme/agent.md) [📝](https://ours.meme/baw.md?lang=en) — OursMeme's hosted BNB Chain perpetual DEX MCP (testnet): market data and bounded non-custodial order execution via session keys or Binance Agentic Wallet.
- [Robinhood Trading MCP](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/) [⚡](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/) — Robinhood's hosted MCP: trades only in a separate Agentic account, with an optional review step.
- [Tradier MCP](https://docs.tradier.com/brokerage-api/using-ai/tradier-mcp) [⚡](https://docs.tradier.com/brokerage-api/using-ai/tradier-mcp) — Tradier's hosted MCP: quotes, option chains and account data, with stock, option and bracket orders on a paper or live account chosen by token.
- [Webull Cloud MCP](https://developer.webull.com/apis/docs/AI-friendly-Resources/mcp/) [⚡](https://developer.webull.com/apis/docs/AI-friendly-Resources/mcp/) — Webull's hosted Cloud MCP: market data, account and watchlists; orders are instructions you confirm in the Webull app, unlike Webull's open-source server that you run yourself.

### 4. Harness layer: how you run, test and trust it

[All 28 repositories, with limits and evidence →](layers/harness.md)

#### Research environments and bias control

- [Qlib](https://github.com/microsoft/qlib) — Quant research platform with data layer, ML model zoo and backtest tooling.
- [Agentic Trading Lab](https://github.com/Open-Finance-Lab/AgenticTrading) [⚡](https://github.com/Open-Finance-Lab/AgenticTrading/blob/03f948ccebc6dfdcaa3a7a0a914b31ce92b07694/dashboard/backend/api/routers/robinhood_live.py#L1-L5) — Research platform to build, backtest and paper-trade LLM trading agents.
- [TradeTrap](https://github.com/Yanlewen/TradeTrap) — Fault-injection toolkit testing LLM trading agents against attacks and data manipulation.
- [FINSABER](https://github.com/waylonli/FINSABER) [⚡](https://github.com/waylonli/FINSABER/blob/e72c26206d08de2ffeab736b96878109f144040f/rl_traders/finrl/config.py#L75) — Bias-aware backtester for testing LLM investing strategies over decades and many symbols.
- [PineTS (with pinets-cli)](https://github.com/LuxAlgo/PineTS) — Runs Pine Script indicators and strategies in Node or the browser; pinets-cli returns JSON to agents.

#### Simulators and paper-trading gyms

- [FinRL-Meta](https://github.com/AI4Finance-Foundation/FinRL-Meta) [⚡](https://github.com/AI4Finance-Foundation/FinRL-Meta/blob/fabd0077c1b6cb07d52d6de04315859705884696/README.md?plain=1#L132) — Gym-style market environments and benchmarks for financial reinforcement learning.
- [StockAgent](https://github.com/MingyuJ666/Stockagent) [❓](https://github.com/MingyuJ666/Stockagent/tree/e2a9c052b81694067b1dbed4ccf39be9ab7f392c) — Simulated stock exchange where LLM investors trade under external factors.
- [polymarket-paper-trader](https://github.com/agent-next/polymarket-paper-trader) [📝](https://github.com/agent-next/polymarket-paper-trader/blob/55bb35b7956815c71f5fb58292b2d1e859abff05/README.md?plain=1#L13) — Paper-trading gym for agents on live Polymarket order books with MCP server.
- [MarS](https://github.com/microsoft/MarS) — Order-level market simulator driven by a generative order model, from Microsoft.
- [QFinZero](https://github.com/CityU-MLO/qfinzero) — Self-hosted trading environment for LLM agents: time-locked data, news and a paper broker over MCP.
- [1 more →](layers/harness.md#simulators-and-paper-trading-gyms)

#### Benchmarks, arenas and forward records

- [AI-Trader](https://github.com/HKUDS/AI-Trader) [📝](https://github.com/HKUDS/AI-Trader/blob/666806ce8485c6ed63e4698b03068bd6482f7d86/README.md?plain=1#L122) [❓](https://github.com/HKUDS/AI-Trader/blob/666806ce8485c6ed63e4698b03068bd6482f7d86/README.md?plain=1#L11) — Agent-native trading platform and live leaderboard where outside AI agents trade.
- [LLM Trading Lab](https://github.com/LuckyOne7777/LLM-Trading-Lab) [❓](https://github.com/LuckyOne7777/LLM-Trading-Lab/tree/589c92abe36616e3495cc46c05019d2c451c566f) — Logged six-month live experiment of ChatGPT managing a real-money micro-cap portfolio.
- [PIXIU / FinBen](https://github.com/The-FinAI/PIXIU) — Open financial LLM FinMA with instruction data and FinBen evaluation suite.
- [DeepFund](https://github.com/HKUSTDial/DeepFund) — Live arena benchmarking LLM fund managers on post-cutoff market data.
- [StockBench](https://github.com/ChenYXxxx/stockbench) ⚪ — Backtest benchmark: an LLM agent runs a 20-stock Dow portfolio for months on post-2024 data.
- [5 more →](layers/harness.md#benchmarks-arenas-and-forward-records)

#### Agent harness: loops, evals, traces and state

- [Harbor](https://github.com/harbor-framework/harbor) — Containerized agent evaluation: tasks, independent verifiers that write rewards, benchmarks and RL rollouts.
- [Harness²](https://github.com/google-research/harness2) — Research framework that tunes an agent's harness (prompts, tools, memory, skills) per task with weights fixed.
- [Langfuse](https://github.com/langfuse/langfuse) [❓](https://github.com/langfuse/langfuse/blob/c2cd4f9fa09437cfc9c0557622ea969b1822da67/LICENSE) — Self-hostable tracing, prompt management and evals for LLM apps and agents.
- [learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) — Step-by-step tutorial that builds a small coding-agent harness from scratch in Python.
- [Pi (with Pi Durable)](https://github.com/earendil-works/pi) — Minimal, hackable TypeScript agent harness; Pi Durable checkpoints each step so runs resume after a crash.
- [2 more →](layers/harness.md#agent-harness-loops-evals-traces-and-state)

### 5. Application layer: what you build with it

[All 24 repositories, with limits and evidence →](layers/application.md)

#### Research desks and reports

- [daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis) — Scheduled LLM stock reports for a multi-market watchlist, pushed to chat or email.
- [Claude for Financial Services](https://github.com/anthropics/financial-services) — Anthropic's reference agents, skills and data connectors for research, banking and fund work.
- [Dexter](https://github.com/virattt/dexter) [❓](https://github.com/virattt/dexter/blob/534f6be455523c5926eba72bdaf4f914555be5c9/README.md?plain=1#L190-L192) — Autonomous research agent that plans, calls financial-data tools, checks its own work and iterates.
- [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) [🔬](docs/teardowns/finrobot.md) — Equity-research agent platform where code computes figures and LLMs write narrative.
- [OpenAlice](https://github.com/TraderAlice/OpenAlice) [⚡](https://github.com/TraderAlice/OpenAlice/blob/91a316db2da9c6e4d15a9911c3d66e97af07fd24/README.md?plain=1#L98-L101) — Local workspace that gives Claude Code, Codex and other agents market tools and an approved order path.
- [7 more →](layers/application.md#research-desks-and-reports)

#### AI funds and portfolio managers

- [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund) [📝](https://github.com/virattt/ai-hedge-fund/blob/4b9a91e472baa05fe7c6fed0804fee8370b2fdb0/README.md?plain=1#L57) — LLM investor agents run paper funds on real market days, with historical backtest replay.
- [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) [⚡](https://github.com/HKUDS/Vibe-Trading/blob/9755ac94c1f5cc1582f6ae4e62aa041cee7f46ff/guides/capabilities.md?plain=1#L195-L197) — Personal trading-agent stack (CLI, MCP, web): research, backtests with run cards and validation, paper accounts and a reconciling live runner.
- [TradingAgents-CN](https://github.com/hsliuping/TradingAgents-CN) [📝](https://github.com/hsliuping/TradingAgents-CN/blob/7f7afac61695d599edb7b579af004c236d940aa2/README.md?plain=1#L106) [❓](https://github.com/hsliuping/TradingAgents-CN/blob/7f7afac61695d599edb7b579af004c236d940aa2/LICENSE) — Chinese A-share derivative of TradingAgents with web app, screening and paper trading.
- [QuantDinger](https://github.com/OpenByteInc/QuantDinger) [⚡](https://github.com/OpenByteInc/QuantDinger/blob/f9d7eba29f4c748a78bd2c1a02184e86ecb18a9f/README.md?plain=1#L457) — Self-hosted AI research, backtest and live-trading backend with an agent gateway and MCP server.
- [PRISM-INSIGHT](https://github.com/dragon1086/prism-insight) [⚡](https://github.com/dragon1086/prism-insight/blob/4a6560b44e2b2caf9854f6fae61643c69c2d6277/trading/domestic_stock_trading.py#L396-L403) — Multi-agent Korean and US stock analysis with Telegram reports and trading through Korea Investment & Securities.

#### Alpha factories (automated quant research)

- [RD-Agent](https://github.com/microsoft/RD-Agent) — Agent loop that proposes, implements and evaluates quant factor and model ideas.
- [QuantaAlpha](https://github.com/QuantaAlpha/QuantaAlpha) [❓](https://github.com/QuantaAlpha/QuantaAlpha/blob/b7ceb27b1001261d7a95b209a963664ae1f8ab23/README.md?plain=1#L17) — LLM-driven evolutionary factor mining from research direction to backtested factors.
- [AlphaGen](https://github.com/ICT-FinD-Lab/alphagen) [❓](https://github.com/ICT-FinD-Lab/alphagen/tree/259687e8f316994426416c530a94842a2fe6405e) — RL agent generating formulaic alpha factor sets on Qlib, with LLM module.
- [Alpha-R1](https://github.com/FinStep-AI/Alpha-R1) [❓](https://github.com/FinStep-AI/Alpha-R1/blob/5a55d35c2efb9157b5d58f869d2c8c1afb511768/README_en.md?plain=1#L196-L198) — RL-trained Qwen3-8B that picks which Alpha101 factors to use from text on factors and the market.
- [CosmosAlpha](https://github.com/wzhmtldswz/CosmosAlpha) — LLM alpha mining over a multi-relational factor graph, with an MCTS baseline in the same code.

#### Prediction markets

- [Oracle3](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent) [⚡](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent/blob/aab8fd71bed86418ed446c4b40e2b390ecd91382/README.md?plain=1#L24-L27) — Prediction-market agent toolkit for Kalshi and Polymarket with paper and live execution.
- [Kalshi Trading Bot CLI](https://github.com/OctagonAI/kalshi-trading-bot-cli) [⚡](https://github.com/OctagonAI/kalshi-trading-bot-cli/blob/fcba2ff115de7cf736b51a0b5611ee7ef709142e/README.md?plain=1#L189-L191) — CLI that estimates Kalshi market probabilities and sizes trades with fractional Kelly.
<!-- /gen:directory -->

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
| [Lab](docs/lab.md) | Command-line tools to check a claim yourself: Sharpe error bars, record length, a report card. |
| [Methodology](docs/07-methodology.md) | How the catalog was built and what a program checks. |
| Deep dives | [TradingAgents](docs/teardowns/tradingagents.md) · [FinRobot](docs/teardowns/finrobot.md) · [FinMem](docs/teardowns/finmem.md) · [ContestTrade](docs/teardowns/contesttrade.md) · [FinRL-X](docs/teardowns/finrl-x.md), each read down to the code at a named commit. |
| [Component matrix](docs/components.md) | 16 common components side by side: runtime, interface, inputs and outputs, keys, order authority, with cross-layer recipes. |
| [Full catalog](docs/catalog/projects.md) · [All papers](docs/catalog/papers.md) | Flat tables with evidence grades and longer notes. |
| [Method cards](docs/cards/index.md) | Machine-extracted paper summaries; every field is backed by a quote a program found in the paper. |

## Timeline

The timeline records events that changed how people build or judge agentic trading systems: papers, protocols, benchmarks, regulation and broker access, not only order execution. The newest three are below.

<!-- gen:recent -->
- **2026-10** · [Interactive Brokers lets agents trade without per-order approval](https://www.interactivebrokers.com/en/general/about/mediaRelations/10-21-26.php): A global broker let connected AI place orders without per-trade approval, inside a separately funded AI Partition, under the client's instructions and the broker's funding, account and eligibility limits. Approval moved from each order to instructions and limits fixed before trading starts.
- **2026-10** · [Alpaca brings paper trading to ChatGPT](https://alpaca.markets/blog/paper-trading-and-live-portfolio-monitoring-now-available-in-chatgpt-with-alpaca/): A broker offered paper orders and read-only live accounts inside a general chat app. Order authority is split by mode: the live plugin cannot submit, modify or cancel orders.
- **2026-07** · [Interactive Brokers opens its MCP server to any MCP client](https://www.interactivebrokers.com/en/general/about/mediaRelations/7-28-26.php): A global broker let any MCP-compatible agent connect to a client's account once the client authorizes it on the broker's own login screen. Each trade instruction still needs the client's review before it becomes an order.

Last checked for new events 2026-12-17.
<!-- /gen:recent -->

[Full timeline, from FinRL (2020) to today →](docs/milestones.md)

## Surveys

<details>
<summary>Surveys of LLMs in finance and agentic trading</summary>

<!-- gen:surveys -->
- [Large Language Models in Finance: A Survey](https://arxiv.org/abs/2311.10723) — Yinheng Li et al., 2023 · 🗂️ method card. Practical survey of LLMs in finance: zero-shot use, fine-tuning, custom training.
- [A Survey of Large Language Models for Financial Applications: Progress, Prospects and Challenges](https://arxiv.org/abs/2406.11903) — Yuqi Nie et al., 2024 · 🔖 abstract only. Survey of LLM applications in finance with prospects and challenges.
- [From Deep Learning to LLMs: A survey of AI in Quantitative Investment](https://arxiv.org/abs/2503.21422) — Bokai Cao et al., 2025 · 🔖 abstract only. Survey of AI in quantitative investment from hand-crafted features through deep learning to LLM agents, using alpha strategies as the running example.
- [The New Quant: A Survey of Large Language Models in Financial Prediction and Trading](https://arxiv.org/abs/2510.05533) — Weilong Fu, 2025 · 🔖 abstract only. Task-centered taxonomy of LLMs for return prediction and trading, built on 50+ primary studies.
- [Agentic Trading: When LLM Agents Meet Financial Markets](https://arxiv.org/abs/2605.19337) — Yihan Xia et al., 2026 · 🗂️ method card. Survey organizing agentic trading by architecture, capability and adaptation.
- [Agentic Quantitative Trading: A Survey of Workflows, Systems, and Evaluation](https://arxiv.org/abs/2608.31041) — Fengrui Hua et al., 2026 · 🔖 abstract only. Survey of agentic quantitative trading across five stages (factor mining, signal discovery, portfolio construction, order execution, risk management), covering system architecture, coordination and adaptation, and comparing benchmarks for strategy construction, offline trading, live evaluation and reliability. Limit: Finds that systems remain concentrated on signal discovery, and that strong model or forecasting capability does not reliably translate into trading performance under live conditions and reliability controls.
- [Artificial Intelligence in Equity and Crypto Markets: Progress, Profitability Evidence, and the Limits of Automated Investing](https://arxiv.org/abs/2609.04917) — Linsen Zhu et al., 2026 · 🔖 abstract only. Critical review of public research through 31 August 2026 on AI in listed equities, ETFs and crypto markets, organized as an alpha-translation chain from point-in-time information to risk-adjusted returns after costs. Limit: Concludes that within the public evidence examined, no general AI architecture is shown to deliver persistent, cross-regime, capacity-aware net alpha, and that audited live-capital records are few.
<!-- /gen:surveys -->

</details>

## Related lists

Lists this one was built from and compared against ([comparison](docs/03-lists-compared.md)).

<!-- gen:related -->
- [LLMQuant awesome-trading-agents](https://github.com/LLMQuant/awesome-trading-agents) — Link list of trading-agent repos and tooling (116 distinct GitHub repos besides itself and 3 arXiv links, by our link count).
- [Awesome-LLM-Quantitative-Trading-Papers](https://github.com/Tom-roujiang/Awesome-LLM-Quantitative-Trading-Papers) — Paper list for LLM quant trading (37 arXiv links and 12 GitHub repos, by our link count).
- [awesome-open-source-trading](https://github.com/WallStreetPete/awesome-open-source-trading) — Largest list: 470 distinct GitHub repos and 94 arXiv links by our link count, including its JSON data files.
- [trading-agents (formerly awesome-llm-trading-agents)](https://github.com/bettyguo/trading-agents) — Mixed list of repos and papers with per-entry files (37 GitHub repos and 33 arXiv links, by our link count).
<!-- /gen:related -->

## How this list is curated

- **A source check, not a performance check.** Each repository is read at a named commit: its README, its license file and the lines that decide whether it can place orders. That says what the code contains, not that a strategy works or that a return is real.
- **Every entry carries its limit and its evidence.** The layer pages give the one limit most likely to change your decision, the commit we checked, and links to the exact lines behind each order, license and maintenance mark.
- **Dated and re-checked.** A weekly job re-resolves every link and publishes what moved ([latest report](https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml)); the check date on an entry is the day a person last read it. Every page is generated from [`catalog/`](catalog/), and CI fails when one is stale.

Scope, admission rules and license classes: [methodology](docs/07-methodology.md) and [CONTRIBUTING.md](CONTRIBUTING.md).

## Contributing

Suggestions and corrections are welcome. The shortest path is an [issue](https://github.com/orangejustin/awesome-agentic-trading/issues/new/choose) with a link and one sentence; see [CONTRIBUTING.md](CONTRIBUTING.md) for the entry template and admission rules.

## License

[MIT](LICENSE) for the text and tools in this repository. Linked papers and repositories keep their own licenses.
