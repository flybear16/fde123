<!-- 本文件由 scripts/build_news.py 生成，请改 news/_src/ 下的源文件 -->

# How forward deployed engineers work（PostHog Handbook）

| 项目 | 内容 |
|---|---|
| 原文 | [PostHog Handbook](https://posthog.com/handbook/forward-deployed-engineering/how-we-work) · 日期未标注 |
| 栏目 | [方法论与实战](pillar-method.md)，分组「怎么做」 |
| 层级 | 一手 · 海外 · 已核实 |
| 对应 | 手册第 3 步：[第三步，激活部署](../handbook/05-第三步-激活部署.md) |
| 标签 | [岗位手册](by-tag.md) · [交付流程](by-tag.md) · [定价](by-tag.md) |

## 说了什么

PostHog 手册讲 FDE 团队怎么工作。价值单位是可衡量的客户结果，项目开始前要有可衡量的结果、里程碑、大致时间和共同的完成定义。定价按里程碑交付物报价，不按小时。交付以两周一个 sprint 走，站会在周一和周三。

## 对落地的用处

把「范围收小、按里程碑报价、两周一个 sprint」写进第三步激活部署的交付节奏，定价和验收的做法可以直接抄。

## 笔记

从 fde-engagement-lifecycle 页面链接过来。页面没有发布日期和作者。

关键句。

- "The unit of value is a measurable customer outcome."
- "Scope small: it's cheaper to expand a tight scope than to unwind a loose one."
- "Pricing is quoted per milestone deliverable, not per hour."
- "As AI handles more of the production, an FDE's value is less in how much they can produce and more in the judgment they bring to it."
- 售前的发现和界定范围时间免费且限时，现场报价不给精确数字（"Never invent an exact number on the spot."）。

章节：The engagement lifecycle、Principles、Judgment over volume、Improvement loop、Compounding work、Sprints、Working as a team。

数字。

- 里程碑发出后客户 10 个工作日不回复，就视为通过。
- 1 万美元以上的收费项目，一半预收，Net 30，里程碑金额从预收款里扣。
- 低于 1 万美元的项目，签约时全额开票，Net 30。
- sprint 两周一次，周一开题，周五收尾时 GitHub Action 自动建下一期 issue。
- 站会周一和周三，英国时间下午 2:30，美东上午 9:30。

## 相关条目

- **[FDE Engagement Lifecycle（PostHog Handbook）](posthog-fde-engagement-lifecycle.md)** · 方法论与实战 · 标签：交付流程、岗位手册，同栏目
- **[The Rise of the Forward Deployed Engineer — and How To Do the Job](latent-space-rise-of-the-fde-how-to-do-the-job.md)** · 方法论与实战 · 标签：岗位手册，同栏目
- **[《前线共创，双向赋能：FDE 模式行业观察与实践》（腾讯研究院）](tencent-research-institute-fde-report.md)** · 方法论与实战 · 标签：定价，同栏目
- **[The Great Data Integration Schlep](sarah-constantin-the-great-data-integration-schlep.md)** · 方法论与实战 · 同一步，同栏目
- **[月薪最高 8 万元，FDE 为何如此抢手？](2026-11-16-it-times-fde-pricing.md)** · 观点与争议 · 标签：定价
- **[What FDE means at OpenAI](openai-what-fde-means.md)** · 方法论与实战 · 同栏目
