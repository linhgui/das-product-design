#!/usr/bin/env python3
"""需求文档 Markdown → 方案01 单页 HTML（通用生成器）。

无参数运行时：仍使用仓库内《单位档案》默认路径，输出与历史预览一致。
指定 ``.md`` 路径后：任意需求文档均可导出为同一套内联样式 HTML。

内置增强（仅命中特征时替换，否则保留 fenced 源码）：

- 《单位档案》「页面结构」ASCII（含「页面标题：单位档案」）→ HTML 线框图
- 《单位档案》流程图 Mermaid（含关键节点文案）→ HTML+CSS 流程图；其它 Mermaid → 可折叠源码 + 外链说明

用法示例（在仓库根目录执行，路径按本机调整）：
         python3 .cursor/skills/das-agent-tooling/das-requirement-to-html/build_full_html.py
         python3 .cursor/skills/das-agent-tooling/das-requirement-to-html/build_full_html.py product/需求文档/某模块/某需求-v1.0.md
         python3 .cursor/skills/das-agent-tooling/das-requirement-to-html/build_full_html.py 某需求.md -o /tmp/out.html --title 自定义标题
"""
from __future__ import annotations

import argparse
import datetime
import re
from pathlib import Path

import markdown
from bs4 import BeautifulSoup, NavigableString

WIREFRAME_UNIT_ARCHIVE_HTML = """<figure class="wireframe" aria-label="单位档案页面线框结构">
<div class="wf">
<div class="wf-head">页面标题：单位档案</div>
<div class="wf-zone">
<div class="wf-zone-label">查询区</div>
<div class="wf-chips">
<span class="wf-chip">单位名称</span>
<span class="wf-chip">统一社会信用代码</span>
<span class="wf-chip">单位类型</span>
<span class="wf-chip">所属区域</span>
<span class="wf-chip">单位状态</span>
<span class="wf-chip wf-chip-solid">查询</span>
<span class="wf-chip wf-chip-solid">重置</span>
</div>
</div>
<div class="wf-zone">
<div class="wf-zone-label">工具栏</div>
<div class="wf-chips">
<span class="wf-chip wf-chip-solid">新增单位</span>
<span class="wf-chip">Excel导入</span>
<span class="wf-chip">Excel导出</span>
</div>
</div>
<div class="wf-zone">
<div class="wf-zone-label">列表区</div>
<div class="wf-lines">
<div>数据表格：单位名称 | 信用代码 | 单位类型 | 所属区域 | 联系人 | 联系电话 | 状态 | 备注摘要 | 更新时间 | 更新人 …</div>
<div>行操作：<strong>查看详情</strong> | <strong>编辑</strong> | <strong>启用 / 停用</strong></div>
</div>
</div>
<div class="wf-zone">
<div class="wf-zone-label">分页区</div>
<div class="wf-chips">
<span class="wf-chip">总条数</span>
<span class="wf-chip">每页条数</span>
<span class="wf-chip">页码跳转</span>
</div>
</div>
<div class="wf-branches">
<div class="wf-branches-title">由列表触发的承载方式</div>
<div class="wf-branch">
<span class="wf-branch-k">查看详情</span>
<span class="wf-branch-arrow">→</span>
<span class="wf-branch-v">只读详情（抽屉或独立区）：全字段 + 创建人/创建时间</span>
</div>
<div class="wf-branch">
<span class="wf-branch-k">新增 / 编辑</span>
<span class="wf-branch-arrow">→</span>
<span class="wf-branch-v">表单（抽屉或独立区）：底部主操作「保存」、次要「取消」；取消时若有未保存修改须二次确认</span>
</div>
</div>
</div>
<figcaption>与需求正文「页面结构」代码块语义一致；线框为 HTML+CSS 呈现。</figcaption>
</figure>"""

def flowchart_figure_html(mermaid_source: str) -> str:
    """与需求「流程图」Mermaid 语义一致的 HTML+CSS 示意；源码置于可折叠 details。"""
    src = escape_html(mermaid_source)
    return f"""<figure class="flowchart" aria-label="单位档案操作流程示意">
<div class="fc-wrap">
  <div class="fc-main">
    <div class="fc-node fc-n-start">进入单位档案</div>
    <span class="fc-gly" aria-hidden="true">→</span>
    <div class="fc-node">查询 / 重置列表</div>
    <span class="fc-gly" aria-hidden="true">→</span>
    <div class="fc-node fc-n-hub" title="自列表发起的分支操作">操作</div>
  </div>
  <div class="fc-fan" role="list">
    <div class="fc-row" role="listitem">
      <span class="fc-arm">新增 / 编辑</span>
      <span class="fc-arrow" aria-hidden="true">→</span>
      <span class="fc-pill">表单校验并保存</span>
      <span class="fc-arrow" aria-hidden="true">→</span>
      <span class="fc-pill fc-pill-merge">写审计并刷新列表</span>
    </div>
    <div class="fc-row" role="listitem">
      <span class="fc-arm">启用 / 停用</span>
      <span class="fc-arrow" aria-hidden="true">→</span>
      <span class="fc-pill">二次确认后更新状态</span>
      <span class="fc-arrow" aria-hidden="true">→</span>
      <span class="fc-pill fc-pill-merge">写审计并刷新列表</span>
    </div>
    <div class="fc-row" role="listitem">
      <span class="fc-arm">Excel 导入</span>
      <span class="fc-arrow" aria-hidden="true">→</span>
      <span class="fc-pill">按行校验入库</span>
      <span class="fc-arrow" aria-hidden="true">→</span>
      <span class="fc-pill fc-pill-merge">写审计并刷新列表</span>
    </div>
    <div class="fc-row fc-row-terminal" role="listitem">
      <span class="fc-arm">Excel 导出</span>
      <span class="fc-arrow" aria-hidden="true">→</span>
      <span class="fc-pill fc-pill-terminal">导出当前可见数据</span>
    </div>
    <div class="fc-row fc-row-terminal" role="listitem">
      <span class="fc-arm">查看详情</span>
      <span class="fc-arrow" aria-hidden="true">→</span>
      <span class="fc-pill fc-pill-terminal">只读展示</span>
    </div>
  </div>
  <p class="fc-legend">新增 / 编辑、启用 / 停用、Excel 导入成功后均进入「写审计并刷新列表」；导出与查看详情为独立终点。</p>
</div>
<details class="fc-source">
<summary>查看 Mermaid 源码</summary>
<pre><code class="language-mermaid">{src}</code></pre>
</details>
<figcaption>上图与需求正文「流程图」代码块语义一致；无需外链脚本即可预览。</figcaption>
</figure>"""


def is_unit_archive_wireframe_block(text: str) -> bool:
    """识别《单位档案》页面结构 ASCII 块。"""
    return "页面标题：单位档案" in text and "┌" in text


def is_unit_archive_flowchart_mermaid(source: str) -> bool:
    """识别《单位档案》流程图 Mermaid。"""
    return (
        "flowchart" in source
        and "进入单位档案" in source
        and "写审计并刷新列表" in source
    )


def flowchart_mermaid_fallback_html(mermaid_source: str) -> str:
    """其它 Mermaid：源码 + 外链提示（无运行时脚本）。"""
    src = escape_html(mermaid_source)
    return f"""<figure class="flowchart flowchart--fallback" aria-label="Mermaid 流程图（源码）">
<p class="fc-fallback-note"><strong>说明</strong>：静态 HTML 不执行 Mermaid；可将下方源码复制到
<a href="https://mermaid.live" target="_blank" rel="noopener noreferrer">mermaid.live</a> 等工具中查看渲染效果。</p>
<details class="fc-source">
<summary>查看 Mermaid 源码</summary>
<pre><code class="language-mermaid">{src}</code></pre>
</details>
<figcaption>未命中内置可视化模板时，仅以源码形式保留。</figcaption>
</figure>"""


def parse_headings(md: str) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    for line in md.splitlines():
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if m:
            out.append((len(m.group(1)), m.group(2)))
    return out


def assign_ids(headings: list[tuple[int, str]]) -> list[str]:
    return [f"sec-{i:03d}" for i in range(len(headings))]


def chapter_numbers(headings: list[tuple[int, str]]) -> list[str]:
    """多级章节编号：1、1.1、1.1.1 … 与标题层级一致。"""
    cnt = [0] * 6
    out: list[str] = []
    for level, _ in headings:
        if level < 1 or level > 6:
            out.append("—")
            continue
        i = level - 1
        cnt[i] += 1
        for j in range(i + 1, 6):
            cnt[j] = 0
        out.append(".".join(str(cnt[k]) for k in range(level)))
    return out


def build_toc_nav(
    headings: list[tuple[int, str]],
    ids: list[str],
    numbers: list[str],
) -> str:
    """扁平目录：按标题层级缩进，含 h1～h5（跳过 h6）。"""
    max_level = 5
    lines: list[str] = [
        '<nav class="toc" aria-label="目录">',
        '<p class="toc-title">目录</p>',
        '<ol class="toc-flat">',
    ]
    for (level, title), sid, num in zip(headings, ids, numbers):
        if level > max_level:
            continue
        pad = max(0, (level - 1) * 12)
        n_esc = escape_html(num)
        t_esc = escape_html(title)
        lines.append(
            f'<li style="padding-left:{pad}px"><a href="#{sid}">'
            f'<span class="toc-num">{n_esc}</span>'
            f'<span class="toc-num-sep" aria-hidden="true">\u00a0</span>{t_esc}</a></li>'
        )
    lines.extend(["</ol>", "</nav>"])
    return "\n".join(lines)


def escape_html(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def inject_heading_anchors(
    soup: BeautifulSoup,
    ids: list[str],
    numbers: list[str],
) -> None:
    tags = soup.find_all(re.compile(r"^h[1-6]$"))
    if len(tags) != len(ids):
        raise RuntimeError(f"标题数量不一致: HTML {len(tags)} vs MD {len(ids)}")
    for tag, sid, num in zip(tags, ids, numbers):
        tag["id"] = sid
        plain = tag.get_text()
        label = "锚点：" + num + " " + plain[:36]
        contents = list(tag.contents)
        tag.clear()
        num_span = soup.new_tag("span", attrs={"class": "h-num"})
        num_span.string = num
        span = soup.new_tag("span", attrs={"class": "h-wrap"})
        for c in contents:
            span.append(c)
        a = soup.new_tag(
            "a",
            attrs={
                "class": "anchor",
                "href": f"#{sid}",
                "title": "复制本段链接",
                "aria-label": label,
            },
        )
        a.append("#")
        tag.append(num_span)
        tag.append(span)
        tag.append(a)


def wrap_tables(soup: BeautifulSoup) -> None:
    for table in list(soup.find_all("table")):
        parent = table.parent
        if parent and parent.name == "div" and "table-wrap" in (parent.get("class") or []):
            continue
        wrap = soup.new_tag("div", attrs={"class": "table-wrap"})
        table.insert_before(wrap)
        wrap.append(table.extract())


def replace_wireframe_block(soup: BeautifulSoup) -> None:
    for pre in list(soup.find_all("pre")):
        code = pre.find("code")
        if not code:
            continue
        cls = code.get("class") or []
        text = code.get_text()
        if "language-text" in cls and text.strip().startswith("┌"):
            if not is_unit_archive_wireframe_block(text):
                continue
            fig = BeautifulSoup(WIREFRAME_UNIT_ARCHIVE_HTML, "html.parser")
            pre.replace_with(fig)


def replace_mermaid_with_flowchart(soup: BeautifulSoup) -> None:
    for pre in list(soup.find_all("pre")):
        code = pre.find("code")
        if not code:
            continue
        cls = code.get("class") or []
        if "language-mermaid" not in cls:
            continue
        src = code.get_text()
        if is_unit_archive_flowchart_mermaid(src):
            fig = BeautifulSoup(flowchart_figure_html(src), "html.parser")
        else:
            fig = BeautifulSoup(flowchart_mermaid_fallback_html(src), "html.parser")
        pre.replace_with(fig)


def strip_toc_ids_duplicate(soup: BeautifulSoup) -> None:
    """若扩展生成了 toc，移除（本脚本自建目录）。"""
    for el in soup.find_all(id="toc"):
        el.decompose()
    for el in soup.find_all(class_="toc"):
        if el.name == "div":
            el.decompose()


def resolve_page_title(
    headings: list[tuple[int, str]], md_path: Path, page_title: str | None
) -> str:
    if page_title:
        return page_title
    if headings and headings[0][0] == 1:
        return headings[0][1]
    return md_path.stem


def source_path_for_meta(md_path: Path) -> str:
    try:
        return str(md_path.resolve().relative_to(Path.cwd().resolve()))
    except ValueError:
        return str(md_path.resolve())


def repo_root() -> Path:
    """定位仓库根目录（存在 ``product/需求文档`` 的祖先）。"""
    start = Path(__file__).resolve().parent
    for p in [start, *start.parents]:
        if (p / "product" / "需求文档").is_dir():
            return p
    raise RuntimeError(
        "无法定位仓库根：请在本仓库内运行，或保证存在目录 product/需求文档。"
    )


def default_io_paths() -> tuple[Path, Path]:
    """无 CLI 参数时的默认输入/输出（《单位档案》示例；HTML 仍落在原预览路径）。"""
    repo = repo_root()
    md = repo / "product/需求文档/单位档案/单位档案需求文档-v1.0.md"
    out = (
        repo
        / "product/mode_type/单位档案需求-方案01预览/方案01-单页内联全量固定样式.html"
    )
    return md, out


def build_file(
    md_path: Path,
    out_path: Path,
    *,
    page_title: str | None = None,
) -> int:
    """将 Markdown 转为方案01单页 HTML；返回标题数量。"""
    md = md_path.read_text(encoding="utf-8")
    headings = parse_headings(md)
    ids = assign_ids(headings)
    numbers = chapter_numbers(headings)

    html_body = markdown.markdown(
        md,
        extensions=["tables", "fenced_code", "nl2br", "sane_lists"],
    )
    soup = BeautifulSoup(html_body, "html.parser")
    strip_toc_ids_duplicate(soup)
    replace_wireframe_block(soup)
    replace_mermaid_with_flowchart(soup)
    wrap_tables(soup)
    inject_heading_anchors(soup, ids, numbers)

    h1 = soup.find("h1")
    if h1:
        meta = soup.new_tag("p")
        meta.append("源文件：")
        c = soup.new_tag("code")
        c.string = source_path_for_meta(md_path)
        meta.append(c)
        meta.append(NavigableString(" · HTML 生成时间："))
        meta.append(
            NavigableString(datetime.datetime.now().strftime("%Y-%m-%d %H:%M"))
        )
        h1.insert_after(meta)

    toc_html = build_toc_nav(headings, ids, numbers)
    inner = str(soup)

    css = r"""/* 方案01：需求文档 MD → HTML（通用生成器 · 内联样式） */
html { scroll-behavior: smooth; }
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
}
body {
  font-family: system-ui, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
  font-size: 15px;
  line-height: 1.65;
  color: #1a1a1a;
  margin: 0;
  padding: 0;
  background: #f0f2f5;
}
.page {
  max-width: 1180px;
  margin: 0 auto;
  padding: 24px 20px 56px;
  display: grid;
  grid-template-columns: minmax(220px, 280px) minmax(0, 1fr);
  gap: 28px 32px;
  align-items: start;
  box-sizing: border-box;
}
.toc {
  position: sticky;
  top: 16px;
  align-self: start;
  font-size: 12px;
  line-height: 1.4;
  border: 1px solid #e5e5e5;
  border-radius: 10px;
  padding: 14px 12px 16px;
  background: #ffffff;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.04);
  max-height: calc(100vh - 32px);
  overflow-y: auto;
}
.toc-title {
  margin: 0 0 10px;
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.02em;
  color: #4a4a4a;
}
.toc-num {
  font-variant-numeric: tabular-nums;
  font-weight: 600;
  color: #57606a;
}
.toc ol { margin: 0; padding-left: 1em; }
.toc > ol { list-style: none; padding-left: 0; }
.toc > ol > li { margin-bottom: 0.35em; }
.toc ol ol { margin-top: 0.25em; margin-bottom: 0.1em; font-size: 11px; }
.toc a {
  color: #0969da;
  text-decoration: none;
  border-radius: 3px;
  padding: 1px 2px;
  word-break: break-word;
}
.toc a:hover { text-decoration: underline; background: rgba(9, 105, 218, 0.06); }
.toc a:focus-visible { outline: 2px solid #0969da; outline-offset: 2px; }
.toc ol.toc-flat { list-style: none; padding-left: 0; margin: 0; }
.toc ol.toc-flat > li { margin-bottom: 0.28em; }
main.content {
  max-width: 860px;
  margin: 0;
  padding: 28px 32px 40px;
  background: #ffffff;
  border: 1px solid #e5e5e5;
  border-radius: 10px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
}
h1 {
  font-size: 1.85rem;
  font-weight: 600;
  margin: 0 0 0.35em;
  letter-spacing: -0.02em;
  line-height: 1.25;
  border-bottom: 1px solid #e5e5e5;
  padding-bottom: 0.45em;
}
.content > p:first-of-type { margin-top: 0.5em; font-size: 14px; color: #4a4a4a; }
h2, h3, h4, h5 {
  scroll-margin-top: 20px;
  position: relative;
}
h2 {
  font-size: 1.28rem;
  font-weight: 600;
  margin: 1.65em 0 0.65em;
  padding-left: 10px;
  border-left: 4px solid #0969da;
  color: #1a1a1a;
}
h2:first-of-type { margin-top: 0.25em; }
h3 {
  font-size: 1.08rem;
  font-weight: 600;
  margin: 1.35em 0 0.55em;
  color: #24292f;
}
h4 {
  font-size: 1rem;
  font-weight: 600;
  margin: 1.15em 0 0.5em;
  color: #24292f;
}
h5 {
  font-size: 0.95rem;
  font-weight: 600;
  margin: 1em 0 0.45em;
  color: #424a53;
}
.h-wrap { display: inline; }
.h-num {
  display: inline;
  margin-right: 0.45em;
  font-weight: 600;
  font-variant-numeric: tabular-nums;
  color: #57606a;
  user-select: none;
}
.anchor {
  display: inline-block;
  margin-left: 8px;
  font-weight: 500;
  font-size: 0.75em;
  color: #8c959f;
  text-decoration: none;
  opacity: 0;
  transition: opacity 0.12s ease;
  vertical-align: middle;
}
h1:hover .anchor,
h2:hover .anchor,
h3:hover .anchor,
h4:hover .anchor,
h5:hover .anchor,
.anchor:focus {
  opacity: 1;
}
.anchor:hover { color: #0969da; }
h1:target,
h2:target,
h3:target,
h4:target,
h5:target {
  background: linear-gradient(90deg, rgba(255, 248, 163, 0.55) 0%, transparent 100%);
  border-radius: 4px;
  margin-left: -6px;
  padding-left: 6px;
  padding-right: 6px;
}
p { margin: 0.65em 0; color: #1a1a1a; }
strong { font-weight: 600; }
hr { border: 0; border-top: 1px solid #e5e5e5; margin: 1.65em 0; }
.table-wrap {
  overflow-x: auto;
  margin: 0.85em 0;
  border-radius: 8px;
  border: 1px solid #e5e5e5;
}
table { border-collapse: collapse; width: 100%; font-size: 13px; }
th, td {
  border: 1px solid #e8eaed;
  padding: 8px 10px;
  text-align: left;
  vertical-align: top;
}
tbody tr:nth-child(even) { background: #fafbfc; }
th { background: #f0f3f6; font-weight: 600; color: #1a1a1a; }
code {
  font-family: ui-monospace, Menlo, Consolas, monospace;
  font-size: 0.88em;
  background: #f0f3f6;
  padding: 0.12em 0.4em;
  border-radius: 5px;
}
pre {
  background: #f6f8fa;
  border: 1px solid #e5e5e5;
  border-radius: 8px;
  padding: 14px 16px;
  overflow-x: auto;
  font-size: 11.5px;
  line-height: 1.5;
  color: #1a1a1a;
}
pre code {
  background: transparent;
  padding: 0;
  font-size: inherit;
}
ul, ol { margin: 0.55em 0; padding-left: 1.45em; }
li { margin: 0.3em 0; }
figure.flowchart {
  margin: 0.85rem 0 1.35rem;
  padding: 0;
}
figure.flowchart figcaption {
  margin-top: 10px;
  font-size: 12px;
  color: #57606a;
  line-height: 1.45;
  font-family: system-ui, "PingFang SC", sans-serif;
}
figure.flowchart--fallback {
  margin: 0.85rem 0 1.25rem;
  padding: 0;
  border: 1px solid #d0d7de;
  border-radius: 10px;
  overflow: hidden;
  background: #fafbfc;
}
figure.flowchart--fallback .fc-fallback-note {
  margin: 0;
  padding: 10px 14px;
  font-size: 13px;
  line-height: 1.5;
  color: #57606a;
  background: #fff8e6;
  border-bottom: 1px solid #eac54f;
}
figure.flowchart--fallback .fc-fallback-note a { color: #0550ae; }
.fc-wrap {
  border: 1px solid #30363d;
  border-radius: 10px;
  overflow: hidden;
  background: #fafbfc;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.06);
}
.fc-main {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: center;
  gap: 6px 8px;
  padding: 14px 16px;
  background: linear-gradient(180deg, #ffffff 0%, #f0f3f6 100%);
  border-bottom: 1px solid #d0d7de;
}
.fc-node {
  padding: 9px 14px;
  font-size: 13px;
  font-weight: 600;
  color: #24292f;
  background: #ffffff;
  border: 2px solid #0969da;
  border-radius: 8px;
  box-shadow: 0 1px 2px rgba(9, 105, 218, 0.12);
}
.fc-n-start { border-color: #1a7f37; color: #116329; background: #f0fff4; }
.fc-n-hub {
  background: linear-gradient(145deg, #fff8e6 0%, #ffecc7 100%);
  border-color: #bf8700;
  color: #744210;
  min-width: 3.5em;
  text-align: center;
  border-radius: 6px;
  transform: rotate(0deg);
}
.fc-gly {
  color: #0969da;
  font-weight: 800;
  font-size: 1.05rem;
  user-select: none;
}
.fc-fan {
  padding: 14px 14px 10px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  background: #ffffff;
}
.fc-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 10px;
  padding: 11px 14px;
  border: 1px solid #d8dee4;
  border-radius: 8px;
  border-left: 4px solid #0969da;
  background: #ffffff;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.04);
}
.fc-row-terminal { border-left-color: #2ea043; }
.fc-arm {
  flex: 0 0 auto;
  font-weight: 700;
  font-size: 12px;
  color: #0550ae;
  min-width: 6.5em;
}
.fc-arrow {
  color: #8c959f;
  font-weight: 700;
  font-size: 14px;
  user-select: none;
}
.fc-pill {
  font-size: 12px;
  padding: 5px 12px;
  background: #eef2f6;
  border: 1px solid #c9d1d9;
  border-radius: 999px;
  color: #24292f;
  font-weight: 500;
}
.fc-pill-merge {
  background: #ddf4ff;
  border-color: #54aeff;
  color: #0550ae;
  font-weight: 600;
}
.fc-pill-terminal {
  background: #f0fff4;
  border-color: #56d364;
  color: #116329;
  font-weight: 600;
}
.fc-legend {
  margin: 0;
  padding: 10px 14px 12px;
  font-size: 11px;
  line-height: 1.5;
  color: #57606a;
  background: #f6f8fa;
  border-top: 1px dashed #d8dee4;
  font-family: system-ui, "PingFang SC", sans-serif;
}
details.fc-source {
  margin-top: 0;
  border-top: 1px solid #d0d7de;
  background: #f6f8fa;
}
details.fc-source > summary {
  cursor: pointer;
  padding: 10px 14px;
  font-size: 12px;
  font-weight: 600;
  color: #0550ae;
  list-style: none;
  user-select: none;
}
details.fc-source > summary::-webkit-details-marker { display: none; }
details.fc-source[open] > summary { border-bottom: 1px solid #d8dee4; }
details.fc-source pre {
  margin: 0;
  border-radius: 0;
  border: 0;
  border-top: 1px solid #e5e5e5;
  font-size: 11px;
  max-height: 220px;
}
@media (max-width: 520px) {
  .fc-main { justify-content: flex-start; }
  .fc-arm { min-width: 5.5em; }
}
figure.wireframe { margin: 0.75rem 0 1.25rem; padding: 0; }
figure.wireframe figcaption {
  margin-top: 10px;
  font-size: 12px;
  color: #57606a;
  line-height: 1.45;
  font-family: system-ui, "PingFang SC", sans-serif;
}
.wf {
  font-size: 13px;
  line-height: 1.5;
  border: 1px solid #30363d;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.07);
  font-family: ui-monospace, "SF Mono", Menlo, Consolas, "PingFang SC", monospace;
}
.wf-head {
  background: linear-gradient(180deg, #353b43 0%, #24292f 100%);
  color: #f0f3f6;
  text-align: center;
  padding: 12px 16px;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-shadow: 0 1px 1px rgba(0, 0, 0, 0.35);
}
.wf-zone {
  padding: 12px 14px 13px;
  border-top: 1px solid #c9d1d9;
  background: #ffffff;
}
.wf-zone:nth-child(odd):not(.wf-head) { background: #f8fafc; }
.wf-zone-label {
  font-size: 11px;
  font-weight: 700;
  color: #0550ae;
  margin: 0 0 8px;
  padding: 3px 10px;
  display: inline-block;
  background: linear-gradient(180deg, #eaf6ff 0%, #ddf4ff 100%);
  border: 1px solid rgba(84, 174, 255, 0.55);
  border-radius: 5px;
  letter-spacing: 0.02em;
}
.wf-chips { display: flex; flex-wrap: wrap; gap: 6px 8px; align-items: center; }
.wf-chip {
  padding: 4px 10px;
  border: 1px dashed #8c959f;
  border-radius: 6px;
  color: #24292f;
  background: rgba(255, 255, 255, 0.92);
  font-size: 12px;
}
.wf-chip.wf-chip-solid {
  border-style: solid;
  border-color: #0969da;
  color: #0550ae;
  background: #ddf4ff;
  font-weight: 600;
}
.wf-lines { margin-top: 10px; font-size: 12px; color: #424a53; line-height: 1.55; }
.wf-lines div + div { margin-top: 4px; }
.wf-branches {
  margin: 0;
  padding: 14px 16px 16px;
  border-top: 1px solid #30363d;
  background: linear-gradient(180deg, #eef2f6 0%, #e6eaef 100%);
  font-family: system-ui, "Segoe UI", "PingFang SC", sans-serif;
  font-size: 12px;
  line-height: 1.55;
  color: #24292f;
}
.wf-branches-title {
  font-size: 11px;
  font-weight: 600;
  color: #57606a;
  margin-bottom: 10px;
  text-align: center;
  letter-spacing: 0.08em;
}
.wf-branch {
  display: grid;
  grid-template-columns: auto 1fr;
  gap: 10px 12px;
  align-items: start;
  padding: 10px 12px;
  margin-top: 8px;
  background: #ffffff;
  border-radius: 6px;
  border: 1px solid #d0d7de;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.04);
}
.wf-branch:first-of-type { margin-top: 0; }
.wf-branch-k { font-weight: 700; color: #0969da; white-space: nowrap; }
.wf-branch-arrow { color: #8c959f; font-weight: 600; }
.wf-branch-v {
  grid-column: 1 / -1;
  padding-left: 0;
  color: #24292f;
  border-top: 1px solid #eaeef2;
  margin: 6px -12px -10px;
  padding: 8px 12px 10px;
  font-size: 12px;
  line-height: 1.55;
}
@media (min-width: 520px) {
  .wf-branch { grid-template-columns: max-content auto 1fr; }
  .wf-branch-v {
    grid-column: 3;
    border-top: none;
    margin: 0;
    padding: 0 0 0 4px;
    align-self: center;
  }
  .wf-branch-arrow, .wf-branch-k { align-self: center; }
}
footer.preview-foot {
  margin-top: 2.25rem;
  padding-top: 1rem;
  border-top: 1px dashed #d0d7de;
  font-size: 12px;
  color: #57606a;
}
@media (max-width: 900px) {
  .page {
    grid-template-columns: 1fr;
    padding: 16px 14px 40px;
  }
  .toc { position: static; max-height: none; order: -1; }
  main.content { padding: 22px 18px 28px; }
}
"""

    title_esc = escape_html(resolve_page_title(headings, md_path, page_title))
    script_name = Path(__file__).name
    doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_esc} · HTML 预览</title>
<style>
{css}
</style>
</head>
<body>
<div class="page">
{toc_html}
<main class="content">
{inner}
<footer class="preview-foot">由 <code>{script_name}</code> 自 Markdown 生成 · 方案01 单页内联样式</footer>
</main>
</div>
</body>
</html>"""

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(doc, encoding="utf-8")
    print("Wrote", out_path, "headings", len(headings))
    return len(headings)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="需求文档 Markdown → 方案01 单页 HTML（内联样式、目录与锚点）。",
    )
    parser.add_argument(
        "md",
        nargs="?",
        type=Path,
        default=None,
        help="源 .md 路径；省略则使用仓库内《单位档案》默认路径与预览文件名",
    )
    parser.add_argument(
        "-o",
        "--out",
        type=Path,
        default=None,
        help="输出 .html；省略则与源同目录、同名 .html",
    )
    parser.add_argument(
        "--title",
        default=None,
        help="浏览器标题（默认取文档首个一级标题或文件名）",
    )
    args = parser.parse_args()
    if args.md is None:
        md_p, out_p = default_io_paths()
    else:
        md_p = args.md.expanduser().resolve()
        out_p = (
            args.out.expanduser().resolve()
            if args.out
            else md_p.with_suffix(".html")
        )
    build_file(md_p, out_p, page_title=args.title)
