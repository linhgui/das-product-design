---
name: das-edit-delete-ops
description: 本项目在编辑、删除功能时的规范，包括需求文档同步、模块化、枚举与数据一致性、业务逻辑与权限检查。Use when editing or deleting features, modifying existing code or requirements, fixing bugs that affect functionality or data, or refactoring that changes behavior or UI in this project.
---

> **归属与触发**：本 Skill 位于 **`das-requirement-delivery`** 目录下，与主流程 [`../SKILL.md`](../SKILL.md) 叠加使用；主 Rule **步骤 3**（编辑/删除/行为变更）须叠加本 Skill，且仍须满足 **`product/需求文档/**` 同步**（见 `das-requirement-delivery` 正文与 `das-process-guides/`）。需求文档模板（第一编+第二编）仍以 [`das-requirement-document/requirement-document-template.md`](../das-requirement-document/requirement-document-template.md) 为准。

# 编辑与删除操作规范

进行**编辑**或**删除**操作时，必须遵循以下要求。

## 文档与结构

- **编辑**：同步更新对应需求文档，保持文档与代码一致。
- **删除**：同步删除或按目录约定归档对应需求文档，保持文档与代码一致。
- 编辑和删除都遵循**模块化**，保持文件结构清晰。
- 编辑和删除都遵循**平台界面与模块设计规范**（功能与交互层面，不含视觉样式细则）。
- 操作要**记录到需求文档**中，保证可追溯。
- **白皮书同步**：若修改影响产品对外表述（功能、能力、方案描述、页面内容），须同步更新产品白皮书（见 `das-whitepaper`）。
- 确保**不影响其他模块**正常功能。
- 进行**充分测试验证**，保证操作正确。
- 遵循**权限控制**要求，保证操作安全。

## 业务与数据一致性

- **业务逻辑**：确保修改后的逻辑符合业务规则（状态流转、数据关联、权限控制等）。
- **枚举值一致性**：修改时检查同一页面/模块内枚举值一致，避免前后不一致。
- **跨文件验证**：检查数据文件、组件文件、工具函数文件中的枚举值是否统一。
- **完整性**：修改后验证相关功能是否正常，枚举值在整个页面/模块中保持一致。

