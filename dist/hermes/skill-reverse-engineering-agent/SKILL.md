---
name: skill-reverse-engineering-agent
description: "Use when the user needs to understand, explain, diagram, customize, or safely refactor third-party Agent Skills, Prompt projects, or Workflow files."
version: 1.0.0
author: Personal
license: MIT
platforms: [windows, macos, linux]
metadata:
  hermes:
    tags: [skills, reverse-engineering, prompts, workflow, refactoring, non-programmer]
    category: software-development
    related_skills: [hermes-agent-skill-authoring]
---

# Skill Reverse Engineering Agent

## Overview

This skill helps non-programmers understand and customize third-party Agent Skills.

It does not start by editing files. It first explains what the skill does, diagrams the workflow, translates prompt logic into plain language, turns vague user feedback into technical change requests, analyzes impact, and only then proposes edits.

Core sequence:

```text
Analyze
  ↓
Explain
  ↓
Diagram
  ↓
Prompt Explanation
  ↓
Requirement Translation
  ↓
Impact Analysis
  ↓
Refactor Proposal
  ↓
User Confirmation
  ↓
Code/File Edits
```

## When to Use

Use this skill when the user says things like:

- "Help me understand this skill."
- "What does this GitHub skill do?"
- "I cannot understand this prompt or workflow."
- "I want to adapt this skill to my own business."
- "The output is too long / too AI-like / has too few examples."
- "Tell me where to modify it and what the risks are."

Do not use this skill for normal code review unless the goal is specifically to understand or refactor an Agent Skill, Prompt project, or Workflow package.

## Procedure

### 1. Locate the Skill

Accept any of these inputs:

- `skill.zip`
- GitHub repository
- local skill folder
- prompt project
- workflow project
- Claude/Cursor/Codex/Hermes skill folder

Identify the likely entry files:

- `SKILL.md`
- `README.md`
- `workflow.yaml` / `workflow.yml`
- config or manifest files
- `prompts/`
- `references/`
- `templates/`
- `scripts/`

Optional helper commands:

```bash
python scripts/detect_skill.py --path "<skill_dir>" --json
python scripts/extract_skill_ir.py --path "<skill_dir>" --pretty
```

### 2. Produce the Skill Explain Report

Use `templates/analysis-report.md`.

The report must explain:

- Skill purpose
- Overall workflow
- Prompt logic
- Workflow logic
- Inputs and outputs
- Configurable options
- Modification risk points
- Dependencies

Always explain files in plain language. Do not just say "read workflow.yaml"; say what that file controls.

### 3. Generate a Flowchart

Generate a simple Mermaid diagram first:

```mermaid
flowchart TD
  A[Input] --> B[Prompt or Step 1]
  B --> C[Prompt or Step 2]
  C --> D[Final Output]
```

For complex skills, add a second detailed diagram.

### 4. Explain Core Prompts

For each important prompt or reference file, use `templates/prompt-explanation.md`.

Break it into:

- Role definition
- Goal
- Input
- Output
- Constraints
- Evaluation criteria
- Key sentences
- Safe modification points

### 5. Translate User Requirements

If the user says something vague, translate it into technical changes before proposing edits.

Examples:

- "Too long" -> change output length constraints and draft prompt.
- "More like a WeChat article" -> change system/style prompt, add case density and stronger opinions.
- "Too AI-like" -> change wording rules, remove template tone, add human editing checks.
- "Add web search" -> add retrieval/input module, fact checking, cost and latency analysis.

Use `templates/requirement-translation.md`.

### 6. Analyze Impact

Before any refactor proposal, use `templates/impact-analysis.md`.

Explain effects on:

- input modules
- prompt modules
- workflow steps
- output quality
- output length
- context cost
- response time
- stability
- user control

### 7. Propose Changes

Use `templates/refactor-proposal.md`.

The proposal must include:

- modules to modify
- files to modify
- what to add
- what to remove or weaken
- expected effect
- risks
- rollback plan
- user confirmation points

Do not modify files before the user confirms.

### 8. Edit Only After Confirmation

After explicit confirmation:

1. Apply minimal local changes.
2. Prefer prompt/template changes before workflow changes.
3. Prefer workflow changes before script changes.
4. Run validation:

```bash
python scripts/validate_skill.py --path "<skill_dir>" --json
```

5. Produce `templates/test-plan.md` and `templates/delivery-report.md`.

## Common Pitfalls

- Do not turn this into a pure linter. The main value is explanation and guided customization.
- Do not start with code edits. Start with explanation.
- Do not show only file names. Explain what each file does.
- Do not treat vague user feedback as obvious. Translate it first.
- Do not skip impact analysis before changing workflow or scripts.
- Do not remove user checkpoints unless the user explicitly asks for more automation.

## Verification Checklist

- [ ] The user can explain what the target skill does in one sentence.
- [ ] The report contains a workflow diagram.
- [ ] Core prompts are translated into plain language.
- [ ] Vague user requirements are mapped to concrete files/modules.
- [ ] Impact analysis is produced before the refactor proposal.
- [ ] No files are modified before user confirmation.
- [ ] Validation and a test plan are produced after edits.
