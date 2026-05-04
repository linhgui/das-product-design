---
name: das-requirement-delivery
description: 将产品设计整理为需求文档，按模板生成或更新需求文档，并告知路径与定稿确认；阶段 4 须显式执行 pre-delivery-checklist.md 全文并在 logs/ 留痕。交付物为需求文档（Markdown），本 skill 不编写业务代码。用户在「版本与确认」环节回复定稿确认后，须调用 das-requirement-to-html 为已确认的需求 Markdown 生成/更新同目录 HTML 预览。需求定稿后若需前端实现，衔接 das-code-generation。
---

# 需求文档与交付（第二步、第三步）

## 入口判定（产品设计 vs 直接交付）

| 情形 | 前置 / 叠加 | 再执行本 skill |
|------|-------------|----------------|
| 新模块、新能力或范围/交互未收敛 | 先 **[`das-product-design`](das-product-design/SKILL.md)**（或等价设计结论） | 模板化需求文档 + 全部门禁 |
| 已有明确结论，仅落盘或改版需求文档 | — | 直接本 skill |
| 小变更（文案、映射/README、版本号），不改变页面逻辑与结构 | — | 直接本 skill；日志标明「更新」 |
| 编辑/删除或影响行为、数据、对外表述 | 叠加 **[`das-edit-delete-ops`](das-edit-delete-ops/SKILL.md)** | 同步/修订需求与关联交付物 |

## 快速执行模板（统一）

### 何时调用
- 新建、更新、重写需求文档。
- 页面逻辑/交互/结构/入口变化后，需要同步需求文档。
- 需要执行需求定稿确认与版本状态管理。

### 必须产物
- 生成步骤（先对用户输出，并**同步写入**仓库 `logs/` 下单个日志文件，见下文「生成步骤计划落盘」）。
- 需求文档正文（Markdown）。
- README/索引/映射同步结果。
- 文档版本与状态更新结果（已确认/未确认）。
- 定稿场景下的固定确认问句。
- **`pre-delivery-checklist.md` 留痕**：打开 **`das-process-guides/pre-delivery-checklist.md`**，**0～15** 项逐项自检；在 **`logs/`** 写入含清单文末 **「交付前检查结果」** 汇总块的记录。**禁止**未对照清单全文仅以 content-check 代替。

### 禁止事项
- 不得只改业务代码而不更新需求文档。
- 不得只改正文不改 README/索引/映射。
- 不得在需求正文中写实现细节（含组件标签/属性/事件、源码路径、路由名称/参数、组件或 composable 名）。
- 发现上述红线时，须先改写为产品与交互语义再继续产出。

### 完成判定
- 已先向用户输出“生成步骤”，且已在 `logs/` 落盘对应 **单次** 日志文件（未落盘不得进入正文落盘）。
- 正文、版本、清单、映射全部一致。
- 触发条件满足时已完成确认问句。
- 回复中已明确披露本次调用的 Skill。
- 页面结构与列表卡片（如命中）已产出 ASCII 框线图。
- **锚点**：凡命中锚点导航（见 `das-page-layout-split-skills/layout-sections/anchor-section.md` 触发判定），需求正文须含 `#### 锚点明细清单（逐项验收）` 及每个锚点对应的 `##### …` 字段表小节；无锚点须在生成步骤或拆分输出中显式声明「本页无锚点导航」。缺失不得宣称交付完成。
- **内容走查**：须已按 `das-process-guides/requirement-doc-content-check.md` 完成 **T1（及适用时 T2）+ T3**，并在交付说明或 `logs/` 中留下各档通过记录或问题清单（与 **`das-process-guides/pre-delivery-checklist.md`** 第 15 项一致）。
- **交付前漏调清单**：**`das-process-guides/pre-delivery-checklist.md`** 全文 **0～14** 与 **第 15 项（含 T3）**；结论写入 **`logs/`**（可与上条同一文件），须含清单建议的汇总块；缺失不得宣称「已交付完成」。
- 未满足任一完成判定项，不得宣称「已交付完成」。

## 下挂指南索引

- **需求文档模板（含规则第二编）**：[`das-requirement-document/requirement-document-template.md`](das-requirement-document/requirement-document-template.md)（**第一编**骨架与示例 + **第二编**规则与门禁）
- **[`README.md`（L1/L2）](./README.md#das-delivery-guide-index)**
- **章节嵌入**：[`das-requirement-embed-skills/README.md`](das-requirement-embed-skills/README.md)
- **L1**：[`das-process-guides/README.md`](das-process-guides/README.md) · [`field-writing-rules.md`](das-process-guides/field-writing-rules.md)
- **L2**：[`das-page-layout-split-skills/README.md`](das-page-layout-split-skills/README.md) · [`das-page-layout-split`](das-page-layout-split-skills/SKILL.md)（含 **2.13**）

## 调用告知

- 向用户说明依据《需求文档模板》（含第二编规则）及联动 skill；禁止静默调用。

## 与主 Rule

- 需求文档流程细则以**本文件**为准；Rule 仅结论层。冲突时先按本文件执行。

## 输入 / 输出

- **输入**：设计结论、现有需求、目录与映射约定。
- **输出**：需求正文、README/索引/映射、版本状态、定稿问句（若触发）、**`logs/`** 生成步骤与交付前检查留痕路径（可检索「交付前检查结果」）。

## 路径与版本规则

- **落盘路径**：结合当前仓库规则、README、现有目录与用户指定路径，识别**需求根目录**、白皮书/规范/索引位置；**不**套用他仓路径习惯。
- **需求目录结构（强制）**：需求文档须存放在**需求根目录**下的**菜单级子目录**中，遵循**一个菜单一个文件夹**；**不得**将业务需求 `.md` 直接堆放在需求根目录。需求根目录根层可仅保留索引类文件，例如目录 `README.md`、页面与文档映射表等。
- **索引与映射（强制）**：与仓库已有总索引、树索引、页面映射一致；路径列用**本仓相对路径**。
- **文件名（强制）**：需求文档 **`*.md` 须包含版本号**，格式 **`…需求文档-v{主版本}.{次版本}.md`**。**禁止**使用无 `-v*` 后缀的 `…需求文档.md` 作为**新建**或**当前有效**需求文档；`文档信息` 中 **「文档版本」** 须与文件名 `-v*` 一致。
- **需求文档模板**（权威）：**`.cursor/skills/das-requirement-delivery/das-requirement-document/requirement-document-template.md`**（含第一编 + 第二编）。
- **白皮书**：对外表述变更按 **`das-whitepaper`**；路径以本仓为准。

## 生成步骤计划落盘（强制）

产出「生成步骤 / 章节映射 / 布局驱动需求步骤」等计划正文时，须将**同一份全文**写入 **`<仓库根>/logs/`**，**一次调用一个文件**。

### 路径与命名

- **目录**：`<仓库根>/logs/`（若不存在则创建）。
- **文件名**：`YYYYMMDD` + **四位序号** + `.log`（例：`202604240001.log`）。
- **序号规则**：取当天已有 `logs/YYYYMMDD*.log` 中最大序号 **+1**；当日首个从 `0001` 起。
- **编码**：UTF-8 纯文本。

### 文件内容（最少包含）

1. **文首元信息**：日期、任务简述、任务类型（新建/更新/重生成）。
2. **生成步骤正文**：与用户可见「生成步骤」**一致**（阶段 1～4、章节映射、版本、联动 skill）。
3. **可选**：需求路径列表、是否触发定稿问句。

### 门禁关系

- 展示生成步骤的**同一轮或紧随其后**写日志；**禁止**正文落盘后再补计划。
- 交付回复附：**生成步骤已记录 `logs/YYYYMMDDNNNN.log`**。

## 执行总流程（阶段门禁）

```mermaid
flowchart TD
    A[开始: 接收需求文档任务] --> B{阶段1: 识别与拆分完成?}
    B -->|否| C[执行页面拆分与路径校验]
    C --> B
    B -->|是| D[阶段2: 正文编写与章节判定]
    D --> E{是否涉及导入导出?}
    E -->|是| F[调用 das-import-export-fields 确认字段]
    E -->|否| G[进入阶段3]
    F --> G[阶段3: 联动与版本写入]
    G --> H[按状态规则写入版本]
    H --> I[阶段4: README/索引/映射同步]
    I --> J[执行 pre-delivery-checklist]
    J --> K{通过交付门禁?}
    K -->|否| D
    K -->|是| L[输出交付说明与确认问句]
    L --> M[结束]
```

### 阶段 1：识别与拆分（未完成不得写正文）
- 识别任务类型：新建 / 更新 / 重新生成。
- 锁定目标路径并校验目录结构（见 `das-process-guides/requirement-docs-directory-layout.md`）。
- 先执行 **`das-page-layout-split`**（`das-page-layout-split-skills/SKILL.md`）；未完成不得进入正文。**2.7 锚点清单**、**2.13 独立页面判定**（`independent-pages/detail-page-flow.md`、`das-detail-page-check.md`）与其余 2.x **同等门禁**；结论须在拆分阶段产出。
- 页面拆分后先向用户输出“生成步骤”（章节映射步骤清单），并**同时**按上文「生成步骤计划落盘」写入 `logs/YYYYMMDDNNNN.log`；**未输出或未写日志**不得进入正文落盘。

### 阶段 2：正文编写与章节判定
- 按 **`requirement-document-template.md`**（第一编 + 第二编）生成正文。
- **内容走查（T1 · 每次生成必检）**：本轮**每一篇**在阶段 2 已落盘的需求 `.md`，须在进入阶段 3 **之前**，按 `das-process-guides/requirement-doc-content-check.md` 各执行至少一遍冲突与遗漏走查；未通过则先修订正文再走阶段 3。
- 按需判定并生成章节：页面结构、**枚举**（模板固定 `### 枚举`，见 `das-enum-management`）、目录树、列表卡片、列表、查询、工具栏、弹层（见 `das-page-layout-split-skills/layout-sections/*.md`）；独立页面判定见 `das-page-layout-split-skills/independent-pages/` 下 `detail-page-flow.md` / `das-detail-page-check.md`；**字段表**列与填写口径见 `das-process-guides/field-writing-rules.md`。
- **锚点（强制）**：命中 `das-page-layout-split-skills/layout-sections/anchor-section.md` 任一条件时，须 **`#### 锚点明细清单（逐项验收）`** + 各 **`##### <编码> · <名称>`** 字段表；无锚点须声明「本页无锚点导航」。**禁止**仅在页面结构写「可点击锚点」而不出明细与小节。
- 线图门禁：`### 页面结构` 必须使用 ASCII 框线图；命中卡片式列表时 `### 列表卡片` 也必须包含 ASCII 框线图。
- **独立页面**：**2.13 步**已判定且结论在拆分/生成步骤中；阶段 2 按结论成文并同步 README/映射；**禁止**正文阶段另起判定。

### 阶段 3：联动与版本写入
- 联动 skill：角色权限（`das-user-role-permission`）、数据来源（`das-data-source`）、导入导出（`das-import-export-fields`）、字段验证与正则结构（`das-field-validation-rules`，与模板 `### 数据验证规则` 一致）。
- 写入前先判定文档状态：已确认则新建更高版本；未确认可原位更新（详见 `das-process-guides/version-and-confirmation.md`）。
- **内容走查（T2）**：若本阶段改动了任一需求 `.md` 正文，须对该文件再执行一遍 `das-process-guides/requirement-doc-content-check.md`；未改需求正文可声明跳过 T2 并说明原因。

### 阶段 4：清单同步与交付收口
- 同步 README、总索引与映射：`das-process-guides/readme-sync.md`。
- **交付前漏调清单（强制）**
  1. 打开 **`das-process-guides/pre-delivery-checklist.md`**，**0～15** 逐项对照本轮落盘 `.md` 与索引；禁止凭记忆宣称已检。
  2. **`logs/`** 留痕：含 **「交付前检查结果」** 汇总块；可与 T1/T2、T3 同轮互引。
  3. 回复须含：**已执行 `pre-delivery-checklist.md`，留痕：`logs/…`**。
- **`das-process-guides/requirement-doc-content-check.md` T3**：清单第 15 项；不得跳过已要求的 T1/T2。
- 交付时说明路径、版本、状态；命中触发条件时发出固定确认问句。

## 联动 skill 规则

| 场景 | 必须联动的 skill | 要求 |
|------|------------------|------|
| 角色权限章节 | `das-user-role-permission` | 输出数据权限与功能权限；无差异也须写“不适用”及理由 |
| 枚举章节（静态码表） | `das-enum-management`（`das-requirement-embed-skills/das-enum-management/SKILL.md`） | 与模板 `### 枚举` 骨架一致；无静态码表须写「不适用」及理由 |
| 字段数据来源 | `das-data-source` | 字段表中补齐数据来源，或在说明首句标明来源 |
| 导入导出能力 | `das-import-export-fields` | 先确认导入字段、导出字段，再落正文 |
| 数据验证规则章节 | `das-field-validation-rules`（`das-requirement-embed-skills/das-field-validation-rules/SKILL.md`） | 须满足 `####` 子结构（校验范围 → 正则按字段 `#####` + fenced `regex` 代码块 → 非正则 → 跨字段 → 验收清单）；无适用正则时须显式「本页无」及理由 |
| 阶段 4 交付收口 | **须对照执行** `das-process-guides/pre-delivery-checklist.md` | **全文 0～15 项**；留痕见「阶段 4」；**不得**被其它 skill 替代 |
| 需求定稿后需生成前端代码 | `das-code-generation` | 仅在用户明确要求生成代码时衔接 |
| **用户就「本次需求是否确认已完成？」回复确认并完成状态回写后** | **`das-requirement-to-html`**（`das-agent-tooling/das-requirement-to-html/SKILL.md`） | **须**为本轮已确认的需求 `.md` 生成或更新预览 HTML；细则与路径约定以该 Skill 正文为准；回复须披露 HTML 路径 |
| 功能或对外表述变化 | `das-whitepaper` | 需求变更与白皮书变更需保持一致 |
| 编辑/删除/行为或 UI 变更维护 | `das-edit-delete-ops` | 同步 **`product/需求文档/**`**、模块化、枚举与跨文件一致；影响对外表述时叠加 **`das-whitepaper`** 等（见该 Skill 正文） |

## 已有文档更新规则（强制）

细则：`das-process-guides/version-and-confirmation.md`。

- 已确认：变更须**新版本**，不覆盖旧版。
- 未确认：可原位修订。
- 全文重写：仅规则允许范围，不绕过已确认保护。
- 仅文案：不改变需求语义边界。

## 能力下沉与路由（本文件为唯一主控；细则见下表）

| 能力域 | 负责内容 | 调用入口 |
|---|---|---|
| 目录结构与落盘路径 | 一个菜单一个目录、索引树与路径一致性 | `das-process-guides/requirement-docs-directory-layout.md` |
| 页面拆分主流程 | 页面区块拆分、编写前置准备 | `das-page-layout-split-skills/SKILL.md` |
| 页面结构章节 | 页面结构线图、区块联动与打开方式 | `das-page-layout-split-skills/layout-sections/page-structure-section.md` |
| **枚举章节** | 模板固定 `### 枚举`；静态码表用 `#### 枚举：<含义>` + 全量值表；与字段表交叉引用 | **`das-requirement-embed-skills/das-enum-management/SKILL.md`**（格式示例见模板 `### 枚举`） |
| 目录树/列表卡片/列表/查询/工具栏/弹层 | 各章节专用规则与验收颗粒度 | `das-page-layout-split-skills/layout-sections/*.md`（锚点单独见下行；独立页面见 `independent-pages/*.md`） |
| **锚点** | 锚点明细、逐锚点字段表、条数一致 | **`das-page-layout-split-skills/layout-sections/anchor-section.md`**（须单独打开） |
| 字段表规则 | 默认值、唯一值、数据来源字段完整性 | `das-process-guides/field-writing-rules.md` |
| **数据验证规则** | 模板 `### 数据验证规则` 子结构、正则按字段、验收清单 | **`das-requirement-embed-skills/das-field-validation-rules/SKILL.md`** |
| 独立页面 | 是否独立成文；**2.13 步** | `das-page-layout-split-skills/SKILL.md` + `das-page-layout-split-skills/independent-pages/detail-page-flow.md`、`das-detail-page-check.md` |
| 版本与确认 | 已确认/未确认、确认问句触发与状态回写；**用户确认后**须联动 HTML 预览（见上表 `das-requirement-to-html`） | `das-process-guides/version-and-confirmation.md` |
| README/索引/映射同步 | 菜单 README、总索引、映射联动更新 | `das-process-guides/readme-sync.md` |
| 交付前门禁 | 漏调检查、重复校验、交付阻断项 | `das-process-guides/pre-delivery-checklist.md` |
| **正文一致性走查** | 冲突、遗漏、锚点、字段表互斥等 | **`das-process-guides/requirement-doc-content-check.md`**（T1/T2/T3；与清单第 15 项联动） |
| **编辑/删除/行为变更维护** | 需求与代码一致、模块化、枚举一致、白皮书与规格同步口径 | **`das-edit-delete-ops/SKILL.md`**（与主 Rule **步骤 3** 叠加；仍须走本文件阶段 2～4 与 `product/需求文档/**` 同步） |

## 强制结论（摘要）

1. **`das-page-layout-split`** 全部强制子步（含 **2.13**）未完成，不得写正文。  
2. 导入导出字段未确认，不得进入落盘。  
3. 未先输出“生成步骤”，不得进入正文落盘。  
4. README/索引/映射未同步，不得宣称交付完成。  
5. 未通过交付前检查（含 **`requirement-doc-content-check.md`** 与 `pre-delivery-checklist.md` 联动项）不得宣称交付完成。  
6. 页面结构（及命中场景下的列表卡片）未提供 ASCII 框线图，不得宣称交付完成。  
7. 需求定稿场景必须发出固定确认问句。  
8. 回复中必须披露本次调用的 Skill 清单。  
9. **生成步骤计划**须已写入 `logs/YYYYMMDDNNNN.log`（与「生成步骤计划落盘」一致）；缺失不得宣称交付完成。  
10. **锚点**：命中 `das-page-layout-split-skills/layout-sections/anchor-section.md` 时缺明细/`#####` 或与条数不一致不得宣称完成；无锚点须事先声明。  
11. **`pre-delivery-checklist.md`**：未全文自检且 **`logs/`** 无「交付前检查结果」汇总块，不得宣称完成。  

## 交付与确认

- 说明**路径、文件名、版本、状态**；触发条件时问：**「本次需求是否确认已完成？」**（仅针对需求定稿，不用于改 Rule/Skill）。
- 定稿口径：`das-process-guides/version-and-confirmation.md`。
- 用户确认 → 状态**已确认**、填确认日期、更新 README；**随后按 [`das-requirement-to-html`](../das-agent-tooling/das-requirement-to-html/SKILL.md)** 为本次已确认的需求 Markdown **生成或更新**同目录 `.html` 预览，并在回复中写明 HTML 路径；若要代码再衔接 **`das-code-generation`**。
- 未确认 → 保持**未确认**，按版本规则继续（**不**强制生成 HTML；用户显式要求预览时仍可按 `das-requirement-to-html` 单独执行）。

## 代码与回复披露

- 未完成需求文档前不代写业务代码；定稿后用户明确要求再 **`das-code-generation`**。
- 回复须含：**本次调用 `das-requirement-delivery`**；**`das-process-guides/pre-delivery-checklist.md`** 是否全文执行及 **`logs/`** 路径。
- 另调用的 skill 须列名；无则写「本次未调用其它 Skill」。**`pre-delivery-checklist` 为阶段 4 内置步骤**，不记入「未调用」豁免。
