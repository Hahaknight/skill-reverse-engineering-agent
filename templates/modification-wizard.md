# 修改向导

像装修房子一样，不问技术问题，先问你想改哪里。

## 第 1 步：你想改什么

请选择一个主目标：

- [ ] 风格：更公众号、更专业、更口语、更像人写
- [ ] 字数：更短、更长、更精简、更完整
- [ ] 输出格式：改成文章、表格、报告、卡片、脚本
- [ ] 工作流：增加/删除某个步骤
- [ ] 数据源：增加联网搜索、本地知识库、文件读取
- [ ] 自动化程度：更自动，或每一步都让我确认

## 第 2 步：翻译成技术修改

| 选择 | 技术修改方向 | 常见文件 |
|---|---|---|
| 风格 | 修改 system prompt / style prompt | `prompt.md`, `draft.md`, `style.md` |
| 字数 | 修改长度约束和输出规则 | `draft.md`, `config.json` |
| 输出格式 | 修改模板和 schema | `template.md`, `output.md`, `schema.json` |
| 工作流 | 修改步骤编排 | `workflow.yaml`, `SKILL.md` |
| 数据源 | 增加工具调用和输入模块 | `workflow.yaml`, `tools/*`, `scripts/*` |
| 自动化程度 | 增删确认点 | `SKILL.md`, `workflow.yaml` |

## 第 3 步：生成方案前必须确认

- 你最想保留原 skill 的哪部分：{{keep_part}}
- 你最不能接受的结果：{{bad_result}}
- 是否允许改脚本代码：{{allow_code_change}}
- 是否允许新增依赖：{{allow_dependency}}

## 第 4 步：输出修改方案

使用 `templates/refactor-proposal.md`，只出方案，不直接改。
