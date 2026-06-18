# Skill Doctor Refactor Playbook

## 核心原则

改代码是最后一步，不是第一步。

正确顺序：

```text
解释 Skill
  ↓
画流程图
  ↓
拆 Prompt
  ↓
翻译需求
  ↓
影响分析
  ↓
修改方案
  ↓
用户确认
  ↓
自动改文件
```

## 1. 需求翻译

用户通常不会说技术需求，而会说感受：

- “太长了”
- “不够公众号”
- “案例太少”
- “太像 AI”
- “我想加联网搜索”
- “能不能自动一点”

必须先翻译成技术修改目标，使用 `templates/requirement-translation.md`。

## 2. 常见需求映射

| 用户原话 | 技术修改目标 | 常见修改位置 | 主要风险 |
|---|---|---|---|
| 太长了 | 降低字数限制，压缩段落结构 | `draft.md`, `output.md`, `config.json` | 信息量下降 |
| 更像公众号 | 修改风格 Prompt，增加观点、案例、叙事 | `system.md`, `style.md`, `draft.md` | 风格变强但事实密度下降 |
| 案例太少 | 增加案例密度规则 | `draft.md`, `examples.md` | 可能编造案例 |
| 太像 AI | 删除模板腔，增加口语和个人判断 | `draft.md`, `polish.md` | 风格不稳定 |
| 增加联网搜索 | 增加检索模块和事实校验步骤 | `workflow.yaml`, `tools/*`, `scripts/*` | Token 成本、速度、真实性风险 |
| 更自动 | 删除或合并确认点 | `SKILL.md`, `workflow.yaml` | 用户控制感下降 |

## 3. 影响分析

修改方案前必须输出 `templates/impact-analysis.md`。

重点分析：

- 影响哪些模块
- 影响哪些文件
- 影响输出质量
- 影响 Token 成本
- 影响响应速度
- 影响稳定性
- 有没有连锁反应

## 4. 修改方案

使用 `templates/refactor-proposal.md`。

方案必须包含：

- 修改模块
- 修改文件
- 修改内容
- 删除什么
- 新增什么
- 预计效果
- 风险
- 回滚方式

## 5. 用户确认

以下情况必须确认：

- 修改 Prompt 主体
- 修改 workflow 步骤
- 修改脚本代码
- 新增依赖
- 新增联网/API/外部工具
- 删除确认点
- 出现危险命令

## 6. 自动修改

确认后才能改。

修改策略：

- 优先改 Prompt 和模板
- 其次改 Workflow
- 最后才改脚本
- 优先局部 patch，不整文件重写

## 7. 修改后检查

运行：

```bash
python scripts/validate_skill.py --path "<skill_dir>" --json
```

再输出：

- `templates/test-plan.md`
- `templates/delivery-report.md`

## 8. 失败处理

- 结构校验失败：阻断交付，先修结构
- 命中危险命令：要求二次确认
- 测试失败：回滚或出修复方案
- 需求不清：回到修改向导，不猜测
