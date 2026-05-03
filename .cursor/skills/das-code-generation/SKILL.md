---
name: das-code-generation
description: 协调指挥类平台项目前端代码生成规范，包括仅前端/桌面端、无 header、文件与数据分离、示例数据与 Excel/通知等约束；主要操作按钮须用 primary 实心、禁止 plain。Use when the user chooses to generate code after design and requirement doc are done, or when adding new frontend pages or modules for this project.
---

# 代码生成规范（第四步）

仅在用户选择「生成代码」时执行，并严格按下列要求生成。

## 范围与界面

- 仅生成**前端代码**，不生成后端代码。
- 仅**桌面端**，不生成移动端代码。
- 页面**没有 header**。

## 代码与文件组织

- 代码生成到**指定目录与指定文件**中。
- **分离存放**：CSS、JS、示例数据、模拟数据、枚举值分开。
- 页面拆成**多个组件**，每个组件单独文件。
- 样式拆成**多个文件**，每个样式文件单独存放。
- 数据拆成**多个文件**，每个数据文件单独存放。
- 接口拆成**多个文件**，每个接口文件单独存放。
- 工具函数拆成**多个文件**，每个工具文件单独存放。
- 示例数据拆成**多个文件**，单独存放。

## 示例数据（强制）

- 生成或更新示例数据时，**必须先调用** `das-example-data-generation`，按其“结构一致、数量建议、枚举来源、质量检查清单”执行。
- 每次生成的示例数据**不少于 11 条，且不多于 15 条**。
- 数据要**真实存在**，不使用虚拟姓名、虚拟数据。
- **时间要求**：时间字段（创建时间、更新时间、审批时间等）须与**当前时间接近**（建议相差不超过 3 个月），并按 `das-example-data-generation` 的时间约束生成。
- **人名要求**：联系人、操作人等人名字段按 `das-example-data-generation` 的人名约束生成，禁止使用“张三、李四”等占位名。

### 示例数据联动 skill（强制）

- 对外调用入口：`das-example-data-generation`

## 功能与格式

- 所有导入导出功能使用 **Excel 格式（.xlsx）**，不支持其他格式。
- 所有通知方式仅**短信通知**和**系统通知**两种。

## 设计规范

- 严格按 `.cursor/skills/das-code-generation/das-platform-design-specs/system-ui-design-spec/global-layout.md` 做页面骨架与区块顺序。
- 严格按 `.cursor/skills/das-code-generation/das-platform-design-specs/system-ui-design-spec/business-page-structure.md` 做功能、权限与交互结构设计。
- 严格按 `.cursor/skills/das-code-generation/das-platform-design-specs/system-ui-design-spec/component-styles.md` 做视觉与组件样式实现。
- 确保生成代码符合上述设计规范；若校验不通过，必须先整改，不得输出“代码已可交付”结论。

### 按钮规范（强制）

- **主要操作按钮**（新增、保存、提交、确定、下载、导出等）：使用 **`type="primary"` 实心按钮**，文字白色、背景主色蓝。
- **禁止**对主要操作使用 **`plain` 线框样式**：不得写 `type="primary" plain`，应写 `type="primary"`。
- 次要操作可使用 `default` 或 `link` 类型；危险操作使用 `type="danger"`。
- 依据：`.cursor/skills/das-code-generation/das-platform-design-specs/system-ui-design-spec/component-styles.md` §2.1（主按钮等）与 `das-module-design-spec` 条文中与按钮层级一致的要求。
