---
name: das-ui-design-standard
description: 协调指挥类平台界面合规；条文见 system-ui-design-spec/*.md，本文件为调用门禁与自检。Use when designing or implementing UI、页面布局、组件样式、按钮与交互, or when reviewing or modifying interface to align with platform design standards.
---

# 界面设计标准 Skill

## 快速执行模板

### 何时调用
- 页面布局、视觉样式、按钮、抽屉、列表呈现发生改动。
- 审查或回归界面合规性。

### 必须产物
- 符合性结论（通过/不通过与差异点）。
- 色彩、字号、间距、按钮、结构的调整结果说明。

### 禁止事项
- 主要操作按钮不得使用 primary+plain。
- 管理类核心流程不得新建居中弹窗替代右侧抽屉。

### 完成判定
- 已对照下表 **1→3** 全文；与 `das-module-design-spec` 不冲突。
- 不符合项已整改或已阻断交付；未整改前不得宣称已符合或可交付。

---

## 源文件（细则以此为准；**1→3** 为现行条文，兼容文件仅旧稿对照）

| 序 | 文档 | 路径 |
|----|------|------|
| 1 | `global-layout.md` | `.cursor/skills/das-code-generation/das-platform-design-specs/system-ui-design-spec/global-layout.md` |
| 2 | `business-page-structure.md` | `.cursor/skills/das-code-generation/das-platform-design-specs/system-ui-design-spec/business-page-structure.md` |
| 3 | `component-styles.md` | `.cursor/skills/das-code-generation/das-platform-design-specs/system-ui-design-spec/component-styles.md` |
| — | `ui-design-standards.md`（兼容） | `.cursor/skills/das-code-generation/das-platform-design-specs/system-ui-design-spec/ui-design-standards.md` |
| — | `functional-module-design-spec.md`（兼容） | `.cursor/skills/das-code-generation/das-platform-design-specs/system-ui-design-spec/functional-module-design-spec.md` |

---

## 自检清单

- [ ] `component-styles.md`（含 §5 门禁）、`global-layout.md`、`business-page-structure.md` 已逐项对照。  
- [ ] 与 `das-module-design-spec` 无冲突。
