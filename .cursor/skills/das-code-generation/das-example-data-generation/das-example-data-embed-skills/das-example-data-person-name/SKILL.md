---
name: das-example-data-person-name
description: 示例数据人名规范：示例数据中的联系人、操作人、当前用户等人名字段须使用真实感强的中文姓名，禁止使用“张三、李四、王五、赵六”等明显占位符。Use when generating or updating example/mock data that contains person names for this supervision platform project.
---

# 示例数据人名规范

在监管平台项目中，凡**示例数据、模拟数据、样本数据**里出现**人名**的字段（如当前用户、联系人、操作人、发布人、经办人等），必须遵循本规范。

## 要求

1. **使用真实感强的中文姓名**：示例中的人名应像真实生活中常见姓名，如：王建国、刘洋、陈静、赵磊、周敏、吴芳、徐明、孙丽、马超、朱婷、胡军、郭亮、林娜、何勇、高霞、罗斌 等。
2. **禁止使用明显占位符**：不得使用「张三、李四、王五、赵六、孙七、周八、吴九、郑十」等约定俗成的占位符姓名。
3. **与邮箱等保持一致**：若示例中同时存在邮箱、工号等与人员相关的字段，其拼音或简称应与所用人名一致（如联系人「刘洋」对应邮箱 `liuyang@xxx.gov.cn`）。

## 适用字段示例

| 场景           | 字段示例                         |
|----------------|----------------------------------|
| 当前用户       | `currentUser.name`、`operator`   |
| 事件/风险上报  | `contactName`、`contactEmail`   |
| 操作日志       | `operator`、`creator`、`handler`  |
| 审批/流程      | `assignee`、`processManager`     |
| 通报/通知      | `publisher`、`author`            |

## 与其它规范的关系

- 本规范与 **[`das-example-data-time`](../das-example-data-time/SKILL.md)**（示例数据时间规范）并列，共同约束示例数据质量；二者同属 **`das-example-data-generation/das-example-data-embed-skills/`**。
- 新增或修改示例数据时，若涉及人名，应同时遵循本 skill。
