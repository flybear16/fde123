# mock 照片集

> 版本 v1.0 ｜ 日期 2026-12-01 ｜ 所属：[FDE 123](../README.md)

26 张合成的养车门店巡检照片，用来验证巡检评测流程和判罚标准写得对不对。

- **规格**：1760×2368，3:4 竖幅，MiniMax-H3-Image 生成。画面里没有人脸和车牌。
- **覆盖**：[实施手册](../handbook/README.md)一期的 10 个违规项，EH-01 到 EH-06、HW-01 到 HW-04，每个违规项各 1 张正例。
- **构成**：10 张正例、15 张负例、1 张边界例。负例里有 5 张难负例：施工中摊开的工具、整齐存放的新轮胎、地面阴影、未开封的新机油、旧件放进暂存箱。

## 目录结构

| 路径 | 内容 |
|---|---|
| `images/` | 26 张照片，文件名是"违规项-标签-序号" |
| `manifest.jsonl` | 每张图的标签 |
| `scripts/` | 提示词清单、生成脚本、标签生成脚本、缩略图脚本 |
| `contact_sheets/` | 带标签的缩略图总览，每张 6 张图 |
| `pilot/` | 选图片模型时生成的试水图 |

生成时留下的记录在本地 `logs/` 和 `pilot/*.txt` 里，不入库。

## 标签怎么读

`manifest.jsonl` 里有两套标签，不要混用：

| 字段 | 含义 |
|---|---|
| `intended_label`、`expected_codes` | 写提示词时想要的画面 |
| `codes_definite`、`codes_possible` | 逐张目检后，画面里实际确定存在、可能存在的违规项 |

一张图常常同时命中多个违规项，负例也可能带着别的违规线索。按违规项算精确率、召回率时，用 `codes_definite` 作真值；`codes_possible` 非空的"图片加违规项"组合单独统计，不计入对错。

`visual_check` 是目检结论：24 张完全符合预期，2 张部分符合。部分符合的两张是 `HW-01_neg_b` 和 `HW-04_neg_a`，桶身没有标签。

## 缩略图总览

图下的标签是预期标签：violation 是正例，pass 是负例，boundary 是边界例。点图可以放大。

| | |
|---|---|
| ![](contact_sheets/sheet_01.jpg) | ![](contact_sheets/sheet_02.jpg) |
| ![](contact_sheets/sheet_03.jpg) | ![](contact_sheets/sheet_04.jpg) |
| ![](contact_sheets/sheet_05.jpg) | |

## 局限

- 这些是合成图，而且每个违规项只有 1 张确定正例，只够验证流程和判罚标准，不能拿来报准确率和召回率。
- 对外引用时要标明是 AI 生成的 mock 图。

## 重新生成

在仓库根目录运行，需要先安装 MiniMax 的命令行工具 `mmx` 并登录：

```bash
python3 -I mock-photos/scripts/generate.py       # 生成照片，已有照片会跳过
python3 -I mock-photos/scripts/build_manifest.py # 生成标签文件
python3 -I mock-photos/scripts/contact_sheet.py  # 生成缩略图总览
```

提示词和目检结果在 `scripts/prompts.jsonl` 和 `scripts/visual_checks.jsonl`，改标签只需要改这两个文件再重跑标签脚本。
