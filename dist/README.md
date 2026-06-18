# Skill Reverse Engineering Agent - Platform Builds

这里是 `Skill Reverse Engineering Agent` 的平台安装包。

## 包结构

```text
dist/
  claude/
    skill-reverse-engineering-agent/
      SKILL.md
      reference/
      templates/
      schemas/
      scripts/
  hermes/
    skill-reverse-engineering-agent/
      SKILL.md
      reference/
      templates/
      schemas/
      scripts/
  install-claude.ps1
  install-hermes.ps1
  install-all.ps1
```

## Claude Code 安装

运行：

```powershell
powershell -ExecutionPolicy Bypass -File skill-reverse-engineer/dist/install-claude.ps1
```

安装位置：

```text
~/.claude/skills/skill-reverse-engineering-agent/
```

使用方式：

```text
/skill-reverse-engineering-agent
```

或直接对 Claude 说：

```text
用 Skill Reverse Engineering Agent 分析这个 skill 文件夹：<path>
```

## Hermes 安装

运行：

```powershell
powershell -ExecutionPolicy Bypass -File skill-reverse-engineer/dist/install-hermes.ps1
```

安装位置：

```text
~/.hermes/skills/skill-reverse-engineering-agent/
```

使用方式：

```text
/skill-reverse-engineering-agent
```

或直接对 Hermes 说：

```text
Use skill-reverse-engineering-agent to explain this skill folder: <path>
```

## 两个平台都安装

```powershell
powershell -ExecutionPolicy Bypass -File skill-reverse-engineer/dist/install-all.ps1
```

## 验证

安装后，向 Claude 或 Hermes 输入：

```text
用 Skill Reverse Engineering Agent 分析：
skill-reverse-engineer/samples/local/garden-skills/skills/beautiful-article

先不要改代码，只输出：
1. Skill 用途
2. 整体流程图
3. 每一步输入输出
4. Prompt 逻辑
5. Workflow 逻辑
6. 可修改项
7. 修改风险
```

你应该看到小白可读的解释报告，而不是纯校验结果。
