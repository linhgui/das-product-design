# das-agent-tooling

规则加载、Rule/Skill 自改进、可选文档工具；**可选工具**默认不改需求正文，仅在用户选用时将 HTML **与对应需求 Markdown 同目录**生成（详见 `das-requirement-to-html`）。

| 子目录 | 说明 |
|--------|------|
| [das-rule-loading/](das-rule-loading/SKILL.md) | 启动或重载规则时的固定格式确认 |
| [das-self-improving-agent/](das-self-improving-agent/SKILL.md) | 用户确认后修订 `.cursor/rules/*.mdc` 与 `.cursor/skills/**/SKILL.md` |
| [das-requirement-to-html/](das-requirement-to-html/SKILL.md) | **可选**：将 `product/需求文档/**` 下 Markdown 转为独立 HTML；同目录含 **`inline-html-style-template.md`**（样式模板说明）、**`build_full_html.py`**（通用生成器）；**不绑定**主规则 Step，不替代代码生成 |

上级：[`../README.md`](../README.md)。需求主流程：[`../das-requirement-delivery/SKILL.md`](../das-requirement-delivery/SKILL.md)。
