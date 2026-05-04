# Cursor Skills architecture & file map

本文从 **Skill**（可 `@` 的 `SKILL.md`）与 **Guide**（流程/门禁/条文的 `.md`，由 Skill 编排引用）描述 **`.cursor/skills/`** 架构；**不**把各包内 `README.md` 当作执行链上的节点（`README.md` 仅人机检索索引，可省略不读）。

编排与强制关系以 **`.cursor/rules/jg-product-rules.mdc`** 与各 **`SKILL.md`** 为准；本文件为结构索引，不替代条文。

**路径根**：`.cursor/skills/`（下表路径相对仓库根）。

---

## 1. 图例

| 类型 | 含义 |
|------|------|
| **Skill** | 含 YAML `name` / `description` 的 **`SKILL.md`**，Agent 可 **`@name`** 或 `@路径` |
| **Guide** | 无独立 `name` 的 **`.md`**，由某 Skill 正文或流程**显式引用**后执行 |
| **Template** | 文档模板类 `.md`，由需求/白皮书 Skill 引用 |
| **Compat** | 历史兼容索引类 `.md`，条文以现行三文件为准 |

---

## 2. 完整架构图（Skill / Guide 视角）

### 2.1 组成与引用关系

图中节点均为 **Skill**（圆角块内为 `name`）或 **Guide 包**（聚合块内为目录与条数）。不含 `README.md`。

```mermaid
flowchart TB
  RULES["jg-product-rules.mdc\n编排 · 强制调用"]

  subgraph AGT["包: das-agent-tooling"]
    SK_RL["Skill: das-rule-loading"]
    SK_SIA["Skill: das-self-improving-agent"]
    SK_R2H["Skill: das-requirement-to-html\n（显式选用；定稿确认后由 RD 强制）"]
  end

  subgraph ACC["包: das-acceptance-materials"]
    SK_OD["Skill: das-outline-design"]
    SK_DD["Skill: das-detailed-design"]
    SK_ST["Skill: das-spec-table"]
    SK_WPH["Skill: das-whitepaper"]
    G_WP_TPL["Guide: das-whitepaper-template.md\n（白皮书模板）"]
    SK_WPH --> G_WP_TPL
  end

  subgraph CGN["包: das-code-generation"]
    SK_CG["Skill: das-code-generation"]
    SK_UI["Skill: das-ui-design-standard"]
    SK_MD["Skill: das-module-design-spec"]
    G_UIS["Guide 包: system-ui-design-spec\n· global-layout / business-page-structure / component-styles\n· ui-design-standards · functional-module-design-spec compat"]
    SK_EDG["Skill: das-example-data-generation"]
    SK_EDT["Skill: das-example-data-time"]
    SK_EDN["Skill: das-example-data-person-name"]
    SK_CG --> SK_UI
    SK_CG --> SK_MD
    SK_CG --> SK_EDG
    SK_UI --> G_UIS
    SK_MD --> G_UIS
    SK_EDG --> SK_EDT
    SK_EDG --> SK_EDN
  end

  subgraph REQ["包: das-requirement-delivery（总控域）"]
    SK_RD["Skill: das-requirement-delivery"]
    G_TPL["Template:\nrequirement-document-template.md"]
    SK_PD["Skill: das-product-design"]
    SK_EDO["Skill: das-edit-delete-ops"]

    subgraph PLS["由 das-page-layout-split 编排"]
      SK_PLS["Skill: das-page-layout-split"]
      G_LS["Guide 包: layout-sections\n8 个 section .md"]
      G_IP["Guide: independent-pages\n· das-detail-page-check\n· detail-page-flow"]
      SK_PLS --> G_LS
      SK_PLS --> G_IP
    end

    subgraph PGU["由 das-requirement-delivery 阶段引用"]
      G_PG["Guide 包: das-process-guides\n6 个 L1 .md"]
    end

    subgraph EMB["由 das-requirement-delivery 按需 @ 嵌入 Skill"]
      SK_URP["Skill: das-user-role-permission"]
      SK_DSRC["Skill: das-data-source"]
      SK_ENUM["Skill: das-enum-management"]
      SK_IEF["Skill: das-import-export-fields"]
      SK_FVR["Skill: das-field-validation-rules"]
      G_RR["Guide 包: regex-reference\n35 个格式条目 .md"]
      SK_FVR --> G_RR
    end

    SK_RD --> G_TPL
    SK_RD --> SK_PD
    SK_RD --> SK_EDO
    SK_RD --> SK_PLS
    SK_RD --> G_PG
    SK_RD --> SK_URP
    SK_RD --> SK_DSRC
    SK_RD --> SK_ENUM
    SK_RD --> SK_IEF
    SK_RD --> SK_FVR
    SK_RD -->|定稿确认后| SK_R2H
  end

  RULES -.编排.-> SK_RD
  RULES -.编排.-> SK_CG
```

### 2.2 主流程与强制调用（仅 Skill 名）

```mermaid
flowchart TB
  RL["das-rule-loading"]

  subgraph P1["可选前置"]
    PD["das-product-design"]
  end

  subgraph P2["需求主链"]
    RD["das-requirement-delivery"]
    PS["das-page-layout-split"]
    PG["das-process-guides\n（Guide 包，非 Skill）"]
    EMSK["嵌入 Skills\nuser-role-permission · data-source · enum · import-export · field-validation"]
    EDO["das-edit-delete-ops"]
  end

  subgraph P3["页面非纯文案 · 强制"]
    UI["das-ui-design-standard"]
    MS["das-module-design-spec"]
    G_UIS["system-ui-design-spec\n（Guide 真源三文件）"]
  end

  subgraph P4["代码 · 用户确认后"]
    CG["das-code-generation"]
    ED["das-example-data-generation\ntime · person-name"]
  end

  subgraph P5["验收 · 询问后"]
    OD["das-outline-design"]
    DD["das-detailed-design"]
    ST["das-spec-table"]
    WP["das-whitepaper"]
  end

  SI["das-self-improving-agent"]

  subgraph PTOOL["das-requirement-to-html（显式选用；定稿确认后强制）"]
    R2H["das-requirement-to-html"]
  end

  RL --> PD
  PD --> RD
  RD --> PS
  PS --> RD
  RD --> PG
  RD --> EMSK
  RD -.步骤3.-> EDO
  RD -.页面非纯文案.-> UI
  RD -.页面非纯文案.-> MS
  UI --> G_UIS
  MS --> G_UIS
  RD -.定稿后用户确认.-> CG
  RD -.定稿确认后 HTML 预览.-> R2H
  CG --> UI
  CG --> MS
  CG -.示例数据.-> ED
  RD --> OD
  RD --> ST
  RD --> WP
  DD --> ST
  DD --> WP
```

**图 2.2 说明**

- **`das-process-guides`**：图中与 RD 相连的是 **Guide 目录整体**，执行时按 `SKILL.md` 内路径**逐文件打开**，不是单独 Skill。  
- **`das-page-layout-split`**：编排 **`layout-sections/*`** 与 **`independent-pages/*`** 两类 Guide。  
- **`das-field-validation-rules`** Skill 编排 **`regex-reference/*`** 各条 Guide。  
- **`system-ui-design-spec`**：由 **`das-ui-design-standard`** 与 **`das-module-design-spec`** 共同对照；三现行文件为真源（见各 Skill 正文）。
- **`das-requirement-to-html`**：需求 Markdown → 静态 HTML。**用户显式选用**时可单独执行；另按 **`das-requirement-delivery`** / **`version-and-confirmation.md`**，用户对「本次需求是否确认已完成？」**确认定稿并完成状态回写后须调用**（默认与源 `.md` 同目录 `.html`，常用 **`build_full_html.py`**）。图中 **`RD -.定稿确认后 HTML 预览.-> R2H`** 表示该强制边；**不**替代 `das-code-generation`。

---

## 3. Skill 全表（执行入口）

以下均为 **`SKILL.md`**；`name` 与 Cursor 中 `@` 名一致（与目录名一致）。

| `name` | 路径 |
|--------|------|
| das-requirement-delivery | `.cursor/skills/das-requirement-delivery/SKILL.md` |
| das-page-layout-split | `.cursor/skills/das-requirement-delivery/das-page-layout-split-skills/SKILL.md` |
| das-product-design | `.cursor/skills/das-requirement-delivery/das-product-design/SKILL.md` |
| das-edit-delete-ops | `.cursor/skills/das-requirement-delivery/das-edit-delete-ops/SKILL.md` |
| das-user-role-permission | `.cursor/skills/das-requirement-delivery/das-requirement-embed-skills/das-user-role-permission/SKILL.md` |
| das-data-source | `.cursor/skills/das-requirement-delivery/das-requirement-embed-skills/das-data-source/SKILL.md` |
| das-enum-management | `.cursor/skills/das-requirement-delivery/das-requirement-embed-skills/das-enum-management/SKILL.md` |
| das-import-export-fields | `.cursor/skills/das-requirement-delivery/das-requirement-embed-skills/das-import-export-fields/SKILL.md` |
| das-field-validation-rules | `.cursor/skills/das-requirement-delivery/das-requirement-embed-skills/das-field-validation-rules/SKILL.md` |
| das-rule-loading | `.cursor/skills/das-agent-tooling/das-rule-loading/SKILL.md` |
| das-self-improving-agent | `.cursor/skills/das-agent-tooling/das-self-improving-agent/SKILL.md` |
| das-requirement-to-html | `.cursor/skills/das-agent-tooling/das-requirement-to-html/SKILL.md` |
| das-code-generation | `.cursor/skills/das-code-generation/SKILL.md` |
| das-ui-design-standard | `.cursor/skills/das-code-generation/das-platform-design-specs/das-ui-design-standard/SKILL.md` |
| das-module-design-spec | `.cursor/skills/das-code-generation/das-platform-design-specs/das-module-design-spec/SKILL.md` |
| das-example-data-generation | `.cursor/skills/das-code-generation/das-example-data-generation/SKILL.md` |
| das-example-data-time | `.cursor/skills/das-code-generation/das-example-data-generation/das-example-data-embed-skills/das-example-data-time/SKILL.md` |
| das-example-data-person-name | `.cursor/skills/das-code-generation/das-example-data-generation/das-example-data-embed-skills/das-example-data-person-name/SKILL.md` |
| das-outline-design | `.cursor/skills/das-acceptance-materials/das-outline-design/SKILL.md` |
| das-detailed-design | `.cursor/skills/das-acceptance-materials/das-detailed-design/SKILL.md` |
| das-spec-table | `.cursor/skills/das-acceptance-materials/das-spec-table/SKILL.md` |
| das-whitepaper | `.cursor/skills/das-acceptance-materials/das-whitepaper/SKILL.md` |

---

## 4. Guide / Template 归属（由谁引用）

### 4.1 归属 **`das-requirement-delivery`**

| 类型 | 路径 |
|------|------|
| Template | `das-requirement-delivery/das-requirement-document/requirement-document-template.md` |

### 4.2 归属 **`das-process-guides`（L1，非 Skill）**

| Guide | 路径 |
|-------|------|
| 交付前清单 | `das-requirement-delivery/das-process-guides/pre-delivery-checklist.md` |
| 正文走查 | `das-requirement-delivery/das-process-guides/requirement-doc-content-check.md` |
| 字段表口径 | `das-requirement-delivery/das-process-guides/field-writing-rules.md` |
| 需求目录布局 | `das-requirement-delivery/das-process-guides/requirement-docs-directory-layout.md` |
| 索引与映射同步 | `das-requirement-delivery/das-process-guides/readme-sync.md` |
| 版本与定稿 | `das-requirement-delivery/das-process-guides/version-and-confirmation.md` |

### 4.3 归属 **`das-page-layout-split`**

前缀：`.cursor/skills/das-requirement-delivery/das-page-layout-split-skills/`

| Guide | 相对前缀路径 |
|-------|----------------|
| 页面结构 | `layout-sections/page-structure-section.md` |
| 列表 | `layout-sections/list-section.md` |
| 列表卡片 | `layout-sections/list-card-section.md` |
| 查询区 | `layout-sections/query-section.md` |
| 工具栏 | `layout-sections/toolbar-section.md` |
| 目录树 | `layout-sections/tree-structure-section.md` |
| 锚点 | `layout-sections/anchor-section.md` |
| 弹层 | `layout-sections/dialog-section.md` |
| 独立页判定 | `independent-pages/das-detail-page-check.md` |
| 独立页流程 | `independent-pages/detail-page-flow.md` |

### 4.4 归属 **`das-field-validation-rules`**（`regex-reference/`）

每个文件一条格式参考，均为 **Guide**；入口说明见同目录内 `regex-reference/README.md`（仍属指南索引，非 Skill）。

`administrative-licence-doc-number-cn.md` · `asn-bgp.md` · `bank-card-number.md` · `date-iso-yyyy-mm-dd.md` · `datetime-iso.md` · `domain-name.md` · `email.md` · `foreign-permanent-resident-id.md` · `gb-t-2260-division-code.md` · `geographic-coordinates-wgs84.md` · `government-procurement-project-code-cn.md` · `government-service-order-no-cn.md` · `hk-mo-mainland-travel-permit.md` · `icp-filing-number-cn.md` · `identity-card.md` · `ipv4-cidr.md` · `ipv4.md` · `ipv6.md` · `landline-phone.md` · `license-plate-cn.md` · `mac-address.md` · `md5-hex.md` · `mobile-phone.md` · `mps-public-security-filing-cn.md` · `official-document-wenhao-cn.md` · `organization-code.md` · `passport-cn.md` · `port-number.md` · `postal-code-cn.md` · `semver-loose.md` · `sha256-hex.md` · `taiwan-mainland-travel-permit.md` · `taxpayer-identification-number-cn.md` · `unified-social-credit-code.md` · `url.md` · `uuid.md`

根路径：`.cursor/skills/das-requirement-delivery/das-requirement-embed-skills/das-field-validation-rules/regex-reference/`

### 4.5 归属 **`das-ui-design-standard` / `das-module-design-spec`**（条文对照）

前缀：`.cursor/skills/das-code-generation/das-platform-design-specs/system-ui-design-spec/`

| 类型 | 文件名 |
|------|--------|
| Guide（现行） | `global-layout.md` |
| Guide（现行） | `business-page-structure.md` |
| Guide（现行） | `component-styles.md` |
| Compat | `ui-design-standards.md` |
| Compat | `functional-module-design-spec.md` |

### 4.6 归属 **`das-whitepaper`**

| 类型 | 路径 |
|------|------|
| Template | `das-acceptance-materials/das-whitepaper/das-whitepaper-template/das-whitepaper-template.md` |

### 4.7 归属 **`das-requirement-to-html`**（脚本与模板说明）

前缀：`.cursor/skills/das-agent-tooling/das-requirement-to-html/`

| 类型 | 相对前缀路径 |
|------|----------------|
| 生成脚本（方案01 单页 HTML） | `build_full_html.py` |
| 内联样式模板说明 | `inline-html-style-template.md` |

定稿确认后的调用门禁见 **`das-requirement-delivery`** 与 **`das-process-guides/version-and-confirmation.md`**；条文以各 **`SKILL.md`** 为准。

---

## 5. 维护说明

- 新增 / 移动 / 重命名 **Skill**（`SKILL.md`）或成为依赖的 **Guide / Template**：同步 **本文件**、**`.cursor/rules/jg-product-rules.mdc`**；若仍维护人机索引，可顺带更新 **`.cursor/skills/**/README.md`**（非必须执行链）。  
- 真源仍为各 **`SKILL.md`** 与 **`jg-product-rules.mdc`**。
