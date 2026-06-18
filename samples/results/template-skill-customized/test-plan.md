# Skill 改造测试方案

## 测试对象

- skill 名称：`template-skill-customized`
- 版本：`1`
- 平台：`generic`

## A. 最小可用测试（Smoke）

1. `detect_skill.py` 能识别为有效 skill 目录
2. `extract_skill_ir.py` 能输出完整 JSON
3. `validate_skill.py` 返回 passed

## B. 边界测试（Edge Cases）

1. 删除 description 字段后校验应报错
2. 增加不存在引用路径时应出现 warning
3. frontmatter 非法格式时应报错

## C. 失败路径测试（Failure）

1. skill 目录缺少 SKILL.md
2. 指向不存在目录运行脚本
3. strict 模式下 warning 升级为 failed

## D. 真实业务场景测试（Business）

1. 输入“我看不懂这个 skill，帮我拆解”能触发理解流程
2. 输入“按我的业务改造这个 skill”能触发先方案后修改

## E. 验收门槛

- [x] frontmatter 校验通过
- [x] 文件引用与脚本路径校验通过
- [x] 风险扫描无 critical 级问题
- [x] 关键业务场景成功率达到 `100%`
