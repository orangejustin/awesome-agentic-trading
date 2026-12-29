<h1 align="center">Awesome Agentic Trading</h1>

<h3 align="center"><a name="check-a-trading-agent-before-you-trust-it"></a>交易智能体，先核查再信任。</h3>

<p align="center">收录研究市场、做决策和下单的 LLM 交易智能体的仓库、论文和文章；每个仓库都在固定的 commit 上读过，标明许可证、能否下真实订单，以及最主要的一条限制。</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/ci.yml"><img src="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml"><img src="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml/badge.svg" alt="来源核查"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/commits/main"><img src="https://img.shields.io/github/last-commit/orangejustin/awesome-agentic-trading?label=updated&color=dfe6da&labelColor=5e5c56" alt="最近更新"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-dfe6da?labelColor=5e5c56" alt="许可证：MIT"></a>
</p>

<p align="center"><sub><!-- gen:headline -->117 个仓库（99 个开源 · 7 个混合或受限许可 · 11 个许可待确认）· 89 篇论文 · 49 篇文章与帖子 · 5 个深度拆解<!-- /gen:headline --> · <a href="#收录原则">条目怎么核查</a></sub></p>

<p align="center">
  <b><a href="#从这里开始">从这里开始</a></b> &nbsp;·&nbsp;
  <b><a href="#项目目录">项目目录</a></b> &nbsp;·&nbsp;
  <b><a href="#指南与深度拆解">指南</a></b> &nbsp;·&nbsp;
  <b><a href="CONTRIBUTING.md">参与贡献</a></b>
  <br>
  <a href="README.md">English</a> · <b>简体中文</b> · <a href="README.zh-TW.md">繁體中文</a>
</p>

> [!WARNING]
> 仅供研究和学习，不构成投资建议。标 ⚡ 的工具能下真实订单；先用只读模式，有模拟盘的先用模拟账户。收录不代表项目能盈利，也不代表能直接用于生产。

<a name="contents"></a>

## 目录

- [从这里开始](#从这里开始)
- [证据说明了什么](#证据说明了什么)
- [项目目录](#项目目录)：[数据层](#1-data-layer-what-the-agent-sees) · [Agent 层](#2-agent-layer-how-it-thinks) · [执行层](#3-execution-layer-how-it-acts) · [Harness 层](#4-harness-layer-how-you-run-test-and-trust-it) · [应用层](#5-application-layer-what-you-build-with-it)
- [指南与深度拆解](#指南与深度拆解)
- [时间线](#时间线)
- [综述](#综述)
- [相关清单](#相关清单)
- [收录原则](#收录原则)
- [参与贡献](#参与贡献)

<a name="start-here"></a>

## 从这里开始

| 你想要 | 从这里开始 | 所在层 |
|---|---|---|
| 研究让多个智能体辩论个股的“交易公司” | [TradingAgents v0.7](https://github.com/TauricResearch/TradingAgents/tree/0.7.x)、[ContestTrade](https://github.com/FinStep-AI/ContestTrade) | Agent 层 |
| 研究一家公司并写报告，数字由代码算 | [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) | 应用层 |
| 给智能体接入行情数据 | [OpenBB](https://github.com/openbq-org/OpenBB)、[Yahoo Finance MCP](https://github.com/Alex2Yang97/yahoo-finance-mcp)、[Massive MCP Server](https://github.com/massive-com/mcp_massive) | 数据层 |
| 让智能体下单，但先把安全做好 | [Alpaca MCP Server](https://github.com/alpacahq/alpaca-mcp-server)（默认模拟盘）、[tastytrade MCP](https://github.com/tastytrade/tastytrade-mcp)（只读或沙箱模式） | 执行层 |
| 评测或压力测试交易智能体 | [DeepFund](https://github.com/HKUSTDial/DeepFund)、[Live Trade Bench](https://github.com/ulab-uiuc/live-trade-bench)、[TradeTrap](https://github.com/Yanlewen/TradeTrap) | Harness 层 |
| 判断别人给你看的回测是否可信 | [如何读回测](docs/06-reading-a-backtest.md)（英文）与[实验工具](docs/lab.md)（英文） | Harness 层 |

<a name="what-the-evidence-shows"></a>

## 证据说明了什么

- **论文主打的交易结果，我们一个也没能复现。** 我们读过三个公布了交易结果表的智能体系统（TradingAgents、FinMem、ContestTrade），在我们检查的 commit 上，三个仓库都没附上复现这张表所需的完整代码和数据。这只反映它们在那几个 commit 时的状态，不等于没人试过。我们知道的独立重跑只有一次，是 FINSABER 重跑 FinMem，得到的收益低得多（[论文与代码核对](docs/05-claim-audit.md)）。
- **论文主打的 Sharpe 只靠几个月的数据。** 只有三个月数据时，Sharpe 的标准误约为 2，95% 区间约为 ±4。若观测到的 Sharpe 为 1，要积累约 2.7 年记录，才能在 95% 置信水平上与零区分开；想以 80% 的把握检出真实 Sharpe 为 1，大约要六年（[如何读回测](docs/06-reading-a-backtest.md)）。
- **比较架构时，很少有人把成本拉平。** TradingAgents 每做一个决策要调用模型 11 次以上，对照组却是规则基线，而不是同一个模型调用一次（[公平评测](docs/04-fair-evaluation.md)）。
- **几个热门清单几乎不重合。** 四个清单一共链接了 584 个仓库，没有一个仓库是四个清单都收了的（[清单对比](docs/03-lists-compared.md)）。


<a name="directory"></a>

## 项目目录

<p align="center"><img src="assets/stack.zh-CN.svg" alt="智能体交易系统的五层结构" width="100%"></p>

数据层、Agent 层、执行层是主流程，分别对应看、想、做。Harness 层套在这三层外面，管的是怎么运行、怎么测试，以及能不能信任它们；应用层在最上面。[条目怎么归层 →](layers/README.md#how-entries-are-placed)

<!-- gen:stack -->
| 层 | 回答的问题 | 仓库 | 论文 | 文章 |
|---|---|---|---|---|
| [1. 数据层](layers/data.md) | 智能体知道什么？什么时候知道的？ | 26 | 6 | 7 |
| [2. Agent 层](layers/agent.md) | 看到信号之后，它得出什么结论，理由是什么？ | 12 | 26 | 3 |
| [3. 执行层](layers/execution.md) | 决策如何安全地变成成交？ | 27 | 3 | 13 |
| [4. Harness 层](layers/harness.md) | 结果是真的吗？一旦失效，我们能及时发现吗？ | 28 | 35 | 16 |
| [5. 应用层](layers/application.md) | 它替用户端到端完成哪些工作？ | 24 | 12 | 10 |
<!-- /gen:stack -->

下面每个主题最多列五个项目，各占一行。全部仓库、每个仓库最主要的限制、核验用的 commit，以及每个标记依据的原文行，都在各层的分层页上（英文）。没有智能体接口的通用量化库不在收录范围内，可以看 [awesome-quant](https://github.com/wilsonfreitas/awesome-quant)。

**图例：** ⚡ 能下真实订单 · 📝 只能模拟交易 · ⚪ 停更或不再维护 · ❓ 许可证待确认、混合或受限 · 🔬 我们做过深度拆解。完整图例在分层页上。

<!-- gen:directory -->
<a name="1-data-layer-what-the-agent-sees"></a>

### 1. 数据层：智能体看到什么

[全部 26 个仓库，附限制和证据 →](layers/data.md)

<a name="market-macro-and-crypto-data"></a>

#### 行情、宏观与加密货币数据

- [OpenBB](https://github.com/openbq-org/OpenBB)：面向 Python 与 AI 智能体的开放金融数据集成平台。
- [CoinGecko MCP Server](https://github.com/coingecko/coingecko-typescript)：CoinGecko 官方 MCP 服务：加密货币价格、市场和链上 DEX 数据，由智能体编写 SDK 代码来取数。
- [dbn-go (Databento MCP servers)](https://github.com/NimbleMarkets/dbn-go)：Databento 的 Go 工具集，带两个 MCP 服务：一个查元数据和费用，一个把行情数据缓存到本地供 SQL 查询。
- [fred-mcp-server](https://github.com/stefanoamorelli/fred-mcp-server)：FRED 的 MCP 服务：80 多万条经济数据序列，可按 ALFRED 历史版本取数。
- [AKShare](https://github.com/akfamily/akshare)：把中国及全球公开行情、宏观与新闻数据取成 pandas，附面向 LLM 的 llms.txt。

<a name="news-filings-and-options-flow"></a>

#### 新闻、监管披露与期权资金流

- [edgartools](https://github.com/dgunning/edgartools)：把 SEC EDGAR 公告转成 Python 对象与 DataFrame，并提供面向智能体的 MCP 服务。
- [FinBERT](https://github.com/ProsusAI/finBERT) [❓](https://github.com/ProsusAI/finBERT/blob/3b4bfed383a8bb6b013db2f1ce9c766ff5100d24/LICENSE)：在金融文本上微调的 BERT，把句子判为正面、负面或中性。
- [Unusual Whales MCP (official)](https://github.com/unusual-whales/unusual-whales-official-mcp)：Unusual Whales 官方 MCP 服务：期权资金流、暗池成交、希腊值敞口、国会议员和内部人交易。
- [Agent-Reach](https://github.com/Panniantong/Agent-Reach)：让编程智能体读取 X、Reddit、小红书、雪球、视频字幕等平台的命令行工具。
- [OpenCLI](https://github.com/jackwener/OpenCLI)：把网站变成 JSON 命令的浏览器自动化命令行，通过已登录的 Chrome 为智能体取数。
- [另有 3 个 →](layers/data.md#news-and-web-text)

<a name="data-servers-for-agents-mcp"></a>

#### 面向智能体的数据服务（MCP）

- [TradingMCP](https://github.com/atilaahmettaner/tradingmcp)：无界面 MCP 服务：行情、期权、主力资金解读、滚动回测与新闻情绪，数据来自 Yahoo Finance、CoinGecko 与 Marketaux。
- [Financial Datasets MCP Server](https://github.com/financial-datasets/mcp-server) ⚪：MCP 服务器，提供 Financial Datasets API 的财务、价格和新闻数据。
- [Massive MCP Server](https://github.com/massive-com/mcp_massive)：Massive（原 Polygon.io）行情 API 的官方 MCP 服务器。
- [Yahoo Finance MCP](https://github.com/Alex2Yang97/yahoo-finance-mcp)：为 LLM 客户端提供 Yahoo Finance 数据的 MCP 服务器。
- [EODHD MCP Server](https://github.com/EodHistoricalData/EODHD-MCP-Server)：EODHD 的 MCP 服务：88 个工具，覆盖全球日线、分钟线与逐笔行情、基本面、新闻和宏观。
- [另有 5 个 →](layers/data.md#data-servers-for-agents-mcp)

<a name="datasets-and-data-validation"></a>

#### 数据集与数据校验

- [FNSPID](https://github.com/Zdong104/FNSPID_Financial_News_Dataset) [⚪](https://github.com/Zdong104/FNSPID_Financial_News_Dataset/blob/4054842ec476953b30ee874d4b7e8eea786a21fa/README.md?plain=1#L3) [❓](https://github.com/Zdong104/FNSPID_Financial_News_Dataset/blob/4054842ec476953b30ee874d4b7e8eea786a21fa/LICENSE)：4,775 家标普 500 公司在 1999–2023 年间按时间对齐的新闻与价格数据。
- [macro-time-machine (pitfred)](https://github.com/Nadimul96/macro-time-machine) [❓](https://github.com/Nadimul96/macro-time-machine/blob/cfd4fad55210da244f0ad67d40bfcc3b701bb3be/LICENSE)：FRED/ALFRED 时点数据库：按某一天实际发布的版本查询宏观序列。
- [pandera](https://github.com/unionai-oss/pandera)：数据框的模式与统计校验：缺 K 线、类型错误、价格越界时立即失败。

<a name="official-data-mcps-hosted-closed-source"></a>

#### 数据商官方 MCP（托管、闭源）

- [aikstockdata MCP](https://aikstockdata.com/en/mcp)：aikstockdata 官方托管的 MCP：韩国股票的每日收盘价、带受理时间的 DART 公告、财报，以及按公告种类统计的公告后股价表现；不需要账户或密钥。
- [CoinMarketCap MCP](https://coinmarketcap.com/api/documentation/ai-agent-hub/mcp)：CoinMarketCap 官方托管的 MCP：加密资产报价、市场指标、技术分析、新闻和热门叙事，需要 API key。
- [Dune MCP](https://docs.dune.com/docs/agents/mcp)：Dune 官方托管的 MCP：查找数据表，对解码后的链上数据编写并运行 DuneSQL，按 API 额度计费。
- [Equibles MCP (hosted)](https://equibles.com/docs/mcp)：Equibles 官方托管的 MCP：可搜索的 SEC 文件和财报电话会议记录、基本面、13F 持仓、内部人和国会议员交易，以及美国和国际上市股票的价格。
- [Glassnode MCP Server](https://docs.glassnode.com/integrations-and-tools/glassnode-mcp-server)：Glassnode 官方托管的 MCP（测试版）：加密资产的链上指标，不用 key 时只有 30 天历史。
- [Kalshi MCP Server](https://docs.kalshi.com/getting_started/mcp)：Kalshi 官方托管的 MCP：预测市场的价格、规则和订单簿，登录后还能读自己的持仓；不能下单。
- [Quiver Quantitative MCP](https://api.quiverquant.com/mcp-server/)：Quiver Quantitative 官方托管的 MCP：国会议员交易、游说、政府合同和 Polymarket 赔率；内部人交易和 13F 数据要更高一档的方案。
- [Twelve Data MCP Server (hosted)](https://twelvedata.com/docs/ai/mcp-server)：Twelve Data 官方托管的 MCP：价格、技术指标、基本面、ETF、新闻和监管文件，用 Twelve Data 账户登录。
- [Upstox MCP](https://upstox.com/developer/api-documentation/mcp-integration)：Upstox 官方托管的 MCP：只读访问持仓、订单、头寸、共同基金和资金；不能交易。

IBKR AI Integration (official MCP)、Public MCP (hosted)、Robinhood Trading MCP、Tradier MCP、Webull Cloud MCP 也属于这一层，列在[执行层](#3-execution-layer-how-it-acts)。
IBKR AI Integration (official MCP)、OursMeme Perpetual DEX MCP、Robinhood Trading MCP 也属于这一层，列在[执行层](#3-execution-layer-how-it-acts)。

<a name="2-agent-layer-how-it-thinks"></a>

### 2. Agent 层：智能体如何思考

[全部 12 个仓库，附限制和证据 →](layers/agent.md)

<a name="models-and-forecasting-tools"></a>

#### 模型与预测工具

- [FinGPT](https://github.com/AI4Finance-Foundation/FinGPT)：开源金融 LLM 项目，含数据管道与 LoRA 微调方案。
- [Qwen DianJin](https://github.com/aliyun/qwen-dianjin)：阿里云金融推理模型、数据与基准合集。
- [FinCast](https://github.com/vincent05r/FinCast-fts)：金融时序基础模型（混合专家解码器），零样本给出点预测和分位数预测。
- [Kronos](https://github.com/shiyu-coder/Kronos)：面向 K 线（OHLCV）序列的基础模型，已发布权重与微调脚本。
- [TimeCopilot](https://github.com/TimeCopilot/timecopilot)：LLM 驱动的预测智能体，在统计模型和时序基础模型之间交叉验证，选出表现最好的一个并解释预测结果。

<a name="multi-agent-and-single-agent-designs"></a>

#### 多智能体与单智能体设计

- [TradingAgents v0.7 (the paper's LangGraph framework)](https://github.com/TauricResearch/TradingAgents/tree/0.7.x) [🔬](docs/teardowns/tradingagents.md)：论文里那套 LangGraph 多智能体“交易公司”（0.7.x 分支），经过分析和风控辩论给出五级评级；主分支现在是另一个产品：v1 终端投研智能体。
- [QuantAgent / QuantHarness](https://github.com/Y-Research-SBU/QuantHarness)：LangGraph 多智能体短线技术分析系统。
- [FinMem](https://github.com/pipiku915/FinMem-LLM-StockTrading) ⚪ [🔬](docs/teardowns/finmem.md)：单个 LLM 交易智能体，带风险画像和三层衰减记忆。
- [ContestTrade](https://github.com/FinStep-AI/ContestTrade) [🔬](docs/teardowns/contesttrade.md)：多智能体竞赛框架，按预测 Sharpe 分配权重。

<a name="decisions-risk-and-learned-policies"></a>

#### 买卖决策、风控与学习型策略

- [FinRL](https://github.com/AI4Finance-Foundation/FinRL) [⚡](https://github.com/AI4Finance-Foundation/FinRL/blob/f99a934d06d30f4816c2d06b4fcf79ce76081f60/README.md?plain=1#L64)：面向股票交易环境的深度强化学习库与教程。
- [quant-agent](https://github.com/yebof/quant-agent) [⚡](https://github.com/yebof/quant-agent/blob/beb4f6b4ea3e843e83b3016a702d629251dc2dd9/config/settings.yaml#L9-L11)：按交易时段定时运行的美股多智能体交易系统，入场止损和股数由代码计算，LLM 的离场决定受代码规则限制。
- [TradeMemory Protocol](https://github.com/mnemox-ai/tradememory-protocol) [⚡](https://github.com/mnemox-ai/tradememory-protocol/blob/cb599bd3614560435670a7afaee44d1bb62ec507/src/tradememory/proxy/cli.py#L80-L93)：交易记忆加下单前刹车，智能体的订单只要超出你设的限制，就在送到 Alpaca 之前被拦下。

<a name="3-execution-layer-how-it-acts"></a>

### 3. 执行层：智能体如何下单

[全部 27 个仓库，附限制和证据 →](layers/execution.md)

<a name="broker-and-venue-tools-for-agents"></a>

#### 券商与交易场所工具

- [CCXT (with ccxt-mcp)](https://github.com/ccxt/ccxt) [⚡](https://github.com/ccxt/ccxt/blob/4c78eaf0e4c209b75e55f2b173ebc772331b4148/mcp/README.md?plain=1#L19-L25)：统一接入 100 多家加密货币交易所的 API，现在还带一个围绕安全护栏设计的官方 MCP 服务。
- [AgentKit](https://github.com/coinbase/agentkit) [⚡](https://github.com/coinbase/agentkit/blob/0d52c8da0e55102e6159892a92876d36ba61d76d/README.md?plain=1#L200-L204)：为 AI 智能体提供加密钱包与链上操作：转账、兑换、支付。
- [Alpaca MCP Server](https://github.com/alpacahq/alpaca-mcp-server) [⚡](https://github.com/alpacahq/alpaca-mcp-server/blob/9daa38cc41d2327467b8dd83cceb06b457074cbc/README.md?plain=1#L245-L258)：让 LLM 客户端查询行情并通过 Alpaca 下单的 MCP 服务器。
- [Kraken CLI](https://github.com/krakenfx/kraken-cli) [⚡](https://github.com/krakenfx/kraken-cli/blob/981418e32c40f523628d0f359af729194fe936c7/README.md?plain=1#L116-L118)：Kraken 官方命令行与 MCP 服务：实盘下单、出入金，并内置按实时价格成交的模拟引擎。
- [Polymarket MCP Server](https://github.com/caiovicentino/polymarket-mcp-server) [⚡](https://github.com/caiovicentino/polymarket-mcp-server/blob/c81ac99980b2afab21a2d739614bebc56c6f0532/README.md?plain=1#L184-L195)：提供 45 个 Polymarket 交易与监控工具的 MCP 服务器。
- [另有 17 个 →](layers/execution.md#broker-and-venue-tools-for-agents)

<a name="trading-engines-and-order-pipelines"></a>

#### 交易引擎与下单流程

- [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) [⚡](https://github.com/nautechsystems/nautilus_trader/blob/32da20f640e4b52829265c56e9db6e7b46fa488f/README.md?plain=1#L61)：事件驱动引擎，同一份策略代码既能回测也能实盘。
- [LEAN](https://github.com/QuantConnect/Lean) [⚡](https://github.com/QuantConnect/Lean/blob/2f0b9b5529c817569d452e5ccac4b1aee046e0e4/readme.md?plain=1#L97)：用于研究、回测与实盘交易的事件驱动交易引擎。
- [FinRL-X (FinRL-Trading)](https://github.com/AI4Finance-Foundation/FinRL-Trading) [⚡](https://github.com/AI4Finance-Foundation/FinRL-Trading/blob/4409abe925c904e570be78ebfb5e77ac3491dff8/README.md?plain=1#L61) [🔬](docs/teardowns/finrl-x.md)：围绕目标权重的流水线：既能回测目标权重，也能把它们发给券商下单。
- [Freqtrade](https://github.com/freqtrade/freqtrade) [⚡](https://github.com/freqtrade/freqtrade/blob/61ae2c7b71dd0fd681f2c6aef2e348e9e8504607/freqtrade/exchange/exchange.py#L1515)：加密货币交易机器人：回测、dry-run、REST API 和 Telegram 控制，FreqAI 里带强化学习智能体。
- [Monte](https://github.com/monad-xyz/monte) [⚡](https://github.com/monad-xyz/monte/blob/27607c6af3d07debf141205c92759735472234e0/README.md?plain=1#L204)：Rust 和 Python 做市框架：回放、模拟和实盘用同一套策略循环，附带给编程智能体用的 skill。

<a name="official-broker-mcps-hosted-closed-source"></a>

#### 券商官方 MCP（托管、闭源）

- [IBKR AI Integration (official MCP)](https://www.interactivebrokers.com/support/faq/content/connecting-ibkr-account-ai-platform-1437187133) [⚡](https://www.interactivebrokers.com/support/faq/content/connecting-ibkr-account-ai-platform-1437187133)：盈透证券官方托管的 MCP：每笔订单由你自己审批，或者让智能体在有资金上限的 AI 分区里自主交易。
- [Public MCP (hosted)](https://public.com/mcp-trading) [⚡](https://public.com/mcp-trading)：Public 官方托管的 MCP（mcp.public.com）：实盘交易美股、ETF、期权、加密资产和债券，不一定逐笔确认；和 Public 开源、需要自己运行的服务器是两回事。
- [OursMeme Perpetual DEX MCP](https://ours.meme/agent.md) [📝](https://ours.meme/baw.md?lang=en)：OursMeme 官方托管的 BNB Chain 永续合约 DEX MCP（测试网）：提供行情数据，以及通过会话密钥或 Binance Agentic Wallet 免交私钥执行受限下单。
- [Robinhood Trading MCP](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/) [⚡](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/)：Robinhood 官方托管的 MCP：只在单独的 Agentic 账户里交易，下单前可以先审核。
- [Tradier MCP](https://docs.tradier.com/brokerage-api/using-ai/tradier-mcp) [⚡](https://docs.tradier.com/brokerage-api/using-ai/tradier-mcp)：Tradier 官方托管的 MCP：报价、期权链和账户数据，可下股票、期权和括号单；模拟还是实盘由 token 决定。
- [Webull Cloud MCP](https://developer.webull.com/apis/docs/AI-friendly-Resources/mcp/) [⚡](https://developer.webull.com/apis/docs/AI-friendly-Resources/mcp/)：Webull 官方托管的 Cloud MCP：行情、账户和自选股；下单只生成指令，要在 Webull App 里确认，这一点和 Webull 开源、需要自己运行的服务器不同。

<a name="4-harness-layer-how-you-run-test-and-trust-it"></a>

### 4. Harness 层：如何运行、测试并信任它

[全部 28 个仓库，附限制和证据 →](layers/harness.md)

<a name="research-environments-and-bias-control"></a>

#### 研究环境与偏差控制

- [Qlib](https://github.com/microsoft/qlib)：含数据层、ML 模型库与回测工具的量化研究平台。
- [Agentic Trading Lab](https://github.com/Open-Finance-Lab/AgenticTrading) [⚡](https://github.com/Open-Finance-Lab/AgenticTrading/blob/03f948ccebc6dfdcaa3a7a0a914b31ce92b07694/dashboard/backend/api/routers/robinhood_live.py#L1-L5)：研究平台：搭建 LLM 交易智能体，回测，再做模拟交易。
- [TradeTrap](https://github.com/Yanlewen/TradeTrap)：面向 LLM 交易智能体的故障注入测试工具。
- [FINSABER](https://github.com/waylonli/FINSABER) [⚡](https://github.com/waylonli/FINSABER/blob/e72c26206d08de2ffeab736b96878109f144040f/rl_traders/finrl/config.py#L75)：针对偏差设计的回测框架，在数十年、多标的上检验 LLM 投资策略。
- [PineTS (with pinets-cli)](https://github.com/LuxAlgo/PineTS)：在 Node 或浏览器里运行 Pine Script 指标和策略；pinets-cli 把结果以 JSON 返回给智能体。

<a name="simulators-and-paper-trading-gyms"></a>

#### 模拟器与模拟交易环境

- [FinRL-Meta](https://github.com/AI4Finance-Foundation/FinRL-Meta) [⚡](https://github.com/AI4Finance-Foundation/FinRL-Meta/blob/fabd0077c1b6cb07d52d6de04315859705884696/README.md?plain=1#L132)：面向金融强化学习的 Gym 式市场环境与基准。
- [StockAgent](https://github.com/MingyuJ666/Stockagent) [❓](https://github.com/MingyuJ666/Stockagent/tree/e2a9c052b81694067b1dbed4ccf39be9ab7f392c)：LLM 投资者在模拟股票交易所中交易。
- [polymarket-paper-trader](https://github.com/agent-next/polymarket-paper-trader) [📝](https://github.com/agent-next/polymarket-paper-trader/blob/55bb35b7956815c71f5fb58292b2d1e859abff05/README.md?plain=1#L13)：基于 Polymarket 实时订单簿的智能体模拟交易环境。
- [MarS](https://github.com/microsoft/MarS)：微软的订单级市场模拟器，由生成式订单模型驱动。
- [QFinZero](https://github.com/CityU-MLO/qfinzero)：自托管的 LLM 交易环境：带时间锁的行情、新闻和模拟券商，通过 MCP 调用。
- [另有 1 个 →](layers/harness.md#simulators-and-paper-trading-gyms)

<a name="benchmarks-arenas-and-forward-records"></a>

#### 基准、竞技场与前向记录

- [AI-Trader](https://github.com/HKUDS/AI-Trader) [📝](https://github.com/HKUDS/AI-Trader/blob/666806ce8485c6ed63e4698b03068bd6482f7d86/README.md?plain=1#L122) [❓](https://github.com/HKUDS/AI-Trader/blob/666806ce8485c6ed63e4698b03068bd6482f7d86/README.md?plain=1#L11)：供外部 AI 智能体注册和交易的平台，带实时排行榜。
- [LLM Trading Lab](https://github.com/LuckyOne7777/LLM-Trading-Lab) [❓](https://github.com/LuckyOne7777/LLM-Trading-Lab/tree/589c92abe36616e3495cc46c05019d2c451c566f)：ChatGPT 管理真实资金微盘股组合的六个月实盘记录。
- [PIXIU / FinBen](https://github.com/The-FinAI/PIXIU)：开源金融 LLM FinMA 及 FinBen 评测套件。
- [DeepFund](https://github.com/HKUSTDial/DeepFund)：实时竞技场：用模型截止日之后的行情评测 LLM 基金经理。
- [StockBench](https://github.com/ChenYXxxx/stockbench) ⚪：回测基准：LLM 智能体用 2024 年之后的数据连续数月管理 20 只道指成分股组合。
- [另有 5 个 →](layers/harness.md#benchmarks-arenas-and-forward-records)

<a name="agent-harness-loops-evals-traces-and-state"></a>

#### Agent Harness：循环、评测、追踪与状态

- [Harbor](https://github.com/harbor-framework/harbor)：容器化的智能体评测框架：任务、写入奖励的独立验证器、基准与 RL 轨迹。
- [Harness²](https://github.com/google-research/harness2)：在不改模型权重的前提下按任务调优智能体 Harness（提示词、工具、记忆、技能）的研究框架。
- [Langfuse](https://github.com/langfuse/langfuse) [❓](https://github.com/langfuse/langfuse/blob/c2cd4f9fa09437cfc9c0557622ea969b1822da67/LICENSE)：可自托管的平台，为 LLM 应用和智能体提供追踪、提示词管理和评测。
- [learn-claude-code](https://github.com/shareAI-lab/learn-claude-code)：用 Python 从零逐步搭建小型编程智能体 Harness 的教程。
- [Pi (with Pi Durable)](https://github.com/earendil-works/pi)：极简、可改造的 TypeScript 智能体 Harness；Pi Durable 为每一步做检查点，崩溃后可续跑。
- [另有 2 个 →](layers/harness.md#agent-harness-loops-evals-traces-and-state)

<a name="5-application-layer-what-you-build-with-it"></a>

### 5. 应用层：用它做出什么

[全部 24 个仓库，附限制和证据 →](layers/application.md)

<a name="research-desks-and-reports"></a>

#### 投研与报告

- [daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis)：按计划为多市场自选股生成 LLM 分析报告，并推送到聊天工具或邮箱。
- [Claude for Financial Services](https://github.com/anthropics/financial-services)：Anthropic 官方参考实现：面向投研、投行和基金运营的智能体、技能与数据连接器。
- [Dexter](https://github.com/virattt/dexter) [❓](https://github.com/virattt/dexter/blob/534f6be455523c5926eba72bdaf4f914555be5c9/README.md?plain=1#L190-L192)：自主投研智能体：拆解问题、调用金融数据工具、自查并迭代。
- [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) [🔬](docs/teardowns/finrobot.md)：股票研究智能体平台：数字由代码算，文字由 LLM 写。
- [OpenAlice](https://github.com/TraderAlice/OpenAlice) [⚡](https://github.com/TraderAlice/OpenAlice/blob/91a316db2da9c6e4d15a9911c3d66e97af07fd24/README.md?plain=1#L98-L101)：本地工作台：让 Claude Code、Codex 等智能体用上行情工具和需人工批准的下单流程。
- [另有 7 个 →](layers/application.md#research-desks-and-reports)

<a name="ai-funds-and-portfolio-managers"></a>

#### AI 基金与组合管理

- [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund) [📝](https://github.com/virattt/ai-hedge-fund/blob/4b9a91e472baa05fe7c6fed0804fee8370b2fdb0/README.md?plain=1#L57)：LLM 投资者智能体按真实交易日运行模拟基金，也能回放历史做回测。
- [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) [⚡](https://github.com/HKUDS/Vibe-Trading/blob/9755ac94c1f5cc1582f6ae4e62aa041cee7f46ff/guides/capabilities.md?plain=1#L195-L197)：个人交易智能体全栈（CLI、MCP、Web）：投研、带运行卡与验证的回测、模拟账户，以及会对账的实盘执行器。
- [TradingAgents-CN](https://github.com/hsliuping/TradingAgents-CN) [📝](https://github.com/hsliuping/TradingAgents-CN/blob/7f7afac61695d599edb7b579af004c236d940aa2/README.md?plain=1#L106) [❓](https://github.com/hsliuping/TradingAgents-CN/blob/7f7afac61695d599edb7b579af004c236d940aa2/LICENSE)：面向 A 股的 TradingAgents 社区衍生框架。
- [QuantDinger](https://github.com/OpenByteInc/QuantDinger) [⚡](https://github.com/OpenByteInc/QuantDinger/blob/f9d7eba29f4c748a78bd2c1a02184e86ecb18a9f/README.md?plain=1#L457)：自托管的 AI 研究、回测与实盘交易后端，带智能体网关和 MCP 服务。
- [PRISM-INSIGHT](https://github.com/dragon1086/prism-insight) [⚡](https://github.com/dragon1086/prism-insight/blob/4a6560b44e2b2caf9854f6fae61643c69c2d6277/trading/domestic_stock_trading.py#L396-L403)：多智能体分析韩股和美股，推送 Telegram 报告，并通过韩国投资证券（KIS）下单。

<a name="alpha-factories-automated-quant-research"></a>

#### 因子工厂（量化研究自动化）

- [RD-Agent](https://github.com/microsoft/RD-Agent)：提出、实现并评估量化因子与模型的智能体循环。
- [QuantaAlpha](https://github.com/QuantaAlpha/QuantaAlpha) [❓](https://github.com/QuantaAlpha/QuantaAlpha/blob/b7ceb27b1001261d7a95b209a963664ae1f8ab23/README.md?plain=1#L17)：LLM 驱动的进化式因子挖掘框架。
- [AlphaGen](https://github.com/ICT-FinD-Lab/alphagen) [❓](https://github.com/ICT-FinD-Lab/alphagen/tree/259687e8f316994426416c530a94842a2fe6405e)：基于 Qlib 的强化学习公式化因子生成框架。
- [Alpha-R1](https://github.com/FinStep-AI/Alpha-R1) [❓](https://github.com/FinStep-AI/Alpha-R1/blob/5a55d35c2efb9157b5d58f869d2c8c1afb511768/README_en.md?plain=1#L196-L198)：用 RL 训练的 Qwen3-8B，根据因子和市场的文字描述挑选要启用的 Alpha101 因子。
- [CosmosAlpha](https://github.com/wzhmtldswz/CosmosAlpha)：在多关系因子图上做 LLM 因子挖掘，同一套代码里带 MCTS 基线。

<a name="prediction-markets"></a>

#### 预测市场

- [Oracle3](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent) [⚡](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent/blob/aab8fd71bed86418ed446c4b40e2b390ecd91382/README.md?plain=1#L24-L27)：Kalshi 和 Polymarket 预测市场的智能体工具包，支持模拟和实盘执行。
- [Kalshi Trading Bot CLI](https://github.com/OctagonAI/kalshi-trading-bot-cli) [⚡](https://github.com/OctagonAI/kalshi-trading-bot-cli/blob/fcba2ff115de7cf736b51a0b5611ee7ef709142e/README.md?plain=1#L189-L191)：估算 Kalshi 市场概率并以分数 Kelly 定仓的 CLI。
<!-- /gen:directory -->

<a name="guides-and-deep-dives"></a>

## 指南与深度拆解

这些页面只有英文版。

| 页面 | 一句话 |
|---|---|
| [第一性原理](docs/00-first-principles.md) | 任何交易系统都要满足的七条原则，用不用 LLM 都一样。 |
| [五层结构](layers/README.md) | 五层各回答什么问题，条目怎么归层。 |
| [证据阶梯](docs/02-evidence-ladder.md) | L0 到 L4：别人能把一个说法检查到哪一步。 |
| [清单对比](docs/03-lists-compared.md) | 四个热门清单覆盖了什么、遗漏了什么。 |
| [公平评测](docs/04-fair-evaluation.md) | 同数据、同模型、同预算，并设单次调用基线。 |
| [论文与代码核对](docs/05-claim-audit.md) | 论文与仓库对不上的地方，附版本号。 |
| [如何读回测](docs/06-reading-a-backtest.md) | 误差范围、记录长度、选择偏差。 |
| [实验工具](docs/lab.md) | 自己核对说法的命令行工具：Sharpe 误差范围、所需记录长度、评测报告卡。 |
| [方法论](docs/07-methodology.md) | 目录怎么建，哪些环节由程序检查。 |
| 深度拆解 | [TradingAgents](docs/teardowns/tradingagents.md) · [FinRobot](docs/teardowns/finrobot.md) · [FinMem](docs/teardowns/finmem.md) · [ContestTrade](docs/teardowns/contesttrade.md) · [FinRL-X](docs/teardowns/finrl-x.md)，每个都对照固定的 commit 读到了代码层面。 |
| [组件矩阵](docs/components.md) | 16 个常用组件并排比较运行环境、接口、输入输出、密钥和下单权限，附跨层组合的例子。 |
| [完整目录](docs/catalog/projects.md) · [全部论文](docs/catalog/papers.md) | 总表，带证据等级和更长的说明。 |
| [方法卡片](docs/cards/index.md) | 程序从论文里抽取的摘要；每个字段都附有程序在原文中找到的引文。 |


<a name="timeline"></a>

## 时间线

这里记的是改变了大家怎么搭建、怎么评判交易智能体的事件，论文、协议、评测、监管、券商开放都算，不只看下单。下面是最近三条。

<!-- gen:recent -->
- **2026-10** · [盈透证券允许智能体不经逐单审批直接下单](https://www.interactivebrokers.com/en/general/about/mediaRelations/10-21-26.php)：全球性券商允许接入的 AI 不经逐单审批直接下单，范围限在单独注资的 AI 分区里，按客户的指令执行，并受券商在资金、账户和资格上的限制。审批从每一笔订单改到交易开始前定好的指令和限制上。
- **2026-10** · [Alpaca 在 ChatGPT 里开放模拟交易](https://alpaca.markets/blog/paper-trading-and-live-portfolio-monitoring-now-available-in-chatgpt-with-alpaca/)：券商在通用聊天应用里开放模拟下单和只读的实盘账户。下单权限按模式分开，实盘插件不能提交、修改或撤销订单。
- **2026-07** · [盈透证券向任意 MCP 客户端开放 MCP 服务](https://www.interactivebrokers.com/en/general/about/mediaRelations/7-28-26.php)：全球性券商允许任何兼容 MCP 的智能体接入客户账户，前提是客户在券商自己的登录页上授权。每条交易指令仍要客户审核后才会变成订单。

最近一次检查更新：2026-12-17。
<!-- /gen:recent -->

[完整时间线：从 FinRL（2020）到今天 →](docs/milestones.zh-CN.md)


<a name="surveys"></a>

## 综述

<details>
<summary>金融 LLM 与智能体交易的综述论文</summary>

<!-- gen:surveys -->
- [Large Language Models in Finance: A Survey](https://arxiv.org/abs/2311.10723)：Yinheng Li 等，2023 · 🗂️ 方法卡片。实用综述：金融场景中 LLM 的零样本使用、微调与定制训练。
- [A Survey of Large Language Models for Financial Applications: Progress, Prospects and Challenges](https://arxiv.org/abs/2406.11903)：Yuqi Nie 等，2024 · 🔖 仅读摘要。金融领域 LLM 应用综述，含前景与挑战。
- [From Deep Learning to LLMs: A survey of AI in Quantitative Investment](https://arxiv.org/abs/2503.21422)：Bokai Cao 等，2025 · 🔖 仅读摘要。量化投资中的 AI 综述：从手工特征、深度学习到 LLM 智能体，以 alpha 策略为主线。
- [The New Quant: A Survey of Large Language Models in Financial Prediction and Trading](https://arxiv.org/abs/2510.05533)：Weilong Fu，2025 · 🔖 仅读摘要。以任务为中心的 LLM 收益预测与交易分类体系，基于 50 余篇一手研究。
- [Agentic Trading: When LLM Agents Meet Financial Markets](https://arxiv.org/abs/2605.19337)：Yihan Xia 等，2026 · 🗂️ 方法卡片。按架构、能力与适应方式梳理智能体交易的综述。
- [Agentic Quantitative Trading: A Survey of Workflows, Systems, and Evaluation](https://arxiv.org/abs/2608.31041)：Fengrui Hua 等，2026 · 🔖 仅读摘要。智能体量化交易综述，覆盖五个环节（因子挖掘、信号发现、组合构建、订单执行、风险管理），讨论系统架构、协作与适应，并比较策略构建、离线交易、实盘评测和可靠性四类基准。局限：现有系统大多集中在信号发现；模型或预测能力强，在实盘条件和可靠性约束下并不一定能转化成交易表现。
- [Artificial Intelligence in Equity and Crypto Markets: Progress, Profitability Evidence, and the Limits of Automated Investing](https://arxiv.org/abs/2609.04917)：Linsen Zhu 等，2026 · 🔖 仅读摘要。批判性综述，梳理截至 2026 年 8 月 31 日关于 AI 用于上市股票、ETF 和加密市场的公开研究，按一条 alpha 转化链组织：从时点信息一直到扣除成本后的风险调整收益。局限：在所查的公开证据里，没有哪种通用 AI 架构被证明能持续获得跨市场周期、考虑容量的净 alpha；经过审计的实盘资金记录也很少。
<!-- /gen:surveys -->

</details>

<a name="related-lists"></a>

## 相关清单

我们参考过、也做过对比的几个清单（[对比](docs/03-lists-compared.md)）。

<!-- gen:related -->
- [LLMQuant awesome-trading-agents](https://github.com/LLMQuant/awesome-trading-agents)：智能体交易仓库与工具的链接清单（据我们统计，除自身外有 116 个不重复的 GitHub 仓库、3 个 arXiv 链接）。
- [Awesome-LLM-Quantitative-Trading-Papers](https://github.com/Tom-roujiang/Awesome-LLM-Quantitative-Trading-Papers)：LLM 量化交易论文清单（据我们统计，有 37 个 arXiv 链接、12 个 GitHub 仓库）。
- [awesome-open-source-trading](https://github.com/WallStreetPete/awesome-open-source-trading)：规模最大的清单：据我们统计有 470 个不重复的 GitHub 仓库、94 个 arXiv 链接（含其 JSON 数据文件）。
- [trading-agents (formerly awesome-llm-trading-agents)](https://github.com/bettyguo/trading-agents)：仓库与论文混合清单，每个条目一个文件（据我们统计，有 37 个 GitHub 仓库、33 个 arXiv 链接）。
<!-- /gen:related -->

<a name="how-this-list-is-curated"></a>

## 收录原则

- **来源核查，不是收益验证。** 每个仓库都对照一个固定的 commit 读过：README、许可证文件，以及决定它能不能下单的那几行。这只说明代码里有什么，不说明策略有效，也不证明哪个收益是真的。
- **每个条目都有限制和证据。** 分层页写出最可能改变你取舍的那条限制和核验用的 commit，下单、许可证和维护标记都链接到原文的具体行。
- **标日期，定期复查。** 每周有一个任务重新检查所有链接，并公布有变化的地方（[最新报告](https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml)）；条目上的核验日期，是有人最后一次读这个仓库的日期。所有页面都由 [`catalog/`](catalog/) 生成，页面没跟上数据，CI 就会报错。

收录范围、准入规则和许可证分类见[方法论](docs/07-methodology.md)（英文）和 [CONTRIBUTING.md](CONTRIBUTING.md)。

<a name="contributing"></a>

## 参与贡献

欢迎推荐项目，也欢迎纠错。最快的办法是开一个 [issue](https://github.com/orangejustin/awesome-agentic-trading/issues/new/choose)，贴上链接，写一句说明；条目模板和准入规则见 [CONTRIBUTING.md](CONTRIBUTING.md)。

<a name="license"></a>

## 许可证

本仓库的文字和工具采用 [MIT](LICENSE) 许可证；链接到的论文和仓库沿用各自的许可证。
