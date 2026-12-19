# FDE 123

> 前向部署工程师（FDE）落地方法的沉淀：一份实施手册、一个巡检案例、一套合成 mock 照片，加一个持续更新的 FDE 资讯库。

## 内容

| 部分 | 是什么 | 入口 |
|---|---|---|
| 实施手册 | 以连锁养车门店 AI 巡检为示范场景的 FDE 六步落地法，附 9 个可直接使用的模板 | [进入手册](handbook/README.md) |
| 巡检案例 | 风控环境卫生多模态巡检的一页纸 case study | [查看案例](case-study/01-环境卫生巡检一页纸案例.md) |
| mock 照片集 | 26 张合成的巡检照片，带标签文件和生成脚本 | [照片集说明](mock-photos/README.md) |
| FDE 资讯库 | 收录的 FDE 资讯、岗位、案例和数据，每条写明说了什么、对落地有什么用、对应手册哪一步 | [进入资讯库](news/README.md) |

## 三个要分清的地方

- 连锁养车门店是**示范案例**，手册里的数字都是示例参数。风控环境卫生巡检是真实项目，case study 里的数字位留空待填。
- mock 照片是 AI 生成的合成图，只够验证评测流程和判罚标准，不能用来报准确率、召回率。
- 资讯库里是外部链接加批注，只存链接、摘要和批注，不全文转载。每条有一个状态，只有「已核实」的内容才回填进常青页，规则见[资讯库说明](news/README.md)。

## 本地预览

文档站用 [Docsify](https://docsify.js.org/) 搭建，页面打开时从 CDN 加载 Docsify。

```bash
npx docsify-cli serve .
```

然后打开 <http://localhost:3000>。

## 发布

站点由 GitHub Pages 从 `docs/fde-materials` 分支发布，地址是 <https://flybear16.github.io/fde123/>。推送到这个分支后 Pages 会自动重建。页面顶部的“编辑文档”链接也指向这个分支，要换分支改 `index.html` 里的 `EDIT_BRANCH`。

## 新增一条资讯

```bash
cp scripts/news_template.md news/_src/2026-12-20-example-slug.md   # 复制模板后填写
python3 -I scripts/build_news.py                                   # 生成条目页和索引页
python3 -I scripts/build_news.py --check                           # 提交前检查字段和生成结果
```

字段含义和收录规则见 [news/_src/README.md](news/_src/README.md)。`news/` 下除 `_src/` 以外的页面都是生成的，不要手改。

## 目录结构

```text
fde123/
├── index.html        # Docsify 入口
├── _sidebar.md       # 侧边栏
├── _navbar.md        # 顶部导航
├── _coverpage.md     # 封面
├── handbook/         # 实施手册，按章节拆分的页面
├── case-study/       # 一页纸 case study
├── mock-photos/      # mock 照片集：照片、标签、脚本
├── news/             # FDE 资讯库：_src/ 是手写的源文件，其余页面由脚本生成
├── topics/           # 常青页：术语、版图、数据口径、争议
└── scripts/          # 资讯库的生成脚本和条目模板
```
