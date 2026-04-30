---
name: das-requirement-docs
description: 将产品设计整理为需求文档，按模板生成或更新需求文档，并告知路径与定稿确认；阶段 4 须显式执行 pre-delivery-checklist.md 全文并在 logs/ 留痕。交付物为需求文档（Markdown），本 skill 不编写业务代码。需求定稿后若需前端实现，衔接 das-code-generation。
---

# 需求文档与交付（第二步、第三步）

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
- **`pre-delivery-checklist.md` 执行留痕**：须已打开 **`das-process-guides/pre-delivery-checklist.md`** 并按其 **0～15** 项逐项自检，在 **`logs/`** 写入**可追溯记录**（当日新序号 `.log` 文件或与前序计划日志明确区分的追加段），该记录须含清单文末**「交付结论格式」**中的 **「交付前检查结果」** 汇总块；**禁止**仅以「已做 content-check」口头替代而**未对照清单全文**。（汇总块落在 **`logs/`**，不要求写入业务需求 `.md` 正文。）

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
- **锚点**：凡命中锚点导航（见 `das-page-layout-split-skills/anchor-section.md` 触发判定），需求正文须含 `#### 锚点明细清单（逐项验收）` 及每个锚点对应的 `##### …` 字段表小节；无锚点须在生成步骤或拆分输出中显式声明「本页无锚点导航」。缺失不得宣称交付完成。
- **内容走查**：须已按 `das-process-guides/requirement-doc-content-check.md` 完成 **T1（及适用时 T2）+ T3**，并在交付说明或 `logs/` 中留下各档通过记录或问题清单（与 `pre-delivery-checklist.md` 第 15 项一致）。
- **交付前漏调清单**：须已对照 **`das-process-guides/pre-delivery-checklist.md`** 全文执行 **0～14** 与 **第 15 项（含 T3）**，结论写入 **`logs/`**（或等价交付说明），与上条可合并于**同一留痕文件**但须**显式出现**清单建议的汇总块；缺失不得宣称“已交付完成”。
- 未满足任一完成判定项，不得宣称“已交付完成”。

## 定位

- **本 skill 的交付终点是需求文档（Markdown）**，以及与之配套的 README 清单、映射同步、定稿确认流程。
- **本 skill 不直接编写业务代码**；若需求定稿后需实现前端代码，衔接 **`das-code-generation`**。

## 适用场景

- 新建需求文档。
- 更新现有需求文档。
- 重新生成需求文档（全文重写）。
- 页面逻辑、交互、结构、入口变化后同步需求文档。

## 调用本 skill 时的告知

- 调用时应先向用户简要说明：例如「正在按《需求文档模板》与《需求文档编写要求》处理」。
- 回复中不得静默调用；需让用户知道当前依据了哪些规范与哪些联动 skill。

## 与主 Rule 的边界约定（单一真源）

- 主 Rule 只保留需求流程的强制结论；本 skill 作为需求文档流程与判定细则的单一真源。
- 下列细则统一由本 skill 承载并执行：需求确认询问触发/不触发判定、目录与版本规则、README/映射同步、正文写法门禁、交付前检查。
- 当 Rule 与需求文档细节出现重复描述时，以本 skill 的最新条款为准，并同步回写 Rule 的“结论层”表述。
- 若 Rule 与本 skill 出现冲突：先按本 skill 执行当前任务，并在同轮任务中补充 Rule 结论层对齐（若本轮允许修改 Rule）。

## 输入与输出

- **输入**：产品设计结论、页面实现或定稿设计稿、现有需求文档、仓库目录约定、相关 README 与映射文件。
- **输出**：需求文档正文、README/索引/映射同步结果、文档状态更新结果、是否需要定稿确认的发问、**`logs/` 下生成步骤计划日志文件路径**、**`logs/` 下 `pre-delivery-checklist.md` 执行留痕路径**（可与 content-check T3 同文件，须可检索「交付前检查结果」）。

## 路径与版本规则

- **先识别仓库约定，再确定落盘路径**：本 skill 只约束目录结构原则，**不预设固定目录名**。执行前须结合当前仓库中的规则、README、现有文档目录与用户指定路径，识别该仓库实际使用的**需求根目录**、**白皮书目录**、**规范目录**、**索引文件**；不得把其它仓库的 `Docs/需求文档/`、`product/` 等路径习惯直接套用到当前仓库。
- **需求目录结构（强制）**：需求文档须存放在**需求根目录**下的**菜单级子目录**中，遵循**一个菜单一个文件夹**；**不得**将业务需求 `.md` 直接堆放在需求根目录。需求根目录根层可仅保留索引类文件，例如目录 `README.md`、页面与文档映射表等。
- **索引与映射（强制）**：若仓库已维护需求总索引、目录树索引、页面与需求文档映射表，则需求文档路径须与这些索引文件保持一致；映射中的路径列须使用**该仓库实际采用的相对路径**（如 `<需求根目录>/<菜单目录>/...`），不得混入其它项目的路径前缀。
- **文件名（强制）**：需求文档 **`*.md` 须包含版本号**，格式 **`…需求文档-v{主版本}.{次版本}.md`**。**禁止**使用无 `-v*` 后缀的 `…需求文档.md` 作为**新建**或**当前有效**需求文档；`文档信息` 中 **「文档版本」** 须与文件名 `-v*` 一致。
- **模板与编写要求**（权威）：**`.cursor/skills/das-requirements-design/requirement-document-writing-spec/requirement-document-template.md`** 与同目录 **`requirement-document-writing-guidelines.md`**。
- **白皮书**：功能或对外表述变更需同步白皮书时，按 **`das-whitepaper`** skill 执行；落盘路径**以当前仓库实际目录为准**。

## 生成步骤计划落盘（强制）

每次执行本 skill、且产出「生成步骤 / 章节映射步骤清单 / 布局驱动需求步骤」等**阶段计划正文**时，须将**同一份计划全文**写入仓库根下 **`logs/`** 目录，**一次调用一个文件**，不得省略。

### 路径与命名

- **目录**：`<仓库根>/logs/`（若不存在则创建）。
- **文件名**：`YYYYMMDD` + **四位序号** + `.log`，示例：`202604240001.log`（2026 年 04 月 24 日第 1 个计划文件）。
- **序号规则**：取当天已有 `logs/YYYYMMDD*.log` 中最大序号 **+1**；当日首个从 `0001` 起。
- **编码**：UTF-8 纯文本；可用 `\n` 分段，不要求特定日志框架格式。

### 文件内容（最少包含）

1. **首行或文首元信息**（推荐）：执行日期、任务简述（如菜单/文档名）、需求任务类型（新建/更新/重生成）。
2. **生成步骤计划正文**：与向用户输出的「生成步骤」**一致**（阶段 1～4、章节映射、版本策略、联动 skill 判定等），便于审计与复盘。
3. **可选**：本轮计划写入的需求路径列表、是否触发定稿确认问句。

### 门禁关系

- **须在向用户展示生成步骤的同一轮或紧随其后**写入日志文件，**不得**在需求正文已全部落盘后再补写（避免计划与执行不一致）。
- 交付回复中建议附带一行：**生成步骤计划已记录：`logs/YYYYMMDDNNNN.log`**。

## 执行总流程（阶段门禁）

优先按下图执行主流程，阶段内细则以各子能力文档为准。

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
- 先执行页面拆分（见 `das-process-guides/page-layout-split.md`）；未完成不得进入正文；其中**第 2.7 步「锚点清单草稿」**与目录树、卡片等子步同等门禁——凡存在锚点导航，拆分输出须含锚点清单草稿，不得留到正文阶段再补判。
- 页面拆分后先向用户输出“生成步骤”（章节映射步骤清单），并**同时**按上文「生成步骤计划落盘」写入 `logs/YYYYMMDDNNNN.log`；**未输出或未写日志**不得进入正文落盘。

### 阶段 2：正文编写与章节判定
- 按模板与编写要求生成正文：`requirement-document-template.md`、`requirement-document-writing-guidelines.md`。
- **内容走查（T1 · 每次生成必检）**：本轮**每一篇**在阶段 2 已落盘的需求 `.md`，须在进入阶段 3 **之前**，按 `das-process-guides/requirement-doc-content-check.md` 各执行至少一遍冲突与遗漏走查；未通过则先修订正文再走阶段 3。
- 按需判定并生成章节：页面结构、目录树、列表卡片、列表、查询、工具栏、弹层（见 `das-page-layout-split-skills/*.md`）。
- **锚点（强制单列，不得并入「按需」而跳过）**：凡页面拆分或产品/实现语义命中 `das-page-layout-split-skills/anchor-section.md` 中任一触发条件，**必须**执行该文件并落盘 **`#### 锚点明细清单（逐项验收）`** 及 **`##### <锚点编码> · <锚点名称>`** 逐锚点字段表；无锚点则须在正文或生成步骤中显式写「本页无锚点导航」及理由。**禁止**仅在「页面结构」中描述「可点击锚点」而不产出锚点明细与逐锚点小节。
- 线图门禁：`### 页面结构` 必须使用 ASCII 框线图；命中卡片式列表时 `### 列表卡片` 也必须包含 ASCII 框线图。
- 判定独立页面集合：调用 `das-detail-page-check`，存在独立页面时分别成文并同步清单。

### 阶段 3：联动与版本写入
- 联动 skill：角色权限（`das-user-role-permission`）、数据来源（`das-data-source`）、导入导出（`das-import-export-fields`）。
- 写入前先判定文档状态：已确认则新建更高版本；未确认可原位更新（详见 `das-process-guides/version-and-confirmation.md`）。
- **内容走查（T2）**：若本阶段改动了任一需求 `.md` 正文，须对该文件再执行一遍 `das-process-guides/requirement-doc-content-check.md`；未改需求正文可声明跳过 T2 并说明原因。

### 阶段 4：清单同步与交付收口
- 同步 README、总索引与映射（详见 `das-process-guides/readme-sync.md`）。
- **交付前漏调清单（强制 · 须显式执行，不得省略）**
  1. **打开** `das-process-guides/pre-delivery-checklist.md`，自 **0** 至 **15** 逐项对照本轮已落盘的需求 `.md` 与索引产物，在纸上或编辑器中完成勾选式自检（禁止仅凭记忆宣称「已检查」）。
  2. **留痕**：在 **`logs/`** 写入**当日新序号**的 `.log` 文件（或与阶段 2 计划日志同日续号，但须单独成段、标题含 `pre-delivery-checklist`），正文至少包含：清单文末建议的 **「交付前检查结果」** 汇总块（各条通过/不通过）+ 不通过项处理说明（可无）；并与 **T1/T2** 结论、**`requirement-doc-content-check.md` 的 T3 终检**（清单第 **15** 项）在同一轮交付中可互相引用。
  3. **用户回复**：须单列一行披露：**已执行 `pre-delivery-checklist.md`，留痕：`logs/YYYYMMDDNNNN.log`**（路径以实际为准）。
- 须执行 **`das-process-guides/requirement-doc-content-check.md`** 的 **T3 终检**（见该文件「何时执行」与清单第 15 项）；**不得**跳过已在阶段 2/3 要求完成的 T1/T2。
- 交付时说明路径、版本、状态；命中触发条件时发出固定确认问句。

## 联动 skill 规则

| 场景 | 必须联动的 skill | 要求 |
|------|------------------|------|
| 角色权限章节 | `das-user-role-permission` | 输出数据权限与功能权限；无差异也须写“不适用”及理由 |
| 字段数据来源 | `das-data-source` | 字段表中补齐数据来源，或在说明首句标明来源 |
| 导入导出能力 | `das-import-export-fields` | 先确认导入字段、导出字段，再落正文 |
| 阶段 4 交付收口 | **须对照执行** `das-process-guides/pre-delivery-checklist.md` | **全文 0～15 项**；留痕见「阶段 4」；**不得**被其它 skill 替代 |
| 需求定稿后需生成前端代码 | `das-code-generation` | 仅在用户明确要求生成代码时衔接 |
| 功能或对外表述变化 | `das-whitepaper` | 需求变更与白皮书变更需保持一致 |

## 已有文档更新规则（强制）

- 状态判定、版本升级、确认日期回写、全文重写边界统一以 `das-process-guides/version-and-confirmation.md` 为准。
- 主 Skill 仅保留结论：
  - 已确认版本：新增需求变更必须新建更高版本，不覆盖旧版。
  - 未确认版本：允许在当前版本修订。
  - 全文重写：仅在规则允许范围内执行，不得绕过已确认版本保护。
  - 仅文案修订：不得改变需求语义边界。

## 主 Skill 管理边界（唯一主控）

- 本文件是**对外唯一主 Skill**：负责任务识别、流程编排、能力路由、交付收口。
- 细则统一下沉到能力 Skill/子能力文档，本文件不再维护重复细节正文。
- 当细则与本文件摘要不一致时，以对应能力文档为准，本文件只同步更新“入口与结论”。

## 能力下沉与路由（按职责调用）

| 能力域 | 负责内容 | 调用入口 |
|---|---|---|
| 目录结构与落盘路径 | 一个菜单一个目录、索引树与路径一致性 | `das-process-guides/requirement-docs-directory-layout.md` |
| 页面拆分主流程 | 页面区块拆分、编写前置准备 | `das-process-guides/page-layout-split.md` |
| 页面结构章节 | 页面结构线图、区块联动与打开方式 | `das-page-layout-split-skills/page-structure-section.md` |
| 目录树/列表卡片/列表/查询/工具栏/弹层 | 各章节专用规则与验收颗粒度 | `das-page-layout-split-skills/*.md`（锚点单独见下行） |
| **锚点导航与专题字段** | 锚点明细清单、逐锚点字段表、与清单条数一致性 | **`das-page-layout-split-skills/anchor-section.md`**（须显式打开，不得仅依赖通配 `*.md` 顺带浏览） |
| 字段表规则 | 默认值、唯一值、数据来源字段完整性 | `das-page-layout-split-skills/field-writing-rules.md` |
| 独立页面判定 | 详情/新增/编辑是否独立成文 | `das-page-layout-split-skills/detail-page-flow.md` |
| 版本与确认 | 已确认/未确认、确认问句触发与状态回写 | `das-process-guides/version-and-confirmation.md` |
| README/索引/映射同步 | 菜单 README、总索引、映射联动更新 | `das-process-guides/readme-sync.md` |
| 交付前门禁 | 漏调检查、重复校验、交付阻断项 | `das-process-guides/pre-delivery-checklist.md` |
| **需求正文内容一致性** | 冲突、遗漏、跨文档口径、锚点引用、**字段表间互斥**等走查 | **`das-process-guides/requirement-doc-content-check.md`**（**T1/T2/T3** 见该文；阶段 2/3/4 与 `pre-delivery-checklist` 第 15 项联动） |

## 主 Skill 仅保留的强制结论

1. 页面拆分未完成，不得进入正文编写。  
2. 导入导出字段未确认，不得进入落盘。  
3. 未先输出“生成步骤”，不得进入正文落盘。  
4. README/索引/映射未同步，不得宣称交付完成。  
5. 未通过交付前检查（含 **`requirement-doc-content-check.md`** 与 `pre-delivery-checklist.md` 联动项）不得宣称交付完成。  
6. 页面结构（及命中场景下的列表卡片）未提供 ASCII 框线图，不得宣称交付完成。  
7. 需求定稿场景必须发出固定确认问句。  
8. 回复中必须披露本次调用的 Skill 清单。  
9. **生成步骤计划**须已写入 `logs/YYYYMMDDNNNN.log`（与「生成步骤计划落盘」一致）；缺失不得宣称交付完成。  
10. **锚点**：命中 `anchor-section.md` 触发条件时，锚点明细清单与逐锚点 `#####` 字段表缺失或与清单条数不一致，不得宣称交付完成；无锚点须有事前声明。  
11. **交付前漏调清单**：未按 **`pre-delivery-checklist.md`** 全文自检并在 **`logs/`**（或等价交付说明）留下含「交付前检查结果」汇总块的记录，不得宣称交付完成。  

## 交付与确认

- 交付时须明确告知：需求文档已完成，并说明**文件名、存放目录、版本、状态**。
- 若本轮尚未执行确认发问，且满足触发条件，须补充固定话术：**「本次需求是否确认已完成？」**。
- 该问题仅用于询问**需求文档是否定稿**；**不用于** `.cursor/rules/`、`.cursor/skills/**` 等规则与 skill 的修改。
- 触发/不触发场景统一以本 skill 的门禁与 `das-process-guides/version-and-confirmation.md` 为准，避免重复口径。
- 若用户明确确认：
  - 将当前版本需求文档的 **状态** 改为 **已确认**，并填写 **确认日期**；
  - 同步更新相关 README 的状态、版本、摘要与确认说明；
  - 若用户同时要求生成代码，再衔接 **`das-code-generation`**。
- 若用户未确认或要求继续修改：保持或继续 **未确认** 状态，并按当前版本或新版本规则继续处理。

## 能力索引（下沉细则）

- 需求文档目录与树形索引：`das-process-guides/requirement-docs-directory-layout.md`
- 页面拆分与布局驱动：`das-process-guides/page-layout-split.md`
- 页面结构章节生成：`das-page-layout-split-skills/page-structure-section.md`
- 目录树章节生成：`das-page-layout-split-skills/tree-structure-section.md`
- 列表卡片章节生成：`das-page-layout-split-skills/list-card-section.md`
- 列表展示章节生成：`das-page-layout-split-skills/list-section.md`
- 查询功能章节生成：`das-page-layout-split-skills/query-section.md`
- 工具栏章节生成：`das-page-layout-split-skills/toolbar-section.md`
- 锚点章节生成：`das-page-layout-split-skills/anchor-section.md`
- 弹层章节生成：`das-page-layout-split-skills/dialog-section.md`
- 版本与确认规则：`das-process-guides/version-and-confirmation.md`
- README 与映射同步：`das-process-guides/readme-sync.md`
- 独立页面存在性判断与联动：`das-page-layout-split-skills/detail-page-flow.md`
- 字段表填写规则：`das-page-layout-split-skills/field-writing-rules.md`
- 交付前漏调检查：`das-process-guides/pre-delivery-checklist.md`
- 需求文档内容检查（冲突与遗漏）：`das-process-guides/requirement-doc-content-check.md`

## 流程引导

- 若用户**直接要求写代码**而尚未完成产品设计与需求文档：先引导完成需求文档，以产出定稿需求文档为目标；不在未完成需求文档前代为编写业务代码。
- 若用户已完成需求文档且明确要求编码：衔接 **`das-code-generation`** 按项目规范生成前端代码；**`das-requirement-docs`** 本身不写业务代码。

## 输出与总结

- 当次回复中须至少写明：**本次调用了 das-requirement-docs**。
- **须写明**：是否已对照执行 **`das-process-guides/pre-delivery-checklist.md`** 全文，以及 **`logs/`** 留痕文件路径（可与 `requirement-doc-content-check` T3 同文件）。
- 若还调用了 **`das-detail-page-check`**、**`das-user-role-permission`**、**`das-data-source`**、**`das-import-export-fields`**、**`das-whitepaper`** 等，也要逐一写明。
- 若确实未调用其它 skill，也需明确写明“本次未调用其它 Skill”（**`pre-delivery-checklist.md` 为本文阶段 4 内置强制步骤，不属「其它 Skill」省略项**；未执行不得宣称交付完成）。
