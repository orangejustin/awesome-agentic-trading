<h1 align="center">Awesome Agentic Trading</h1>

<h3 align="center"><a name="check-a-trading-agent-before-you-trust-it"></a>交易智能体，先核查再信任。</h3>

<p align="center">
  <b>这里收录 LLM 交易智能体的仓库、论文和文章，从研究市场、做决策到下单都有。</b><br>
  每个仓库都锁定一个 commit 读过，标明许可证、能否下真实订单，以及最主要的一条限制。<br>
  条目分数据、Agent、执行、Harness、应用五层。这是一张地图，不是赚钱排行榜。
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/ci.yml"><img src="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml"><img src="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml/badge.svg" alt="来源核查"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/commits/main"><img src="https://img.shields.io/github/last-commit/orangejustin/awesome-agentic-trading?label=updated&color=dfe6da&labelColor=5e5c56" alt="最近更新"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-dfe6da?labelColor=5e5c56" alt="许可证：MIT"></a>
</p>

<p align="center"><sub><!-- gen:headline -->96 个仓库（82 个开源 · 7 个混合或受限许可 · 7 个许可待确认）· 79 篇论文 · 49 篇文章与帖子 · 5 个深度拆解<!-- /gen:headline --> · <a href="#收录原则">条目怎么核查</a></sub></p>

<p align="center">
  <b><a href="#从这里开始">从这里开始</a></b> &nbsp;·&nbsp;
  <b><a href="#五层结构">五层结构</a></b> &nbsp;·&nbsp;
  <b><a href="#项目目录">项目目录</a></b> &nbsp;·&nbsp;
  <b><a href="#实验工具">实验工具</a></b> &nbsp;·&nbsp;
  <b><a href="CONTRIBUTING.md">参与贡献</a></b>
  <br>
  <a href="README.md">English</a> · <b>简体中文</b> · <a href="README.zh-TW.md">繁體中文</a>
</p>

<table>
  <tr>
    <td width="33%" valign="top"><b>🔎 找工具</b><br>想按要做的事挑，看<a href="#从这里开始">从这里开始</a>；到<a href="#项目目录">项目目录</a>看每个仓库和它的限制，或者用<a href="docs/components.md">组件矩阵</a>（英文）挑能配合的组件。</td>
    <td width="33%" valign="top"><b>🧭 了解这个领域</b><br><a href="#五层结构">五层结构</a>讲每一层做什么，<a href="#时间线">时间线</a>讲这个方向怎么走到今天。想再深入，读<a href="docs/00-first-principles.md">第一性原理</a>（英文）和<a href="#指南与深度拆解">深度拆解</a>。</td>
    <td width="33%" valign="top"><b>🧪 核对一个说法</b><br><a href="#证据说明了什么">四条发现</a>都附了出处；想自己验一个数字，用<a href="docs/06-reading-a-backtest.md">如何读回测</a>（英文）和<a href="#实验工具">评测工具</a>；论文和代码对不上的地方，记在<a href="docs/05-claim-audit.md">论文与代码核对</a>（英文）。</td>
  </tr>
</table>

> [!WARNING]
> 仅供研究和学习，不构成投资建议。标 ⚡ 的工具能下真实订单；先用只读模式，有模拟盘的先用模拟账户。收录不代表项目能盈利，也不代表能直接用于生产。


<a name="contents"></a>

## 目录

- [从这里开始](#从这里开始)
- [五层结构](#五层结构)
- [证据说明了什么](#证据说明了什么)
- [项目目录](#项目目录)：[数据层](#1-数据层智能体看到什么) · [Agent 层](#2-agent-层智能体如何思考) · [执行层](#3-执行层智能体如何下单) · [Harness 层](#4-harness-层如何运行测试并信任它) · [应用层](#5-应用层用它做出什么)
- [综述](#综述)
- [指南与深度拆解](#指南与深度拆解)
- [实验工具](#实验工具)
- [时间线](#时间线)
- [相关清单](#相关清单)
- [收录原则](#收录原则)
- [参与贡献](#参与贡献)

<a name="start-here"></a>

## 从这里开始

| 你想要 | 从这里开始 | 所在层 |
|---|---|---|
| 研究一家公司并写报告，数字由代码算 | [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) | 应用层 |
| 研究让多个智能体辩论个股的“交易公司” | [TradingAgents](https://github.com/TauricResearch/TradingAgents)、[ContestTrade](https://github.com/FinStep-AI/ContestTrade) | Agent 层 |
| 在模拟基金里试验投资智能体 | [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund) | 应用层 |
| 让因子和模型研究自动化 | 基于 [Qlib](https://github.com/microsoft/qlib) 的 [RD-Agent](https://github.com/microsoft/RD-Agent) | 应用层、Harness 层 |
| 给智能体接入行情数据 | [OpenBB](https://github.com/openbq-org/OpenBB)、[Yahoo Finance MCP](https://github.com/Alex2Yang97/yahoo-finance-mcp)、[Massive MCP Server](https://github.com/massive-com/mcp_massive) | 数据层 |
| 让智能体下单，但先把安全做好 | [Alpaca MCP Server](https://github.com/alpacahq/alpaca-mcp-server)（默认模拟盘）、[tastytrade MCP](https://github.com/tastytrade/tastytrade-mcp)（只读或沙箱模式）、[CCXT](https://github.com/ccxt/ccxt)（ccxt-mcp：交易权限默认关闭，需手动开启） | 执行层 |
| 为自己的系统挑选能配合的组件 | [组件矩阵](docs/components.md)（英文）：语言、运行环境、接口、输入输出、密钥与费用、下单权限 | 全部 |
| 用成熟引擎回测与实盘 | [LEAN](https://github.com/QuantConnect/Lean)、[NautilusTrader](https://github.com/nautechsystems/nautilus_trader) | 执行层 |
| 评测或压力测试交易智能体 | [DeepFund](https://github.com/HKUSTDial/DeepFund)、[Live Trade Bench](https://github.com/ulab-uiuc/live-trade-bench)、[TradeTrap](https://github.com/Yanlewen/TradeTrap) | Harness 层 |
| 看真实的前向记录，不论好坏 | [Kalshi AI Trading Bot](https://github.com/ryanfrigo/kalshi-ai-trading-bot)（公开了自己“未测出优势”的结论）、[LLM Trading Lab](https://github.com/LuckyOne7777/LLM-Trading-Lab) | Harness 层 |
| 判断别人给你看的回测是否可信 | [如何读回测](docs/06-reading-a-backtest.md)（英文）与[评测工具](#实验工具) | Harness 层 |

<a name="the-stack"></a>

## 五层结构

<p align="center"><img src="assets/stack.zh-CN.svg" alt="智能体交易系统的五层结构" width="100%"></p>

数据层、Agent 层、执行层是主流程，分别对应看、想、做。Harness 层套在这三层外面，管的是怎么运行、怎么测试，以及能不能信任它们；应用层在最上面。每层有单独的页面（英文），列出这一层的全部仓库、论文、文章和帖子，每个标记背后的证据，还有常见的失败方式和搭建建议。[条目怎么归层 →](layers/README.md#how-entries-are-placed)

<!-- gen:stack -->
| 层 | 回答的问题 | 仓库 | 论文 | 文章 |
|---|---|---|---|---|
| [1. 数据层](layers/data.md) | 智能体知道什么？什么时候知道的？ | 22 | 6 | 7 |
| [2. Agent 层](layers/agent.md) | 看到信号之后，它得出什么结论，理由是什么？ | 12 | 25 | 3 |
| [3. 执行层](layers/execution.md) | 决策如何安全地变成成交？ | 18 | 3 | 13 |
| [4. Harness 层](layers/harness.md) | 结果是真的吗？一旦失效，我们能及时发现吗？ | 24 | 30 | 16 |
| [5. 应用层](layers/application.md) | 它替用户端到端完成哪些工作？ | 20 | 8 | 10 |
<!-- /gen:stack -->

<a name="what-the-evidence-shows"></a>

## 证据说明了什么

- **论文主打的交易结果，我们一个也没能复现。** 我们读过三个公布了交易结果表的智能体系统（TradingAgents、FinMem、ContestTrade），在我们检查的提交里，三个仓库都没附上复现这张表所需的完整代码和数据。这只反映它们在那几个提交时的状态，不等于没人试过。我们知道的独立重跑只有一次，是 FINSABER 重跑 FinMem，得到的收益低得多（[论文与代码核对](docs/05-claim-audit.md)）。
- **论文主打的 Sharpe 只靠几个月的数据。** 只有三个月数据时，Sharpe 的标准误约为 2，95% 区间约为 ±4。若观测到的 Sharpe 为 1，要积累约 2.7 年记录，才能在 95% 置信水平上与零区分开；想以 80% 的把握检出真实 Sharpe 为 1，大约要六年（[如何读回测](docs/06-reading-a-backtest.md)）。
- **比较架构时，很少有人把成本拉平。** TradingAgents 每做一个决策要调用模型 11 次以上，对照组却是规则基线，而不是同一个模型调用一次（[公平评测](docs/04-fair-evaluation.md)）。
- **几个热门清单几乎不重合。** 四个清单一共链接了 584 个仓库，没有一个仓库是四个清单都收了的（[清单对比](docs/03-lists-compared.md)）。

<a name="directory"></a>

## 项目目录

收录的全部仓库，按层排列，每个一行：先说它是什么，⚠️ 后面是最可能影响你取舍的那条限制。核验用的提交、核验日期和许可证依据，都在各自的分层页上。

**图例：** ⚡ 能下真实订单 · 📝 只能模拟交易（这两个标记都链接到仓库里写明这一点的那几行）· 🟡 放缓（最近一次提交距核验日超过 90 天）· ⚪ 停更（超过一年）· 💤 作者声明不再维护 · 🧩 开源核心带专有部分 · 🔒 源码公开但使用受限 · ❓ 许可待确认 · 🧰 拿来用在这一环节的通用工具 · 🏢 券商官方的托管服务，闭源（与仓库分开列出）· 🔬 我们做过深度拆解。没有标记，表示项目活跃、采用开源许可证。同一类别里，金融专用项目排前面，通用工具（🧰）排后面；两组各按我们记录的 GitHub Star 数排序。Star 只反映热度，不代表质量。

<!-- gen:directory -->
<a name="1-data-layer-what-the-agent-sees"></a>

### 1. 数据层：智能体看到什么

> 智能体知道什么？什么时候知道的？

**22 个仓库 · 6 篇论文 · 7 篇文章** · [分层页：证据链接、核验日期、全部论文（英文）→](layers/data.md)

<a name="market-and-fundamental-data"></a>

#### 行情与基本面数据

- [OpenBB](https://github.com/openbq-org/OpenBB)：面向 Python 与 AI 智能体的开放金融数据集成平台。⚠️ 只管取数，时点正确性需自己保证。
- [dbn-go (Databento MCP servers)](https://github.com/NimbleMarkets/dbn-go)：Databento 的 Go 工具集，带两个 MCP 服务：一个查元数据和费用，一个把行情数据缓存到本地供 SQL 查询。⚠️ Databento 按下载的字节数计费（默认单次查询 1 美元、单个会话 10 美元封顶）；Go 二进制程序；非官方项目。
- [AKShare](https://github.com/akfamily/akshare) 🧰：把中国及全球公开行情、宏观与新闻数据取成 pandas，附面向 LLM 的 llms.txt。⚠️ 抓取型接口会随网站改版失效；给的是当前数据，不是时点数据；MCP 和 HTTP 接口由独立的 AKTools 项目提供。

<a name="news-and-web-text"></a>

#### 新闻与网页文本

- [Agent-Reach](https://github.com/Panniantong/Agent-Reach) 🧰：让编程智能体读取 X、Reddit、小红书、雪球、视频字幕等平台的命令行工具。⚠️ 复用浏览器登录 Cookie（建议用备用账号）；有平台条款风险；健康检查通过不等于取数正确。
- [OpenCLI](https://github.com/jackwener/OpenCLI) 🧰：把网站变成 JSON 命令的浏览器自动化命令行，通过已登录的 Chrome 为智能体取数。⚠️ 以已登录账户的权限运行；网站改版会导致适配器失效；应只放行只读命令。
- [Trafilatura](https://github.com/adbar/trafilatura) 🧰：从新闻、公告网页中抽取正文与元数据（标题、作者、日期）。⚠️ 只负责抽取，不支持登录与 JavaScript 渲染；仍需遵守网站条款。

<a name="filings-insider-and-congress-trades"></a>

#### 监管披露、内部人与国会议员交易

- [edgartools](https://github.com/dgunning/edgartools)：把 SEC EDGAR 公告转成 Python 对象与 DataFrame，并提供面向智能体的 MCP 服务。⚠️ 仅覆盖美国 SEC 申报主体；请求须带联系身份并遵守 SEC 限速。
- [Financial Modeling Prep MCP Server](https://github.com/imbenrabi/Financial-Modeling-Prep-MCP-Server)：Financial Modeling Prep 的社区版 MCP 服务：267 个工具，含内部人交易和参众两院议员交易。⚠️ FMP 免费方案只有日终数据，国会议员披露也只给最新 25 条；托管实例要把密钥放进 URL。

<a name="options-flow-and-positioning"></a>

#### 期权资金流与持仓

- [Unusual Whales MCP (official)](https://github.com/unusual-whales/unusual-whales-official-mcp)：Unusual Whales 官方 MCP 服务：期权资金流、暗池成交、希腊值敞口、国会议员和内部人交易。⚠️ 只有付费 API 套餐，没有免费方案；MCP 不提供推送流；高级工具默认关闭。

<a name="macro-and-rates"></a>

#### 宏观与利率

- [fred-mcp-server](https://github.com/stefanoamorelli/fred-mcp-server) 🟡：FRED 的 MCP 服务：80 多万条经济数据序列，可按 ALFRED 历史版本取数。⚠️ 不指定历史版本就返回修订后的数值；AGPL-3.0 许可；需要免费的 FRED 密钥。

<a name="crypto-and-on-chain"></a>

#### 加密货币与链上数据

- [CoinGecko MCP Server](https://github.com/coingecko/coingecko-typescript)：CoinGecko 官方 MCP 服务：加密货币价格、市场和链上 DEX 数据，由智能体编写 SDK 代码来取数。⚠️ 需要 Demo 或 Pro 密钥；智能体写的代码在本地 Deno 沙箱里运行；未核查时点正确性。

<a name="data-servers-for-agents-mcp"></a>

#### 面向智能体的数据服务（MCP）

- [TradingMCP](https://github.com/atilaahmettaner/tradingmcp)：无界面 MCP 服务：行情、期权、主力资金解读、滚动回测与新闻情绪，数据来自 Yahoo Finance、CoinGecko 与 Marketaux。⚠️ Yahoo 与 CoinGecko 数据可能延迟；README 推广付费托管版；回测结果未经审计。
- [Financial Datasets MCP Server](https://github.com/financial-datasets/mcp-server) ⚪：MCP 服务器，提供 Financial Datasets API 的财务、价格和新闻数据。⚠️ 需要 Financial Datasets API 密钥；最后提交于 2025-06-05。
- [Massive MCP Server](https://github.com/massive-com/mcp_massive)：Massive（原 Polygon.io）行情 API 的官方 MCP 服务器。⚠️ 作者标注为实验性，且需要 API 密钥。
- [Yahoo Finance MCP](https://github.com/Alex2Yang97/yahoo-finance-mcp)：为 LLM 客户端提供 Yahoo Finance 数据的 MCP 服务器。⚠️ 基于 yfinance 当前数据而非时点存档，不适合回测。
- [EODHD MCP Server](https://github.com/EodHistoricalData/EODHD-MCP-Server)：EODHD 的 MCP 服务：88 个工具，覆盖全球日线、分钟线与逐笔行情、基本面、新闻和宏观。⚠️ 需要 EODHD 密钥；许多工具要求特定付费套餐；有三个工具会触发邮件报告。
- [Alpha Vantage MCP Server](https://github.com/alphavantage/alpha_vantage_mcp)：Alpha Vantage 官方 MCP 服务：把行情、基本面、宏观和技术指标接口变成智能体工具。⚠️ 需要 API 密钥；免费密钥限速严格，部分功能需付费；不保证时点数据。
- [MaverickMCP](https://github.com/wshobson/maverick-mcp)：本地股票分析 MCP 服务器：行情、指标、选股、组合记录，可选回测。⚠️ 数据来自 yfinance，可能延迟或出错；不能下单。
- [TradingView MCP (Desktop), iliaal fork](https://github.com/iliaal/tradingview-mcp)：让智能体读取并操作本地 TradingView 桌面版的 MCP 服务：图表、指标、Pine 脚本、告警。⚠️ 经未公开接口操控桌面应用（有条款风险）；没有只读模式；原仓库已不可访问。

<a name="datasets"></a>

#### 数据集

- [FNSPID](https://github.com/Zdong104/FNSPID_Financial_News_Dataset) [💤](https://github.com/Zdong104/FNSPID_Financial_News_Dataset/blob/4054842ec476953b30ee874d4b7e8eea786a21fa/README.md?plain=1#L3) 🔒 `CC-BY-NC-4.0`：4,775 家标普 500 公司在 1999–2023 年间按时间对齐的新闻与价格数据。⚠️ 数据止于 2023 年；许可证文件（CC BY-NC）与 README 说明冲突；已停止维护。

<a name="data-validation-and-evidence-records"></a>

#### 数据校验与证据记录

- [macro-time-machine (pitfred)](https://github.com/Nadimul96/macro-time-machine) 🧩 `MIT code; bundled ALFRED data under FRED terms`：FRED/ALFRED 时点数据库：按某一天实际发布的版本查询宏观序列。⚠️ 只有 4 个宏观序列，时间精度到日；仓库自带 ALFRED 数据，与 FRED 关于缓存的条款是否相符，还没厘清。
- [pandera](https://github.com/unionai-oss/pandera) 🧰：数据框的模式与统计校验：缺 K 线、类型错误、价格越界时立即失败。⚠️ 只检查结构与取值，无法单独发现前视偏差、幸存者偏差或数据过期。

<a name="official-broker-mcps-hosted-closed-source"></a>

#### 券商官方 MCP（托管、闭源）

- [IBKR AI Integration (official MCP)](https://www.interactivebrokers.com/support/faq/content/connecting-ibkr-account-ai-platform-1437187133) 🏢：一个已授权账户的持仓、余额、未成交订单、交易历史、保证金和行情；可通过 Claude、ChatGPT 等平台的认证连接器接入，也可在任意 MCP 客户端里作为自定义连接器接入。⚠️ 闭源的托管服务。Autonomous Trading 只开放给通过资格测试的个人非保证金账户；关掉它不会撤销已挂出的订单。
- [Robinhood Trading MCP](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/) 🏢：该用户的全部 Robinhood 账户（含账号），以及持仓、余额、交易流水、订单历史和行情。⚠️ 闭源的托管服务。它能读全部 Robinhood 账户，却只在 Agentic 账户里交易；需要先有一个状态良好的个人主账户。

<a name="essential-reading"></a>

#### 必读

- [Can ChatGPT Forecast Stock Price Movements? Return Predictability and Large Language Models](https://arxiv.org/abs/2304.07619)：Alejandro Lopez-Lira 等，2023 · 🗂️ 方法卡片。用 ChatGPT/GPT-4 给新闻标题打分，并用模型截止日期之后的标题检验其对次日收益的预测力；预测力随 LLM 普及而减弱。
- [FNSPID: A Comprehensive Financial News Dataset in Time Series](https://arxiv.org/abs/2402.06698)：Zihan Dong 等，2024 · 🗂️ 方法卡片。FNSPID：与股价按时间对齐的金融新闻数据集，用于文本加数值的预测研究。
- 📘 [TradingView MCP Server FAQ](https://www.tradingview.com/support/solutions/43000795700-mcp-server-faq/)：TradingView，未注明日期（2026-12-06 核验）。接入前必读：不支持无人参与的自动或定时调用，试用账户无权使用，且仅限个人使用，不能接入团队或机器人。部分回答落后于文档（仍写着测试版不支持 Pine，但 2026-11-16 的更新已加入）。适合交互式研究，不适合作为无人值守的数据源。

<a name="2-agent-layer-how-it-thinks"></a>

### 2. Agent 层：智能体如何思考

> 看到信号之后，它得出什么结论，理由是什么？

**12 个仓库 · 25 篇论文 · 3 篇文章** · [分层页：证据链接、核验日期、全部论文（英文）→](layers/agent.md)

<a name="finance-foundation-and-reasoning-models"></a>

#### 金融基础模型与推理模型

- [FinGPT](https://github.com/AI4Finance-Foundation/FinGPT)：开源金融 LLM 项目，含数据管道与 LoRA 微调方案。⚠️ 模型与数据项目，未核对交易表现。
- [Qwen DianJin](https://github.com/aliyun/qwen-dianjin)：阿里云金融推理模型、数据与基准合集。⚠️ 研究合集，不是交易系统；各子项目的文档和许可证相互独立。

<a name="multi-agent-decision-architectures"></a>

#### 多智能体决策架构

- [TradingAgents v0.7 (the paper's LangGraph framework)](https://github.com/TauricResearch/TradingAgents/tree/0.7.x) [🔬](docs/teardowns/tradingagents.md)：论文里那套 LangGraph 多智能体“交易公司”，经过分析和风控辩论给出五级评级（0.7.x 分支）。⚠️ 只评估决策质量，没有组合模拟，也没有论文用的评测框架；上游主分支已经换成另一个产品。
- [QuantAgent / QuantHarness](https://github.com/Y-Research-SBU/QuantHarness)：LangGraph 多智能体短线技术分析系统。⚠️ 论文回测没有重跑；短周期的结果要靠更长的记录验证。
- [ContestTrade](https://github.com/FinStep-AI/ContestTrade) 🟡 [🔬](docs/teardowns/contesttrade.md)：多智能体竞赛框架，按预测 Sharpe 分配权重。⚠️ 仓库没有回测代码，论文 Table 1 的结果无法复现。

<a name="single-agents-memory-and-reflection"></a>

#### 单智能体、记忆与反思

- [FinMem](https://github.com/pipiku915/FinMem-LLM-StockTrading) ⚪ [🔬](docs/teardowns/finmem.md)：单个 LLM 交易智能体，带风险画像和三层衰减记忆。⚠️ 仓库没有市场数据，只有占位文件和一个假数据样例压缩包。

<a name="reinforcement-learning-and-learned-policies"></a>

#### 强化学习与学习型策略

- [FinRL](https://github.com/AI4Finance-Foundation/FinRL) [⚡](https://github.com/AI4Finance-Foundation/FinRL/blob/d08e638dc7cafd374a631d48573ad354b37687ad/README.md?plain=1#L55)：面向股票交易环境的深度强化学习库与教程。⚠️ 偏教学的强化学习环境，Alpaca 实盘只有基础支持；生产环境请用 FinRL-X。

<a name="trade-decisions-and-signals"></a>

#### 买卖决策与信号

- [quant-agent](https://github.com/yebof/quant-agent) [⚡](https://github.com/yebof/quant-agent/blob/8508d3901baca04b5c88f81a664a66135cabdf01/config/settings.yaml#L9-L11)：按交易时段定时运行的美股多智能体交易系统，入场止损和股数由代码计算，LLM 的离场决定受代码规则限制。⚠️ 通过 Alpaca 下单（默认模拟盘）；仓库里没有回测代码；配置文件里的注释写着它跑输了 SPY。

<a name="risk-and-sizing"></a>

#### 风控与仓位

- [TradeMemory Protocol](https://github.com/mnemox-ai/tradememory-protocol) [⚡](https://github.com/mnemox-ai/tradememory-protocol/blob/cb599bd3614560435670a7afaee44d1bb62ec507/src/tradememory/proxy/cli.py#L80-L93)：交易记忆加下单前刹车，智能体的订单只要超出你设的限制，就在送到 Alpaca 之前被拦下。⚠️ 刹车功能仍是预览版，只支持 Alpaca，依赖 AGPL 许可的 Mnemox Control；接实盘账户时会转发真实订单。

<a name="forecasting-tools"></a>

#### 预测工具

- [FinCast](https://github.com/vincent05r/FinCast-fts) 🟡：金融时序基础模型（混合专家解码器），零样本给出点预测和分位数预测。⚠️ 仅供研究；权重放在 Hugging Face；README 说微调代码还没测完。
- [Kronos](https://github.com/shiyu-coder/Kronos) 🟡：面向 K 线（OHLCV）序列的基础模型，已发布权重与微调脚本。⚠️ 研究级预测；使用前须在样本外与简单基线、随机游走对比。
- [TimeCopilot](https://github.com/TimeCopilot/timecopilot) 🧰：LLM 驱动的预测智能体，在统计模型和时序基础模型之间交叉验证，选出表现最好的一个并解释预测结果。⚠️ 不是金融专用；有几个基础模型的权重限非商用；需要支持工具调用的 LLM 密钥。

<a name="essential-reading-1"></a>

#### 必读

- [FinMem: A Performance-Enhanced LLM Trading Agent with Layered Memory and Character Design](https://arxiv.org/abs/2311.13743)：Yangyang Yu 等，2023 · 📖 全文精读。单一交易智能体：新闻、10-Q、10-K 三层衰减记忆加风险画像提示词；在 5 只股票上测试约 6 个月。
- [FinCon: A Synthesized LLM Multi-Agent System with Conceptual Verbal Reinforcement for Enhanced Financial Decision Making](https://arxiv.org/abs/2407.06567)：Yangyang Yu 等，2024 · 🗂️ 方法卡片。经理带分析师的层级结构，外加一个风控组件，由它把每轮的自我批评作为“概念化语言强化”反馈回去。
- [TradingAgents: Multi-Agents LLM Financial Trading Framework](https://arxiv.org/abs/2412.20138)：Yijia Xiao 等，2024 · 📖 全文精读。按角色组织的 LLM“交易公司”：分析师、多空辩论、交易员、风险辩论、组合经理；回测仅覆盖 2024 年 1–3 月的少数美股科技股。
- 🎤 [How Bridgewater's AIA Labs Built PAT: The AI Pocket Analyst Tool](https://www.bridgewater.com/aia-labs/how-bridgewaters-aia-labs-built-pat-the-ai-pocket-analyst-tool)：Brendan McManus, Michael Ran, Santi Weight (Bridgewater AIA Labs)，2026-05。大型宏观基金少见的工程分享：如何把编码化的投资知识与智能体式 LLM 工作流、投资人反馈循环结合起来。

<a name="3-execution-layer-how-it-acts"></a>

### 3. 执行层：智能体如何下单

> 决策如何安全地变成成交？

**18 个仓库 · 3 篇论文 · 13 篇文章** · [分层页：证据链接、核验日期、全部论文（英文）→](layers/execution.md)

<a name="broker-and-venue-tools-for-agents"></a>

#### 券商与交易场所工具

- [CCXT (with ccxt-mcp)](https://github.com/ccxt/ccxt) [⚡](https://github.com/ccxt/ccxt/blob/c8ac0b4547f98559a626166f50b9fe24c0e18ad9/mcp/README.md?plain=1#L16-L22)：统一接入 100 多家加密货币交易所的 API，现在还带一个围绕安全护栏设计的官方 MCP 服务。⚠️ MCP 服务还处于早期；交易权限等级写在本地配置里，这份配置也存着 API 密钥。
- [AgentKit](https://github.com/coinbase/agentkit) [⚡](https://github.com/coinbase/agentkit/blob/7fdeb737b1c584db84fe368005b7f6630d114e3c/README.md?plain=1#L200-L204)：为 AI 智能体提供加密钱包与链上操作：转账、兑换、支付。⚠️ 默认无审批、限额与白名单：提示注入可能转走资金，须先加护栏。
- [Alpaca MCP Server](https://github.com/alpacahq/alpaca-mcp-server) [⚡](https://github.com/alpacahq/alpaca-mcp-server/blob/9daa38cc41d2327467b8dd83cceb06b457074cbc/README.md?plain=1#L245-L258)：让 LLM 客户端查询行情并通过 Alpaca 下单的 MCP 服务器。⚠️ 默认模拟盘，但改一个开关就是实盘；不加限制时所有工具集都开着。
- [Kraken CLI](https://github.com/krakenfx/kraken-cli) [⚡](https://github.com/krakenfx/kraken-cli/blob/671cdd7f1483409f7b45554725f2a07ac5abd33f/README.md?plain=1#L314-L317)：Kraken 官方命令行与 MCP 服务：实盘下单、出入金，并内置按实时价格成交的模拟引擎。⚠️ 命令行实盘下单没有确认提示；MCP 的审批关卡取决于客户端，且可以关闭。
- [Polymarket MCP Server](https://github.com/caiovicentino/polymarket-mcp-server) [⚡](https://github.com/caiovicentino/polymarket-mcp-server/blob/c81ac99980b2afab21a2d739614bebc56c6f0532/README.md?plain=1#L184-L195)：提供 45 个 Polymarket 交易与监控工具的 MCP 服务器。⚠️ 完整模式用钱包真实资金交易；DEMO 模式只读；Polymarket 没有模拟盘账户。
- [OKX Agent Trade Kit](https://github.com/okx/agent-trade-kit) [⚡](https://github.com/okx/agent-trade-kit/blob/ad9eef484761859ed9f54be40dd42c4d3a227b78/packages/core/src/tools/spot-trade.ts#L30-L36)：OKX 官方 MCP 服务和命令行：行情、下单、划转、理财和机器人都做成了智能体工具。⚠️ 除非使用模拟盘配置或加 --read-only，写入工具直接作用于真实账户；没有内置确认步骤。
- [fintool](https://github.com/second-state/fintool) [⚡](https://github.com/second-state/fintool/blob/177a9b8e3a09e507cdb2c8458f2be4b9574abaaf/README.md?plain=1#L86-L97) 🟡 ❓ `MIT`：给智能体用的 Rust CLI 套件，每个交易所一个交易程序，另有行情数据。⚠️ 能在真实交易所下单，先用小仓位或测试网。
- [Condor](https://github.com/hummingbot/condor) [⚡](https://github.com/hummingbot/condor/blob/2d8f563667eaa1dcadc7ed7848a29a10d095df54/README.md?plain=1#L29-L31)：通过 Hummingbot API 监控和交易的 Telegram 机器人与面板，内置 LLM 智能体。⚠️ 会下真实加密订单并保存交易所密钥；需部署 Hummingbot API；使用统计默认开启。
- [Schwab MCP](https://github.com/jkoelker/schwab-mcp) [⚡](https://github.com/jkoelker/schwab-mcp/blob/95ab0d45907a12b93ba0008a2072ec282a0644c2/README.md?plain=1#L144-L162)：嘉信理财（Schwab）社区版 MCP 服务：行情、期权链、持仓与下单，下单前需人工审批。⚠️ 非官方；审批通过就向真实账户下单；要先申请 Schwab 开发者应用。
- [Bybit MCP Server](https://github.com/bybit-exchange/trading-mcp) [⚡](https://github.com/bybit-exchange/trading-mcp/blob/a8388ef6c950f2cb12f6622c463e757a9098ec6a/src/tools/trade/createOrder.ts#L46-L51)：Bybit 官方 MCP 服务：约 400 个 V5 接口工具，覆盖行情、下单、借贷和理财。⚠️ 不设 BYBIT_TESTNET=true 即为主网；高风险工具要求客户端能弹出确认表单；没有只读开关。
- [tastytrade MCP](https://github.com/tastytrade/tastytrade-mcp) [⚡](https://github.com/tastytrade/tastytrade-mcp/blob/140dcb046127c45faa4f250ce8a049aa11d7248a/README.md?plain=1#L10-L19)：tastytrade 官方 MCP 服务：行情、期权链、持仓与下单。⚠️ 默认连接生产环境（真实资金）；应先用只读或沙箱模式。
- [Longbridge MCP Server](https://github.com/longbridge/longbridge-mcp) [⚡](https://github.com/longbridge/longbridge-mcp/blob/e2a432bbc73b900365274e7e9a87beb43eece76d/README.md?plain=1#L140)：长桥官方 MCP 服务：203 个工具，覆盖美股港股行情、研究、下单、基金、定投与网格。⚠️ 默认作用于真实账户；写操作须经确认表单或引用预演返回的确认码；模拟盘需手动开启。
- [Interactive Brokers MCP](https://github.com/code-rabi/interactive-brokers-mcp) [⚡](https://github.com/code-rabi/interactive-brokers-mcp/blob/3caecfc5072dab09b832728085636fa4fd90e9fc/README.md?plain=1#L225) 🟡 🧩 `MIT`：社区版盈透证券 MCP 服务器：持仓、行情、Flex 报表和下单。⚠️ 非官方 alpha 版；不开只读模式就能下单，实盘还是模拟取决于登录的账户；打包了 IB 的专有网关。
- [Kite MCP Server](https://github.com/zerodha/kite-mcp-server) [⚡](https://github.com/zerodha/kite-mcp-server/blob/5e044dc11c0846794af1a3f1e74bf50701cf44e3/README.md?plain=1#L203-L218) 🟡：Zerodha 官方 Kite MCP 服务器：持仓、行情、下单和 GTT 单，面向印度市场。⚠️ 自建部署才会实盘下单，需自备 Kite Connect 密钥；官方托管服务不含下单工具。
- [TickWire](https://github.com/Mathieu2301/tickwire) [⚡](https://github.com/Mathieu2301/tickwire/blob/1e3019970e563934db46ee1c1a34785de4eff78f/docs/agents.md?plain=1#L307-L311)：面向编程智能体的 TypeScript 行情工具包，走交易所与券商官方接口：K 线、盯盘、回测，以及带防护的模拟或实盘下单。⚠️ 交易者设置限额并开启后即可向真实账户下单；默认不逐单确认。

<a name="trading-engines-same-code-in-backtest-and-live"></a>

#### 交易引擎（回测与实盘同一套代码）

- [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) [⚡](https://github.com/nautechsystems/nautilus_trader/blob/49125fa070b5e48cf0663fc917f8be3024ea010d/README.md?plain=1#L61)：事件驱动引擎，同一份策略代码既能回测也能实盘。⚠️ 通用引擎，不是 LLM 专用的，接入智能体要自己做。
- [LEAN](https://github.com/QuantConnect/Lean) [⚡](https://github.com/QuantConnect/Lean/blob/5871a1d2832b2e604d65060abce3ecd5d9a14c6a/readme.md?plain=1#L97)：用于研究、回测与实盘交易的事件驱动交易引擎。⚠️ 通用引擎，不是 LLM 专用的，接入智能体要自己做。

<a name="from-target-weights-to-orders"></a>

#### 从目标权重到订单

- [FinRL-X (FinRL-Trading)](https://github.com/AI4Finance-Foundation/FinRL-Trading) [⚡](https://github.com/AI4Finance-Foundation/FinRL-Trading/blob/4409abe925c904e570be78ebfb5e77ac3491dff8/README.md?plain=1#L61) [🔬](docs/teardowns/finrl-x.md)：围绕目标权重的流水线：既能回测目标权重，也能把它们发给券商下单。⚠️ RL 仓位配置只比等权略好；不加择时，两者都跑不赢 QQQ。

<a name="official-broker-mcps-hosted-closed-source-1"></a>

#### 券商官方 MCP（托管、闭源）

- [IBKR AI Integration (official MCP)](https://www.interactivebrokers.com/support/faq/content/connecting-ibkr-account-ai-platform-1437187133) 🏢 [⚡](https://www.interactivebrokers.com/support/faq/content/connecting-ibkr-account-ai-platform-1437187133)：两种模式。Review & Approve：智能体只起草指令，每一笔订单由账户持有人自己提交。Autonomous Trading：智能体在 AI 分区里不经逐单审批直接下单，分区注资上限为净值的 10%（该上限不低于 1,000 美元、不高于 25,000 美元，按所有分区终身累计），可另设单笔金额、每小时下单数和净值下限。⚠️ 闭源的托管服务。Autonomous Trading 只开放给通过资格测试的个人非保证金账户；关掉它不会撤销已挂出的订单。
- [Robinhood Trading MCP](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/) 🏢 [⚡](https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/)：提供股票、期权和加密资产的交易工具，但只能在单独的 Agentic 账户里、用存进该账户的钱下单。用户可以先审核再执行；智能体被告知不必询问时，可能不经确认直接下单。⚠️ 闭源的托管服务。它能读全部 Robinhood 账户，却只在 Agentic 账户里交易；需要先有一个状态良好的个人主账户。

<a name="essential-reading-2"></a>

#### 必读

- [FinRL-X: An AI-Native Modular Infrastructure for Quantitative Trading](https://arxiv.org/abs/2603.21330)：Hongyang Yang 等，2026 · 📖 全文精读。FinRL-X：围绕目标权重的流水线（选股、配置、择时、风控叠加），回测和券商执行共用一套代码；含 2018–2025 年的回测和 4.5 个月模拟盘。
- 📝 [Robinhood is Now Open to Agents](https://robinhood.com/newsroom/robinhood-is-now-open-to-agents/)：Robinhood，2026-05。美国大型零售券商通过官方 MCP 服务向第三方智能体开放实盘交易，配了隔离的智能体专用账户、交易预览和紧急停止开关，是下单权限设计的参考范例。

<a name="4-harness-layer-how-you-run-test-and-trust-it"></a>

### 4. Harness 层：如何运行、测试并信任它

> 结果是真的吗？一旦失效，我们能及时发现吗？

**24 个仓库 · 30 篇论文 · 16 篇文章** · [分层页：证据链接、核验日期、全部论文（英文）→](layers/harness.md)

<a name="research-and-backtest-environments"></a>

#### 研究与回测环境

- [Qlib](https://github.com/microsoft/qlib)：含数据层、ML 模型库与回测工具的量化研究平台。⚠️ 通用量化平台，LLM 智能体部分要自己搭。
- [Agentic Trading Lab](https://github.com/Open-Finance-Lab/AgenticTrading) [⚡](https://github.com/Open-Finance-Lab/AgenticTrading/blob/03f948ccebc6dfdcaa3a7a0a914b31ce92b07694/dashboard/backend/api/routers/robinhood_live.py#L1-L5)：研究平台：搭建 LLM 交易智能体，回测，再做模拟交易。⚠️ 自带的 Robinhood 实盘通道默认关闭；用的是少见的 OpenMDW-1.0 许可证。

<a name="simulators-and-paper-trading-gyms"></a>

#### 模拟器与纸面交易环境

- [FinRL-Meta](https://github.com/AI4Finance-Foundation/FinRL-Meta) [⚡](https://github.com/AI4Finance-Foundation/FinRL-Meta/blob/fabd0077c1b6cb07d52d6de04315859705884696/README.md?plain=1#L132)：面向金融强化学习的 Gym 式市场环境与基准。⚠️ 为强化学习而做，不是 LLM 智能体；模拟盘环境默认连 Alpaca 的模拟接口。
- [StockAgent](https://github.com/MingyuJ666/Stockagent) 🟡 ❓ 无许可证：LLM 投资者在模拟股票交易所中交易。⚠️ 仓库里没有 LICENSE 文件，使用条款不明确。
- [polymarket-paper-trader](https://github.com/agent-next/polymarket-paper-trader) [📝](https://github.com/agent-next/polymarket-paper-trader/blob/55bb35b7956815c71f5fb58292b2d1e859abff05/README.md?plain=1#L13)：基于 Polymarket 实时订单簿的智能体模拟交易环境。⚠️ 只做预测市场，不做股票；成交是否逼真只有作者自己的说法。
- [MarS](https://github.com/microsoft/MarS)：微软的订单级市场模拟器，由生成式订单模型驱动。⚠️ 只放出 2M 到 10M 的订单模型；需要 GPU 和特权 Docker 容器。
- [TwinMarket](https://github.com/FreedomIntelligence/TwinMarket) 🟡：LLM 多智能体股市模拟，带行为偏差、论坛和社交网络。⚠️ 默认每个模拟投资者在每个模拟日都要调用 LLM，人数越多成本越高；2026 年 3 月之后没有更新。

<a name="benchmarks-arenas-and-forward-records"></a>

#### 基准、竞技场与前向记录

- [AI-Trader](https://github.com/HKUDS/AI-Trader) [📝](https://github.com/HKUDS/AI-Trader/blob/d03ff6c056b32ced735adf7c19ed8175adb1c8df/README.md?plain=1#L119) 🟡 ❓ `MIT`：供外部 AI 智能体注册和交易的平台，带实时排行榜。⚠️ 仓库根目录没有 LICENSE 文件，只有 README 徽章写着 MIT。
- [LLM Trading Lab](https://github.com/LuckyOne7777/LLM-Trading-Lab) 🟡 ❓ 无许可证：ChatGPT 管理真实资金微盘股组合的六个月实盘记录。⚠️ 只跑过一次，为期六个月，结果由作者自评；代码没有券商接口；没有许可证文件。
- [PIXIU / FinBen](https://github.com/The-FinAI/PIXIU)：开源金融 LLM FinMA 及 FinBen 评测套件。⚠️ 任务得分高，不代表实际交易表现好。
- [DeepFund](https://github.com/HKUSTDial/DeepFund) 🟡：实时竞技场：用模型截止日之后的行情评测 LLM 基金经理。⚠️ 不交易，只在实时数据上给决策打分；结果依赖较短的实时窗口。
- [StockBench](https://github.com/ChenYXxxx/stockbench) ⚪：回测基准：LLM 智能体用 2024 年之后的数据连续数月管理 20 只道指成分股组合。⚠️ 仅 20 只股票、默认四个月窗口；只做回测；较新的模型可能已见过测试区间。
- [Vals Finance Agent benchmark harness](https://github.com/vals-ai/finance-agent)：Vals AI 金融智能体基准的运行框架：让会用工具的 LLM 回答基于 SEC 文件的研究问题。⚠️ 完整题集需获批访问受限的 Vals 平台；公开题仅 50 道；搜索接口需付费密钥。
- [Live Trade Bench](https://github.com/ulab-uiuc/live-trade-bench) [📝](https://github.com/ulab-uiuc/live-trade-bench/blob/05fbfec8df76c2c309201e6b4b7c26aff7e6d0f9/README.md?plain=1#L64-L71) 🟡 🔒 `PolyForm-Noncommercial-1.0.0`：用美股和 Polymarket 的实时行情运行并监控 LLM 交易智能体（模拟组合）。⚠️ 只是实时行情上的模拟组合，不动用真实资金；非商业许可。
- [FAB: Finance Agents Benchmark](https://github.com/SecondState-ai/finance-agents-benchmark)：尽职调查基准：在虚构公司数据室中完成 50 道按评分细则打分的任务，公开 600 次运行。⚠️ 仅一家虚构公司，考的是尽调而非交易；每条标准由 LLM 裁判评分。

<a name="robustness-and-bias-control"></a>

#### 稳健性与偏差控制

- [TradeTrap](https://github.com/Yanlewen/TradeTrap) 🟡：面向 LLM 交易智能体的故障注入测试工具。⚠️ 测的是鲁棒性，不是盈利能力。
- [FINSABER](https://github.com/waylonli/FINSABER) [⚡](https://github.com/waylonli/FINSABER/blob/e72c26206d08de2ffeab736b96878109f144040f/rl_traders/finrl/config.py#L75)：针对偏差设计的回测框架，在数十年、多标的上检验 LLM 投资策略。⚠️ 只是回测器；附带的 FinRL Alpaca 代码默认走模拟盘，但也能实盘；复现论文要用 reproduce 分支。

<a name="agent-harness-loops-evals-traces-and-state"></a>

#### Agent Harness：循环、评测、追踪与状态

- [Harbor](https://github.com/harbor-framework/harbor) 🧰：容器化的智能体评测框架：任务、写入奖励的独立验证器、基准与 RL 轨迹。⚠️ 行情数据和模拟器要打包成容器任务；云沙箱收费。
- [Harness²](https://github.com/google-research/harness2) 🧰：在不改模型权重的前提下按任务调优智能体 Harness（提示词、工具、记忆、技能）的研究框架。⚠️ 研究代码，评测基准与交易无关；要留一份改进循环看不到的留出集。
- [Langfuse](https://github.com/langfuse/langfuse) 🧩 `MIT + proprietary ee/` 🧰：可自托管的平台，为 LLM 应用和智能体提供追踪、提示词管理和评测。⚠️ ee/ 目录用单独的许可证；自托管要部署好几个服务。
- [learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) 🧰：用 Python 从零逐步搭建小型编程智能体 Harness 的教程。⚠️ 教学代码，不适合生产；与 Anthropic 无关。
- [Pi (with Pi Durable)](https://github.com/earendil-works/pi) 🧰：极简、可改造的 TypeScript 智能体 Harness；Pi Durable 为每一步做检查点，崩溃后可续跑。⚠️ Durable 包还是实验性的；续跑某一步，不等于核对过它的真实副作用（比如订单）。
- [promptfoo](https://github.com/promptfoo/promptfoo) 🧰：声明式的提示词与智能体评测和红队测试，可在 CI 中运行。⚠️ 通用 LLM 评测：交易专用的评分器、行情样例和盈亏指标都要自己写。
- [Single Agent Loop Kit](https://github.com/anthropics/single-agent-loop-kit) [💤](https://github.com/anthropics/single-agent-loop-kit/blob/c43796287b83bec847db923f07131d1cc8de750d/README.md?plain=1#L11) 🧰：参考工具包：度量多智能体系统，并在评测把关下把子智能体并进单个循环。⚠️ 参考实现，不再维护；示例是客服场景而非交易。

<a name="essential-reading-3"></a>

#### 必读

- [Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?](https://arxiv.org/abs/2505.07078)：Weixian Waylon Li 等，2025 · 📖 部分精读。FINSABER：控制幸存者偏差、前视偏差和数据窥探的回测框架，覆盖二十年、100 多个标的；早先报告的 LLM 优势明显缩小。
- [Time Travel is Cheating: Going Live with DeepFund for Real-Time Fund Investment Benchmarking](https://arxiv.org/abs/2505.11065)：Changlun Li 等，2025 · 🗂️ 方法卡片。DeepFund：只使用各模型知识截止日之后发布的数据的实时基金竞技场；报告称即使强模型（DeepSeek-V3、Claude-3.7-Sonnet）在实时运行中也亏损。
- [Detecting Lookahead Bias in LLM Forecasts](https://arxiv.org/abs/2512.23847)：Zhenyu Gao 等，2025 · 🗂️ 方法卡片。前视倾向（LAP）：只给出日期，让 LLM 回忆当时的结果，以此估计它记住了多少，用来检测预测有没有被污染。
- 𝕏 [Season 1 of Alpha Arena has officially ended](https://x.com/jay_azhang/status/1985481491078328621)：Jay A. Zhang (@jay_azhang, Nof1)，2025-11。赛季结果帖，点明影响结果的设计限制：只有数值时间序列上下文、标的范围窄、动作空间有限、模型“性格”固定。两周、单次运行无法区分能力与运气。
- 📝 [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)：Justin Young (Anthropic)，2025-11。先由初始化智能体搭好脚手架，再由工作智能体每次只完成一个单元、端到端测试，并为下一次会话留下 git 历史和进度记录。持续多天的投研和策略开发同样适用。
- 📝 [Your LLM's Alpha Might Be Mere Memorization](https://hedgefundalpha.com/education/your-llms-alpha-might-be-mere-memorization/)：Greg Kapoustin (Hedge Fund Alpha)，2026-04。从业者文章：LLM 在回测里的优势，常常过了训练截止日就消失。所以时点一致性既要覆盖数据，也要覆盖模型本身。
- 📝 [Building agents: When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)：Diane Sarkis (Anthropic)，2026-10。许多智能体用“单循环 + 按需加载技能”比“协调者 + 多个子智能体”效果更好；只在需要隔离上下文、并行独立任务或指令冲突时保留子智能体，并在评测下逐步迁移。分析师、风控、交易员这类多智能体团队可以直接参考。

<a name="5-application-layer-what-you-build-with-it"></a>

### 5. 应用层：用它做出什么

> 它替用户端到端完成哪些工作？

**20 个仓库 · 8 篇论文 · 10 篇文章** · [分层页：证据链接、核验日期、全部论文（英文）→](layers/application.md)

<a name="research-desks-and-reports"></a>

#### 投研与报告

- [daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis)：按计划为多市场自选股生成 LLM 分析报告，并推送到聊天工具或邮箱。⚠️ 只出报告、不下单；需要 LLM 密钥；免费数据源有限流；买卖点位没有前向记录。
- [Claude for Financial Services](https://github.com/anthropics/financial-services)：Anthropic 官方参考实现：面向投研、投行和基金运营的智能体、技能与数据连接器。⚠️ 只起草分析材料供人工签核，不做交易；需要 Claude 及付费数据商订阅。
- [Dexter](https://github.com/virattt/dexter) ❓ `MIT`：自主投研智能体：拆解问题、调用金融数据工具、自查并迭代。⚠️ 只做研究；依赖付费数据 API；README 说是 MIT，但没有 LICENSE 文件。
- [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) [🔬](docs/teardowns/finrobot.md)：股票研究智能体平台：数字由代码算，文字由 LLM 写。⚠️ 是股票研究工作站，不是交易系统；没有可供检验的交易业绩说法。
- [OpenAlice](https://github.com/TraderAlice/OpenAlice) [⚡](https://github.com/TraderAlice/OpenAlice/blob/91a316db2da9c6e4d15a9911c3d66e97af07fd24/README.md?plain=1#L98-L101)：本地工作台：让 Claude Code、Codex 等智能体用上行情工具和需人工批准的下单流程。⚠️ 交易执行仍是测试版，启用后可触达真实账户；AGPL-3.0；需自备智能体和模型额度。
- [Claude Trading Skills](https://github.com/tradermonty/claude-trading-skills)：一组 Claude Skills：市场环境检查、选股、仓位计算、交易日志与回测评审。⚠️ 仅辅助决策、不下单；多数选股需 FMP 密钥或付费 FINVIZ Elite；无业绩记录。
- [Trading-R1](https://github.com/TauricResearch/Trading-R1)：终端里的投研智能体：行情数据、网页检索与估值工具，可导出 PDF 报告并定时推送。⚠️ 数据工具需要 Tauric 密钥，会话默认同步到 Tauric；论文模型的权重、训练代码与回测均未发布。
- [LangAlpha](https://github.com/ginlix-ai/langalpha) [⚡](https://github.com/ginlix-ai/langalpha/blob/0c44b3bde05932f842783390f1aeea57a1f03cf8/README.md?plain=1#L7-L10)：可自托管的智能体工作台：研究市场，并通过一条统一管控的下单通道交易你的券商账户。⚠️ 会下实盘单；默认逐单审批，但可以关掉；托管的 beta 版有付费方案。
- [OpenTerminalUI](https://github.com/Hitheshkaranth/OpenTerminalUI) [📝](https://github.com/Hitheshkaranth/OpenTerminalUI/blob/6800518578528e28a1849773d079f7ae5406662a/README.md?plain=1#L209)：可自托管的投研终端，AI 分析师会引用公告并标注每个数字的来源。⚠️ 一个人维护的小项目；免费数据可能延迟，也可能是合成数据（有标注）；只支持模拟操作。
- [TradingAgents v1 (research terminal)](https://github.com/TauricResearch/TradingAgents)：TradingAgents v1：终端里的研究智能体，带专项子智能体、数据工具与技能。⚠️ 多数数据要 Tauric 密钥；不下单；不是论文里的那个框架。

<a name="ai-funds-and-portfolio-managers"></a>

#### AI 基金与组合管理

- [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund) [📝](https://github.com/virattt/ai-hedge-fund/blob/5c553b5222044f6a5527bd377b4104c50ee0ad28/README.md?plain=1#L57)：LLM 投资者智能体按真实交易日运行模拟基金，也能回放历史做回测。⚠️ 作者声明仅供教学；只有模拟基金，不下真实订单；结果未经复现。
- [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) [⚡](https://github.com/HKUDS/Vibe-Trading/blob/bd7b97d2cfba43e4675c153cef7ecc3479b5a79e/guides/capabilities.md?plain=1#L196-L198)：个人交易智能体全栈（CLI、MCP、Web）：投研、带运行卡与验证的回测、模拟账户，以及会对账的实盘执行器。⚠️ 接上实盘券商就有真实成交风险；业绩说法未核对；当心冒名社群和诱导钱包签名的骗局。
- [TradingAgents-CN](https://github.com/hsliuping/TradingAgents-CN) [📝](https://github.com/hsliuping/TradingAgents-CN/blob/7f7afac61695d599edb7b579af004c236d940aa2/README.md?plain=1#L106) 🧩 `Apache-2.0 + proprietary`：面向 A 股的 TradingAgents 社区衍生框架。⚠️ 混合许可：应用层只公开源码，不算开源。
- [QuantDinger](https://github.com/OpenByteInc/QuantDinger) [⚡](https://github.com/OpenByteInc/QuantDinger/blob/08da2f48bcc63e82d22f8a1c95fee007ef9318e4/README.md?plain=1#L124-L127) 🧩 `Apache-2.0 + source-available clients`：自托管的 AI 研究、回测与实盘交易后端，带智能体网关和 MCP 服务。⚠️ 能下真实订单，智能体默认只能模拟；网页端和移动端用的是源码可见许可，不是 Apache-2.0。

<a name="alpha-factories-automated-quant-research"></a>

#### 因子工厂（量化研究自动化）

- [RD-Agent](https://github.com/microsoft/RD-Agent)：提出、实现并评估量化因子与模型的智能体循环。⚠️ 论文主打的结果未核对；因子收益要用留出样本检验。
- [QuantaAlpha](https://github.com/QuantaAlpha/QuantaAlpha) 🟡 ❓ `MIT`：LLM 驱动的进化式因子挖掘框架。⚠️ 没有 LICENSE 文件；MIT 只出现在 README 徽章和 pyproject 分类器里。
- [AlphaGen](https://github.com/ICT-FinD-Lab/alphagen) 🟡 ❓ 无许可证：基于 Qlib 的强化学习公式化因子生成框架。⚠️ 仓库没有 LICENSE 文件；核心是强化学习，LLM 模块是后来加的。

<a name="prediction-markets"></a>

#### 预测市场

- [Kalshi AI Trading Bot](https://github.com/ryanfrigo/kalshi-ai-trading-bot) [⚡](https://github.com/ryanfrigo/kalshi-ai-trading-bot/blob/5d7b70addcc61a1cc1f64f1025f3386888a210b7/README.md?plain=1#L212-L215)：Kalshi 交易工具包，带优势审计、MCP 服务和智能体工具。⚠️ 项目自己用 55 笔前向交易得出的结论是测不出优势，而且账户里混有人工交易。
- [Oracle3](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent) [⚡](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent/blob/8b2aa9901eeeb2ef5e4f349fbbe5e39b3e43eecb/README.md?plain=1#L24-L27)：Kalshi 和 Polymarket 预测市场的智能体工具包，支持模拟和实盘执行。⚠️ 只有自述，没有公开的回测或交易记录。
- [Kalshi Trading Bot CLI](https://github.com/OctagonAI/kalshi-trading-bot-cli) [⚡](https://github.com/OctagonAI/kalshi-trading-bot-cli/blob/fcba2ff115de7cf736b51a0b5611ee7ef709142e/README.md?plain=1#L189-L191)：估算 Kalshi 市场概率并以分数 Kelly 定仓的 CLI。⚠️ 会在 Kalshi 下真实订单；先用自带模拟账本或 Kalshi 演示环境；未公布业绩记录。

<a name="essential-reading-4"></a>

#### 必读

- [FinRobot: An Open-Source AI Agent Platform for Financial Applications using Large Language Models](https://arxiv.org/abs/2405.14767)：Hongyang Yang 等，2024 · 📖 全文精读。FinRobot 白皮书：分层的金融 LLM 智能体平台（智能调度器、金融思维链）；第 5 节展示两个应用样例，没有收益指标。
- [R&D-Agent-Quant: A Multi-Agent Framework for Data-Centric Factors and Model Joint Optimization](https://arxiv.org/abs/2505.15155)：Yuante Li 等，2025 · 🗂️ 方法卡片。RD-Agent(Q)：多智能体循环，自动提出、实现并评估量化研究中的因子与模型。
- 𝕏 [AI Hedge Fund 2.0 is now live](https://x.com/virattt/status/2075666117293658374)：Virat Singh (@virattt)，2026-07。热门仓库的重新设计：投资者智能体负责研究，量化模型负责交易，每次决策都给出解释。从业者主动不再让 LLM 决定仓位，也不让它直接下单。
<!-- /gen:directory -->

<a name="surveys"></a>

## 综述

<!-- gen:surveys -->
- [Large Language Models in Finance: A Survey](https://arxiv.org/abs/2311.10723)：Yinheng Li 等，2023 · 🗂️ 方法卡片。实用综述：金融场景中 LLM 的零样本使用、微调与定制训练。
- [A Survey of Large Language Models for Financial Applications: Progress, Prospects and Challenges](https://arxiv.org/abs/2406.11903)：Yuqi Nie 等，2024 · 🔖 仅读摘要。金融领域 LLM 应用综述，含前景与挑战。
- [From Deep Learning to LLMs: A survey of AI in Quantitative Investment](https://arxiv.org/abs/2503.21422)：Bokai Cao 等，2025 · 🔖 仅读摘要。量化投资中的 AI 综述：从手工特征、深度学习到 LLM 智能体，以 alpha 策略为主线。
- [The New Quant: A Survey of Large Language Models in Financial Prediction and Trading](https://arxiv.org/abs/2510.05533)：Weilong Fu，2025 · 🔖 仅读摘要。以任务为中心的 LLM 收益预测与交易分类体系，基于 50 余篇一手研究。
- [Agentic Trading: When LLM Agents Meet Financial Markets](https://arxiv.org/abs/2605.19337)：Yihan Xia 等，2026 · 🗂️ 方法卡片。按架构、能力与适应方式梳理智能体交易的综述。
- [Agentic Quantitative Trading: A Survey of Workflows, Systems, and Evaluation](https://arxiv.org/abs/2608.31041)：Fengrui Hua 等，2026 · 🔖 仅读摘要。智能体量化交易综述，覆盖五个环节（因子挖掘、信号发现、组合构建、订单执行、风险管理），讨论系统架构、协作与适应，并比较策略构建、离线交易、实盘评测和可靠性四类基准。局限：现有系统大多集中在信号发现；模型或预测能力强，在实盘条件和可靠性约束下并不一定能转化成交易表现。
- [Artificial Intelligence in Equity and Crypto Markets: Progress, Profitability Evidence, and the Limits of Automated Investing](https://arxiv.org/abs/2609.04917)：Linsen Zhu 等，2026 · 🔖 仅读摘要。批判性综述，梳理截至 2026 年 8 月 31 日关于 AI 用于上市股票、ETF 和加密市场的公开研究，按一条 alpha 转化链组织：从时点信息一直到扣除成本后的风险调整收益。局限：在所查的公开证据里，没有哪种通用 AI 架构被证明能持续获得跨市场周期、考虑容量的净 alpha；经过审计的实盘资金记录也很少。
<!-- /gen:surveys -->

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
| [方法论](docs/07-methodology.md) | 目录怎么建，哪些环节由程序检查。 |
| 深度拆解 | [TradingAgents](docs/teardowns/tradingagents.md) · [FinRobot](docs/teardowns/finrobot.md) · [FinMem](docs/teardowns/finmem.md) · [ContestTrade](docs/teardowns/contesttrade.md) · [FinRL-X](docs/teardowns/finrl-x.md)，每个都对照固定的提交读到了代码层面。 |
| [组件矩阵](docs/components.md) | 16 个常用组件并排比较运行环境、接口、输入输出、密钥和下单权限，附跨层组合的例子。 |
| [完整目录](docs/catalog/projects.md) · [全部论文](docs/catalog/papers.md) | 总表，带 Star、证据等级和更长的说明。 |
| [方法卡片](docs/cards/index.md) | 程序从论文里抽取的摘要；每个字段都附有程序在原文中找到的引文。 |

<a name="lab"></a>

## 实验工具

自己动手核对别人的说法。需要 Python 3.11 及以上；除了抽取方法卡片，其余只用标准库。

```bash
python -m tools.evalkit se --sr 5.6 --years 0.25            # 某个已报告 Sharpe 的标准误
python -m tools.evalkit min-record --sr 1.0                 # 要几年记录才能把 Sharpe 和零区分开
python -m tools.evalkit diff-years --delta 0.5 --sr-low 0.5 --rho 0.9   # 区分两个智能体需要几年
python -m tools.evalkit card-template                       # 一次评测应该公布的报告卡
python tools/verify.py all                                  # 重新核对每个 arXiv 编号与仓库（需联网）
```

- [`tools/evalkit`](tools/evalkit/)：Sharpe 误差范围、最短记录长度、Deflated Sharpe、配对 bootstrap、预算账本。
- [`tools/extract`](tools/extract/)：生成方法卡片，每篇论文调用一次 Claude API；某个字段的引文在原文里找不到，程序就丢掉这个字段。

<a name="timeline"></a>

## 时间线

这里记的是改变了大家怎么搭建、怎么评判交易智能体的事件，论文、协议、评测、监管、券商开放都算，不只看下单。下面是最近三条。

<!-- gen:recent -->
- **2026-10** · [盈透证券允许智能体不经逐单审批直接下单](https://www.interactivebrokers.com/en/general/about/mediaRelations/10-21-26.php)：全球性券商允许接入的 AI 不经逐单审批直接下单，范围限在单独注资的 AI 分区里，按客户的指令执行，并受券商在资金、账户和资格上的限制。审批从每一笔订单改到交易开始前定好的指令和限制上。
- **2026-10** · [Alpaca 在 ChatGPT 里开放模拟交易](https://alpaca.markets/blog/paper-trading-and-live-portfolio-monitoring-now-available-in-chatgpt-with-alpaca/)：券商在通用聊天应用里开放模拟下单和只读的实盘账户。下单权限按模式分开，实盘插件不能提交、修改或撤销订单。
- **2026-07** · [盈透证券向任意 MCP 客户端开放 MCP 服务](https://www.interactivebrokers.com/en/general/about/mediaRelations/7-28-26.php)：全球性券商允许任何兼容 MCP 的智能体接入客户账户，前提是客户在券商自己的登录页上授权。每条交易指令仍要客户审核后才会变成订单。

最近一次检查更新：2026-12-09。
<!-- /gen:recent -->

[完整时间线：从 FinRL（2020）到今天 →](docs/milestones.zh-CN.md)

<a name="related-lists"></a>

## 相关清单

我们参考过、也做过对比的几个清单（[对比](docs/03-lists-compared.md)）。要找不带智能体组件的通用量化工具，看 [awesome-quant](https://github.com/wilsonfreitas/awesome-quant)。

<!-- gen:related -->
- [LLMQuant awesome-trading-agents](https://github.com/LLMQuant/awesome-trading-agents)：智能体交易仓库与工具的链接清单（据我们统计，除自身外有 116 个不重复的 GitHub 仓库、3 个 arXiv 链接）。
- [Awesome-LLM-Quantitative-Trading-Papers](https://github.com/Tom-roujiang/Awesome-LLM-Quantitative-Trading-Papers)：LLM 量化交易论文清单（据我们统计，有 37 个 arXiv 链接、12 个 GitHub 仓库）。
- [awesome-open-source-trading](https://github.com/WallStreetPete/awesome-open-source-trading)：规模最大的清单：据我们统计有 470 个不重复的 GitHub 仓库、94 个 arXiv 链接（含其 JSON 数据文件）。
- [trading-agents (formerly awesome-llm-trading-agents)](https://github.com/bettyguo/trading-agents)：仓库与论文混合清单，每个条目一个文件（据我们统计，有 37 个 GitHub 仓库、33 个 arXiv 链接）。
<!-- /gen:related -->

<a name="how-this-list-is-curated"></a>

## 收录原则

- **来源核查，不是收益验证。** 每个仓库我们都对照一个固定的提交读过，包括 README、许可证文件，还有决定它能不能下单的那几行。这只能说明仓库里有什么，不能说明策略有效，也不能证明哪个收益是真的。装过、端到端跑通过，是更进一步的结论；只有页面上明确写了的才算（见[组件矩阵](docs/components.md)，英文）。
- **收什么，不收什么。** 收录让 LLM 或智能体做研究、决策或交易的公开仓库和已发表的论文、文章、帖子，也收这类系统依赖的数据、执行和 Harness 基础设施。不收没有智能体接口的通用量化库（见 [awesome-quant](https://github.com/wilsonfreitas/awesome-quant)）、闭源产品和卖信号的服务。
- **准入门槛。** 仓库要有已发布的代码、读得懂的 README，还要有自己独特的用途。只发了公告、还没有代码的，放进分层页的观察名单；已归档或已弃用的，移到归档区。
- **许可证逐个看原文。** 每个仓库都读过许可证文件原文，标为开源、混合（🧩）、受限（🔒）或待确认（❓），首页分开计数。本清单从不把收录的项目统称为开源；这里说“仓库”，只表示代码公开。
- **每个条目都写限制。** 只写最可能改变你取舍的那一条，比如环境要求、只能模拟、下单权限、缺数据、少见的许可证。
- **收了不等于读了。** 论文标出阅读深度（📖 全文精读、🗂️ 方法卡片、🔖 仅读摘要）；仓库也一样（🔬 深度拆解，或浏览过 README 和代码）。
- **证据可以点开看。** 分层页上每个条目都链接到核验时的提交（🔍）。下单权限（⚡ 📝）、待确认或受限的许可证、维护声明，都链接到这个提交里的具体行。DEMO 模式和只读模式不算模拟交易。
- **两种日期，分开记。** 每周有一个任务重新检查所有论文、仓库、文章和证据链接，并公布有变化的地方（[最新报告](https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml)，也见页首的“来源核查”徽章）。条目上的核验日期，是有人最后一次对照链接里的提交读这个仓库的日期；每周任务跑通了也不会改它。活跃度按这个日期时的最近提交计算，所以核验过期了，一眼就看得出来。
- **页面由数据生成。** 这些页面都是 [`tools/build.py`](tools/build.py) 从 [`catalog/`](catalog/) 生成的，中英文出自同一份条目；页面没跟上数据，CI 就会报错。详见[方法论](docs/07-methodology.md)。

<a name="contributing"></a>

## 参与贡献

欢迎推荐项目，也欢迎纠错。最快的办法是开一个 [issue](https://github.com/orangejustin/awesome-agentic-trading/issues/new/choose)，贴上链接，写一句说明；条目模板和准入规则见 [CONTRIBUTING.md](CONTRIBUTING.md)。

<a name="license"></a>

## 许可证

本仓库的文字和工具采用 [MIT](LICENSE) 许可证；链接到的论文和仓库沿用各自的许可证。
