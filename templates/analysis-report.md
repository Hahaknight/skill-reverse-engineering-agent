# Skill Doctor Explain Report

## 1. 一句话解释

这是一个 `{{skill_type}}` Skill。它的作用是：`{{plain_goal}}`。

适合人群：`{{target_user}}`

典型使用场景：`{{usage_scene}}`

## 2. Skill 用途

- 它帮你完成：{{main_job}}
- 它不负责：{{out_of_scope}}
- 它最核心的价值：{{core_value}}

## 3. 整体流程（小白版）

```text
{{input_name}}
  ↓
{{step_1_name}}
  ↓
{{step_2_name}}
  ↓
{{step_3_name}}
  ↓
{{output_name}}
```

## 4. 流程图（Mermaid）

```mermaid
flowchart TD
  Input["{{input_name}}"] --> Step1["{{step_1_name}}"]
  Step1 --> Step2["{{step_2_name}}"]
  Step2 --> Step3["{{step_3_name}}"]
  Step3 --> Output["{{output_name}}"]
```

## 5. 分步骤解释

### 步骤 1：{{step_1_name}}

- **这一步在干嘛**：{{step_1_plain}}
- **输入**：{{step_1_input}}
- **输出**：{{step_1_output}}
- **对应文件**：`{{step_1_file}}`
- **用到的 Prompt / Workflow**：`{{step_1_prompt_or_workflow}}`
- **这里能不能改**：{{step_1_changeable}}

### 步骤 2：{{step_2_name}}

- **这一步在干嘛**：{{step_2_plain}}
- **输入**：{{step_2_input}}
- **输出**：{{step_2_output}}
- **对应文件**：`{{step_2_file}}`
- **用到的 Prompt / Workflow**：`{{step_2_prompt_or_workflow}}`
- **这里能不能改**：{{step_2_changeable}}

### 步骤 3：{{step_3_name}}

- **这一步在干嘛**：{{step_3_plain}}
- **输入**：{{step_3_input}}
- **输出**：{{step_3_output}}
- **对应文件**：`{{step_3_file}}`
- **用到的 Prompt / Workflow**：`{{step_3_prompt_or_workflow}}`
- **这里能不能改**：{{step_3_changeable}}

## 6. Prompt 逻辑

| Prompt 文件 | 人话解释 | 输入 | 输出 | 可改方向 |
|---|---|---|---|---|
| `{{prompt_1_file}}` | {{prompt_1_plain}} | {{prompt_1_input}} | {{prompt_1_output}} | {{prompt_1_change}} |
| `{{prompt_2_file}}` | {{prompt_2_plain}} | {{prompt_2_input}} | {{prompt_2_output}} | {{prompt_2_change}} |
| `{{prompt_3_file}}` | {{prompt_3_plain}} | {{prompt_3_input}} | {{prompt_3_output}} | {{prompt_3_change}} |

## 7. Workflow 逻辑

- **入口**：`{{workflow_entry}}`
- **主线流程**：{{workflow_mainline}}
- **关键分支**：{{workflow_branches}}
- **人工确认点**：{{confirmation_points}}
- **失败处理**：{{failure_handling}}

## 8. 输入输出

- **用户需要提供什么**：{{required_inputs}}
- **Skill 会生成什么**：{{generated_outputs}}
- **中间产物**：{{intermediate_outputs}}
- **最终交付物**：{{final_outputs}}

## 9. 可配置项

| 可配置项 | 当前值/默认行为 | 修改后会影响什么 | 推荐给小白的改法 |
|---|---|---|---|
| {{config_1}} | {{config_1_current}} | {{config_1_impact}} | {{config_1_suggestion}} |
| {{config_2}} | {{config_2_current}} | {{config_2_impact}} | {{config_2_suggestion}} |
| {{config_3}} | {{config_3_current}} | {{config_3_impact}} | {{config_3_suggestion}} |

## 10. 修改风险点

| 风险点 | 为什么有风险 | 可能影响 | 安全改法 |
|---|---|---|---|
| {{risk_1}} | {{risk_1_reason}} | {{risk_1_impact}} | {{risk_1_safe_change}} |
| {{risk_2}} | {{risk_2_reason}} | {{risk_2_impact}} | {{risk_2_safe_change}} |
| {{risk_3}} | {{risk_3_reason}} | {{risk_3_impact}} | {{risk_3_safe_change}} |

## 11. 依赖关系

- **依赖文件**：{{dependency_files}}
- **依赖脚本**：{{dependency_scripts}}
- **依赖工具/API**：{{dependency_tools}}
- **依赖环境变量**：{{dependency_env}}

## 12. 最适合先改哪里

如果你不懂代码，优先按这个顺序改：

1. **输出风格**：{{first_change_style}}
2. **输出长度**：{{second_change_length}}
3. **输出格式**：{{third_change_format}}
4. **工作流步骤**：{{fourth_change_workflow}}
5. **脚本或 API**：最后再改，因为风险最高
