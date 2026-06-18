---
title: GitHub Skill Sample Set
version: 1
owner: personal
---

# GitHub 样例集（用于逆向分析与改造）

本清单提供 3 个真实开源样例，覆盖简单、中等、复杂三类结构，便于按难度逐步验证本助手。

## Sample 1 - 简单（最小可用）

- 名称：Anthropic Template Skill
- 仓库：`anthropics/skills`
- 文件：`template/SKILL.md`
- URL：[template/SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/template/SKILL.md)
- 结构特征：仅含必需 frontmatter + 最简正文
- 适用验证点：
  - frontmatter 解析
  - name/description 校验
  - 最小流程图生成

## Sample 2 - 中等（长文规则型）

- 名称：Interview Me
- 仓库：`addyosmani/agent-skills`
- 文件：`skills/interview-me/SKILL.md`
- URL：[interview-me/SKILL.md](https://raw.githubusercontent.com/addyosmani/agent-skills/main/skills/interview-me/SKILL.md)
- 结构特征：单文件但内容长，包含步骤、红旗、校验清单
- 适用验证点：
  - workflow 步骤抽取
  - 风险点识别
  - 可改点定位（触发词、流程深度、输出结构）

## Sample 3 - 复杂（多文件+脚本）

- 名称：PDF Skill
- 仓库：`anthropics/skills`
- 入口：`skills/pdf/SKILL.md`
- URL：
  - [pdf/SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/pdf/SKILL.md)
  - [pdf 目录结构 API](https://api.github.com/repos/anthropics/skills/contents/skills/pdf)
- 结构特征：SKILL + reference + forms + scripts 子目录
- 适用验证点：
  - 多文件依赖识别
  - 外部工具/命令风险扫描
  - 改造后关联文件完整性检查

## 采样与分层策略

- 第一步：先跑 Sample 1，确保基础解析稳定。
- 第二步：跑 Sample 2，验证解释能力和流程抽取质量。
- 第三步：跑 Sample 3，验证复杂结构与风险检查闭环。

## 采样通过标准

- 能输出统一 IR，不因平台差异崩溃。
- 能产出中文解释、流程图、可改点地图、风险清单。
- 对复杂样例可识别脚本和外部命令风险，并生成测试建议。
