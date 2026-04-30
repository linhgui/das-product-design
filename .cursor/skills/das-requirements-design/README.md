# das-requirements-design（需求与设计阶段）

本目录存放**需求分析、编写规范、实现约束与配套工作流**相关的 Cursor Agent Skills（**不含**同级目录 [`das-requirement-docs`](../das-requirement-docs/SKILL.md) 内的需求文档主流程；二者配套使用）。

- 上级索引：[`../README.md`](../README.md)（全量 Skill 路径、调用总览）
- 需求文档**主流程与交付终点**：[`../das-requirement-docs/SKILL.md`](../das-requirement-docs/SKILL.md)

---

## 本目录与 `das-requirement-docs` 的分工

| 内容 | 位置 |
|------|------|
| 需求文档**生成顺序、门禁、guides、页面拆分子技能** | `../das-requirement-docs/`（入口 `SKILL.md`） |
| **需求文档模板与编写要求**（章节骨架、质量规则） | 本目录 [`requirement-document-writing-spec/`](requirement-document-writing-spec/requirement-document-template.md) |
| 产品设计、枚举、角色权限/数据来源/导入导出（独立 skill）、规则加载、编辑删除维护、自改进 | 本目录下各 `das-*/SKILL.md` |

**页面拆分**与 **`### 页面结构` 草稿（含线图）** 由 `das-requirement-docs` 主流程**先执行**，规则文件：

- [`../das-requirement-docs/das-process-guides/page-layout-split.md`](../das-requirement-docs/das-process-guides/page-layout-split.md)

**目录树 / 列表卡片 / 独立页面判定（`das-detail-page-check`）**等门禁步骤文件位于 `das-requirement-docs` 的 `das-process-guides/` 与 [`das-page-layout-split-skills/`](../das-requirement-docs/das-page-layout-split-skills/tree-structure-section.md) 下，由需求文档主流程引用（已从本目录迁出，本 README 仅作索引）。

---

## 需求文档模板与编写要求（单一真源）

| 文件 | 说明 |
|------|------|
| [`requirement-document-writing-spec/requirement-document-template.md`](requirement-document-writing-spec/requirement-document-template.md) | 章节骨架、附录 A 填写示例、附录 B 命名与目录 |
| [`requirement-document-writing-spec/requirement-document-writing-guidelines.md`](requirement-document-writing-spec/requirement-document-writing-guidelines.md) | 规则与质量要求 |

编写或修订 `Docs/需求文档/**` 时须调用 **`das-requirement-docs`**，并以上述模板与要求为准；`### 页面结构` 须含页面结构线图（ASCII / 缩进结构图 / Mermaid 任一），且优先复用页面拆分阶段产出的可直接落盘草稿。

---

## 子 Skill 一览

各子目录入口均为 **`SKILL.md`**。调用方式与全局规则一致：写/改需求文档时 **`das-requirement-docs` 强制**；下列嵌入类 skill 通常由 **`das-requirement-docs`** 在主流程内按需触发；其余多为**询问后**执行（详见 `.cursor/rules/jg-product-rules.mdc`）。

| 子目录 | 说明 | 典型调用 |
|--------|------|----------|
| [`das-product-design`](das-product-design/SKILL.md) | 产品设计（需求分析、补全、桌面端方案）；交付物为设计结论，作为需求文档输入 | 询问 |
| [`das-enum-management`](das-enum-management/SKILL.md) | 静态下拉/枚举须走枚举值管理，禁止页面内写死选项 | 询问；与产品设计、需求描述叠加 |
| [`das-user-role-permission`](das-user-role-permission/SKILL.md) | 需求正文 **「角色权限」**（数据权限 + 功能权限增删改查） | 由 `das-requirement-docs` 嵌入 |
| [`das-data-source`](das-data-source/SKILL.md) | 字段 **数据来源**、业务用语 ↔ 主数据/模块对照 | 由 `das-requirement-docs` 嵌入 |
| [`das-import-export-fields`](das-import-export-fields/SKILL.md) | 含导入/导出时先确认字段再写入需求「导入导出」章节 | 由 `das-requirement-docs` 嵌入 |
| （已迁移）`das-detail-page-check` | 规则见 [`../das-requirement-docs/das-page-layout-split-skills/das-detail-page-check.md`](../das-requirement-docs/das-page-layout-split-skills/das-detail-page-check.md)，由 **`das-requirement-docs`** 主流程执行 | — |
| [`das-edit-delete-ops`](das-edit-delete-ops/SKILL.md) | 编辑、删除、修复后的需求/白皮书等与模块化、枚举一致性 | 询问 |
| [`das-rule-loading`](das-rule-loading/SKILL.md) | 启动或运行项目时规则加载与状态确认（固定格式回复用户） | 询问 |
| [`das-self-improving-agent`](das-self-improving-agent/SKILL.md) | 反思并改进 `.cursor/rules/` 与 `.cursor/skills/**`；**不修改 `Docs/`** | 用户显式触发 |

---

## Skill 架构图（与本目录相关部分）

下图强调 **规则加载 → 产品设计 → 需求文档主流程**，以及本目录内 skill 与 `das-requirement-docs` 内页面拆分/门禁的衔接（与 [`../das-requirement-docs/README.md`](../das-requirement-docs/README.md) 中主流程图一致）。

```mermaid
flowchart TD
  RL["das-rule-loading\n规则加载与状态确认"]
  PD["das-product-design\n产品设计"]
  RD["das-requirement-docs\n需求文档主流程"]
  PS["page-layout-split\n页面拆分（先执行）"]
  PG["页面结构章节草稿\n可直接落盘（含线图）"]
  TS["tree-structure-section\n目录树章节门禁"]
  CS["list-card-section\n列表卡片章节门禁"]
  DP["das-detail-page-check\n独立页面判定"]
  RP["das-user-role-permission\n角色权限章节"]
  DS["das-data-source\n字段数据来源"]
  IE["das-import-export-fields\n导入导出字段确认"]
  EN["das-enum-management\n枚举值管理"]
  EO["das-edit-delete-ops\n编辑删除与同步"]
  SI["das-self-improving-agent\n规则/Skill 自改进"]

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
  PD -.约束引用.-> EN
  RD -.约束引用.-> EN
  EO --> RD
  SI -.独立触发.-> RL
```

**说明**：`das-detail-page-check`（**独立页面**含详情/新增/编辑等）、`page-layout-split`、`tree-structure-section`、`list-card-section` 的 Markdown 规则文件在 **`das-requirement-docs`** 的 `guides/` 与 `das-page-layout-split-skills/` 下，不在本子目录；本目录 skill 通过「由主流程调用」或「与主流程叠加」参与交付。`das-edit-delete-ops` 执行时若影响对外表述，须按该 skill 与全局规则同步白皮书、功能规格表等（见 `das-whitepaper`、`das-spec-table`，位于 `das-acceptance-materials/`）。

---

## 建议阅读顺序（参考）

1. 启动或交接：按需 **`das-rule-loading`**
2. 新功能/新页面：先 **`das-product-design`**（或等价设计结论）→ 再 **`das-requirement-docs`**
3. 涉及编辑删除与实现回写：**`das-edit-delete-ops`**，并同步需求文档与验收材料（见各 `SKILL.md`）
4. 规则与 Skill 治理：**`das-self-improving-agent`**（仅改 `.cursor/`，不改 `Docs/`）

具体强制与询问边界以 **`.cursor/rules/jg-product-rules.mdc`** 与各 **`SKILL.md`** 正文为准。
