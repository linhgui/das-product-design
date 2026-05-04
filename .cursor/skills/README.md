# Product skills（产品 Skills）

本目录为 Cursor Agent Skills：每子目录入口 **`SKILL.md`**（YAML `name` / `description`）。编排与强制调用关系以 **`.cursor/rules/jg-product-rules.mdc`** 与各 **`SKILL.md`** 为准。

路径示例：`.cursor/skills/das-requirement-delivery/SKILL.md` · `.cursor/skills/das-code-generation/SKILL.md`

---

## 全量 Skill 入口（`SKILL.md`）

`das-process-guides/`、`layout-sections/` 等为指南 `.md`，由主流程引用；**`das-page-layout-split`** 入口已列入下表。

| `name`（与目录一致） | 相对路径 |
|----------------------|----------|
| das-requirement-delivery | [`das-requirement-delivery/SKILL.md`](das-requirement-delivery/SKILL.md) |
| das-page-layout-split | [`das-requirement-delivery/das-page-layout-split-skills/SKILL.md`](das-requirement-delivery/das-page-layout-split-skills/SKILL.md) |
| das-product-design | [`das-requirement-delivery/das-product-design/SKILL.md`](das-requirement-delivery/das-product-design/SKILL.md) |
| das-enum-management | [`das-requirement-delivery/das-requirement-embed-skills/das-enum-management/SKILL.md`](das-requirement-delivery/das-requirement-embed-skills/das-enum-management/SKILL.md) |
| das-user-role-permission | [`das-requirement-delivery/das-requirement-embed-skills/das-user-role-permission/SKILL.md`](das-requirement-delivery/das-requirement-embed-skills/das-user-role-permission/SKILL.md) |
| das-data-source | [`das-requirement-delivery/das-requirement-embed-skills/das-data-source/SKILL.md`](das-requirement-delivery/das-requirement-embed-skills/das-data-source/SKILL.md) |
| das-import-export-fields | [`das-requirement-delivery/das-requirement-embed-skills/das-import-export-fields/SKILL.md`](das-requirement-delivery/das-requirement-embed-skills/das-import-export-fields/SKILL.md) |
| das-field-validation-rules | [`das-requirement-delivery/das-requirement-embed-skills/das-field-validation-rules/SKILL.md`](das-requirement-delivery/das-requirement-embed-skills/das-field-validation-rules/SKILL.md) |
| das-edit-delete-ops | [`das-requirement-delivery/das-edit-delete-ops/SKILL.md`](das-requirement-delivery/das-edit-delete-ops/SKILL.md) |
| das-rule-loading | [`das-agent-tooling/das-rule-loading/SKILL.md`](das-agent-tooling/das-rule-loading/SKILL.md) |
| das-self-improving-agent | [`das-agent-tooling/das-self-improving-agent/SKILL.md`](das-agent-tooling/das-self-improving-agent/SKILL.md) |
| das-requirement-to-html | [`das-agent-tooling/das-requirement-to-html/SKILL.md`](das-agent-tooling/das-requirement-to-html/SKILL.md) |
| das-code-generation | [`das-code-generation/SKILL.md`](das-code-generation/SKILL.md) |
| das-ui-design-standard | [`das-code-generation/das-platform-design-specs/das-ui-design-standard/SKILL.md`](das-code-generation/das-platform-design-specs/das-ui-design-standard/SKILL.md) |
| das-module-design-spec | [`das-code-generation/das-platform-design-specs/das-module-design-spec/SKILL.md`](das-code-generation/das-platform-design-specs/das-module-design-spec/SKILL.md) |
| das-example-data-generation | [`das-code-generation/das-example-data-generation/SKILL.md`](das-code-generation/das-example-data-generation/SKILL.md) |
| das-example-data-time | [`das-code-generation/das-example-data-generation/das-example-data-embed-skills/das-example-data-time/SKILL.md`](das-code-generation/das-example-data-generation/das-example-data-embed-skills/das-example-data-time/SKILL.md) |
| das-example-data-person-name | [`das-code-generation/das-example-data-generation/das-example-data-embed-skills/das-example-data-person-name/SKILL.md`](das-code-generation/das-example-data-generation/das-example-data-embed-skills/das-example-data-person-name/SKILL.md) |
| das-outline-design | [`das-acceptance-materials/das-outline-design/SKILL.md`](das-acceptance-materials/das-outline-design/SKILL.md) |
| das-detailed-design | [`das-acceptance-materials/das-detailed-design/SKILL.md`](das-acceptance-materials/das-detailed-design/SKILL.md) |
| das-spec-table | [`das-acceptance-materials/das-spec-table/SKILL.md`](das-acceptance-materials/das-spec-table/SKILL.md) |
| das-whitepaper | [`das-acceptance-materials/das-whitepaper/SKILL.md`](das-acceptance-materials/das-whitepaper/SKILL.md) |

**命名**：`name` 与目录 **kebab-case**，前缀 **`das-`**。

---

## 顶层目录

| 目录 | 说明 |
|------|------|
| [`das-requirement-delivery/`](das-requirement-delivery/SKILL.md) | 需求交付总控、模板、页面拆分、嵌入 skill、流程指南；[子目录说明](das-requirement-delivery/README.md) |
| [`das-agent-tooling/`](das-agent-tooling/README.md) | 规则加载、Rule/Skill 自改进、可选需求→HTML |
| [`das-code-generation/`](das-code-generation/README.md) | 代码生成、界面/模块规范、示例数据 |
| [`das-acceptance-materials/`](das-acceptance-materials/README.md) | 概要/详细设计、功能规格表、白皮书 |

---

## 协作顺序（摘要）

产品设计 → 需求文档（**先** `das-page-layout-split`）→ 经询问的验收材料 / 经确认的代码生成；**页面非纯文案**改动须叠加 **`das-ui-design-standard`** + **`das-module-design-spec`**。细则见 **`jg-product-rules.mdc`**。

---

## 同步维护

新增或重命名 Skill 时：更新**本表**、对应**子目录 README**、**`jg-product-rules.mdc`**。
