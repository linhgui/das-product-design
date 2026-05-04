---
name: das-requirement-to-html
description: 将已落盘的 Markdown 需求文档转为独立可打开的 HTML 页面（便于评审、归档外发、浏览器预览）。在用户显式要求、@ 本 skill，或 das-requirement-delivery 场景下用户已对需求定稿作出确认回复后执行；不绑定 jg-product-rules 标准 Step（定稿确认后的调用由 das-requirement-delivery 规定），不替代 das-code-generation 前端实现。Use when the user asks to export requirement docs to HTML, preview requirements in browser, generate static HTML from product/需求文档, or after requirement sign-off per das-requirement-delivery.
---

# 需求文档 → HTML 页面（可选工具）

## 定位与边界

- **用途**：把 **`product/需求文档/**`** 下已生成的 **Markdown 需求文档**（`*.md`）转成 **单文件或可导航的多 HTML**，便于本地双击打开、邮件附件或内网静态托管预览。
- **触发**：（1）用户**明确选用**（口头说明、`@das-requirement-to-html`、打开本 `SKILL.md`）；（2）执行 **`das-requirement-delivery`** 时，用户已就**「本次需求是否确认已完成？」**作出**肯定答复**且 Agent 已完成 `das-process-guides/version-and-confirmation.md` 规定的**状态回写**之后——**须**对本轮定稿的需求 `.md` 执行本 skill（生成/更新 HTML）。**不得**在仅完成交付、用户尚未确认定稿时，以本 skill 代替确认门禁或静默附带执行。
- **非流程绑定**：**不属于** `.cursor/rules/jg-product-rules.mdc` 中步骤 1～7 的通用强制链路，但 **定稿确认后的 HTML 生成**由 **`das-requirement-delivery`** 引用本文件作为**强制后续**；**不**作为代码生成或 UI/模块合规的替代条件。
- **与代码生成的关系**：本产出为**文档呈现层**，**不**等价于 `das-code-generation` 的业务前端页面；不要求符合 `das-ui-design-standard` / `das-module-design-spec` 的实现级组件约定。

---

## 输入约定

1. **源文件**：用户指定一个或多个路径；若未指定，可询问用户后从 **`product/需求文档/**`** 中选取当前要导出的 `*-v*.md` 或项目约定的需求正文。
2. **内容范围**：以需求正文为主；一般**不**把整仓库 README 或 Skill 正文打包进同一 HTML，除非用户明确要求。

---

## 输出约定

1. **默认目录（与需求同目录）**：**不写**集中预览目录。每个源 Markdown 对应的 HTML **默认落在该 `.md` 文件所在的同一目录**下，与需求文档并排。例如 `product/需求文档/<菜单级目录>/某某模块需求文档-v1.0.md` → `product/需求文档/<菜单级目录>/某某模块需求文档-v1.0.html`。
2. **例外**：仅当用户**显式指定**统一输出目录时，才改从用户给定路径落盘（仍须避免路径穿越与非法字符）。
3. **命名**：与源 Markdown 的 basename 对应，扩展名改为 `.html`；文件名做安全字符处理。
4. **多文档**：默认仍为「一源一 HTML、与源同目录」。若用户要求导航页，且多份源在同一目录，可在该目录生成 `index.html`（或用户指定名称）列出相对链接；若源文件分散在多个目录，**优先**在各目录分别生成对应 HTML，或按用户指示决定 `index.html` 放置位置。
5. **编码与语言**：`charset=UTF-8`，`<html lang="zh-CN">`。

---

## HTML 结构与质量要求

1. **单文件自包含**：样式放在同一 HTML 的 `<style>` 中（或用户明确要求时再拆 CSS）；**不依赖** npm 构建与在线 CDN（除非用户明确要求使用字体 CDN）。
2. **语义化**：`h1`～`h6`、`p`、`ul`/`ol`、`table`、`pre`/`code`、`blockquote` 等与 Markdown 结构对应；代码块使用 `<pre><code class="language-xxx">`（可选）。
3. **可读性**：合理 `max-width`、`line-height`、表头背景、表格横向滚动（`overflow-x:auto`）、打印样式（`@media print`）可选。
4. **Markdown 转换**：表格、列表嵌套、粗体/斜体、行内代码等按常见 GFM 子集处理；复杂 Mermaid 若源文中有，可保留为「原文代码块」或提示用户另用专门工具渲染。
5. **元信息**：在页面页脚或注释中标注生成时间、源文件相对路径，便于追溯。
6. **章节锚点（与方案01一致时）**：导出 HTML 时为主要标题设置稳定 **`id`**，并提供 **`nav` 目录**（链向 `#id`）；`h2`/`h3` 使用 **`scroll-margin-top`** 避免锚点被遮挡；细则与版式参考本 Skill 同目录 **`inline-html-style-template.md`**（方案01 · HTML 内联样式模板说明），以及 `product/mode_type/单位档案需求-方案01预览/` 下的示例 HTML（若已生成）。
7. **批量/一致生成（可选）**：可使用本 Skill 同目录脚本 **`build_full_html.py`**（`python3 …/das-requirement-to-html/build_full_html.py <需求.md> [-o 输出.html] [--title …]`；无参时仍生成《单位档案》默认预览 HTML）生成与方案01对齐的单文件 HTML，减少 Agent 手写整页差异。

---

## 执行清单（自检）

- [ ] 触发来源已明确：用户**主动选用**本 skill，或 **`das-requirement-delivery`** 定稿**确认后**的强制调用；非「仅交付未确认」场景下的静默插入。
- [ ] 源路径与输出路径已告知用户；输出目录符合默认或用户指定约定。
- [ ] HTML 可在浏览器中独立打开且无必需外链资源（与用户约定一致）。
- [ ] 未宣称本步骤替代需求定稿、`logs/` 留痕或 `das-code-generation` 交付。

---

## 与上级目录的关系

- 上级说明：[`../README.md`](../README.md)
- 需求真源与目录约束：[`das-requirement-delivery/SKILL.md`](../../das-requirement-delivery/SKILL.md)
- 正式前端实现：[`das-code-generation/SKILL.md`](../../das-code-generation/SKILL.md)
