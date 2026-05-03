---
name: das-rule-loading
description: 在本项目中，每次启动 Cursor 或运行项目时主动加载并确认规则状态，使用固定格式向用户报告。Use when starting Cursor, when the user runs the project, or when the user asks about rule status.
---

# 规则加载与状态确认

## 何时执行

- **每次启动 Cursor 时**：必须首先执行规则加载，为最高优先级，在处理任何其他任务之前完成。
- **每次运行项目时**：主动加载规则并明确告知用户是否已重新加载。
- 无需用户提醒，主动执行加载与确认。

## 执行要求

1. 主动加载并读取 `.cursor/rules/` 下项目规则（主文件：`jg-product-rules.mdc`）及本项目其它 rules，确保规则为最新状态。
2. 每次加载后向用户确认规则已重新加载，并简要说明当前规则状态。
3. 使用统一标题格式向用户报告：

**规则加载格式**：使用「## ✅ Rule规则已重新加载」作为标题，明确告知用户规则加载状态。

## 输出示例

```markdown
## ✅ Rule规则已重新加载

- 已加载项目 `.cursor/rules/jg-product-rules.mdc`
- 当前规则状态：本产品与文档规范已生效，包含产品设计、需求文档、实现阶段代码约定（按需）、编辑删除等规范
```
