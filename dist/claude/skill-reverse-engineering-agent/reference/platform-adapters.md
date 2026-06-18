# Platform Adapters

## 设计目标

用统一 IR 承接不同平台 skill，避免每个平台都单独实现整套流程。

## 适配器接口

每个平台适配器建议实现四个能力：

- `detect(path) -> confidence`
- `parse(path) -> partial_ir`
- `write(partial_ir, target_path) -> changed_files`
- `validate(path) -> issues`

## 已规划平台

### cursor

- 识别线索：`SKILL.md`、`disable-model-invocation`、`references/`、`scripts/`
- 重点：description 的“what + when”质量、SKILL 长度控制

### openclaw

- 识别线索：`metadata.openclaw`、`requires.bins/env/config`、`user-invocable`
- 重点：single-line metadata、环境门控与命令注入风险

### claude-code

- 识别线索：`.claude/skills/`、plugin/install 相关说明、SKILL 结构
- 重点：交互式流程与确认点完整性

### codex

- 识别线索：agent 指令文件、工具约束、SKILL 风格 markdown
- 重点：工具权限边界与行为约束

### hermes

- 识别线索：hermes 生态命名、agent 包装层、通用 markdown/yaml skill 包
- 重点：先按 generic 流程处理，后按真实样例迭代 detector 规则

### generic

- 默认兜底：只要存在 `SKILL.md` 就尝试解析，不做平台特有强化

## 适配策略

- MVP 阶段：`cursor/openclaw/generic` 先可用。
- V1 阶段：补齐 `claude-code/codex/hermes` 的定制规则。
- 不识别平台时：仅输出分析与改造方案，不自动改写。
