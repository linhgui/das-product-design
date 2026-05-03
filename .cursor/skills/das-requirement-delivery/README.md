# das-requirement-delivery

需求文档生成与交付的**总控**目录。对外主入口：**[`SKILL.md`](SKILL.md)**（`das-requirement-delivery`）。

- **模板**：[`das-requirement-document/requirement-document-template.md`](das-requirement-document/requirement-document-template.md)  
- **产品设计**：[`das-product-design/SKILL.md`](das-product-design/SKILL.md)  
- **编辑/删除维护**：[`das-edit-delete-ops/SKILL.md`](das-edit-delete-ops/SKILL.md)（与主 Rule 步骤 3 叠加）

## 下挂文档归类（速查） {#das-delivery-guide-index}

| 层级 | 索引 |
|------|------|
| L1 流程与交付治理 | [`das-process-guides/README.md`](das-process-guides/README.md) |
| 页面拆分与章节门禁 | [`das-page-layout-split-skills/README.md`](das-page-layout-split-skills/README.md)（含 **`das-page-layout-split`** · [`SKILL.md`](das-page-layout-split-skills/SKILL.md)） |
| 需求章节嵌入 Skill | [`das-requirement-embed-skills/README.md`](das-requirement-embed-skills/README.md) |

## 执行主线（摘要）

1. 进入 **`das-requirement-delivery`**（`SKILL.md`）。  
2. **先**执行 **`das-page-layout-split`** 全文（含 `layout-sections/`、`independent-pages/` **2.13**）。  
3. 按总控阶段编写正文，按需联动嵌入 skill（角色权限、数据来源、枚举、导入导出等）。  
4. 阶段 4：同步 README/索引/映射；执行 **`pre-delivery-checklist.md`** 并在 `logs/` 留痕；**`requirement-doc-content-check.md` T3**。  
5. 版本与定稿见 **`version-and-confirmation.md`**。

## 关键门禁

- 未完成 **`das-page-layout-split`**，不得写需求正文。  
- **`### 页面结构`** 须含线图；优先复用拆分阶段草稿。  
- 命中目录树、列表卡片、锚点、弹层、列表、查询、工具栏等时，须产出对应独立章节（细则见 `layout-sections/`）。  
- 含导入导出须先走 **`das-import-export-fields`** 确认字段。  
- 未执行交付前清单并 **`logs/`** 留痕，不得宣称需求交付完成。

## 关联

- 代码生成（用户确认后）：`das-code-generation`  
- 对外表述变更：`das-whitepaper` 等验收材料

上级索引：[`../README.md`](../README.md)。
