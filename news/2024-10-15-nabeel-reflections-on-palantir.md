<!-- 本文件由 scripts/build_news.py 生成，请改 news/_src/ 下的源文件 -->

# Reflections on Palantir

| 项目 | 内容 |
|---|---|
| 原文 | [Nabeel S. Qureshi 个人网站](https://nabeelqu.co/reflections-on-palantir) · 2024-10-15 |
| 栏目 | [方法论与实战](pillar-method.md)，分组「怎么做」 |
| 层级 | 一手 · 海外 · 已核实 |
| 对应 | 手册第 6 步：[第六步，规模化复制](../handbook/08-第六步-规模化复制.md) |
| 标签 | [Palantir](by-tag.md) · [规模化](by-tag.md) · [数据接入](by-tag.md) · [海外案例](by-tag.md) |

## 说了什么

在 Palantir 做了八年 FDE 的工程师写的回顾。和 FDE 有关的部分：公司当时把工程师分成两类，和客户一起工作的 FDE，和很少见客户的产品研发。FDE 每周到客户现场 3 到 4 天，先弄懂难行业的业务流程，再设计真正解决问题的软件。产品团队把 FDE 的产出泛化。Foundry 里的数据接入、可视化、快速搭应用这些工具，最初都是产品团队为了替 FDE 省掉重复劳动做的。作者在图卢兹的空客工厂待了一年，帮 A350 产线做了一个“造飞机用的 Asana”。

## 对落地的用处

FDE 和规模化复制之间缺不了产品团队这一环：FDE 的职责是解决问题、不管过拟合，泛化是产品团队的事。这条分工可以写进手册第六步，说清现场的人该交什么、不该交什么。

## 笔记

- 文中数字：
  - 2023 年毛利率 80%，对比 Accenture 的 32%。
  - Foundry 现在贡献公司一半以上收入。
  - A350 产线节奏提到 4 倍。
- 数据接入是核心工作量，最难的是组织政治：有公司买了 8 到 12 周的试点，全部时间都花在拿数据权限上。
- 客户团队通常 4 到 5 个人，小而快。
- 脚注推荐了两篇，已单独收录：Ted Mabrey《Sorry, that isn't an FDE》和 Sarah Constantin《The Great Data Integration Schlep》。

## 相关条目

- **[How Palantir built the ultimate founder factory（Nabeel Qureshi 访谈）](2025-05-11-lenny-nabeel-palantir-founder-factory.md)** · 方法论与实战 · 标签：Palantir、规模化，同一步，同栏目
- **[The Great Data Integration Schlep](sarah-constantin-the-great-data-integration-schlep.md)** · 方法论与实战 · 标签：Palantir、数据接入，同栏目
- **[Eating Pain, Excreting Product with Colin Jarvis](colin-jarvis-eat-pain-excrete-product.md)** · 方法论与实战 · 标签：规模化，同一步，同栏目
- **[《前线共创，双向赋能：FDE 模式行业观察与实践》（腾讯研究院）](tencent-research-institute-fde-report.md)** · 方法论与实战 · 标签：规模化，同一步，同栏目
- **[Palantir × General Mills：供应链决策系统 ELF（据数据猿报道）](palantir-general-mills-supply-chain.md)** · 案例库 · 标签：Palantir、海外案例
- **[Gartner 预测：到 2028 年 70% 的企业将放弃由供应商 FDE 模式构建的智能体 AI 应用](2026-09-29-gartner-70pct-abandon-vendor-fde-agents.md)** · 数据与口径 · 标签：规模化，同一步
