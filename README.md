# FDE 123

> 前向部署工程师（FDE）落地方法的沉淀：一份实施手册、一个巡检案例、一套合成 mock 照片。

## 内容

| 部分 | 是什么 | 入口 |
|---|---|---|
| 实施手册 | 以连锁养车门店 AI 巡检为示范场景的 FDE 六步落地法，附 9 个可直接使用的模板 | [进入手册](handbook/README.md) |
| 巡检案例 | 风控环境卫生多模态巡检的一页纸 case study | [查看案例](case-study/01-环境卫生巡检一页纸案例.md) |
| mock 照片集 | 26 张合成的巡检照片，带标签文件和生成脚本 | [照片集说明](mock-photos/README.md) |

## 两个要分清的地方

- 连锁养车门店是**示范案例**，手册里的数字都是示例参数。风控环境卫生巡检是真实项目，case study 里的数字位留空待填。
- mock 照片是 AI 生成的合成图，只够验证评测流程和判罚标准，不能用来报准确率、召回率。

## 本地预览

文档站用 [Docsify](https://docsify.js.org/) 搭建，页面打开时从 CDN 加载 Docsify。

```bash
npx docsify-cli serve .
```

然后打开 <http://localhost:3000>。

## 目录结构

```text
fde123/
├── index.html        # Docsify 入口
├── _sidebar.md       # 侧边栏
├── _navbar.md        # 顶部导航
├── _coverpage.md     # 封面
├── handbook/         # 实施手册，按章节拆分的页面
├── case-study/       # 一页纸 case study
└── mock-photos/      # mock 照片集：照片、标签、脚本
```
