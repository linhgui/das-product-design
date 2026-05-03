# das-code-generation

前端代码生成、界面/模块合规、示例数据。**上级** [`../README.md`](../README.md)；**需求输入** [`../das-requirement-delivery/SKILL.md`](../das-requirement-delivery/SKILL.md)；**规则** `.cursor/rules/jg-product-rules.mdc`。

## Skill 入口

| Skill | 路径 |
|-------|------|
| **das-code-generation**（主） | [`SKILL.md`](SKILL.md) |
| das-ui-design-standard | [`das-platform-design-specs/das-ui-design-standard/SKILL.md`](das-platform-design-specs/das-ui-design-standard/SKILL.md) |
| das-module-design-spec | [`das-platform-design-specs/das-module-design-spec/SKILL.md`](das-platform-design-specs/das-module-design-spec/SKILL.md) |
| das-example-data-generation | [`das-example-data-generation/SKILL.md`](das-example-data-generation/SKILL.md) |

界面/模块**条文真源**：`das-platform-design-specs/system-ui-design-spec/` 下 **`global-layout.md`**、**`business-page-structure.md`**、**`component-styles.md`**；`ui-design-standards.md`、`functional-module-design-spec.md` 为兼容索引。

## 与设计文档的衔接（摘录）

1. 实现以 **`das-requirement-delivery`** 产出的 `product/需求文档/**` 为准；**`### 页面结构`**（含线图）为布局依据。  
2. **枚举**以需求 **`das-enum-management`** 子章节为唯一依据。  
3. 列表/管理类叠加层：**右侧抽屉**，非居中弹窗（存量可渐进改）。

## 调用（摘录）

| 场景 | Skill |
|------|--------|
| 用户确认生成代码 | `das-code-generation`；示例数据走 **`das-example-data-generation`** |
| 写/改需求或页面逻辑 | **`das-requirement-delivery`** |
| 改页面（非纯文案） | **`das-requirement-delivery`** + **`das-ui-design-standard`** + **`das-module-design-spec`** |

全文以根级 [`SKILL.md`](SKILL.md) 及各子 **`SKILL.md`** 为准。
