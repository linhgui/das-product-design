# das-code-generation（代码生成与设计规范）

本目录存放与**前端实现、界面/模块设计规范校验、示例数据规范**相关的 Cursor Agent Skills（目录名 **`das-code-generation`**）。

- 上级索引：[`../README.md`](../README.md)（全量 Skill 路径、调用总览）
- 需求文档主流程（生成代码的前置输入）：[`../das-requirement-docs/SKILL.md`](../das-requirement-docs/SKILL.md)
- 全局强制约定：`.cursor/rules/jg-product-rules.mdc`

---

## 本目录包含的 Skill

每个子目录入口均为 **`SKILL.md`**（含 YAML `name` / `description`）。

| Skill | 入口 | 用途摘要 |
|-------|------|----------|
| **das-code-generation** | [`das-code-generation/SKILL.md`](das-code-generation/SKILL.md) | 前端代码生成总规范：桌面端、无 header、CSS/JS/数据/接口分文件、主按钮 primary 实心禁止 plain、导入导出 Excel、通知方式约定等 |
| **das-ui-design-standard** | [`das-ui-design-standard/SKILL.md`](das-ui-design-standard/SKILL.md) | 按《界面设计标准》做界面层合规；**对页面进行修改（非纯文案）时与 `das-module-design-spec` 一并强制调用** |
| **das-module-design-spec** | [`das-module-design-spec/SKILL.md`](das-module-design-spec/SKILL.md) | 按《功能模块设计规范》做模块行为层合规；**页面修改时与 `das-ui-design-standard` 一并强制调用** |
| **das-example-data-time** | [`das-example-data-time/SKILL.md`](das-example-data-time/SKILL.md) | 示例/模拟数据时间：先取当前时间，再按规范生成；对接 `src/utils/exampleDataTimeUtils.js` |
| **das-example-data-person-name** | [`das-example-data-person-name/SKILL.md`](das-example-data-person-name/SKILL.md) | 示例数据人名：真实感中文姓名，禁用「张三、李四」等占位符 |
| **das-example-data-generation** | [`das-example-data-generation/SKILL.md`](das-example-data-generation/SKILL.md) | 示例数据生成总规范：结构一致、数量建议、时间/人名/枚举对齐与质量检查清单 |

新增与本目录职责相关的 skill 时，继续在 `das-code-generation/<skill-name>/SKILL.md` 下扩展，并同步 [`../README.md`](../README.md) 与 `.cursor/rules/jg-product-rules.mdc` 中的 Skill 列表。

---

## 与需求文档、设计文档的衔接

1. **输入**：实现与生成代码应以 **`das-requirement-docs`** 产出的 `Docs/需求文档/**` 为准；需求内 **`### 页面结构`**（含线图：ASCII / 缩进结构图 / Mermaid）为布局与层级的主要依据，避免与页面拆分结论偏离。  
2. **设计规范（权威落盘路径）**：  
   - [`.cursor/skills/das-code-generation/system-ui-design-spec/ui-design-standards.md`](system-ui-design-spec/ui-design-standards.md)  
   - [`.cursor/skills/das-code-generation/system-ui-design-spec/functional-module-design-spec.md`](system-ui-design-spec/functional-module-design-spec.md)  
   两者**共同构成**平台设计规范；做 UI 或模块行为时须**同时符合**。  
3. **枚举**：静态下拉选项须来自**枚举值管理**，禁止在页面或组件内写死选项列表（与 [`../das-requirements-design/das-enum-management/SKILL.md`](../das-requirements-design/das-enum-management/SKILL.md) 及全局规则一致）。  
4. **抽屉与弹窗（全局规则摘要）**：列表/管理类场景的新增、编辑、详情/档案、删除确认、多区块配置等，新建或重新生成时应使用**右侧抽屉**（`direction="rtl"`，底部操作区），**不得**将上述场景实现为居中弹窗（存量可逐步重构）。

---

## 调用方式（与 `jg-product-rules.mdc` 一致）

| 场景 | 须调用的 Skill |
|------|----------------|
| 用户确认「生成代码 / 新增前端页面模块」 | 建议 **`das-code-generation`**；可按需叠加 **`das-example-data-generation`**、**`das-example-data-time`**、**`das-example-data-person-name`**、**`das-enum-management`**（询问） |
| **写/改** `Docs/需求文档/**` 或**页面逻辑**变更 | **`das-requirement-docs`**（强制，不询问） |
| **改页面**（功能、交互、布局、按钮、结构等，非纯文案） | **`das-requirement-docs`** + **`das-ui-design-standard`** + **`das-module-design-spec`**（强制） |
| 仅改文案、错别字，不涉及逻辑与 UI | 可**仅** **`das-requirement-docs`**（若需与需求表述同步） |

具体以各 **`SKILL.md`** 与 **`.cursor/rules/jg-product-rules.mdc`** 正文为准。

---

## 推荐协作顺序（参考）

```mermaid
flowchart LR
  RD["das-requirement-docs\n需求已定稿或可迭代"]
  CG["das-code-generation\n生成/调整实现"]
  UI["das-ui-design-standard"]
  MS["das-module-design-spec"]
  ET["das-example-data-time\n可选"]
  PN["das-example-data-person-name\n可选"]

  RD --> CG
  CG --> UI
  CG --> MS
  CG -.按需.-> ET
  CG -.按需.-> PN
```

**页面修改**路径：在 **`RD`** 同步需求的前提下，**每次**改页面仍须执行 **`UI` + `MS`** 合规校验（与上表「改页面」行一致）。

---

## 实现要点速查（详见 `das-code-generation/SKILL.md`）

- **范围**：仅前端、桌面端；页面无 header。  
- **文件组织**：`.vue` 尽量薄；样式、逻辑、示例数据、枚举、接口、工具**分文件**；页面拆多组件。  
- **示例数据**：条数、时间接近当前、人名等以对应子 skill 与总规范为准。  
- **按钮**：主要操作为 **`type="primary"`** 实心，**禁止** `plain` 线框主操作。

更多细则请直接阅读 [`das-code-generation/SKILL.md`](das-code-generation/SKILL.md) 及各子目录 **`SKILL.md`**。
