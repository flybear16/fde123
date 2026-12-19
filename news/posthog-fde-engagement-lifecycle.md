<!-- 本文件由 scripts/build_news.py 生成，请改 news/_src/ 下的源文件 -->

# FDE Engagement Lifecycle（PostHog Handbook）

| 项目 | 内容 |
|---|---|
| 原文 | [PostHog Handbook](https://posthog.com/handbook/forward-deployed-engineering/fde-engagement-lifecycle) · 日期未标注 |
| 栏目 | [方法论与实战](pillar-method.md)，分组「怎么做」 |
| 层级 | 一手 · 海外 · 已核实 |
| 对应 | 手册第 1 步：[第一步，找对问题](../handbook/03-第一步-找对问题.md) |
| 标签 | [岗位手册](by-tag.md) · [交付流程](by-tag.md) |

## 说了什么

PostHog 手册把 FDE 项目定义成短周期、范围收得很紧的项目。原文写明团队负责界定问题、设计方案、在客户环境里交付生产级的东西。页面把项目分成五个阶段，Opportunity、Scoping、Pending acceptance、Active engagement、Closed，每个项目以六种方式之一收尾。

## 对落地的用处

一家公司把自己怎么做 FDE 写成了公开手册，可以直接拿来和手册的六步对照，看哪些环节自己漏了。

## 笔记

页面没有发布日期和作者。同目录的 [How forward deployed engineers work](posthog-how-forward-deployed-engineers-work.md) 已单独建条目。

原文定义："FDE engagements are short-term projects with a tight scope. We scope the problem, design the solution, and ship something production-ready in the customer's environment."

五个阶段，按原文顺序，每个一句话。

1. Opportunity：找到能帮客户增长或守住收入的机会，按问题、收入、是否适合自助产品这些标准筛选，30 天没更新的机会直接放弃。
2. Scoping：做发现工作，确认访问权限，给工作分类定价，写出带里程碑和共同完成定义的简短提案。
3. Pending acceptance：提案已发出等客户签字，期间回答问题、更新范围、预订启动日期。
4. Active engagement：签字后启动，按每周同步加异步的节奏交付，新增范围单独报价，结束时交接给客户负责人。
5. Closed：每个项目以 Completed、Partial delivery、Canceled、Assisted、Lost、Disqualified 六种方式之一收尾，结束方式记进管线分析。

补充。

- 项目暂停或停滞超过两个月，就和团队及客户负责人商量重启还是按 canceled 关掉。
- 结束后有季度复盘（Retro）。
- 手册同目录：[PostHog Handbook 的 FDE 部分](https://posthog.com/handbook/forward-deployed-engineering/)

## 相关条目

- **[How forward deployed engineers work（PostHog Handbook）](posthog-how-forward-deployed-engineers-work.md)** · 方法论与实战 · 标签：交付流程、岗位手册，同栏目
- **[The Rise of the Forward Deployed Engineer — and How To Do the Job](latent-space-rise-of-the-fde-how-to-do-the-job.md)** · 方法论与实战 · 标签：岗位手册，同栏目
- **[What FDE means at OpenAI](openai-what-fde-means.md)** · 方法论与实战 · 同一步，同栏目
- **[MIT：95% 的企业生成式 AI 项目没有带来投资回报（据腾讯云开发者社区文章）](mit-95pct-genai-projects-no-roi.md)** · 数据与口径 · 同一步
- **[识渊科技：把产线换线时间从数小时压到 55 秒（据腾讯云开发者社区文章）](shi-yuan-tech-changeover-55-seconds.md)** · 案例库 · 同一步
- **[How Palantir built the ultimate founder factory（Nabeel Qureshi 访谈）](2025-05-11-lenny-nabeel-palantir-founder-factory.md)** · 方法论与实战 · 同栏目
