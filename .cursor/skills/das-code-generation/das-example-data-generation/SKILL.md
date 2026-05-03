---
name: das-example-data-generation
description: 示例数据生成规范：统一约束示例/模拟数据的结构、数量、时间、人名、枚举来源与一致性校验。Use when generating or updating mock data, seed data, sample datasets, example rows, or demo records in this project.
---

# 示例数据生成规范

在本项目中，凡生成或更新**示例数据 / 模拟数据 / 演示数据**时，统一遵循本 skill。

**子规范路径**：时间与示例数据人名等专项约束位于同目录 **`das-example-data-embed-skills/`** 下。

## 适用场景

- 新建页面需要配套示例数据文件。
- 需求变更后需要补齐或重生成示例数据。
- 代码重构后需要同步更新示例数据结构与字段。
- 验收演示前需要生成更贴近真实业务的数据样本。

## 生成原则

1. **结构一致**：字段名、字段层级、数据类型必须与页面/模块当前使用结构一致。
2. **数量合理**：每类示例数据建议 **11-15 条**；若为分组/分页场景，各分组均需有数据。
3. **时间可信**：时间字段基于当前时间生成，优先调用 [`das-example-data-time`](das-example-data-embed-skills/das-example-data-time/SKILL.md) 规范。
4. **人名真实**：涉及联系人、操作人等字段时使用真实感中文姓名，优先调用 [`das-example-data-person-name`](das-example-data-embed-skills/das-example-data-person-name/SKILL.md) 规范。
5. **枚举对齐**：静态选项与需求文档 **`das-enum-management`** 枚举子章节一致，禁止硬编码失配值。
6. **业务闭环**：主列表、详情、统计、时间轴等关联字段口径保持一致。

## 数据来源优先级（强制）

1. **优先使用** `product/示例数据json/` 下已有示例数据文件（如：`单位档案.json`、`系统档案.json` 等）。
2. 若存在同名或同业务域文件，先复用其字段结构与值域口径，再按当前需求做最小增量补充。
3. 仅当 `product/示例数据json/` 无对应数据，或现有数据无法满足当前页面结构时，才允许新生成数据。
4. 新生成数据应与 `product/示例数据json/` 的命名风格和字段风格保持一致，避免同域多套口径。

## 生成步骤（建议执行顺序）

1. 在 `product/示例数据json/` 中检索是否有对应业务域数据文件。
2. 若命中：优先抽取并复用数据结构、枚举口径和样例值。
3. 若未命中：按本 skill 规则新生成数据，并明确“新生成原因”。
4. 生成后执行本 skill 的“字段质量检查清单”。

## 输出要求

- 输出应包含：
  - 示例数据文件路径（或建议路径）
  - 主要数据结构说明（对象、数组、嵌套字段）
  - 样例覆盖范围（正常、空值、边界、异常状态）
- 若仅输出片段，也必须说明“如何补齐为可运行数据文件”。

## 字段质量检查清单

生成后至少检查以下项：

- 字段是否齐全，是否与页面展示字段一致。
- 枚举值是否在可选范围内，是否存在非法值。
- 时间顺序是否合理（创建 <= 更新时间）。
- 联系方式、邮箱、编码等格式是否符合业务约束。
- 统计字段是否与明细数据可互相印证。
- 主键/编号是否唯一，且可读可追踪。

## 与其他 skill 的关系

- 需要时间字段时：调用 [`das-example-data-time`](das-example-data-embed-skills/das-example-data-time/SKILL.md)。
- 需要人名字段时：调用 [`das-example-data-person-name`](das-example-data-embed-skills/das-example-data-person-name/SKILL.md)。
- 需要下拉/状态字段时：可叠加 `das-enum-management` 约束。
- 生成代码场景：通常作为 `das-code-generation` 的配套 skill 使用。

## 注意事项

- 本 skill 只约束示例数据生成，不直接定义页面交互规则。
- 不在需求文档中写入代码实现细节；示例数据口径应与需求文档保持一致。
- 发现需求字段与实现字段不一致时，先同步需求文档再更新示例数据。
- 当 `product/示例数据json/` 与当前实现字段存在差异时，优先以当前实现为准，并在输出中说明映射或差异处理。
