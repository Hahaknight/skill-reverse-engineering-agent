# 改造影响分析

## 修改意图

{{change_intent}}

## 1. 会影响哪些模块

| 受影响模块 | 影响方式 | 严重程度 | 是否需要确认 |
|---|---|---|---|
| {{module_1}} | {{impact_1}} | {{severity_1}} | {{confirm_1}} |
| {{module_2}} | {{impact_2}} | {{severity_2}} | {{confirm_2}} |
| {{module_3}} | {{impact_3}} | {{severity_3}} | {{confirm_3}} |

## 2. 会影响哪些文件

- `{{file_1}}`：{{file_1_impact}}
- `{{file_2}}`：{{file_2_impact}}
- `{{file_3}}`：{{file_3_impact}}

## 3. 会影响哪些体验指标

- **输出质量**：{{quality_impact}}
- **输出长度**：{{length_impact}}
- **响应速度**：{{speed_impact}}
- **Token 成本**：{{token_impact}}
- **稳定性**：{{stability_impact}}
- **用户控制感**：{{control_impact}}

## 4. 连锁反应

```mermaid
flowchart TD
  Change["{{change_node}}"] --> ModuleA["{{module_a}}"]
  Change --> ModuleB["{{module_b}}"]
  ModuleA --> ResultA["{{result_a}}"]
  ModuleB --> ResultB["{{result_b}}"]
```

## 5. 建议改法

- **低风险方案**：{{low_risk_plan}}
- **中风险方案**：{{medium_risk_plan}}
- **不建议方案**：{{bad_plan}}

## 6. 结论

{{impact_conclusion}}
