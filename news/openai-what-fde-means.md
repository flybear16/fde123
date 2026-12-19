<!-- 本文件由 scripts/build_news.py 生成，请改 news/_src/ 下的源文件 -->

# What FDE means at OpenAI

| 项目 | 内容 |
|---|---|
| 原文 | [OpenAI](https://openai.com/index/forward-deployed-engineering-means) · 2026-10-22 |
| 栏目 | [方法论与实战](pillar-method.md)，分组「怎么做」 |
| 层级 | 一手 · 海外 · 已核实 |
| 对应 | 手册第 1 步：[第一步，找对问题](../handbook/03-第一步-找对问题.md) |
| 标签 | [OpenAI](by-tag.md) · [岗位定义](by-tag.md) · [方法论](by-tag.md) · [部署鸿沟](by-tag.md) |

## 说了什么

OpenAI FDE 负责人 Colin Jarvis 在 2026 年 10 月 22 日发文，讲清这家公司怎么定义 FDE。OpenAI 在 2025 年初组建这个团队，理由是模型看起来能做到和人们真正稳定用起来之间有差距，他们叫它 deployment gap。FDE 和客户一起解决最难的问题，边做边学行业，把方案做到生产标准，再把成功做成可复用的东西。他们不打算长期留在客户那里，让客户不再需要 FDE 就是工作目标。

## 对落地的用处

「先看结果，先做成一个，再谈规模」这个三段式原则和手册第一步找对问题、第六步规模化复制的顺序一致，可以拿来校准自己项目的阶段划分。

## 笔记

原文关键句（Colin Jarvis，FDE 负责人，2025 年初组建该团队）。

- "the deployment gap: the distance between what models appear capable of and what people can reliably use to do their work"。组建团队就是为了缩小这个差距。
- 核心原则："Start with the outcome, do what it takes to succeed, then follow with scale"。
- 角色定位："If we make ourselves obsolete every couple of months, our FDE team is doing its job."
- 行业知识："Our FDEs don't need to know the industry on day one but it is their responsibility to learn it."
- 不是做演示，方案要 "to a standard we can stand behind in production"，还要给 Research 定义能力缺口，让成功可复用。

原文里的数字。

- 半导体客户案例：约 15 名 FDE，10 个以上用例。验证约占项目工作量 70%。定向测试生成省约 48% 时间，内核优化带来 22% 的中位数性能提升。
- 换用 Codex 重写后，每个项目去掉约 90% 的定制代码。一个部署花两个月，第二个团队一天做完（2026 年 8 月）。
- 电信语音客户：评测分数六个月内从约 60% 升到 80%，再到 90% 以上。语音约占该客户 90% 的服务量。
- Thrive Holdings 税务 AI：试点处理 7,000 份申报，吞吐量提升约 50%。租赁房产申报做六周后精确率和召回率都到 90%。
- John Deere 的 See & Spray 最多减少 70% 农药用量。
- OpenAI Presence：一个客户过半来电由 AI 处理。

团队构成是通才加领域专家，文中拿奥卡姆剃刀当指导原则。

## 相关条目

- **[Eating Pain, Excreting Product with Colin Jarvis](colin-jarvis-eat-pain-excrete-product.md)** · 方法论与实战 · 标签：OpenAI，同栏目
- **[《前线部署工程师：人工智能时代的客户价值交付秘籍》（开源全文）](fan-bing-fde-guide-book.md)** · 方法论与实战 · 标签：方法论，同栏目
- **[FDE Engagement Lifecycle（PostHog Handbook）](posthog-fde-engagement-lifecycle.md)** · 方法论与实战 · 同一步，同栏目
- **[What are Forward Deployed Engineers, and why are they so in demand?](2025-08-12-pragmatic-engineer-what-are-fdes.md)** · 入门与学习 · 标签：岗位定义
- **[Forward-Deployed Engineer (FDE) Interview Prep（awesome-generative-ai-guide）](awesome-generative-ai-guide-fde-interview-prep.md)** · 岗位与招聘 · 标签：岗位定义
- **[OpenAI launches DeployCo, a new enterprise deployment company](2026-05-openai-launches-deployment-company.md)** · 公司与版图 · 标签：OpenAI
