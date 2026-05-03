---
name: das-self-improving-agent
description: 自改进 Agent：在用户请求或任务结束后，反思对话与产出，提出并（经用户确认后）应用对规则与 Skill 的改进；不改动 product/ 下任何文件。Use when the user asks for self-improving agent, 自我改进, 规则优化, or when reflecting on and improving .cursor/rules/ and skills only.
---

# Self-Improving Agent（自改进 Agent）

当用户明确请求「das-self-improving-agent」「self-improving-agent」「自改进」「规则优化」或在一段重要任务完成后希望**反思并改进**规则与 Skill（仅规则与 Skill，不改 Docs）时，按本 skill 执行自改进流程。

---

## 目标

- **反思**：基于近期对话与任务，识别规则、Skill 中的模糊、遗漏或冲突。
- **提议**：给出具体、可执行的改进建议（改哪条规则、哪个 skill，以及修改内容）。
- **执行**：在用户确认后，仅对 `.cursor/rules/*.mdc`、`.cursor/skills/*/SKILL.md` 做最小必要修改；**不改动 `product/` 下任何文件**。

---

## 自改进流程

### 1. 触发

- 用户说「我要一个 self-improving-agent」「自改进」「规则优化」「反思并改进规则」等，或
- 用户在某次任务后要求「根据这次对话更新规则或 skill」。

### 2. 反思（Reflect）

- **近期任务**：本次或近期对话完成了哪些事（需求、设计、代码、文档）？
- **痛点**：是否有重复解释、被忽略的规范、或与现有规则/Skill 不一致的实践？
- **缺口**：规则表、Skill 列表里是否缺少约定，或某条约定已过时、容易误解？

列出 1～5 条**具体**改进点（每条对应：位置 + 当前问题 + 建议修改）。**示例**：需求正文出现 `el-table` / `type="primary"` 等组件实现细节 → 在 **`das-requirement-delivery`** 与 **《需求文档模板》第二编「七」** 增加禁止项与替代表述，并收紧 **`das-process-guides/pre-delivery-checklist.md`**；**不**在本流程中直接批量改写 `product/需求文档/**`。

### 3. 提议（Propose）

用清晰列表给出**改进方案**：

- **改进点**：简短标题。
- **位置**：`.cursor/rules/jg-product-rules.mdc` 中第几段 或 哪个 Skill 文件（仅限规则与 Skill，不涉及 `product/`）。
- **当前**：现状或问题（可引用原文一句）。
- **建议**：具体修改内容（可直接替换的句子或段落）。
- **理由**：为何这样改能减少歧义、避免重复或提升后续表现。

请用户确认：是否全部采纳、部分采纳、或暂不修改。

### 4. 执行（Apply）

- 仅对用户**已确认**的项执行修改；未确认的不改。
- 修改时保持原有风格与结构，做**最小必要**编辑。
- 若修改了 `.cursor/rules/` 下规则或某 Skill，在当次回复总结中写明「本次自改进：修改了 X、Y」。

### 5. 记录（可选）

- 仅在当次回复总结中说明本次自改进修改了哪些位置；**不向 `product/` 下写入或修改任何文件**。

---

## 改进范围

| 对象 | 说明 | 示例 |
|------|------|------|
| `.cursor/rules/*.mdc`（主文件 `jg-product-rules.mdc`） | 全局规则、Skill 索引、流程建议 | 补充某类场景的强制约定、修正 Skill 名称或触发描述 |
| `.cursor/skills/*/SKILL.md` | 各 Skill 的触发条件、步骤、禁止项 | 增加「不要做 X」、补充输出格式、与其它 skill 对齐表述 |

**不改动（默认）**：`product/` 下任何文件；**`product/`** 下白皮书、概要/详细设计说明书、**`product/<菜单目录>/` 内需求文档与 README 清单**等落盘文件；不改写与当前项目无关的个人设置或 Cursor 全局配置。

**例外（用户显式指令）**：当用户明确要求「调整需求文档目录结构」「按一个菜单一个文件夹整理 `product/需求文档`」「补树形索引 / 修正映射路径」等时，**允许**对 `product/需求文档/**` 进行目录创建、README 与 `页面需求文档管理.md` 的路径修正；此类任务仍以**最小改动**为原则，并在回复中说明**本次不属于**「仅反思不改 Docs」的常规自改进流程。

---

## 约束

- **不擅自改**：未获用户确认的改进项一律不写入文件。
- **最小改动**：能加一句话说清的就不重写整段；能只改一处的就不动多处。
- **可追溯**：修改后总结中写明「本次调用了 das-self-improving-agent」及改动了哪些位置。
- **Skill 文件健康**：若发现某 `SKILL.md` 内出现**多段 YAML frontmatter（多组 `---`）或正文从「## 定位」起整段重复**，应优先建议**合并为单一 frontmatter + 单一路径正文**，避免门禁步骤分叉（常见受影响：`das-requirement-delivery`）。
- **需求文档与实现分层**：若反思结论为「需求正文混入了组件库名/属性名（如 `el-table`、`type="primary"`）」，改进应落在 **`das-requirement-delivery`**、**《需求文档模板》第二编**、**`jg-product-rules.mdc` 需求文档行** 等，用**禁止项 + 替代表述**约束后续产出；**不在本 skill 流程中直接改写 `product/需求文档/**` 存量正文**（去组件化须用户另起任务，已确认文档须走新版本规则）。

---

## 输出与总结

- 反思与提议：用 Markdown 列表清晰列出，便于用户勾选确认。
- 执行后：简短总结「自改进已应用：X、Y、Z」。
- 当次回复总结中须写明：**本次调用了 das-self-improving-agent**。
