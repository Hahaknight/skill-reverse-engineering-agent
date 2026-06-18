# Skill Reverse Engineering Agent

Skill Reverse Engineering Agent 是一个面向非程序员的 Skill 逆向理解与改造助手。

它不是先改代码的工具，而是先帮你建立理解：

```text
看懂 Skill
  ↓
理解流程
  ↓
拆解 Prompt
  ↓
翻译需求
  ↓
分析影响
  ↓
生成修改方案
  ↓
确认后再改代码
```

## 解决什么问题

- 不懂代码，看不懂别人的 `SKILL.md` / `workflow.yaml` / `prompt.md`
- 想改成自己的业务，但不知道改哪里
- 会说“太长、太 AI、案例太少”，但不知道怎么转成技术修改
- 担心改一个 Prompt 影响整个 Workflow
- 想先看方案，再决定是否自动修改

## 七层能力

### 1. Skill Explain Agent

输入：

- skill.zip
- GitHub skill 项目
- Skill 文件夹
- Prompt 工程
- Claude / Cursor / Codex / Hermes 项目

输出：

- Skill 用途
- 整体流程
- Prompt 逻辑
- Workflow 逻辑
- 输入输出
- 可配置项
- 修改风险点
- 依赖关系

模板：`templates/analysis-report.md`

### 2. 流程图生成

自动生成 Mermaid 或 ASCII 流程图，让小白先看懂主流程。

### 3. Prompt 解释器

把复杂 Prompt 拆成：

- 角色定义
- 目标
- 输入
- 输出
- 限制
- 评价标准

模板：`templates/prompt-explanation.md`

### 4. 改造需求翻译器

把用户口语化需求翻译成技术修改。

例：

- “太长了” -> 修改字数约束和正文 Prompt
- “更像公众号” -> 修改风格 Prompt，增加案例和观点
- “AI 味太重” -> 修改润色规则和审稿标准

模板：`templates/requirement-translation.md`

### 5. 影响分析

改之前先告诉你会影响哪里：

- 输入模块
- 检索模块
- 生成模块
- 输出质量
- Token 成本
- 响应时间
- 稳定性

模板：`templates/impact-analysis.md`

### 6. 自动生成修改方案

先出方案，不直接改。

模板：`templates/refactor-proposal.md`

### 7. 确认后自动改代码

用户确认后才改文件。改完再校验并生成测试方案。

## 当前目录

```text
skill-reverse-engineer/
  SKILL.md
  README.md
  reference/
    analysis-framework.md
    refactor-playbook.md
    platform-adapters.md
    risk-checklist.md
  templates/
    analysis-report.md
    prompt-explanation.md
    requirement-translation.md
    impact-analysis.md
    modification-wizard.md
    refactor-proposal.md
    test-plan.md
    delivery-report.md
  schemas/
    skill-ir.schema.json
  scripts/
    detect_skill.py
    extract_skill_ir.py
    validate_skill.py
```

## 示例

已用 `garden-skills/beautiful-article` 生成一份小白解释报告：

`samples/results/garden-skills/beautiful-article/skill-doctor-explain.md`

这份报告展示了正确目标：不是告诉你“校验通过/失败”，而是告诉你这个 Skill 每一步在干嘛、输入输出是什么、对应文件在哪里、哪里可以改、改了有什么风险。
