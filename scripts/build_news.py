#!/usr/bin/env python3
"""根据 news/_src/ 里的资讯源文件，生成资讯库的条目页和索引页。

源文件（手写）：
- news/_src/*.md  每条资讯一个文件。开头是用 +++ 包起来的 TOML 字段，后面是可选的笔记。
                  加新条目时复制 scripts/news_template.md，字段含义见 news/_src/README.md。

生成（不要手改）：
- news/<slug>.md        条目页，文件名和源文件相同
- news/README.md        资讯库首页：说明、栏目、时间线
- news/by-step.md       按手册六步分组的条目
- news/by-tag.md        按标签分组的条目
- news/pillar-<key>.md  每个栏目一页

侧边栏里的资讯库入口是手写的。这里增减栏目后要同步改 _sidebar.md，脚本会提醒。
index.html 里的 newsEditTarget 按上面这份生成页名单，把页面上的“编辑文档”链接指回源文件。增减生成页时两处一起改。

用法:
  python3 -I scripts/build_news.py           生成
  python3 -I scripts/build_news.py --check   只检查不写文件：字段有没有写错，生成结果是不是最新的
"""
import re
import sys
import tomllib
from collections import Counter
from datetime import date
from pathlib import Path
from typing import NamedTuple

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parent
NEWS = ROOT / "news"
SRC = NEWS / "_src"
SIDEBAR = ROOT / "_sidebar.md"

MARKER = "<!-- 本文件由 scripts/build_news.py 生成，请改 news/_src/ 下的源文件 -->"
HANDBOOK = "../handbook"
TOPICS = "../topics"

TIERS = ("一手", "二手", "仅供发现")
REGIONS = ("国内", "海外")
STATUSES = ("待读", "已摘要", "待核实", "已核实")
FORMS = ("厂商派驻", "甲方内部", "咨询外包")
REQUIRED = ("title", "url", "source", "tier", "pillar", "region", "status", "summary", "takeaway")
OPTIONAL = ("published", "step", "tags", "form")
ALLOWED = {"tier": TIERS, "region": REGIONS, "status": STATUSES}
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RELATED = 6

class Pillar(NamedTuple):
    key: str
    name: str
    group: str
    collects: str


PILLARS = [
    Pillar("intro", "入门与学习", "是什么",
           "定义、起源、和售前/实施/咨询的区别，课程、书、社区、活动"),
    Pillar("landscape", "公司与版图", "是什么",
           "谁在做 FDE：公司、岗位名称、汇报线、部署形态、规模，以及新设 FDE 团队的消息"),
    Pillar("jobs", "岗位与招聘", "是什么",
           "JD 样本、JD 对比、面试流程、薪资、成长路径"),
    Pillar("method", "方法论与实战", "怎么做",
           "一线实践者写的方法、模板、复盘，按手册六步打标签"),
    Pillar("cases", "案例库", "怎么做",
           "统一格式的案例卡，标明一手还是二手、海外还是国内"),
    Pillar("data", "数据与口径", "怎么做",
           "关键数字的出处：指标、口径、统计日期"),
    Pillar("tools", "工具与平台", "怎么做",
           "编排、评测、可观测、sandbox、私有化部署、标注"),
    Pillar("debates", "观点与争议", "往哪走",
           "长期争论的正反方观点"),
    Pillar("vertical", "垂直情报", "我的赛道",
           "连锁门店巡检、视觉巡检、合规与风控 AI"),
]
ALLOWED["pillar"] = tuple(p.name for p in PILLARS)
PILLAR_BY_NAME = {p.name: p for p in PILLARS}


class Step(NamedTuple):
    handbook_file: str
    name: str


STEPS = [
    Step("03-第一步-找对问题.md", "第一步，找对问题"),
    Step("04-第二步-赢得客户-共建判罚标准.md", "第二步，赢得客户"),
    Step("05-第三步-激活部署.md", "第三步，激活部署"),
    Step("06-第四步-守住运营.md", "第四步，守住运营"),
    Step("07-第五步-扩大范围.md", "第五步，扩大范围"),
    Step("08-第六步-规模化复制.md", "第六步，规模化复制"),
]


def load(path, name):
    lines = path.read_text(encoding="utf-8").split("\n")
    if not lines or lines[0].strip() != "+++":
        raise ValueError(f"{name}: 第一行必须是 +++")
    ends = [i for i in range(1, len(lines)) if lines[i].strip() == "+++"]
    if not ends:
        raise ValueError(f"{name}: 字段后面缺少结尾的 +++")
    try:
        meta = tomllib.loads("\n".join(lines[1:ends[0]]))
    except tomllib.TOMLDecodeError as e:
        raise ValueError(f"{name}: 字段写法有误，{e}") from None
    return meta, "\n".join(lines[ends[0] + 1:]).strip()


def check(meta, name):
    problems = []

    def bad(msg):
        problems.append(f"{name}: {msg}")

    for key in sorted(set(meta) - set(REQUIRED) - set(OPTIONAL)):
        bad(f"不认识的字段 {key}")
    for key in REQUIRED:
        if key not in meta:
            bad(f"缺少 {key}")
        elif not isinstance(meta[key], str):
            bad(f"{key} 要写成带引号的字符串")
    for key, allowed in ALLOWED.items():
        if isinstance(meta.get(key), str) and meta[key] not in allowed:
            bad(f"{key} 只能是 {' / '.join(allowed)} 之一")
    if isinstance(meta.get("url"), str) and not meta["url"].startswith(("http://", "https://")):
        bad("url 要以 http:// 或 https:// 开头")
    if "published" in meta and not isinstance(meta["published"], date):
        bad("published 要写成 2026-12-20 这样的日期，不加引号")
    if "step" in meta and (type(meta["step"]) is not int or not 1 <= meta["step"] <= len(STEPS)):
        bad(f"step 要是 1 到 {len(STEPS)} 的整数")
    if "form" in meta and meta["form"] not in FORMS:
        bad(f"form 只能是 {' / '.join(FORMS)} 之一，不确定就删掉这一行")
    tags = meta.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(t, str) and t.strip() for t in tags):
        bad('tags 要写成 ["标签一", "标签二"]')
    elif len({t.strip() for t in tags}) != len(tags):
        bad("tags 里有重复的标签")
    if meta.get("status") in STATUSES and meta["status"] != "待读":
        for key in ("summary", "takeaway"):
            if isinstance(meta.get(key), str) and not meta[key].strip():
                bad(f"状态是{meta['status']}时，{key} 不能是空的")
    return problems


def normalize(meta, body, slug):
    for key in ("summary", "takeaway"):
        meta[key] = meta[key].strip()
    meta["tags"] = [t.strip() for t in meta.get("tags", [])]
    meta["form"] = meta.get("form", "")
    return {"slug": slug, "meta": meta, "body": body}


def load_items():
    """读全部源文件并检查，返回 (条目列表, 问题列表)。"""
    items, problems, file_by_link = [], [], {}
    for path in sorted(SRC.glob("*.md")):
        if path.name == "README.md":
            continue
        name = f"news/_src/{path.name}"
        if not SLUG.match(path.stem):
            problems.append(f"{name}: 文件名只能用小写字母、数字和连字符")
            continue
        try:
            meta, body = load(path, name)
        except ValueError as e:
            problems.append(str(e))
            continue
        found = check(meta, name)
        problems += found
        if found:
            continue
        link_in_pillar = (meta["pillar"], meta["url"])
        if link_in_pillar in file_by_link:
            problems.append(f"{name}: 链接和 {file_by_link[link_in_pillar]} 重复了，同一栏目里同一个链接只收一次")
            continue
        file_by_link[link_in_pillar] = path.name
        items.append(normalize(meta, body, path.stem))
    items.sort(key=newest_first)
    return items, problems


def newest_first(item):
    published = item["meta"].get("published")
    undated = published is None
    return (undated, -published.toordinal() if published else 0, item["meta"]["title"])


def day(item):
    published = item["meta"].get("published")
    return published.isoformat()[:10] if published else "日期未标注"


def cell(text):
    """表格和链接文字里，竖线和方括号要转义。"""
    return str(text).replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")


def link(item):
    return f"[{cell(item['meta']['title'])}]({item['slug']}.md)"


def step_line(item):
    step = item["meta"].get("step")
    if not step:
        return "未标注"
    handbook_file, name = STEPS[step - 1]
    return f"手册第 {step} 步：[{name}]({HANDBOOK}/{handbook_file})"


def annotated(items, with_takeaway=True):
    lines = []
    for item in items:
        meta = item["meta"]
        line = f"- **{link(item)}** · {day(item)} · {cell(meta['source'])} · {meta['status']}"
        if with_takeaway and meta["takeaway"]:
            line += f"<br>对落地的用处：{meta['takeaway']}"
        lines.append(line)
    return lines or ["（还没有条目）"]


def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return lines


def page(lines):
    return "\n".join(lines).rstrip("\n") + "\n"


def related(item, items):
    scored = []
    for other in items:
        if other is item:
            continue
        shared = sorted(set(item["meta"]["tags"]) & set(other["meta"]["tags"]))
        same_step = bool(item["meta"].get("step")) and item["meta"]["step"] == other["meta"].get("step")
        same_pillar = item["meta"]["pillar"] == other["meta"]["pillar"]
        score = 3 * len(shared) + 2 * same_step + 2 * same_pillar
        if score:
            why = [f"标签：{'、'.join(shared)}"] if shared else []
            why += ["同一步"] if same_step else []
            why += ["同栏目"] if same_pillar else []
            scored.append((-score, newest_first(other), other, "，".join(why)))
    scored.sort(key=lambda s: s[:2])
    return [(s[2], s[3]) for s in scored[:RELATED]]


def render_item(item, items):
    meta = item["meta"]
    pillar = PILLAR_BY_NAME[meta["pillar"]]
    scope = " · ".join([meta["tier"], meta["region"]] + ([meta["form"]] if meta["form"] else []))
    tags = " · ".join(f"[{cell(t)}](by-tag.md)" for t in meta["tags"]) or "无"
    lines = [
        MARKER, "",
        f"# {cell(meta['title'])}", "",
        "| 项目 | 内容 |", "|---|---|",
        f"| 原文 | [{cell(meta['source'])}]({meta['url']}) · {day(item)} |",
        f"| 栏目 | [{meta['pillar']}](pillar-{pillar.key}.md)，分组「{pillar.group}」 |",
        f"| 层级 | {scope} · {meta['status']} |",
        f"| 对应 | {step_line(item)} |",
        f"| 标签 | {tags} |", "",
        "## 说了什么", "",
        meta["summary"] or "还没有写摘要。", "",
        "## 对落地的用处", "",
        meta["takeaway"] or "还没有写。", "",
    ]
    if item["body"]:
        lines += ["## 笔记", "", item["body"], ""]
    found = related(item, items)
    lines += ["## 相关条目", ""]
    lines += [f"- **{link(other)}** · {other['meta']['pillar']} · {why}" for other, why in found] or ["暂无。"]
    return page(lines)


def render_index(items):
    by_status = Counter(i["meta"]["status"] for i in items)
    by_pillar = Counter(i["meta"]["pillar"] for i in items)
    count = "，".join(f"{s} {by_status[s]}" for s in STATUSES)
    lines = [
        MARKER, "",
        "# FDE 资讯库", "",
        f"> 收录 FDE（前向部署工程师）相关的资讯、案例、岗位和数据。每条都写明说了什么、对落地有什么用、对应[实施手册]({HANDBOOK}/README.md)的哪一步。", "",
        f"按步骤或标签找：[按手册步骤](by-step.md)、[按标签](by-tag.md)。核实过的内容会回填进[常青页]({TOPICS}/README.md)。", "",
        "## 怎么读", "",
        "- 条目只存链接、摘要和批注，不全文转载。看全文点条目页里的原文链接。",
        "- 层级看链接指向的是什么：**一手**是原文本身，当事方自己发布的，或者政府网站、收录站全文转载的；**二手**是媒体和第三方的转述；**仅供发现**是聚合站这类线索，溯源以后才算数。",
        "- 状态：**待读**，只存了链接；**已摘要**，写了摘要，没打开原文核对；**待核实**，摘要里有数字或说法要回到原始出处核对；**已核实**，打开原文核对过。",
        f"- 现在共 {len(items)} 条：{count}。", "",
        "## 栏目", "",
    ]
    lines += table(
        ["栏目", "分组", "收什么", "条数"],
        [[f"[{p.name}](pillar-{p.key}.md)", p.group, p.collects, str(by_pillar[p.name])] for p in PILLARS],
    )
    # 时间线用列表而不是表格。日期、栏目、状态放进表格会被挤成竖排，列表在窄屏上也能自然换行。
    lines += ["", "## 时间线", ""] + annotated(items, with_takeaway=False)
    return page(lines)


def render_by_step(items):
    lines = [
        MARKER, "",
        "# 按手册步骤查资讯", "",
        f"每条资讯都标了它对应[实施手册]({HANDBOOK}/README.md)的哪一步，标了步骤的说明能直接用在那一步的方法或模板上。", "",
    ]
    rows = []
    for n, step in enumerate(STEPS, 1):
        rows.append([f"第 {n} 步", f"[{step.name}]({HANDBOOK}/{step.handbook_file})", str(sum(i["meta"].get("step") == n for i in items))])
    rows.append(["—", "未标注", str(sum(not i["meta"].get("step") for i in items))])
    lines += table(["步骤", "手册章节", "条数"], rows)
    for n, step in enumerate(STEPS, 1):
        lines += ["", f"## {step.name}", ""] + annotated([i for i in items if i["meta"].get("step") == n])
    lines += ["", "## 未标注步骤", ""] + annotated([i for i in items if not i["meta"].get("step")])
    return page(lines)


def render_by_tag(items):
    count = Counter(t for i in items for t in i["meta"]["tags"])
    lines = [
        MARKER, "",
        "# 按标签查资讯", "",
        "标签是自由填写的，同一个意思尽量沿用已有的词。", "",
    ]
    if not count:
        return page(lines + ["还没有条目打了标签。"])
    for tag in sorted(count, key=lambda t: (-count[t], t)):
        # 用加粗的小标题而不是 ##，不然侧边栏会列出几十个标签
        lines += [f"**{cell(tag)}（{count[tag]}）**", ""]
        lines += annotated([i for i in items if tag in i["meta"]["tags"]]) + [""]
    return page(lines)


def render_pillar(pillar, items):
    lines = [
        MARKER, "",
        f"# 栏目：{pillar.name}", "",
        f"> 分组「{pillar.group}」 ｜ 共 {len(items)} 条 ｜ [回资讯库首页](README.md)", "",
        f"收什么：{pillar.collects}。", "",
    ]
    return page(lines + annotated(items))


def render_all(items):
    outputs = {
        "README.md": render_index(items),
        "by-step.md": render_by_step(items),
        "by-tag.md": render_by_tag(items),
    }
    for pillar in PILLARS:
        outputs[f"pillar-{pillar.key}.md"] = render_pillar(pillar, [i for i in items if i["meta"]["pillar"] == pillar.name])
    for item in items:
        outputs[f"{item['slug']}.md"] = render_item(item, items)
    return outputs


def read(path):
    return path.read_text(encoding="utf-8") if path.exists() else None


def missing_in_sidebar():
    text = SIDEBAR.read_text(encoding="utf-8")
    wanted = ["/news/", "/news/by-step.md", "/news/by-tag.md"] + [f"/news/pillar-{p.key}.md" for p in PILLARS]
    return [w for w in wanted if f"]({w})" not in text]


def main():
    check_only = "--check" in sys.argv[1:]
    items, problems = load_items()
    if problems:
        print("\n".join(problems))
        sys.exit(1)

    outputs = render_all(items)
    changed = sorted(name for name, text in outputs.items() if read(NEWS / name) != text)
    stale = sorted(p.name for p in NEWS.glob("*.md") if p.name not in outputs and (read(p) or "").startswith(MARKER))

    if check_only:
        for name in changed:
            print(f"out of date: news/{name}")
        for name in stale:
            print(f"stale:       news/{name}")
        print("up to date" if not changed and not stale else "run scripts/build_news.py to update")
        sys.exit(1 if changed or stale else 0)

    for name in changed:
        (NEWS / name).write_text(outputs[name], encoding="utf-8")
    for name in stale:
        (NEWS / name).unlink()

    by_pillar = Counter(i["meta"]["pillar"] for i in items)
    by_status = Counter(i["meta"]["status"] for i in items)
    print(f"items in index: {len(items)}")
    print(f"by pillar:      {dict(by_pillar)}")
    print(f"by status:      {dict(by_status)}")
    print(f"files written:  {len(changed)}")
    print(f"files removed:  {stale or 'none'}")
    missing = missing_in_sidebar()
    if missing:
        print(f"_sidebar.md 缺少入口: {', '.join(missing)}")


if __name__ == "__main__":
    main()
