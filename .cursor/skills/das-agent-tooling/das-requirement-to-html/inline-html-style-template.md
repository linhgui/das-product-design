# 方案 01：单页内联全量固定样式

> **文件**：`inline-html-style-template.md`（single-page inline HTML style template，对应方案 01；需求转 HTML 的样式约定说明）。

## 定位

每个 HTML 内嵌**完整** `<style>`，所有颜色、字号、间距以**字面量**写死，**不引用**外链 CSS、不设运行时换肤。适合 `das-requirement-to-html` 产出的「单文件、双击即开」场景。

## 核心做法

- 在 `<head>` 中放置唯一 `<style>` 块；规则覆盖 `body`、`h1`–`h6`、`p`、`ul`/`ol`、`table`、`th`/`td`、`pre`/`code`、`blockquote`。
- 色板示例（可整体替换为你们的品牌色，但**每页一致**）：主文 `#1a1a1a`、次文 `#4a4a4a`、边框 `#e5e5e5`、表头底 `#f6f8fa`、链接 `#0969da`。
- 正文 `font-size: 15px`（或 14px）、`line-height: 1.6`；`max-width: 900px`、`margin: 0 auto`、`padding` 固定。
- 表格：`border-collapse: collapse; width: 100%`，表头加粗与背景固定；宽表外包一层 `overflow-x: auto`。
- **章节锚点**：每个 `h1`–`h3`（或导出时与 MD 标题对应的层级）设置稳定 **`id`**（建议英文蛇形，如 `chapter-doc-meta`，与目录一致）；正文侧或顶部提供 **目录**（`<nav>` 链向 `#id`）；`h2`/`h3` 设 **`scroll-margin-top`**，避免锚点滚动后被吸顶遮挡；可选标题旁 **`#` 链** 便于复制带哈希的 URL；`html { scroll-behavior: smooth; }` 平滑滚动（按需关闭以尊重系统「减少动效」时可仅用媒体查询 `prefers-reduced-motion` 覆盖）。

## 目录与文件约定

- 与需求同目录：仅多一个 `.html`，无额外资源文件。
- 若需改版式：全局替换各 HTML 内 `<style>`（或由脚本批量注入同一模板块）。

## 优点

- 零依赖、离线可用、邮件/网盘外发单文件即可。
- 与「需求 MD → HTML」流水线天然匹配。

## 缺点

- 多页时样式重复，批量改色需工具或模板生成。
- 单文件体积略大。

## 与 `das-requirement-to-html` 的衔接

- 在 Skill 或团队模板中规定**固定一段**「标准 `<style>` 块」，Agent 生成 HTML 时**原样嵌入**，仅替换正文 DOM；生成时同步输出 **标题 `id` 与目录 `nav`**，保证 `#章节` 可分享、可验收。
- **通用生成脚本（推荐）**：与本说明同目录的 **`build_full_html.py`**（路径：`.cursor/skills/das-agent-tooling/das-requirement-to-html/build_full_html.py`）可将任意需求 `*.md` 转为与本方案一致的 HTML（默认无参时仍生成《单位档案》预览至 `product/mode_type/单位档案需求-方案01预览/方案01-单页内联全量固定样式.html`）。用法见脚本顶部说明；依赖 `markdown`、`beautifulsoup4`。
