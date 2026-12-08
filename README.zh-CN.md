<p align="center"><img src="assets/banner.svg" alt="Awesome Agentic Trading" width="100%"></p>

<h1 align="center">Awesome Agentic Trading</h1>

<p align="center"><a href="README.md">English</a> | <b>简体中文</b> | <a href="README.zh-TW.md">繁體中文</a></p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/ci.yml"><img src="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml"><img src="https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml/badge.svg" alt="来源核查"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs welcome"></a>
</p>

> 一份逐条核对过来源的指南，帮助你构建和评测**由 LLM 驱动的交易系统**：公开仓库、论文、文章与帖子，按系统的五层组织：**数据层 → Agent 层 → 执行层 → Harness 层 → 应用层**。

<!-- gen:headline -->87 个仓库（73 个开源 · 7 个混合或受限许可 · 7 个许可待确认）· 76 篇论文 · 46 篇文章与帖子 · 5 个深度拆解<!-- /gen:headline -->。每个仓库条目都写明做什么、能否下单、采用什么许可证，以及最关键的限制；每篇论文都标明我们实际读到了什么程度。

**“核验”指什么。** 每个仓库都在一个确定的提交上读过：README、许可证文件，以及决定它能否下单的那几行。这是*来源核查*：它说明仓库里有什么，不说明策略有效，也不说明任何收益属实。安装项目、端到端跑通是更强的结论，只有页面明确写出时才成立（见[组件矩阵](docs/components.md)，英文）。程序每周重新检查全部链接（[最新报告](https://github.com/orangejustin/awesome-agentic-trading/actions/workflows/verify.yml)）；条目上的核验日期是人最后一次读它的日期，程序不会改动。

**三条入口：**

- 🔎 **找工具：** 在[从这里开始](#从这里开始)按你要做的事来选，在[项目目录](#项目目录)浏览全部仓库及各自的限制，或用[组件矩阵](docs/components.md)（英文）挑选能配合使用的组件。
- 🧭 **理解这个领域：** [五层结构](#五层结构)解释五层各自回答的问题，[近期里程碑](#近期里程碑)与[完整时间线](docs/milestones.zh-CN.md)说明它如何走到今天，[第一性原理](docs/00-first-principles.md)（英文）与[深度拆解](#指南与深度拆解)可以继续深入。
- 🧪 **核验一项声明：** [证据告诉我们什么](#证据告诉我们什么)列出四条发现并附来源，[如何读回测](docs/06-reading-a-backtest.md)（英文）与[评测工具](#实验工具)让你自己检验一个数字，[论文与代码核对](docs/05-claim-audit.md)（英文）记录了论文与代码对不上的地方。

> [!WARNING]
> 仅供研究与学习，不构成任何投资建议。部分工具可以下真实订单（标记为 ⚡，链接到支持该结论的原文行）；请先用只读模式，或在有模拟盘时先用模拟账户。被收录不代表项目能盈利或可直接用于生产。


## 目录

- [从这里开始](#从这里开始)
- [五层结构](#五层结构)
- [证据告诉我们什么](#证据告诉我们什么)
- [近期里程碑](#近期里程碑)
- [项目目录](#项目目录)：[数据层](#1-数据层智能体看到什么) · [Agent 层](#2-agent-层智能体如何思考) · [执行层](#3-执行层智能体如何下单) · [Harness 层](#4-harness-层如何运行测试并信任它) · [应用层](#5-应用层用它做出什么)
- [综述](#综述)
- [指南与深度拆解](#指南与深度拆解)
- [实验工具](#实验工具)
- [相关清单](#相关清单)
- [收录原则](#收录原则)
- [参与贡献](#参与贡献)

## 从这里开始

| 你想要 | 从这里开始 | 所在层 |
|---|---|---|
| 研究一家公司并写报告，且数字由代码计算 | [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) | 应用层 |
| 研究会辩论个股的多智能体“交易公司” | [TradingAgents](https://github.com/TauricResearch/TradingAgents)、[ContestTrade](https://github.com/FinStep-AI/ContestTrade) | Agent 层 |
| 在模拟基金里试验投资智能体 | [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund) | 应用层 |
| 自动化因子与模型研究 | 基于 [Qlib](https://github.com/microsoft/qlib) 的 [RD-Agent](https://github.com/microsoft/RD-Agent) | 应用层、Harness 层 |
| 给智能体接入行情数据 | [OpenBB](https://github.com/openbq-org/OpenBB)、[Yahoo Finance MCP](https://github.com/Alex2Yang97/yahoo-finance-mcp)、[Massive MCP Server](https://github.com/massive-com/mcp_massive) | 数据层 |
| 让智能体下单，先确保安全 | [Alpaca MCP Server](https://github.com/alpacahq/alpaca-mcp-server)（默认模拟盘）、[tastytrade MCP](https://github.com/tastytrade/tastytrade-mcp)（只读或沙箱模式）、[CCXT](https://github.com/ccxt/ccxt)（ccxt-mcp：交易权限默认关闭，需手动开启） | 执行层 |
| 为自己的系统挑选能配合的组件 | [组件矩阵](docs/components.md)（英文）：语言、运行环境、接口、输入输出、密钥与费用、下单权限 | 全部 |
| 用成熟引擎回测与实盘 | [LEAN](https://github.com/QuantConnect/Lean)、[NautilusTrader](https://github.com/nautechsystems/nautilus_trader) | 执行层 |
| 评测或压力测试交易智能体 | [DeepFund](https://github.com/HKUSTDial/DeepFund)、[Live Trade Bench](https://github.com/ulab-uiuc/live-trade-bench)、[TradeTrap](https://github.com/Yanlewen/TradeTrap) | Harness 层 |
| 看真实的前向记录，无论好坏 | [Kalshi AI Trading Bot](https://github.com/ryanfrigo/kalshi-ai-trading-bot)（公开了自己“未测出优势”的结论）、[LLM Trading Lab](https://github.com/LuckyOne7777/LLM-Trading-Lab) | Harness 层 |
| 判断别人给你看的回测是否可信 | [如何读回测](docs/06-reading-a-backtest.md)（英文）与[评测工具](#实验工具) | Harness 层 |

## 五层结构

<p align="center"><img src="assets/stack.zh-CN.svg" alt="智能体交易系统的五层结构" width="100%"></p>

数据层、Agent 层、执行层构成主流程：看见、思考、行动。Harness 层包裹这三层，决定你如何运行、测试并信任它们；应用层位于最上方。每一层都有独立页面（英文），收录该层全部仓库、论文、文章与帖子、每个标记背后的证据，以及常见失败模式和构建建议。[条目如何归层 →](layers/README.md#how-entries-are-placed)

<!-- gen:stack -->
| 层 | 回答的问题 | 仓库 | 论文 | 文章 |
|---|---|---|---|---|
| [1. 数据层](layers/data.md) | 智能体知道什么？什么时候知道的？ | 17 | 6 | 7 |
| [2. Agent 层](layers/agent.md) | 拿到信号之后，结论是什么？理由如何论证？ | 8 | 22 | 3 |
| [3. 执行层](layers/execution.md) | 决策如何安全地变成成交？ | 18 | 3 | 10 |
| [4. Harness 层](layers/harness.md) | 结果是真的吗？如果它不再成立，我们能及时发现吗？ | 24 | 30 | 16 |
| [5. 应用层](layers/application.md) | 它为用户端到端完成什么工作？ | 20 | 8 | 10 |
<!-- /gen:stack -->

## 证据告诉我们什么

- **我们没能重新生成任何一个头条交易结果。** 在我们检查的提交上，读过的三个公布交易结果表的智能体系统（TradingAgents、FinMem、ContestTrade）都没有提供复现该表所需的完整代码和数据。这说的是这些仓库在这些提交上的情况，不代表没有人尝试过：我们所知的唯一一次独立重跑（FINSABER 重跑 FinMem）得到的收益低得多（[论文与代码核对](docs/05-claim-audit.md)）。
- **头条 Sharpe 只来自几个月的数据。** 三个月数据下 Sharpe 的标准误约为 2，95% 区间大约是 ±4。观测到的 Sharpe 为 1 时，需要约 2.7 年记录才刚好通过对零的 95% 检验；要以 80% 的把握检出真实 Sharpe 为 1，大约需要六年（[如何读回测](docs/06-reading-a-backtest.md)）。
- **架构对比很少控制成本。** TradingAgents 每个决策调用模型 11 次以上，却只和规则基线比较，而不是和同一模型的单次调用比较（[公平评测](docs/04-fair-evaluation.md)）。
- **热门清单几乎不重叠。** 四个清单共链接 584 个仓库，没有一个同时出现在四个清单里（[清单对比](docs/03-lists-compared.md)）。

## 近期里程碑

<!-- gen:recent -->
- **2026-07** · [盈透证券向任意客户端开放 MCP 服务](https://fxnewsgroup.com/forex-news/retail-forex/interactive-brokers-enables-traders-to-connect-their-accounts-to-any-mcp-compatible-ai-application/)：全球性券商向任意兼容智能体开放远程 MCP 服务，支持 OAuth 授权与撤销。来源为行业媒体报道。
- **2026-05** · [Robinhood 向智能体开放实盘交易](https://robinhood.com/newsroom/robinhood-is-now-open-to-agents/)：大型零售券商通过 MCP 向第三方智能体开放官方下单通道，配以隔离账户、交易预览与紧急停止：下单权限成为产品功能。
- **2025-12** · [FINRA 监管报告首次专门讨论 AI 智能体](https://www.finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/gen-ai)：美国监管机构定义了 AI 智能体并列出机构必须监督的风险（自主性、权限、可审计性），让 Harness 设计变成合规问题。
- **2025-10** · [Alpha Arena：大模型公开用真金白银交易](https://x.com/jay_azhang/status/1979312946154033227)：六个模型各持 1 万美元，公开自主交易加密永续合约；Qwen 3 MAX 于 2025-11-03 位列第一。它让实盘记录进入主流视野，也暴露了单次运行之短。
<!-- /gen:recent -->

[完整时间线：从 FinRL（2020）到今天 →](docs/milestones.zh-CN.md)

## 项目目录

全部收录的仓库，按层排列。每个一行：先说它是什么，再用 ⚠️ 写出最可能改变你选择的限制。每个条目核验时的提交、核验日期和许可证证据都在对应的分层页上。

**图例：** ⚡ 可下真实订单 · 📝 仅模拟交易（两者都链接到支持该结论的原文行）· 🟡 放缓 · ⚪ 停更：最近提交早于核验日 90 天以上，或一年以上 · 💤 作者声明不再维护 · 🧩 开源核心含专有部分 · 🔒 源码可见但受限 · ❓ 许可待确认 · 🧰 用于此环节的通用工具 · 🔬 我们的深度拆解。没有标记表示活跃且采用开源许可证。同一类别内，金融专用项目在前，通用工具（🧰）在后；各自按已记录的 GitHub Star 数排序：这是热度信号，不是质量评分。

<!-- gen:directory -->
### 1. 数据层：智能体看到什么

> 智能体知道什么？什么时候知道的？

**17 个仓库 · 6 篇论文 · 7 篇文章** · [分层页：证据链接、核验日期、全部论文（英文）→](layers/data.md)

#### 行情与基本面数据

- [OpenBB](https://github.com/openbq-org/OpenBB) — 面向 Python 与 AI 智能体的开放金融数据集成平台。 ⚠️ 只管取数，时点正确性需自己保证。
- [AKShare](https://github.com/akfamily/akshare) 🧰 — 把中国及全球公开行情、宏观与新闻数据取成 pandas，附面向 LLM 的 llms.txt。 ⚠️ 抓取型接口会随网站改版失效；为当前数据而非时点数据；MCP 与 HTTP 接口由独立的 AKTools 项目提供。

#### 财报、新闻与文本

- [edgartools](https://github.com/dgunning/edgartools) — 把 SEC EDGAR 公告转成 Python 对象与 DataFrame，并提供面向智能体的 MCP 服务。 ⚠️ 仅覆盖美国 SEC 申报主体；请求须带联系身份并遵守 SEC 限速。
- [FNSPID](https://github.com/Zdong104/FNSPID_Financial_News_Dataset) [💤](https://github.com/Zdong104/FNSPID_Financial_News_Dataset/blob/4054842ec476953b30ee874d4b7e8eea786a21fa/README.md?plain=1#L3) 🔒 `CC-BY-NC-4.0` — 4,775 家标普 500 公司在 1999–2023 年间按时间对齐的新闻与价格数据。 ⚠️ 数据止于 2023 年；许可证文件（CC BY-NC）与 README 说明冲突；已停止维护。
- [Agent-Reach](https://github.com/Panniantong/Agent-Reach) 🧰 — 让编程智能体读取 X、Reddit、小红书、雪球、视频字幕等平台的命令行工具。 ⚠️ 复用浏览器登录 Cookie（建议用小号）；有平台条款风险；健康检查通过不等于取数正确。
- [OpenCLI](https://github.com/jackwener/OpenCLI) 🧰 — 把网站变成 JSON 命令的浏览器自动化命令行，通过已登录的 Chrome 为智能体取数。 ⚠️ 以已登录账户的权限运行；网站改版会导致适配器失效；应只放行只读命令。
- [Trafilatura](https://github.com/adbar/trafilatura) 🧰 — 从新闻、公告网页中抽取正文与元数据（标题、作者、日期） ⚠️ 只负责抽取，不支持登录与 JavaScript 渲染；仍需遵守网站条款。

#### 面向智能体的数据服务（MCP）

- [TradingMCP](https://github.com/atilaahmettaner/tradingmcp) — 无界面 MCP 服务：行情、期权、主力资金解读、滚动回测与新闻情绪，数据来自 Yahoo Finance、CoinGecko 与 Marketaux。 ⚠️ Yahoo 与 CoinGecko 数据可能延迟；README 推广付费托管版；回测结果未经审计。
- [Financial Datasets MCP Server](https://github.com/financial-datasets/mcp-server) ⚪ — 提供 Financial Datasets API 财务、价格与新闻的 MCP 服务器。 ⚠️ 需要 Financial Datasets API 密钥；最后提交于 2025-06-05。
- [Massive MCP Server](https://github.com/massive-com/mcp_massive) — Massive（原 Polygon.io）行情 API 的官方 MCP 服务器。 ⚠️ 作者标注为实验性，且需要 API 密钥。
- [Yahoo Finance MCP](https://github.com/Alex2Yang97/yahoo-finance-mcp) — 为 LLM 客户端提供 Yahoo Finance 数据的 MCP 服务器。 ⚠️ 基于 yfinance 当前数据而非时点存档，不适合回测。
- [EODHD MCP Server](https://github.com/EodHistoricalData/EODHD-MCP-Server) — EODHD 的 MCP 服务：88 个工具，覆盖全球日线、分钟线与逐笔行情、基本面、新闻和宏观。 ⚠️ 需要 EODHD 密钥；许多工具要求特定付费套餐；有三个工具会触发邮件报告。
- [Alpha Vantage MCP Server](https://github.com/alphavantage/alpha_vantage_mcp) — Alpha Vantage 官方 MCP 服务：把行情、基本面、宏观和技术指标接口变成智能体工具。 ⚠️ 需要 API 密钥；免费密钥限速严格，部分功能需付费；不保证时点数据。
- [MaverickMCP](https://github.com/wshobson/maverick-mcp) — 本地股票分析 MCP 服务器：行情、指标、选股、组合记录，可选回测。 ⚠️ 数据来自 yfinance，可能延迟或出错；不能下单。
- [TradingView MCP (Desktop), iliaal fork](https://github.com/iliaal/tradingview-mcp) — 让智能体读取并操作本地 TradingView 桌面版的 MCP 服务：图表、指标、Pine 脚本、告警。 ⚠️ 经未公开接口操控桌面应用（有条款风险）；没有只读模式；原仓库已不可访问。

#### 数据校验与证据记录

- [macro-time-machine (pitfred)](https://github.com/Nadimul96/macro-time-machine) 🧩 `MIT code; bundled ALFRED data under FRED terms` — FRED/ALFRED 时点数据库：按某一天实际发布的版本查询宏观序列。 ⚠️ 仅 4 个宏观序列，精度到日；仓库自带 ALFRED 数据与 FRED 禁止缓存的条款未厘清。
- [pandera](https://github.com/unionai-oss/pandera) 🧰 — 数据框的模式与统计校验：缺 K 线、类型错误、价格越界时立即失败。 ⚠️ 只检查结构与取值，无法单独发现前视偏差、幸存者偏差或数据过期。

#### 必读

- [Can ChatGPT Forecast Stock Price Movements? Return Predictability and Large Language Models](https://arxiv.org/abs/2304.07619) — Alejandro Lopez-Lira et al., 2023 · 🗂️ 方法卡片. 用 ChatGPT/GPT-4 给新闻标题打分，并用模型截止日期之后的标题检验其对次日收益的预测力；预测力随 LLM 普及而减弱。
- [FNSPID: A Comprehensive Financial News Dataset in Time Series](https://arxiv.org/abs/2402.06698) — Zihan Dong et al., 2024 · 🗂️ 方法卡片. FNSPID：与股价按时间对齐的金融新闻数据集，用于文本加数值的预测研究。
- 📘 [TradingView MCP Server FAQ](https://www.tradingview.com/support/solutions/43000795700-mcp-server-faq/) — TradingView, 未注明日期（2026-12-06 核验）. 接入前必读：不支持无人参与的自动或定时调用，试用账户无权使用，且仅限个人使用，不能接入团队或机器人。部分回答落后于文档（仍写着测试版不支持 Pine，但 2026-11-16 的更新已加入）。适合交互式研究，不适合作为无人值守的数据源。

### 2. Agent 层：智能体如何思考

> 拿到信号之后，结论是什么？理由如何论证？

**8 个仓库 · 22 篇论文 · 3 篇文章** · [分层页：证据链接、核验日期、全部论文（英文）→](layers/agent.md)

#### 金融基础模型与推理模型

- [FinGPT](https://github.com/AI4Finance-Foundation/FinGPT) — 开源金融 LLM 项目，含数据管道与 LoRA 微调方案。 ⚠️ 模型与数据项目，未核对交易表现。
- [Qwen DianJin](https://github.com/aliyun/qwen-dianjin) — 阿里云金融推理模型、数据与基准合集。 ⚠️ 属研究合集而非交易系统，各子项目文档与许可证独立。
- [Kronos](https://github.com/shiyu-coder/Kronos) 🟡 — 面向 K 线（OHLCV）序列的基础模型，已发布权重与微调脚本。 ⚠️ 研究级预测；使用前须在样本外与简单基线、随机游走对比。

#### 多智能体决策架构

- [TradingAgents v0.7 (the paper's LangGraph framework)](https://github.com/TauricResearch/TradingAgents/tree/0.7.x) [🔬](docs/teardowns/tradingagents.md) — 论文中的 LangGraph 多智能体交易公司，经分析与风控辩论输出五级评级（0.7.x 分支） ⚠️ 仅评估决策质量，无组合模拟与论文评测框架；上游主分支已换成另一个产品。
- [QuantAgent / QuantHarness](https://github.com/Y-Research-SBU/QuantHarness) — LangGraph 多智能体短线技术分析系统。 ⚠️ 论文回测未重跑，短周期结果需长记录验证。
- [ContestTrade](https://github.com/FinStep-AI/ContestTrade) 🟡 [🔬](docs/teardowns/contesttrade.md) — 多智能体竞赛框架，按预测 Sharpe 分配权重。 ⚠️ 仓库无回测代码，无法复现论文 Table 1 结果。

#### 单智能体、记忆与反思

- [FinMem](https://github.com/pipiku915/FinMem-LLM-StockTrading) ⚪ [🔬](docs/teardowns/finmem.md) — 带风险画像与三层衰减记忆的单一交易智能体。 ⚠️ 仓库不含市场数据，仅有占位文件和伪造样例压缩包。

#### 强化学习与学习型策略

- [FinRL](https://github.com/AI4Finance-Foundation/FinRL) [⚡](https://github.com/AI4Finance-Foundation/FinRL/blob/d08e638dc7cafd374a631d48573ad354b37687ad/README.md?plain=1#L55) — 面向股票交易环境的深度强化学习库与教程。 ⚠️ 偏教学的强化学习环境，带基础的 Alpaca 实盘支持；生产用途请用 FinRL-X。

#### 必读

- [FinMem: A Performance-Enhanced LLM Trading Agent with Layered Memory and Character Design](https://arxiv.org/abs/2311.13743) — Yangyang Yu et al., 2023 · 📖 全文精读. 单一交易智能体：新闻、10-Q、10-K 三层衰减记忆加风险画像提示词；在 5 只股票上测试约 6 个月。
- [FinCon: A Synthesized LLM Multi-Agent System with Conceptual Verbal Reinforcement for Enhanced Financial Decision Making](https://arxiv.org/abs/2407.06567) — Yangyang Yu et al., 2024 · 🗂️ 方法卡片. 经理—分析师层级结构，加一个风控组件，把每轮自我批评作为“概念化语言强化”反馈回去。
- [TradingAgents: Multi-Agents LLM Financial Trading Framework](https://arxiv.org/abs/2412.20138) — Yijia Xiao et al., 2024 · 📖 全文精读. 按角色组织的 LLM“交易公司”：分析师、多空辩论、交易员、风险辩论、组合经理；回测仅覆盖 2024 年 1–3 月的少数美股科技股。
- 🎤 [How Bridgewater's AIA Labs Built PAT: The AI Pocket Analyst Tool](https://www.bridgewater.com/aia-labs/how-bridgewaters-aia-labs-built-pat-the-ai-pocket-analyst-tool) — Brendan McManus, Michael Ran, Santi Weight (Bridgewater AIA Labs), 2026-05. 大型宏观基金少见的工程分享：如何把编码化的投资知识与智能体式 LLM 工作流、投资人反馈循环结合起来。

### 3. 执行层：智能体如何下单

> 决策如何安全地变成成交？

**18 个仓库 · 3 篇论文 · 10 篇文章** · [分层页：证据链接、核验日期、全部论文（英文）→](layers/execution.md)

#### 券商与交易场所工具

- [CCXT (with ccxt-mcp)](https://github.com/ccxt/ccxt) [⚡](https://github.com/ccxt/ccxt/blob/c8ac0b4547f98559a626166f50b9fe24c0e18ad9/mcp/README.md?plain=1#L16-L22) — 统一接入 100 多家加密货币交易所的 API，现附以安全护栏为设计核心的官方 MCP 服务。 ⚠️ MCP 服务尚早期；交易权限等级写在同时保存密钥的本地配置中。
- [AgentKit](https://github.com/coinbase/agentkit) [⚡](https://github.com/coinbase/agentkit/blob/7fdeb737b1c584db84fe368005b7f6630d114e3c/README.md?plain=1#L200-L204) — 为 AI 智能体提供加密钱包与链上操作：转账、兑换、支付。 ⚠️ 默认无审批、限额与白名单：提示注入可能转走资金，须先加护栏。
- [Alpaca MCP Server](https://github.com/alpacahq/alpaca-mcp-server) [⚡](https://github.com/alpacahq/alpaca-mcp-server/blob/9daa38cc41d2327467b8dd83cceb06b457074cbc/README.md?plain=1#L245-L258) — 让 LLM 客户端查询行情并通过 Alpaca 下单的 MCP 服务器。 ⚠️ 默认模拟盘，但一个开关即切到实盘；未限制时所有工具集均开启。
- [Kraken CLI](https://github.com/krakenfx/kraken-cli) [⚡](https://github.com/krakenfx/kraken-cli/blob/671cdd7f1483409f7b45554725f2a07ac5abd33f/README.md?plain=1#L314-L317) — Kraken 官方命令行与 MCP 服务：实盘下单、出入金，并内置按实时价格成交的模拟引擎。 ⚠️ 命令行实盘下单没有确认提示；MCP 的审批关卡取决于客户端，且可以关闭。
- [Polymarket MCP Server](https://github.com/caiovicentino/polymarket-mcp-server) [⚡](https://github.com/caiovicentino/polymarket-mcp-server/blob/c81ac99980b2afab21a2d739614bebc56c6f0532/README.md?plain=1#L184-L195) — 提供 45 个 Polymarket 交易与监控工具的 MCP 服务器。 ⚠️ 完整模式用钱包真实资金交易；DEMO 模式只读；Polymarket 没有模拟盘账户。
- [OKX Agent Trade Kit](https://github.com/okx/agent-trade-kit) [⚡](https://github.com/okx/agent-trade-kit/blob/ad9eef484761859ed9f54be40dd42c4d3a227b78/packages/core/src/tools/spot-trade.ts#L30-L36) — OKX 官方 MCP 服务与命令行：行情、下单、划转、理财和机器人都成为智能体工具。 ⚠️ 除非使用模拟盘配置或加 --read-only，写入工具直接作用于真实账户；没有内置确认步骤。
- [fintool](https://github.com/second-state/fintool) [⚡](https://github.com/second-state/fintool/blob/177a9b8e3a09e507cdb2c8458f2be4b9574abaaf/README.md?plain=1#L86-L97) 🟡 ❓ `MIT` — 为智能体提供分交易所交易与行情的 Rust CLI 套件。 ⚠️ 可在真实交易所下单，建议先用小仓位或测试网。
- [Condor](https://github.com/hummingbot/condor) [⚡](https://github.com/hummingbot/condor/blob/2d8f563667eaa1dcadc7ed7848a29a10d095df54/README.md?plain=1#L29-L31) — 通过 Hummingbot API 监控和交易的 Telegram 机器人与面板，内置 LLM 智能体。 ⚠️ 会下真实加密订单并保存交易所密钥；需部署 Hummingbot API；使用统计默认开启。
- [Schwab MCP](https://github.com/jkoelker/schwab-mcp) [⚡](https://github.com/jkoelker/schwab-mcp/blob/95ab0d45907a12b93ba0008a2072ec282a0644c2/README.md?plain=1#L144-L162) — 嘉信理财（Schwab）社区版 MCP 服务：行情、期权链、持仓与下单，下单前需人工审批。 ⚠️ 非官方；审批后即对真实账户下单；需申请 Schwab 开发者应用。
- [Bybit MCP Server](https://github.com/bybit-exchange/trading-mcp) [⚡](https://github.com/bybit-exchange/trading-mcp/blob/a8388ef6c950f2cb12f6622c463e757a9098ec6a/src/tools/trade/createOrder.ts#L46-L51) — Bybit 官方 MCP 服务：约 400 个 V5 接口工具，覆盖行情、下单、借贷和理财。 ⚠️ 不设 BYBIT_TESTNET=true 即为主网；高风险工具要求客户端能弹出确认表单；没有只读开关。
- [tastytrade MCP](https://github.com/tastytrade/tastytrade-mcp) [⚡](https://github.com/tastytrade/tastytrade-mcp/blob/140dcb046127c45faa4f250ce8a049aa11d7248a/README.md?plain=1#L10-L19) — tastytrade 官方 MCP 服务：行情、期权链、持仓与下单。 ⚠️ 默认连接生产环境（真实资金）；应先用只读或沙箱模式。
- [Longbridge MCP Server](https://github.com/longbridge/longbridge-mcp) [⚡](https://github.com/longbridge/longbridge-mcp/blob/e2a432bbc73b900365274e7e9a87beb43eece76d/README.md?plain=1#L140) — 长桥官方 MCP 服务：203 个工具，覆盖美股港股行情、研究、下单、基金、定投与网格。 ⚠️ 默认作用于真实账户；写操作须经确认表单或引用预演返回的确认码；模拟盘需手动开启。
- [Interactive Brokers MCP](https://github.com/code-rabi/interactive-brokers-mcp) [⚡](https://github.com/code-rabi/interactive-brokers-mcp/blob/3caecfc5072dab09b832728085636fa4fd90e9fc/README.md?plain=1#L225) 🟡 🧩 `MIT` — 社区版盈透证券 MCP 服务器：持仓、行情、Flex 报表和下单。 ⚠️ 非官方 alpha 版；不设只读模式即可下单，实盘还是模拟取决于登录的账户；打包了 IB 的专有网关。
- [Kite MCP Server](https://github.com/zerodha/kite-mcp-server) [⚡](https://github.com/zerodha/kite-mcp-server/blob/5e044dc11c0846794af1a3f1e74bf50701cf44e3/README.md?plain=1#L203-L218) 🟡 — Zerodha 官方 Kite MCP 服务器：持仓、行情、下单和 GTT 单，面向印度市场。 ⚠️ 自建部署才会实盘下单，需自备 Kite Connect 密钥；官方托管服务不含下单工具。
- [TickWire](https://github.com/Mathieu2301/tickwire) [⚡](https://github.com/Mathieu2301/tickwire/blob/1e3019970e563934db46ee1c1a34785de4eff78f/docs/agents.md?plain=1#L307-L311) — 面向编程智能体的 TypeScript 行情工具包，走交易所与券商官方接口：K 线、盯盘、回测，以及带防护的模拟或实盘下单。 ⚠️ 交易者设置限额并开启后即可向真实账户下单；默认不逐单确认。

#### 交易引擎（回测与实盘同一套代码）

- [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) [⚡](https://github.com/nautechsystems/nautilus_trader/blob/49125fa070b5e48cf0663fc917f8be3024ea010d/README.md?plain=1#L61) — 同一策略代码可用于回测与实盘的事件驱动引擎。 ⚠️ 通用引擎，非 LLM 专用，智能体接入需自建。
- [LEAN](https://github.com/QuantConnect/Lean) [⚡](https://github.com/QuantConnect/Lean/blob/5871a1d2832b2e604d65060abce3ecd5d9a14c6a/readme.md?plain=1#L97) — 用于研究、回测与实盘交易的事件驱动交易引擎。 ⚠️ 通用引擎，非 LLM 专用，智能体接入需自建。

#### 从目标权重到订单

- [FinRL-X (FinRL-Trading)](https://github.com/AI4Finance-Foundation/FinRL-Trading) [⚡](https://github.com/AI4Finance-Foundation/FinRL-Trading/blob/4409abe925c904e570be78ebfb5e77ac3491dff8/README.md?plain=1#L61) [🔬](docs/teardowns/finrl-x.md) — 以目标权重为核心的回测与券商下单管线。 ⚠️ RL 配置仅略胜等权，无择时时均不及 QQQ。

#### 必读

- [FinRL-X: An AI-Native Modular Infrastructure for Quantitative Trading](https://arxiv.org/abs/2603.21330) — Hongyang Yang et al., 2026 · 📖 全文精读. FinRL-X：以目标权重为核心的流水线（选股、配置、择时、风控叠加），回测与券商执行共用一套代码；含 2018–2025 回测和 4.5 个月模拟盘。
- 📝 [Robinhood is Now Open to Agents](https://robinhood.com/newsroom/robinhood-is-now-open-to-agents/) — Robinhood, 2026-05. 美国大型零售券商通过官方 MCP 服务向第三方智能体开放实盘交易，采用隔离的智能体专用账户、交易预览与紧急停止开关，是下单权限设计的参考范例。

### 4. Harness 层：如何运行、测试并信任它

> 结果是真的吗？如果它不再成立，我们能及时发现吗？

**24 个仓库 · 30 篇论文 · 16 篇文章** · [分层页：证据链接、核验日期、全部论文（英文）→](layers/harness.md)

#### 研究与回测环境

- [Qlib](https://github.com/microsoft/qlib) — 含数据层、ML 模型库与回测工具的量化研究平台。 ⚠️ 通用量化平台，LLM 智能体部分需自建。
- [Agentic Trading Lab](https://github.com/Open-Finance-Lab/AgenticTrading) [⚡](https://github.com/Open-Finance-Lab/AgenticTrading/blob/03f948ccebc6dfdcaa3a7a0a914b31ce92b07694/dashboard/backend/api/routers/robinhood_live.py#L1-L5) — 构建、回测与模拟交易 LLM 交易智能体的研究平台。 ⚠️ 自带的 Robinhood 实盘通道默认关闭；采用不常见的 OpenMDW-1.0 许可证。

#### 模拟器与纸面交易环境

- [FinRL-Meta](https://github.com/AI4Finance-Foundation/FinRL-Meta) [⚡](https://github.com/AI4Finance-Foundation/FinRL-Meta/blob/fabd0077c1b6cb07d52d6de04315859705884696/README.md?plain=1#L132) — 面向金融强化学习的 Gym 式市场环境与基准。 ⚠️ 为强化学习而建，非 LLM 智能体；模拟盘环境默认连接 Alpaca 模拟接口。
- [StockAgent](https://github.com/MingyuJ666/Stockagent) 🟡 ❓ 无许可证 — LLM 投资者在模拟股票交易所中交易。 ⚠️ 仓库中没有 LICENSE 文件，使用条款不明确。
- [polymarket-paper-trader](https://github.com/agent-next/polymarket-paper-trader) [📝](https://github.com/agent-next/polymarket-paper-trader/blob/55bb35b7956815c71f5fb58292b2d1e859abff05/README.md?plain=1#L13) — 基于 Polymarket 实时订单簿的智能体模拟交易环境。 ⚠️ 仅限预测市场而非股票，成交逼真度为作者自述。
- [MarS](https://github.com/microsoft/MarS) — 微软的订单级市场模拟器，由生成式订单模型驱动。 ⚠️ 只放出 2M 到 10M 的订单模型；需要 GPU 和特权 Docker 容器。
- [TwinMarket](https://github.com/FreedomIntelligence/TwinMarket) 🟡 — LLM 多智能体股市模拟，含行为偏差、论坛和社交网络。 ⚠️ 默认每个模拟投资者每个模拟日都调用 LLM，成本随规模增长；2026 年 3 月后未更新。

#### 基准、竞技场与前向记录

- [AI-Trader](https://github.com/HKUDS/AI-Trader) [📝](https://github.com/HKUDS/AI-Trader/blob/d03ff6c056b32ced735adf7c19ed8175adb1c8df/README.md?plain=1#L119) 🟡 ❓ `MIT` — 外部 AI 智能体注册交易的平台与实时排行榜。 ⚠️ 仓库根目录无 LICENSE 文件，仅 README 徽章标注 MIT。
- [LLM Trading Lab](https://github.com/LuckyOne7777/LLM-Trading-Lab) 🟡 ❓ 无许可证 — ChatGPT 管理真实资金微盘股组合的六个月实盘记录。 ⚠️ 仅一次六个月运行且由作者自评；代码无券商接口；无许可证文件。
- [PIXIU / FinBen](https://github.com/The-FinAI/PIXIU) — 开源金融 LLM FinMA 及 FinBen 评测套件。 ⚠️ 任务高分难以反映实际交易表现。
- [DeepFund](https://github.com/HKUSTDial/DeepFund) 🟡 — 在截止日后数据上评测 LLM 基金经理的实时竞技场。 ⚠️ 不进行交易（在实时数据上为决策打分）；结果依赖较短的实时窗口。
- [StockBench](https://github.com/ChenYXxxx/stockbench) ⚪ — 回测基准：LLM 智能体用 2024 年之后的数据连续数月管理 20 只道指成分股组合。 ⚠️ 仅 20 只股票、默认四个月窗口；只做回测；较新的模型可能已见过测试区间。
- [Vals Finance Agent benchmark harness](https://github.com/vals-ai/finance-agent) — Vals AI 金融智能体基准的运行框架：让会用工具的 LLM 回答基于 SEC 文件的研究问题。 ⚠️ 完整题集需获批访问受限的 Vals 平台；公开题仅 50 道；搜索接口需付费密钥。
- [Live Trade Bench](https://github.com/ulab-uiuc/live-trade-bench) [📝](https://github.com/ulab-uiuc/live-trade-bench/blob/05fbfec8df76c2c309201e6b4b7c26aff7e6d0f9/README.md?plain=1#L64-L71) 🟡 🔒 `PolyForm-Noncommercial-1.0.0` — 用美股与 Polymarket 的实时行情运行并监控 LLM 交易智能体（模拟组合） ⚠️ 只是实时行情上的模拟组合，不动用真实资金；非商业许可。
- [FAB: Finance Agents Benchmark](https://github.com/SecondState-ai/finance-agents-benchmark) — 尽职调查基准：在虚构公司数据室中完成 50 道按评分细则打分的任务，公开 600 次运行。 ⚠️ 仅一家虚构公司，考的是尽调而非交易；每条标准由 LLM 裁判评分。

#### 稳健性与偏差控制

- [TradeTrap](https://github.com/Yanlewen/TradeTrap) 🟡 — 面向 LLM 交易智能体的故障注入测试工具。 ⚠️ 测的是鲁棒性，不是盈利能力。
- [FINSABER](https://github.com/waylonli/FINSABER) [⚡](https://github.com/waylonli/FINSABER/blob/e72c26206d08de2ffeab736b96878109f144040f/rl_traders/finrl/config.py#L75) — 针对偏差设计的回测框架，在数十年、多标的上检验 LLM 投资策略。 ⚠️ 只是回测器；附带的 FinRL Alpaca 代码默认模拟盘，改地址可实盘；复现论文需用 reproduce 分支。

#### Agent Harness：循环、评测、追踪与状态

- [Harbor](https://github.com/harbor-framework/harbor) 🧰 — 容器化的智能体评测框架：任务、写入奖励的独立验证器、基准与 RL 轨迹。 ⚠️ 行情数据与模拟器需打包成容器任务；云沙箱需付费。
- [Harness²](https://github.com/google-research/harness2) 🧰 — 在不改模型权重的前提下按任务调优智能体 Harness（提示词、工具、记忆、技能）的研究框架。 ⚠️ 研究代码，评测基准与交易无关；须保留改进循环看不到的留出集。
- [Langfuse](https://github.com/langfuse/langfuse) 🧩 `MIT + proprietary ee/` 🧰 — 可自托管的 LLM 应用与智能体追踪、提示词管理与评测平台。 ⚠️ ee/ 目录采用单独许可证；自托管需部署多个服务。
- [learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) 🧰 — 用 Python 从零逐步搭建小型编程智能体 Harness 的教程。 ⚠️ 教学代码，非生产级；与 Anthropic 无关。
- [Pi (with Pi Durable)](https://github.com/earendil-works/pi) 🧰 — 极简、可改造的 TypeScript 智能体 Harness；Pi Durable 为每一步做检查点，崩溃后可续跑。 ⚠️ Durable 包仍属实验性；续跑某一步不等于对账真实副作用（如订单）
- [promptfoo](https://github.com/promptfoo/promptfoo) 🧰 — 声明式的提示词与智能体评测和红队测试，可在 CI 中运行。 ⚠️ 通用 LLM 评测：交易专用评分器、行情样例与盈亏指标需自行编写。
- [Single Agent Loop Kit](https://github.com/anthropics/single-agent-loop-kit) [💤](https://github.com/anthropics/single-agent-loop-kit/blob/c43796287b83bec847db923f07131d1cc8de750d/README.md?plain=1#L11) 🧰 — 度量多智能体系统、并在评测下把子智能体合并进单循环的参考工具包。 ⚠️ 参考实现，不再维护；示例是客服场景而非交易。

#### 必读

- [Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?](https://arxiv.org/abs/2505.07078) — Weixian Waylon Li et al., 2025 · 📖 部分精读. FINSABER：控制幸存者偏差、前视偏差和数据窥探的回测框架，覆盖二十年、100 多个标的；早先报告的 LLM 优势明显缩小。
- [Time Travel is Cheating: Going Live with DeepFund for Real-Time Fund Investment Benchmarking](https://arxiv.org/abs/2505.11065) — Changlun Li et al., 2025 · 🗂️ 方法卡片. DeepFund：只使用各模型知识截止日之后发布的数据的实时基金竞技场；报告称即使强模型（DeepSeek-V3、Claude-3.7-Sonnet）在实时运行中也亏损。
- [Detecting Lookahead Bias in LLM Forecasts](https://arxiv.org/abs/2512.23847) — Zhenyu Gao et al., 2025 · 🗂️ 方法卡片. 前视倾向（LAP）：只给日期的回忆式提问，估计 LLM 对结果的记忆程度，用于检测预测是否被污染。
- 𝕏 [Season 1 of Alpha Arena has officially ended](https://x.com/jay_azhang/status/1985481491078328621) — Jay A. Zhang (@jay_azhang, Nof1), 2025-11. 赛季结果帖，点明影响结果的设计限制：只有数值时间序列上下文、标的范围窄、动作空间有限、模型“性格”固定。两周、单次运行无法区分能力与运气。
- 📝 [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) — Justin Young (Anthropic), 2025-11. 先由初始化智能体搭好脚手架，再由工作智能体每次只完成一个单元、端到端测试，并为下一次会话留下 git 历史和进度记录。同样适用于持续多天的投研与策略开发。
- 📝 [Your LLM's Alpha Might Be Mere Memorization](https://hedgefundalpha.com/education/your-llms-alpha-might-be-mere-memorization/) — Greg Kapoustin (Hedge Fund Alpha), 2026-04. 从业者文章：LLM 的回测优势常在训练截止日之后消失，因此“时点一致性”不仅要覆盖数据，也要覆盖模型本身。
- 📝 [Building agents: When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop) — Diane Sarkis (Anthropic), 2026-10. 许多智能体用“单循环 + 按需加载技能”比“协调者 + 多个子智能体”效果更好；只在需要隔离上下文、并行独立任务或指令冲突时保留子智能体，并在评测下逐步迁移。直接适用于分析师/风控/交易员式的多智能体团队。

### 5. 应用层：用它做出什么

> 它为用户端到端完成什么工作？

**20 个仓库 · 8 篇论文 · 10 篇文章** · [分层页：证据链接、核验日期、全部论文（英文）→](layers/application.md)

#### 投研与报告

- [daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis) — 按计划为多市场自选股生成 LLM 分析报告，并推送到聊天工具或邮箱。 ⚠️ 只出报告、不下单；需要 LLM 密钥；免费数据源有限流；买卖点位没有前向记录。
- [Claude for Financial Services](https://github.com/anthropics/financial-services) — Anthropic 官方参考实现：面向投研、投行和基金运营的智能体、技能与数据连接器。 ⚠️ 只起草分析材料供人工签核，不做交易；需要 Claude 及付费数据商订阅。
- [Dexter](https://github.com/virattt/dexter) ❓ `MIT` — 自主投研智能体：拆解问题、调用金融数据工具、自查并迭代。 ⚠️ 仅限研究；依赖付费数据 API；README 称 MIT 但无 LICENSE 文件。
- [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) [🔬](docs/teardowns/finrobot.md) — 代码算数、LLM 写叙述的股票研究智能体平台。 ⚠️ 属于股票研究工作站而非交易系统，无可检验的交易业绩声明。
- [OpenAlice](https://github.com/TraderAlice/OpenAlice) [⚡](https://github.com/TraderAlice/OpenAlice/blob/91a316db2da9c6e4d15a9911c3d66e97af07fd24/README.md?plain=1#L98-L101) — 本地工作台：让 Claude Code、Codex 等智能体用上行情工具和需人工批准的下单流程。 ⚠️ 交易执行仍是测试版，启用后可触达真实账户；AGPL-3.0；需自备智能体和模型额度。
- [Claude Trading Skills](https://github.com/tradermonty/claude-trading-skills) — 一组 Claude Skills：市场环境检查、选股、仓位计算、交易日志与回测评审。 ⚠️ 仅辅助决策、不下单；多数选股需 FMP 密钥或付费 FINVIZ Elite；无业绩记录。
- [Trading-R1](https://github.com/TauricResearch/Trading-R1) — 终端里的投研智能体：行情数据、网页检索与估值工具，可导出 PDF 报告并定时推送。 ⚠️ 数据工具需要 Tauric 密钥，会话默认同步到 Tauric；论文模型的权重、训练代码与回测均未发布。
- [LangAlpha](https://github.com/ginlix-ai/langalpha) [⚡](https://github.com/ginlix-ai/langalpha/blob/0c44b3bde05932f842783390f1aeea57a1f03cf8/README.md?plain=1#L7-L10) — 可自托管的智能体工作台：研究市场，并经统一受控的下单路径交易你的券商账户。 ⚠️ 会下实盘单；逐单审批是默认设置，可以关闭；托管 beta 版有付费方案。
- [OpenTerminalUI](https://github.com/Hitheshkaranth/OpenTerminalUI) [📝](https://github.com/Hitheshkaranth/OpenTerminalUI/blob/6800518578528e28a1849773d079f7ae5406662a/README.md?plain=1#L209) — 可自托管的投研终端，AI 分析师会引用公告并标注每个数字的来源。 ⚠️ 单人维护的小项目；免费数据可能延迟或为合成数据（有标注）；仅支持模拟操作。
- [TradingAgents v1 (research terminal)](https://github.com/TauricResearch/TradingAgents) — TradingAgents v1：终端里的研究智能体，带专项子智能体、数据工具与技能。 ⚠️ 多数数据需要 Tauric 密钥；不下单；并非论文中的框架。

#### AI 基金与组合管理

- [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund) [📝](https://github.com/virattt/ai-hedge-fund/blob/5c553b5222044f6a5527bd377b4104c50ee0ad28/README.md?plain=1#L57) — LLM 投资者智能体在真实交易日上运行模拟基金，并支持历史回测回放。 ⚠️ 作者声明仅供教学；只有模拟基金，不下真实订单；结果未经复现。
- [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) [⚡](https://github.com/HKUDS/Vibe-Trading/blob/bd7b97d2cfba43e4675c153cef7ecc3479b5a79e/guides/capabilities.md?plain=1#L196-L198) — 个人交易智能体全栈（CLI、MCP、Web）：投研、带运行卡与验证的回测、模拟账户，以及会对账的实盘执行器。 ⚠️ 实盘券商连接有真实执行风险；未核对表现声明；注意冒名社群与诱导钱包签名的骗局。
- [TradingAgents-CN](https://github.com/hsliuping/TradingAgents-CN) [📝](https://github.com/hsliuping/TradingAgents-CN/blob/7f7afac61695d599edb7b579af004c236d940aa2/README.md?plain=1#L106) 🧩 `Apache-2.0 + proprietary` — 面向 A 股的 TradingAgents 社区衍生框架。 ⚠️ 混合许可：应用层仅源码可见，并非开源。
- [QuantDinger](https://github.com/OpenByteInc/QuantDinger) [⚡](https://github.com/OpenByteInc/QuantDinger/blob/08da2f48bcc63e82d22f8a1c95fee007ef9318e4/README.md?plain=1#L124-L127) 🧩 `Apache-2.0 + source-available clients` — 自托管的 AI 研究、回测与实盘交易后端，带智能体网关和 MCP 服务。 ⚠️ 可下真实订单；智能体默认仅限模拟。网页和移动端为源码可见许可，并非 Apache-2.0。

#### 因子工厂（量化研究自动化）

- [RD-Agent](https://github.com/microsoft/RD-Agent) — 提出、实现并评估量化因子与模型的智能体循环。 ⚠️ 未核对头条结果，因子收益需留出样本检验。
- [QuantaAlpha](https://github.com/QuantaAlpha/QuantaAlpha) 🟡 ❓ `MIT` — LLM 驱动的进化式因子挖掘框架。 ⚠️ 无 LICENSE 文件；MIT 仅见于 README 徽章与 pyproject 分类器。
- [AlphaGen](https://github.com/ICT-FinD-Lab/alphagen) 🟡 ❓ 无许可证 — 基于 Qlib 的强化学习公式化因子生成框架。 ⚠️ 仓库无 LICENSE 文件；核心为强化学习，LLM 模块为后加。

#### 预测市场

- [Kalshi AI Trading Bot](https://github.com/ryanfrigo/kalshi-ai-trading-bot) [⚡](https://github.com/ryanfrigo/kalshi-ai-trading-bot/blob/5d7b70addcc61a1cc1f64f1025f3386888a210b7/README.md?plain=1#L212-L215) — 带边际审计、MCP server 与代理工具的 Kalshi 交易工具包。 ⚠️ 其自身 55 笔前向交易的结论为无可测边际，账户含人工交易。
- [Oracle3](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent) [⚡](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent/blob/8b2aa9901eeeb2ef5e4f349fbbe5e39b3e43eecb/README.md?plain=1#L24-L27) — Kalshi 与 Polymarket 预测市场代理工具包。 ⚠️ 只有声明，没有公开回测或记录。
- [Kalshi Trading Bot CLI](https://github.com/OctagonAI/kalshi-trading-bot-cli) [⚡](https://github.com/OctagonAI/kalshi-trading-bot-cli/blob/fcba2ff115de7cf736b51a0b5611ee7ef709142e/README.md?plain=1#L189-L191) — 估算 Kalshi 市场概率并以分数 Kelly 定仓的 CLI。 ⚠️ 会在 Kalshi 下真实订单；先用自带模拟账本或 Kalshi 演示环境；未公布业绩记录。

#### 必读

- [FinRobot: An Open-Source AI Agent Platform for Financial Applications using Large Language Models](https://arxiv.org/abs/2405.14767) — Hongyang Yang et al., 2024 · 📖 全文精读. FinRobot 白皮书：分层的金融 LLM 智能体平台（智能调度器、金融思维链）；第 5 节展示两个应用样例，没有收益指标。
- [R&D-Agent-Quant: A Multi-Agent Framework for Data-Centric Factors and Model Joint Optimization](https://arxiv.org/abs/2505.15155) — Yuante Li et al., 2025 · 🗂️ 方法卡片. RD-Agent(Q)：多智能体循环，自动提出、实现并评估量化研究中的因子与模型。
- 𝕏 [AI Hedge Fund 2.0 is now live](https://x.com/virattt/status/2075666117293658374) — Virat Singh (@virattt), 2026-07. 热门仓库的重新设计：投资者智能体负责研究，量化模型负责交易，每次决策都给出解释。从业者主动不再让 LLM 决定仓位或直接执行交易。
<!-- /gen:directory -->

## 综述

<!-- gen:surveys -->
- [Large Language Models in Finance: A Survey](https://arxiv.org/abs/2311.10723) — Yinheng Li et al., 2023 · 🗂️ 方法卡片. 实用综述：金融场景中 LLM 的零样本使用、微调与定制训练。
- [A Survey of Large Language Models for Financial Applications: Progress, Prospects and Challenges](https://arxiv.org/abs/2406.11903) — Yuqi Nie et al., 2024 · 🔖 仅读摘要. 金融领域 LLM 应用综述，含前景与挑战。
- [From Deep Learning to LLMs: A survey of AI in Quantitative Investment](https://arxiv.org/abs/2503.21422) — Bokai Cao et al., 2025 · 🔖 仅读摘要. 量化投资中的 AI 综述：从手工特征、深度学习到 LLM 智能体，以 alpha 策略贯穿。
- [The New Quant: A Survey of Large Language Models in Financial Prediction and Trading](https://arxiv.org/abs/2510.05533) — Weilong Fu, 2025 · 🔖 仅读摘要. 以任务为中心的 LLM 收益预测与交易分类体系，基于 50 余篇一手研究。
- [Agentic Trading: When LLM Agents Meet Financial Markets](https://arxiv.org/abs/2605.19337) — Yihan Xia et al., 2026 · 🗂️ 方法卡片. 按架构、能力与适应方式梳理智能体交易的综述。
- [Agentic Quantitative Trading: A Survey of Workflows, Systems, and Evaluation](https://arxiv.org/abs/2608.31041) — Fengrui Hua et al., 2026 · 🔖 仅读摘要. Survey of agentic quantitative trading across five stages (factor mining, signal discovery, portfolio construction, order execution, risk management), covering system architecture, coordination and adaptation, and comparing benchmarks for strategy construction, offline trading, live evaluation and reliability. Limit: Finds that systems remain concentrated on signal discovery, and that strong model or forecasting capability does not reliably translate into trading performance under live conditions and reliability controls.
- [Artificial Intelligence in Equity and Crypto Markets: Progress, Profitability Evidence, and the Limits of Automated Investing](https://arxiv.org/abs/2609.04917) — Linsen Zhu et al., 2026 · 🔖 仅读摘要. Critical review of public research through 31 August 2026 on AI in listed equities, ETFs and crypto markets, organized as an alpha-translation chain from point-in-time information to risk-adjusted returns after costs. Limit: Concludes that within the public evidence examined, no general AI architecture is shown to deliver persistent, cross-regime, capacity-aware net alpha, and that audited live-capital records are few.
<!-- /gen:surveys -->

## 指南与深度拆解

以下页面以英文维护。

| 页面 | 一句话 |
|---|---|
| [第一性原理](docs/00-first-principles.md) | 任何交易系统（无论是否用 LLM）都必须满足的七条。 |
| [五层结构](layers/README.md) | 五层、每层回答的问题，以及条目如何归层。 |
| [证据阶梯](docs/02-evidence-ladder.md) | L0 到 L4：他人能把一项声明检查到什么程度。 |
| [清单对比](docs/03-lists-compared.md) | 四个热门清单覆盖了什么、遗漏了什么。 |
| [公平评测](docs/04-fair-evaluation.md) | 同数据、同模型、同预算，并设单次调用基线。 |
| [论文与代码核对](docs/05-claim-audit.md) | 论文与仓库对不上的地方，附版本号。 |
| [如何读回测](docs/06-reading-a-backtest.md) | 误差范围、记录长度、选择偏差。 |
| [方法论](docs/07-methodology.md) | 目录如何构建，哪些由程序检查。 |
| 深度拆解 | [TradingAgents](docs/teardowns/tradingagents.md) · [FinRobot](docs/teardowns/finrobot.md) · [FinMem](docs/teardowns/finmem.md) · [ContestTrade](docs/teardowns/contesttrade.md) · [FinRL-X](docs/teardowns/finrl-x.md)，均读到指定提交的代码层面。 |
| [组件矩阵](docs/components.md) | 16 个常用组件横向对比：运行环境、接口、输入输出、密钥、下单权限，并附跨层组合示例。 |
| [完整目录](docs/catalog/projects.md) · [全部论文](docs/catalog/papers.md) | 含 Star、证据等级与更长说明的总表。 |
| [方法卡片](docs/cards/index.md) | 机器抽取的论文摘要；每个字段都有程序在原文中找到的引文支撑。 |

## 实验工具

自己动手检验声明。需要 Python 3.11 及以上；除方法卡片抽取外只用标准库。

```bash
python -m tools.evalkit se --sr 5.6 --years 0.25            # 报告的 Sharpe 的标准误
python -m tools.evalkit min-record --sr 1.0                 # Sharpe 与零区分开需要几年记录
python -m tools.evalkit diff-years --delta 0.5 --sr-low 0.5 --rho 0.9   # 区分两个智能体需要几年
python -m tools.evalkit card-template                       # 一次评测应公布的报告卡
python tools/verify.py all                                  # 重新核对每个 arXiv 编号与仓库（需联网）
```

- [`tools/evalkit`](tools/evalkit/)：Sharpe 误差范围、最短记录长度、Deflated Sharpe、配对 bootstrap、预算账本。
- [`tools/extract`](tools/extract/)：生成方法卡片，每篇论文一次 Claude API 调用；引文不在原文中的字段会被程序丢弃。

## 相关清单

本清单的来源与对照对象（[对比](docs/03-lists-compared.md)）。不含智能体组件的通用量化工具，请看 [awesome-quant](https://github.com/wilsonfreitas/awesome-quant)。

<!-- gen:related -->
- [LLMQuant awesome-trading-agents](https://github.com/LLMQuant/awesome-trading-agents) — 智能体交易仓库与工具的链接清单（按我们的链接计数，除自身外有 116 个 GitHub 仓库、3 个 arXiv 链接）。
- [Awesome-LLM-Quantitative-Trading-Papers](https://github.com/Tom-roujiang/Awesome-LLM-Quantitative-Trading-Papers) — LLM 量化交易论文清单（按我们的链接计数，37 个 arXiv 链接、12 个 GitHub 仓库）。
- [awesome-open-source-trading](https://github.com/WallStreetPete/awesome-open-source-trading) — 规模最大的清单：按我们的链接计数有 470 个 GitHub 仓库、94 个 arXiv 链接（含其 JSON 数据文件）。
- [trading-agents (formerly awesome-llm-trading-agents)](https://github.com/bettyguo/trading-agents) — 仓库与论文混合清单，每个条目一个文件（按我们的链接计数，37 个 GitHub 仓库、33 个 arXiv 链接）。
<!-- /gen:related -->

## 收录原则

- **边界清楚。** 收录：由 LLM 或智能体做研究、决策或交易的公开仓库与已发表的工作，以及这类系统所依赖的数据、执行与 Harness 基础设施。不收录：没有智能体接口的通用量化库（见 [awesome-quant](https://github.com/wilsonfreitas/awesome-quant)）、闭源产品、卖信号。
- **准入门槛。** 仓库需要已发布代码、可读的 README 与独特用途。只有公告、尚无代码的仓库放在分层页的观察名单里；已归档或已弃用的移入归档区。
- **许可证要分类，不能想当然。** 逐一阅读许可证文件原文，把每个仓库标为开源、混合（🧩）、受限（🔒）或待确认（❓）；首页分别计数，本清单也从不把全部收录项目统称为开源：“仓库”只表示代码公开。
- **每个条目都写限制。** 写出最可能改变你选择的那一点：环境要求、仅模拟、下单权限、缺数据、不常见的许可证。
- **收集不等于读过。** 论文按阅读深度标记（📖 全文精读、🗂️ 方法卡片、🔖 仅摘要）；仓库同样标记（🔬 深度拆解，或 README 与代码浏览）。
- **证据可点击。** 在分层页上，每个条目都链接到核验时的提交（🔍）。下单权限（⚡ 📝）、待确认或受限的许可证、维护声明都链接到该提交中的具体行；DEMO 或只读模式不会被称作模拟交易。
- **注明日期并定期复核。** 两种日期分开记录。每周任务会重新检查所有论文、仓库、文章和证据链接，并公布变动（即页首的“来源核查”徽章）。条目上的核验日期，是人最后一次在所链接的提交上读这个仓库的日期；任务通过不会更新它。活跃度按该日期时的最近提交计算，所以过期的核验一眼可见。
- **数据优先。** 以上内容全部由 [`tools/build.py`](tools/build.py) 从 [`catalog/`](catalog/) 生成，中英文来自同一份条目；页面过期时 CI 会失败。详见[方法论](docs/07-methodology.md)。

## 参与贡献

欢迎推荐与纠错。最快的方式是提一个 [issue](https://github.com/orangejustin/awesome-agentic-trading/issues/new/choose)，附链接和一句话；条目模板与准入规则见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

本仓库的文字与工具采用 [MIT](LICENSE) 许可证。所链接的论文与仓库保留各自的许可证。
