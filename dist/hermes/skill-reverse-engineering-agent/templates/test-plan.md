# Skill 改造测试方案

## 测试对象

- skill 名称：`{{skill_name}}`
- 版本：`{{version}}`
- 平台：`{{platform}}`

## A. 最小可用测试（Smoke）

1. `{{smoke_case_1}}`
2. `{{smoke_case_2}}`
3. `{{smoke_case_3}}`

预期结果：核心流程可跑通，不报结构错误。

## B. 边界测试（Edge Cases）

1. `{{edge_case_1}}`
2. `{{edge_case_2}}`
3. `{{edge_case_3}}`

预期结果：对缺失输入、异常格式、超长描述有明确处理。

## C. 失败路径测试（Failure）

1. `{{failure_case_1}}`
2. `{{failure_case_2}}`
3. `{{failure_case_3}}`

预期结果：失败时给出可操作报错，不出现静默失败。

## D. 真实业务场景测试（Business）

1. `{{business_case_1}}`
2. `{{business_case_2}}`

预期结果：输出内容与业务术语、流程约束一致。

## E. 验收门槛

- [ ] frontmatter 校验通过
- [ ] 文件引用与脚本路径校验通过
- [ ] 风险扫描无 critical 级问题
- [ ] 关键业务场景成功率达到 `{{target_pass_rate}}`
