<!-- 本文件由 scripts/build_news.py 生成，请改 news/_src/ 下的源文件 -->

# 按手册步骤查资讯

每条资讯都标了它对应[实施手册](../handbook/README.md)的哪一步，标了步骤的说明能直接用在那一步的方法或模板上。

| 步骤 | 手册章节 | 条数 |
|---|---|---|
| 第 1 步 | [第一步，找对问题](../handbook/03-第一步-找对问题.md) | 6 |
| 第 2 步 | [第二步，赢得客户](../handbook/04-第二步-赢得客户-共建判罚标准.md) | 1 |
| 第 3 步 | [第三步，激活部署](../handbook/05-第三步-激活部署.md) | 4 |
| 第 4 步 | [第四步，守住运营](../handbook/06-第四步-守住运营.md) | 1 |
| 第 5 步 | [第五步，扩大范围](../handbook/07-第五步-扩大范围.md) | 1 |
| 第 6 步 | [第六步，规模化复制](../handbook/08-第六步-规模化复制.md) | 7 |
| — | 未标注 | 27 |

## 第一步，找对问题

- **[What FDE means at OpenAI](openai-what-fde-means.md)** · 2026-10-22 · OpenAI · 已核实<br>对落地的用处：「先看结果，先做成一个，再谈规模」这个三段式原则和手册第一步找对问题、第六步规模化复制的顺序一致，可以拿来校准自己项目的阶段划分。
- **[MIT：95% 的企业生成式 AI 项目没有带来投资回报（据腾讯云开发者社区文章）](mit-95pct-genai-projects-no-roi.md)** · 2026-05-27 · 腾讯云开发者社区（作者鲲志说，引述 MIT 研究） · 待核实<br>对落地的用处：常被拿来论证“为什么需要 FDE”的数字。引用前要找到 MIT 的原报告，核对 95% 的统计口径。
- **[识渊科技：把产线换线时间从数小时压到 55 秒（据腾讯云开发者社区文章）](shi-yuan-tech-changeover-55-seconds.md)** · 2026-05-27 · 腾讯云开发者社区（作者鲲志说） · 待核实<br>对落地的用处：视觉类项目的典型做法：人守在现场采样本，评测集是从产线上长出来的，不是实验室里想出来的。和手册第一步“跟店”、附录 E 的评测集规范是一回事。
- **[FDE Engagement Lifecycle（PostHog Handbook）](posthog-fde-engagement-lifecycle.md)** · 日期未标注 · PostHog Handbook · 已核实<br>对落地的用处：一家公司把自己怎么做 FDE 写成了公开手册，可以直接拿来和手册的六步对照，看哪些环节自己漏了。
- **[腾讯云 AI 门店管家](tencent-cloud-ai-store-manager.md)** · 日期未标注 · 腾讯云开发者社区 · 待读
- **[阿里云智能巡店](aliyun-smart-store-inspection.md)** · 日期未标注 · 阿里云 · 待读

## 第二步，赢得客户

- **[月薪最高 8 万元，FDE 为何如此抢手？](2026-11-16-it-times-fde-pricing.md)** · 2026-11-16 · IT 时报（36氪经授权发布） · 已核实<br>对落地的用处：定价模式决定 FDE 会不会做成外包，这件事在第二步“赢得客户”、谈合作条款时就要定下来：按人天结算，后面所有的“沉淀复用”都很难坚持。Gartner 那条预测是给甲方的提醒，也是给乙方的活儿：交付时要让客户接得住。

## 第三步，激活部署

- **[How forward deployed engineers work（PostHog Handbook）](posthog-how-forward-deployed-engineers-work.md)** · 日期未标注 · PostHog Handbook · 已核实<br>对落地的用处：把「范围收小、按里程碑报价、两周一个 sprint」写进第三步激活部署的交付节奏，定价和验收的做法可以直接抄。
- **[The Great Data Integration Schlep](sarah-constantin-the-great-data-integration-schlep.md)** · 日期未标注 · Sarah Constantin（Substack） · 待读
- **[途虎加盟商治理与 AI 巡检（界面新闻报道）](jiemian-tuhu-governance-ai-inspection.md)** · 日期未标注 · 界面新闻 · 待读
- **[顺丰：高级 FDE 前沿部署工程师（北京）](sf-express-senior-fde-jd.md)** · 日期未标注 · 顺丰（猎聘） · 已核实<br>对落地的用处：JD 把“独立搭建量化评测体系、量化输出业务价值”写进硬性要求，印证手册第三步先建评测集再上线。它同时写了“项目毛利达到要求”，说明厂商派驻型 FDE 是背着交付和毛利指标上客户现场的。

## 第四步，守住运营

- **[Palantir × General Mills：供应链决策系统 ELF（据数据猿报道）](palantir-general-mills-supply-chain.md)** · 2026-10-23 · 数据猿 · 待核实<br>对落地的用处：一个把“建议被采纳率”当核心指标的案例，可以直接对照手册第四步的指标字典：巡检系统的价值不看查了多少张照片，看的是多少条告警被采信、被处理。

## 第五步，扩大范围

- **[工信部《关于开展人工智能应用服务商培育专项行动的通知》](2026-08-31-miit-ai-service-provider-notice.md)** · 2026-08-31 · 工业和信息化部办公厅（广州市工信局网站转载全文） · 已核实<br>对落地的用处：国内做厂商派驻型 FDE 有了部委政策依据，手册第五步“扩大范围”谈客户和合作方时可以引用。

## 第六步，规模化复制

- **[爆火的 FDE，跟驻场工程师有啥区别？](2026-10-23-datayuan-fde-vs-onsite.md)** · 2026-10-23 · 数据猿 · 已核实<br>对落地的用处：作者的结论可以直接当判据用：能不能在现场写生产级代码，能不能从项目里提炼出可复用的能力，能不能对业务结果负责，而不是只对交付物负责。三条都做到才是 FDE，缺一条就降级成别的东西。
- **[Gartner 预测：到 2028 年 70% 的企业将放弃由供应商 FDE 模式构建的智能体 AI 应用](2026-09-29-gartner-70pct-abandon-vendor-fde-agents.md)** · 2026-09-29 · Gartner · 已核实<br>对落地的用处：做第六步规模化复制时，把「客户离场后能自己维护和演进」当成验收标准，交付方案里就写明交接和退出安排。
- **[Trading Margin for Moat: Why the Forward Deployed Engineer Is the Hottest Job in Startups](2025-06-04-a16z-trading-margin-for-moat.md)** · 2025-06-04 · Andreessen Horowitz（a16z） · 已摘要<br>对落地的用处：用利润率换产品学习，是 FDE 商业逻辑的正面论述。反面意见也值得对照：只有学习真的回到产品里，这笔交换才成立，否则就是低毛利的外包。
- **[How Palantir built the ultimate founder factory（Nabeel Qureshi 访谈）](2025-05-11-lenny-nabeel-palantir-founder-factory.md)** · 2025-05-11 · Lenny's Newsletter · 已核实<br>对落地的用处：访谈里谈到新 AI 工具让定制方案的价格点从 500 万美元降到 25 万美元，这是 FDE 能在中小企业市场成立的前提，也是手册第六步算“复制成本”时可以用的一笔账。
- **[Reflections on Palantir](2024-10-15-nabeel-reflections-on-palantir.md)** · 2024-10-15 · Nabeel S. Qureshi 个人网站 · 已核实<br>对落地的用处：FDE 和规模化复制之间缺不了产品团队这一环：FDE 的职责是解决问题、不管过拟合，泛化是产品团队的事。这条分工可以写进手册第六步，说清现场的人该交什么、不该交什么。
- **[Eating Pain, Excreting Product with Colin Jarvis](colin-jarvis-eat-pain-excrete-product.md)** · 日期未标注 · YouTube（Colin Jarvis，OpenAI 前向部署工程负责人） · 已摘要<br>对落地的用处：判断 FDE 工作有没有价值的标准：吃进去的是客户的痛点，吐出来的得是产品能力。吃进去的是苦、吐出来的还是苦，那就是服务生意，不是 FDE。
- **[《前线共创，双向赋能：FDE 模式行业观察与实践》（腾讯研究院）](tencent-research-institute-fde-report.md)** · 日期未标注 · 腾讯云开发者社区（转载腾讯研究院报告介绍） · 已核实<br>对落地的用处：做手册第六步规模化复制时，用它给的三个前提和两个辅助判断自检，头部客户为 FDE 陪跑单独付费百万级到五百万级的行情可以用来校准报价。

## 未标注步骤

- **[LinkedIn：FDE 岗位自 2023 年以来增长 42 倍（据 APPSO 转引）](linkedin-fde-grew-42x.md)** · 2026-12-17 · APPSO（转引 LinkedIn 数据） · 待核实<br>对落地的用处：“42 倍”这种数字是从很小的基数算出来的，引用时必须带上基数和统计窗口。待找到 LinkedIn 的报告原文。
- **[猎聘页面上的北京 FDE 岗位快照（2026-12-17）](2026-12-17-liepin-beijing-fde-jd-snapshot.md)** · 2026-12-17 · 猎聘 · 已核实<br>对落地的用处：一张国内 FDE 岗位名称和薪资的即时快照，能看出三件事：译名没统一、传统 IT 服务商是招聘主力、薪资跨度有五倍以上。样本只是推荐列表，不是完整统计。
- **[硅谷最火的新岗位，划出了 AI 时代职场的斩杀线](2026-12-17-appso-fde-hottest-job.md)** · 2026-12-17 · APPSO（36氪经授权发布） · 已核实<br>对落地的用处：一篇适合当入门读物的综述。里面的招聘数据都是转引的，引用前要先回到 LinkedIn、Indeed 的原始报告。
- **[腾讯、字节的 FDE 岗位挂在哪个职业类别下（据 APPSO）](2026-12-17-tencent-bytedance-fde-job-categories.md)** · 2026-12-17 · APPSO（36氪经授权发布） · 待核实<br>对落地的用处：同一家公司把 FDE 放在研发、产品、销售支持三个不同类别下，说明这个岗位在国内还没定型。版图表里“汇报线”一列的线索。
- **[Forward deployed engineer interview questions (2026): the rounds, real questions and what a good answer covers](2026-12-10-aicodex-fde-interview-questions.md)** · 2026-12-10 · AI Codex · 已核实<br>对落地的用处：面试轮次表可以当求职准备的框架，面试题来自候选人自述，不是官方口径。这篇是 SEO 内容，文末给它自己的 FDE 学习路径和免费资料导流。
- **[Indeed：FDE 在招岗位一年从 643 个涨到 5330 个，涨约 729%（多家媒体转引）](indeed-fde-postings-643-to-5330.md)** · 2026-11-16 · IT 时报（36氪经授权发布，转引 Indeed 数据） · 待核实<br>对落地的用处：“729%”是中英文文章里出现频率最高的 FDE 数字，但都是转引。找到《商业内幕》或 Indeed 的原文前，不要进数据口径表。
- **[《前线部署工程（FDE）交付能力成熟度要求》技术规范正式发布](2026-11-11-caict-fde-delivery-capability-maturity.md)** · 2026-11-11 · 中国信通院鲸智社区 · 已核实<br>对落地的用处：建设 FDE 团队可以按这五个能力域对照补齐，选服务商时也能拿成熟度等级做评估依据。
- **[明略科技、软通动力、致远互联的 FDE 转型（据数据猿报道）](2026-10-23-domestic-vendors-fde-transition.md)** · 2026-10-23 · 数据猿 · 待核实<br>对落地的用处：明略那组数字是“把现场经验沉淀成可复用资产”的国内样本，可以和手册第六步的可复用资产清单对照。数字来自媒体报道，要回明略的中期业绩公告核对。
- **[脉脉：2026 年上半年 FDE 职位发布量同比涨 21 倍（据数据猿转引）](maimai-fde-postings-21x.md)** · 2026-10-23 · 数据猿（转引脉脉数据） · 待核实<br>对落地的用处：两个数字对不上，可能是统计窗口不同。国内岗位增速在找到脉脉原始报告前不要引用。
- **[什么是 FDE？为什么它是 2026 年最吃香的角色？](2026-08-31-tencent-cloud-what-is-fde.md)** · 2026-08-31 · 腾讯云开发者社区（作者 AI拉呱） · 已摘要<br>对落地的用处：摘要里的两个数字都要核实：“72.5 万美元”的币种存疑，729% 是转引 Indeed 的数据。读完正文后再决定收不收。
- **[Forward Deployed Engineers and the future of software engineering](2026-07-01-latent-space-fdes-and-future-of-software-engineering.md)** · 2026-07-01 · Latent Space · 已摘要<br>对落地的用处：模型越强、写代码越便宜，FDE 和产品工程师的边界会怎么动，是“FDE 会不会被更强的模型取代”这个争论的切入点。
- **[FDE（前沿部署工程师）深度解析：AI 时代最火爆的新型技术人才](2026-05-27-tencent-cloud-fde-deep-dive.md)** · 2026-05-27 · 腾讯云开发者社区（作者鲲志说） · 已核实<br>对落地的用处：把 FDE 和驻场开发、咨询顾问的区别讲得最清楚的一篇，第七节的国内挑战可以直接用来回答“FDE 在中国能不能成立”。
- **[So You Want to Hire a Forward Deployed Engineer: How to Know If You Need One and How to Get the Role Right](2026-02-24-first-round-hire-an-fde.md)** · 2026-02-24 · First Round Review · 已摘要<br>对落地的用处：讲的是雇佣方视角，和求职者视角的面试材料互补。要回答“公司该不该设 FDE、这个岗位归谁管”时先读这篇。
- **[What are Forward Deployed Engineers, and why are they so in demand?](2025-08-12-pragmatic-engineer-what-are-fdes.md)** · 2025-08-12 · The Pragmatic Engineer · 已摘要<br>对落地的用处：英文世界里被引用最多的 FDE 入门文章，后面很多文章都在回应它。还没读全文。
- **[AIEventNow：国内 AI 活动日历](aieventnow-ai-event-calendar.md)** · 日期未标注 · AIEventNow · 待读
- **[FFDE Atlas：Forward Deployed Engineer Atlas 的洞察栏目](ffde-atlas-insights.md)** · 日期未标注 · FFDE Atlas · 已核实<br>对落地的用处：当发现渠道用，每周扫一遍。条目要追到原文再收。它列出的几个来源值得单独订阅：Pragmatic Engineer、a16z、First Round Review、Latent Space、PostHog。
- **[Forward-Deployed Engineer (FDE) Interview Prep（awesome-generative-ai-guide）](awesome-generative-ai-guide-fde-interview-prep.md)** · 日期未标注 · awesome-generative-ai-guide（GitHub） · 已核实<br>对落地的用处：找面试材料和各家岗位侧重时从这里起步。社区整理，引用前看原始出处。
- **[JDWatch：FDE 岗位聚合](jdwatch-fde-jobs.md)** · 日期未标注 · JDWatch · 已核实<br>对落地的用处：国内 FDE 岗位的发现渠道，每周扫一次。它自己也说列表可能滞后于公司官网，收 JD 要回到官网原文。
- **[OpenAI launches DeployCo, a new enterprise deployment company](2026-05-openai-launches-deployment-company.md)** · 日期未标注 · OpenAI · 已摘要<br>对落地的用处：模型厂商亲自下场做交付的标志性事件，是“厂商派驻”这种形态的最新样本。公告原文和数字待核对。
- **[Sorry, that isn't an FDE](ted-mabrey-sorry-that-isnt-an-fde.md)** · 日期未标注 · Ted Mabrey（Substack） · 待读
- **[The Forward Deployed：Real Deployments 案例集](theforwarddeployed-real-deployments.md)** · 日期未标注 · The Forward Deployed · 已核实<br>对落地的用处：案例不多但出处意识好。空客和 Palantir 这个案例可以和 Nabeel Qureshi 的亲历文章对照着看。
- **[The Pulse: Forward deployed engineering heats up again](2026-05-pragmatic-engineer-pulse-fde-heats-up.md)** · 日期未标注 · The Pragmatic Engineer · 已摘要<br>对落地的用处：大厂跟进的时间线材料。还没读全文。
- **[The Rise of the Forward Deployed Engineer — and How To Do the Job](latent-space-rise-of-the-fde-how-to-do-the-job.md)** · 日期未标注 · Latent Space · 已摘要<br>对落地的用处：一线 FDE 讲做法的材料，还有公司内部轮岗培训是怎么组织的。
- **[Top FDE Jobs：海外 FDE 岗位聚合站的统计](topfdejobs-census.md)** · 日期未标注 · Top FDE Jobs（Webfuse 维护） · 待核实<br>对落地的用处：海外岗位数和薪资的持续数据源，但两个数字对不上，口径要先弄清楚再进数据口径表。页面上单条岗位的薪资区间从 12.5 万到 38 万美元，比统计值更直观。
- **[《前线部署工程师：人工智能时代的客户价值交付秘籍》（开源全文）](fan-bing-fde-guide-book.md)** · 日期未标注 · 范冰（GitHub） · 已核实<br>对落地的用处：通用方法论已经有这本书了，本站不必再写一份。它和本站实施手册的六步几乎一一对应，建议在手册参考资料里标明框架来源。附录 B 的人物名单和附录 C 的案例出处是继续收集的索引。
- **[猎聘《2026 FDE 人才供需趋势洞察报告》](2026-12-09-liepin-fde-talent-report.md)** · 日期未标注 · 猎聘大数据研究院（水滴研报收录全文） · 已核实<br>对落地的用处：国内 FDE 薪资和供需最常被引用的一组数字，已核对到报告原文。引用时注意样本是猎聘平台新发职位和投递记录，统计期 2025 年 9 月到 2026 年 8 月，报告自己提醒薪资数字不能直接搬到自己公司。
- **[科大讯飞：2026 年前沿部署工程师（FDE）](i-flytek-fde-jd.md)** · 日期未标注 · 科大讯飞（BOSS 直聘） · 已摘要<br>对落地的用处：大模型厂商派驻客户现场的典型 JD，和顺丰那条对照着看，能区分“模型厂商的 FDE”和“行业 IT 服务商的 FDE”。
