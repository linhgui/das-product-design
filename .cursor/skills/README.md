# Product skills（产品 Skills）

本目录存放**本产品 / 本项目**相关 Cursor Agent Skills：每个 skill 为独立子目录，入口文件为 **`SKILL.md`**（含 YAML frontmatter 的 `name` / `description`）。

在 Cursor 中可将具体 skill 加入对话上下文，路径示例：

`.cursor/skills/das-requirements-design/das-product-design/SKILL.md`  
`.cursor/skills/das-requirement-docs/SKILL.md`  
`.cursor/skills/das-acceptance-materials/das-whitepaper/SKILL.md`

---

## 全量 Skill 路径索引（`SKILL.md`）

以下为仓库内已存在的 **Skill 入口文件**（不含 `das-requirement-docs/guides/` 下的门禁指南，指南由需求文档主流程引用）。

| Skill（`name` 与目录一致） | 相对路径 |
|---------------------------|----------|
| das-requirement-docs | [`das-requirement-docs/SKILL.md`](das-requirement-docs/SKILL.md) |
| das-product-design | [`das-requirements-design/das-product-design/SKILL.md`](das-requirements-design/das-product-design/SKILL.md) |
| das-enum-management | [`das-requirements-design/das-enum-management/SKILL.md`](das-requirements-design/das-enum-management/SKILL.md) |
| das-user-role-permission | [`das-requirements-design/das-user-role-permission/SKILL.md`](das-requirements-design/das-user-role-permission/SKILL.md) |
| das-data-source | [`das-requirements-design/das-data-source/SKILL.md`](das-requirements-design/das-data-source/SKILL.md) |
| das-import-export-fields | [`das-requirements-design/das-import-export-fields/SKILL.md`](das-requirements-design/das-import-export-fields/SKILL.md) |
| das-edit-delete-ops | [`das-requirements-design/das-edit-delete-ops/SKILL.md`](das-requirements-design/das-edit-delete-ops/SKILL.md) |
| das-rule-loading | [`das-requirements-design/das-rule-loading/SKILL.md`](das-requirements-design/das-rule-loading/SKILL.md) |
| das-self-improving-agent | [`das-requirements-design/das-self-improving-agent/SKILL.md`](das-requirements-design/das-self-improving-agent/SKILL.md) |
| das-code-generation | [`das-code-generation/das-code-generation/SKILL.md`](das-code-generation/das-code-generation/SKILL.md) |
| das-ui-design-standard | [`das-code-generation/das-ui-design-standard/SKILL.md`](das-code-generation/das-ui-design-standard/SKILL.md) |
| das-module-design-spec | [`das-code-generation/das-module-design-spec/SKILL.md`](das-code-generation/das-module-design-spec/SKILL.md) |
| das-example-data-time | [`das-code-generation/das-example-data-time/SKILL.md`](das-code-generation/das-example-data-time/SKILL.md) |
| das-example-data-person-name | [`das-code-generation/das-example-data-person-name/SKILL.md`](das-code-generation/das-example-data-person-name/SKILL.md) |
| das-example-data-generation | [`das-code-generation/das-example-data-generation/SKILL.md`](das-code-generation/das-example-data-generation/SKILL.md) |
| das-outline-design | [`das-acceptance-materials/das-outline-design/SKILL.md`](das-acceptance-materials/das-outline-design/SKILL.md) |
| das-detailed-design | [`das-acceptance-materials/das-detailed-design/SKILL.md`](das-acceptance-materials/das-detailed-design/SKILL.md) |
| das-spec-table | [`das-acceptance-materials/das-spec-table/SKILL.md`](das-acceptance-materials/das-spec-table/SKILL.md) |
| das-whitepaper | [`das-acceptance-materials/das-whitepaper/SKILL.md`](das-acceptance-materials/das-whitepaper/SKILL.md) |

**命名约定**：子目录与 `SKILL.md` frontmatter 的 `name` 使用 **kebab-case**，前缀 **`das-`**；新增 skill 时须同步更新本表与 `.cursor/rules/jg-product-rules.mdc` 中的 Skill 列表。

---

## 目录分组

| 目录 | 含义 |
|------|------|
| [`das-requirement-docs/`](das-requirement-docs/SKILL.md) | 需求文档主流程与交付（模板与编写规范见 `das-requirements-design/requirement-document-writing-spec/`） |
| [`das-requirements-design/`](das-requirements-design/README.md) | 需求与设计阶段规范、规则加载与自改进等（不含 `das-requirement-docs` 目录） |
| [`das-code-generation/`](das-code-generation/README.md) | **代码生成**（英文目录名 `das-code-generation`）：前端/模块生成类 Skill 存放位置 |
| [`das-acceptance-materials/`](das-acceptance-materials/README.md) | 概要/详细设计说明书、功能规格表、白皮书等；另含 `验收材料编写规范/`（如白皮书编写规范） |

---

## Skill 调用架构

下图表示**常见推荐顺序**与**触发关系**：实线为主链路；虚线为可选跳过、规则约束或「变更后同步」。**概要设计 / 详细设计** skill 与白皮书类相同，须在适用场景下**询问用户确认**后再执行（见各 `SKILL.md`）。

**规范类 skill**（如 `das-enum-management`、`das-user-role-permission`、`das-data-source`、`das-import-export-fields`）通常作为 `das-requirement-docs` 的嵌入约束执行；`das-detail-page-check` 规则正文在 `das-requirement-docs/das-page-layout-split-skills/das-detail-page-check.md`（**独立页面**含详情/新增/编辑等；skill 名历史保留），由主流程内执行。页面拆分能力以 `das-requirement-docs/das-process-guides/page-layout-split.md` 指南形式提供，且在 `das-requirement-docs` 内为**先执行门禁步骤**。页面拆分后必须先产出“可直接落盘的页面结构章节草稿（含线图）”，并按 `das-page-layout-split-skills/list-card-section.md` 判定卡片式列表，命中时新增 `### 列表卡片` 章节（含卡片框线图）。

```mermaid
flowchart TB
  RL["das-rule-loading\n规则加载"]
  PD["das-product-design\n产品设计"]
  RD["das-requirement-docs\n需求文档 · 交付终点"]
  PS["page-layout-split\n页面拆分（先执行）"]
  PG["页面结构章节草稿\n可直接落盘（含线图）"]
  TS["tree-structure-section\n目录树章节门禁"]
  CS["list-card-section\n列表卡片章节门禁"]
  RP["das-user-role-permission\n角色权限章节"]
  DS["das-data-source\n字段数据来源"]
  IE["das-import-export-fields\n导入导出字段确认"]
  DP["das-detail-page-check\n独立页面判断"]
  EN["das-enum-management\n枚举值管理"]
  OD["das-outline-design\n概要设计 · 询问后执行"]
  DD["das-detailed-design\n详细设计 · 询问后执行"]
  ST["das-spec-table\n功能规格表"]
  WP["das-whitepaper\n产品白皮书"]
  ED["das-edit-delete-ops\n编辑 / 删除维护"]
  SI["das-self-improving-agent\n独立触发 · 不改 Docs"]

  RL --> PD
  PD --> RD
  RD --> PS
  PS --> PG
  PG --> TS
  TS --> CS
  CS --> DP
  CS --> RP
  CS --> DS
  CS --> IE
  RD --> OD
  OD --> DD

  CG["das-code-generation\n代码生成 · 询问后执行"]
  UI["das-ui-design-standard\n界面标准 · 页面改强制"]
  MS["das-module-design-spec\n模块规范 · 页面改强制"]

  RD -.用户确认.-> CG
  CG -.合规引用.-> UI
  CG -.合规引用.-> MS
  RD -.页面修改强制.-> UI
  RD -.页面修改强制.-> MS

  RD --> ST
  RD --> WP
  DD --> ST
  DD --> WP

  ED --> RD
  ED --> WP
  PD -.约束引用.-> EN
  RD -.约束引用.-> EN
  SI -.独立触发.-> RL
```

（**主链路交付物为需求文档**（及经询问的概要/详细设计与验收材料同步）；`das-self-improving-agent` 为独立触发，不参与业务交付主链路。）

**图例补充**

- **das-enum-management**：在设计与需求描述**静态下拉/枚举**时叠加，选项须来自枚举值管理，禁止写死选项列表。
- **das-user-role-permission**：编写需求文档时由 **`das-requirement-docs`** **调用**，产出正文中的 **「角色权限」** 专节（数据权限：单位/区域/行业/全局；功能权限：增删改查）。
- **das-data-source**：与需求文档字段表配套，维护 **业务用语 ↔ 数据来源（如单位管理）** 对照表；主数据/下拉类字段须标明取值来源。
- **das-import-export-fields**：需求含导入/导出时由 **`das-requirement-docs`** **调用**；先询问并确认导入字段、导出字段，再写入「导入导出」章节字段表。
- **page-layout-split（guide）**：由 **`das-requirement-docs`** 在主流程内**先执行**；未完成页面拆分不得进入正文生成；需输出可直接落盘的“页面结构章节草稿（含线图）”。
- **tree-structure-section（guide）**：页面拆分后执行目录树判定；命中目录树场景时，需求正文必须新增独立 `### 目录树` 章节。
- **list-card-section（guide）**：页面拆分后执行卡片列表判定；命中卡片式列表场景时，需求正文必须新增独立 `### 列表卡片` 章节并提供卡片框线图。
- **das-detail-page-check**：判断是否存在**须单独交付的独立页面**（详情/新增/编辑等）；每存在一类则**必须调用** `das-requirement-docs` 编写/更新**对应**需求文档，并同步相关清单索引。
- **das-self-improving-agent**：由用户显式触发；产出为对 `.cursor/rules/*.mdc` 与 `.cursor/skills/*/SKILL.md` 等的修订（**不修改 `Docs/`**），与主链路无先后依赖。
- **das-code-generation**：在需求文档（及必要时的产品设计）就绪后，经用户确认再生成/调整 `src/` 实现；可与 **`das-example-data-generation`**、**`das-example-data-time`**、**`das-example-data-person-name`**、**`das-enum-management`** 等按需叠加。
- **das-ui-design-standard / das-module-design-spec**：与平台设计规范两份 Markdown 对应；**凡页面修改（非纯文案）须与 `das-requirement-docs` 一并强制调用**，用于生成前对齐与改后合规校验；亦可在用户确认代码生成时作为 **`das-code-generation`** 的配套约束。

---

## 各 Skill 输出产物

下表概括**按该 skill 执行后应出现或更新的主要结果**；路径以各 `SKILL.md` 及仓库内实际约定为准。

| Skill 子目录 | 主要输出产物 |
|--------------|----------------|
| `das-rule-loading` | 面向用户的**规则已加载说明**（固定标题格式）；**无仓库文档文件** |
| `das-product-design` | **产品设计结论**（方案、交互、边界）；**无单独 skill 规定路径**，作为需求文档输入 |
| `das-enum-management` | **符合约定的枚举使用方式**（配置/接口拉取）；**不单独产出一份「枚举 skill 文档」** |
| `das-requirement-docs` | **本仓库默认** `Docs/需求文档/<菜单目录>/` 下 Markdown 需求文档（一个菜单一个文件夹）；须按 **`das-user-role-permission`**、**`das-data-source`** 等编写角色权限与字段数据来源；页面结构章节须含线图并优先复用 page-layout-split 草稿；同步菜单目录 README、总索引 **`Docs/需求文档/README.md`（含树形目录）** 与 `Docs/需求文档/页面需求文档管理.md`；交付说明含路径与定稿确认 |
| `das-user-role-permission` | 需求文档中的 **「角色权限」** 章节（嵌入 `das-requirement-docs` 流程，不单独规定落盘路径） |
| `das-data-source` | 字段 **数据来源** 与 **业务用语 ↔ 主数据模块** 对照表（嵌入需求文档字段说明，对照表在 skill 内维护） |
| `das-import-export-fields` | 需求文档 **「导入导出」** 章节中的导入字段表与导出字段表（先询问字段清单再落盘） |
| `das-code-generation` | `src/` 下前端页面/模块代码（Vue、样式与逻辑分文件、数据分离）；与 `das-requirement-docs` 产出及平台抽屉/枚举等规则对齐 |
| `das-ui-design-standard` | 按 `.cursor/skills/das-code-generation/system-ui-design-spec/ui-design-standards.md` 做界面层合规校验；**页面修改时强制** |
| `das-module-design-spec` | 按 `.cursor/skills/das-code-generation/system-ui-design-spec/functional-module-design-spec.md` 做模块行为层合规校验；**页面修改时强制** |
| `das-example-data-time` | 示例/模拟数据中的时间字段：先取当前时间，再用 `src/utils/exampleDataTimeUtils.js` 等约定生成 |
| `das-example-data-person-name` | 示例/模拟数据中的人名：须真实感中文姓名，禁用「张三、李四」等占位符 |
| `das-example-data-generation` | 示例数据总生成规范：统一约束结构、数量、时间、人名、枚举来源与质量检查 |
| `das-requirement-docs/das-page-layout-split-skills/das-detail-page-check.md` | **独立页面**存在性判定（含详情/新增/编辑等）；须交付时强制调用 `das-requirement-docs` 落盘**对应**需求文档 |
| `das-requirement-docs/guides/page-layout-split.md` | 页面拆分与布局驱动步骤指南（由 `das-requirement-docs` 主流程内引用） |
| `das-requirement-docs/das-page-layout-split-skills/tree-structure-section.md` | 目录树判定与 `### 目录树` 章节输出门禁（命中必写） |
| `das-requirement-docs/das-page-layout-split-skills/list-card-section.md` | 卡片式列表判定与 `### 列表卡片` 章节输出门禁（命中必写） |
| `das-outline-design` | `product/概要设计说明书/` 下**全项目单文件**概要设计（如 `平台概要设计.md`） |
| `das-detailed-design` | `product/详细设计说明书/` 下**全项目单文件**详细设计（如 `平台详细设计.md`） |
| `das-spec-table` | `Docs/平台功能规格表.md`（一级/二级/三级菜单 + 功能说明四列表） |
| `das-whitepaper` | 编写依据：`.cursor/skills/das-acceptance-materials/验收材料编写规范/白皮书编写规范.md`；产出路径以 skill 内「文档路径」及本仓库 `Docs/白皮书/` 等实际约定为准 |
| `das-edit-delete-ops` | **更新或删除后**的需求文档及关联交付物；影响对外表述时**同步白皮书**；保持模块化与枚举一致 |
| `das-self-improving-agent` | 用户确认后的 **`.cursor/rules/*.mdc`、`.cursor/skills/*/SKILL.md`** 等修订；**不修改 `Docs/`** |

---

## `das-requirements-design/` — 需求设计

（**需求文档主 skill** 为同级目录 [`das-requirement-docs/`](das-requirement-docs/SKILL.md)；模板与编写规范见 `das-requirements-design/requirement-document-writing-spec/`。）

| 子目录 | 说明 |
|--------|------|
| `das-product-design` | 产品设计流程（需求分析、补全、桌面端方案） |
| `das-enum-management` | 静态下拉/枚举须走枚举值管理，禁止写死选项 |
| `das-user-role-permission` | 需求文档「角色权限」专节（数据权限 + 增删改查）；由 `das-requirement-docs` 调用 |
| `das-data-source` | 字段数据来源与对照表；由 `das-requirement-docs` 调用 |
| `das-import-export-fields` | 导入/导出字段确认与配置；含导入导出功能时由 `das-requirement-docs` 调用 |
| `das-edit-delete-ops` | 编辑、删除功能与需求文档/白皮书等同步与一致性 |
| `das-rule-loading` | 启动 Cursor / 运行项目时规则加载与状态确认 |
| `das-self-improving-agent` | 反思并改进 `.cursor/rules/` 与 skills（不改 `Docs/`） |

---

## `das-code-generation/` — 代码生成

| 子目录 | 说明 |
|--------|------|
| `das-code-generation` | 前端代码生成总规范：仅前端/桌面端、CSS 与 JS 分文件、数据与示例分离、主操作按钮 primary 实心等 |
| `das-ui-design-standard` | 界面设计标准 skill；规范落盘于 `.cursor/skills/das-code-generation/system-ui-design-spec/ui-design-standards.md`；**页面修改时与 `das-module-design-spec` 一并强制调用** |
| `das-module-design-spec` | 功能模块设计规范 skill；规范落盘于 `.cursor/skills/das-code-generation/system-ui-design-spec/functional-module-design-spec.md`；**页面修改时与 `das-ui-design-standard` 一并强制调用** |
| `das-example-data-time` | 示例数据时间：基于对话当日当前时间生成，使用 `exampleDataTimeUtils` |
| `das-example-data-person-name` | 示例数据人名：真实感中文姓名，禁止明显占位符 |
| `das-example-data-generation` | 示例数据生成总规范：结构一致、条数建议、时间/人名/枚举对齐与完整性检查 |

详见 [`das-code-generation/README.md`](das-code-generation/README.md)。

---

## `das-acceptance-materials/` — 验收材料

| 子目录 | 说明 |
|--------|------|
| `das-outline-design` | 概要设计说明书编写与同步 |
| `das-detailed-design` | 详细设计说明书编写与同步 |
| `das-spec-table` | 平台功能规格表编写与同步（菜单与功能对照、交付验收） |
| `das-whitepaper` | 产品白皮书编写与同步 |

---

## 建议协作顺序（参考）

产品设计 → 需求文档 →（概要设计 → 详细设计，与需求变更时同步）→ **以需求文档与验收材料为主要交付物**。功能/菜单/对外表述变更时同步**功能规格表**与**白皮书**。具体触发条件与约束以各 `SKILL.md` 正文为准。

---

## 最近同步项（2026-04）

- 主 README 已与各子目录 README 对齐：`das-requirement-docs`、`das-code-generation`、`das-requirements-design`、`das-acceptance-materials`。
- 路径口径统一为当前仓库结构：`das-requirement-docs/das-process-guides/`、`das-requirements-design/requirement-document-writing-spec/`、`das-acceptance-materials/验收材料编写规范/`。
- 设计规范权威引用统一为：
  - `.cursor/skills/das-code-generation/system-ui-design-spec/ui-design-standards.md`
  - `.cursor/skills/das-code-generation/system-ui-design-spec/functional-module-design-spec.md`
- 独立页面判定沿用 `das-detail-page-check`（历史命名），其规则文件位于 `das-requirement-docs/das-page-layout-split-skills/das-detail-page-check.md`。

如后续新增或重命名 Skill，请同步更新：
1. 本文件 `## 全量 Skill 路径索引（SKILL.md）`
2. 对应子目录 `README.md`
3. `.cursor/rules/jg-product-rules.mdc` 中的 Skill 列表与调用约束
