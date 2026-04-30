# das-requirement-docs（需求文档主流程）

该目录承载“需求文档生成与交付”的主流程规则，作为需求文档场景的头 skill。当前结构为：

- `SKILL.md` 负责**总控**
- `das-process-guides/page-layout-split.md` 负责**先拆页面、再映射章节**
- `das-page-layout-split-skills/` 负责**各类章节细则与门禁**

## 入口与定位

- 入口：`SKILL.md`
- 定位：需求文档交付主流程。先调用本 skill，先完成页面拆分，再按章节类型联动子 skill，最后落盘需求文档并同步 README/映射。
- 交付物：需求文档正文、README/总索引/映射同步结果、文档版本与状态更新结果。

## 当前执行主线

1. 进入 `das-requirement-docs`
2. **必须先执行** `das-process-guides/page-layout-split.md`
3. 在页面拆分阶段依次完成结构性判定与章节草稿输出
4. 再执行独立页面判定、角色权限、数据来源、导入导出等后置联动
5. 生成正文并同步 README/索引/映射
6. **显式打开并执行** `das-process-guides/pre-delivery-checklist.md`（0～15 项），在 `logs/` 写入含「交付前检查结果」汇总块的留痕；执行 **`requirement-doc-content-check.md` T3**（清单第 15 项）
7. 最后决定是否触发定稿确认

## 页面拆分阶段的刚性步骤

页面拆分不再只是“画结构图”，而是主流程的前置门禁。进入正文前至少要完成以下判定或草稿：

1. `page-structure-section.md`
2. `tree-structure-section.md`（如命中）
3. `list-card-section.md`（如命中）
4. `anchor-section.md`（如命中）
5. `dialog-section.md`（如命中）
6. `list-section.md`（如命中）
7. `query-section.md`（如命中）
8. `toolbar-section.md`（如命中）

## 关键门禁

- 未完成 `das-process-guides/page-layout-split.md`，不得进入需求正文生成。
- `### 页面结构` 章节必须包含页面结构线图，且应优先复用页面拆分阶段产出的章节草稿。
- 页面命中目录树、卡片式列表、锚点导航、弹层、列表主内容区、查询区、工具栏时，需求正文必须产出对应独立章节。
- 若识别到导入导出能力，必须先执行 `das-import-export-fields` 完成字段确认，未确认不得落盘。
- README / 总索引 / 页面映射未同步，不得宣称交付完成。
- **未对照 `pre-delivery-checklist.md` 全文并在 `logs/` 留痕（含建议汇总块），不得宣称需求文档交付完成**；不得以仅执行 content-check 代替清单 0～14。

## 关联规范来源

- 模板：`../das-requirements-design/requirement-document-writing-spec/requirement-document-template.md`
- 编写要求：`../das-requirements-design/requirement-document-writing-spec/requirement-document-writing-guidelines.md`

## 后置联动 skill

- `das-detail-page-check`
- `das-user-role-permission`
- `das-data-source`
- `das-import-export-fields`
- `das-code-generation`（仅在需求定稿且用户明确要求生成代码时衔接）
- `das-whitepaper`（需求或功能对外表述变化时衔接）

## Skill 架构图

```mermaid
flowchart TD
  RD["das-requirement-docs\n需求文档主流程（总控）"]
  PS["page-layout-split\n页面拆分与布局驱动"]

  PSS["page-structure-section\n页面结构章节草稿"]
  TSS["tree-structure-section\n目录树章节判定"]
  LCS["list-card-section\n列表卡片章节判定"]
  AS["anchor-section\n锚点章节判定"]
  DSG["dialog-section\n弹层章节判定"]
  LS["list-section\n列表展示章节判定"]
  QS["query-section\n查询功能章节判定"]
  TS["toolbar-section\n工具栏章节判定"]

  DP["das-detail-page-check\n独立页面判定"]
  RP["das-user-role-permission\n角色权限章节"]
  DS["das-data-source\n字段数据来源"]
  IE["das-import-export-fields\n导入导出字段确认"]
  WP["das-whitepaper\n白皮书同步"]
  CG["das-code-generation\n定稿后代码生成"]
  RS["README/索引/映射同步"]
  CQ["定稿确认询问"]

  RD --> PS
  PS --> PSS
  PS --> TSS
  PS --> LCS
  PS --> AS
  PS --> DSG
  PS --> LS
  PS --> QS
  PS --> TS

  RD --> DP
  RD --> RP
  RD --> DS
  RD --> IE
  RD --> WP
  RD --> RS
  RD --> CQ
  CQ --> CG
```

## 目录结构

| 路径 | 说明 |
|------|------|
| `SKILL.md` | 需求文档主流程总控 |
| `das-process-guides/page-layout-split.md` | 页面拆分与布局驱动主指南 |
| `das-process-guides/version-and-confirmation.md` | 已确认/未确认版本处理与定稿规则 |
| `das-process-guides/readme-sync.md` | 菜单目录 README、总索引、页面映射同步规则 |
| `das-process-guides/pre-delivery-checklist.md` | 交付前漏调检查 |
| `das-process-guides/requirement-doc-content-check.md` | 需求正文冲突与遗漏走查，含**字段表间冲突核验**（与交付前清单第 15 项联动） |
| `das-process-guides/requirement-docs-directory-layout.md` | 需求目录结构与树形索引规则 |
| `das-page-layout-split-skills/page-structure-section.md` | 页面结构章节生成 |
| `das-page-layout-split-skills/tree-structure-section.md` | 目录树章节生成 |
| `das-page-layout-split-skills/list-card-section.md` | 列表卡片章节生成 |
| `das-page-layout-split-skills/list-section.md` | 列表展示章节生成 |
| `das-page-layout-split-skills/query-section.md` | 查询功能章节生成 |
| `das-page-layout-split-skills/toolbar-section.md` | 工具栏章节生成 |
| `das-page-layout-split-skills/dialog-section.md` | 弹层章节生成 |
| `das-page-layout-split-skills/anchor-section.md` | 锚点章节生成 |
| `das-page-layout-split-skills/das-detail-page-check.md` | 独立页面存在性判断主规则 |
| `das-page-layout-split-skills/detail-page-flow.md` | 独立页面判断流程与联动说明 |
| `das-page-layout-split-skills/field-writing-rules.md` | 字段表默认值/唯一值/数据来源填写要求 |

## 调用顺序约束

- 需求文档场景中，必须先调用 `das-requirement-docs`。
- 进入本 skill 后，必须先执行 `das-process-guides/page-layout-split.md`。
- 页面拆分阶段的子 skill 属于**前置门禁**，不是可选补充。
- 角色权限、数据来源、导入导出、独立页面判定等属于**后置联动**。
- 代码生成不属于本 skill 的直接交付；仅在定稿后且用户明确要求时再衔接。
