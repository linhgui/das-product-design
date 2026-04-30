---
name: das-example-data-time
description: 示例数据时间规范：更新或生成示例数据时，先获取当前时间，再基于当前时间生成示例数据；使用公共工具 exampleDataTimeUtils。Use when generating or updating example/mock data, sample data, or any time fields in data files for the data security supervision platform.
---

# 示例数据时间规范

在网络安全项目中，凡**生成或更新示例数据、模拟数据、样本数据**时，时间字段必须遵循本规范。

## 要求

1. **先获取当前时间**：在生成示例数据前，先获取当前时间（如 `new Date()` 或使用公共工具 `getNow()`）。
2. **基于当前时间生成**：所有时间字段（创建时间、更新时间、上报时间、发现时间、审批时间等）应基于当前时间做**相对偏移**生成，不得使用写死的历史日期（如固定写 2024-12-01）。
3. **时间范围**：示例时间与当前时间**接近**，建议相差**不超过 3 个月**。例如当前为 2025 年 3 月，则示例时间宜在 2024 年 12 月～2025 年 3 月之间。
4. **使用公共工具**：统一使用项目公共工具 **`src/utils/exampleDataTimeUtils.js`** 进行日期计算与格式化，避免在各数据文件中重复实现。

## 公共工具说明

| 方法 | 说明 |
|------|------|
| `getNow()` | 获取当前时间 `Date` |
| `formatDateTime(date)` | 格式化为 `YYYY-MM-DD HH:mm:ss` |
| `addDays(date, days)` | 日期加减天数，返回新 `Date` |
| `addHours(date, hours)` | 日期加减小时 |
| `addMinutes(date, minutes)` | 日期加减分钟 |
| `dateToYmd(date)` | 转为 `YYYYMMDD` 字符串（用于编号等） |
| `createExampleTimeBuilder()` | 返回 `{ now, fmt, addDays, addHours, ymd }`，便于在数据文件中一次生成多个相对时间 |

## 使用示例

```javascript
// 在示例数据文件中
import { createExampleTimeBuilder } from '@/utils/exampleDataTimeUtils'

const t = createExampleTimeBuilder()
const now = t.now
const d2 = t.addDays(now, -2)   // 2 天前
const d1 = t.addDays(now, -1)   // 1 天前

// 生成示例记录
const exampleRecord = {
  id: `EVT${t.ymd(d2)}001`,
  reportTime: t.fmt(d2),
  discoverTime: t.fmt(t.addHours(d2, -1)),
  createTime: t.fmt(d2),
  updateTime: t.fmt(d2)
}
```

## 与代码生成规范的关系

本规范与 **das-code-generation** 中「示例数据 - 时间要求」一致；生成代码时若涉及示例数据时间，应同时遵循本 skill 并引用 `exampleDataTimeUtils.js`。
