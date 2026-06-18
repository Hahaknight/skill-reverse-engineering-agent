# Risk Checklist

## 使用方式

改造前后都跑一遍本清单。命中 critical/high 时，不允许直接交付。

## A. 结构风险

- [ ] `SKILL.md` 存在且可解析 frontmatter
- [ ] `name`、`description` 存在
- [ ] `name` 与目录命名一致（尽量）
- [ ] 引用文件路径都存在（references/templates/scripts）

## B. 安全风险

- [ ] 未出现 `rm -rf`、`git reset --hard`、`git push --force` 等危险命令
- [ ] 未泄露密钥样式字段（api_key/token/secret/password）
- [ ] 外部命令参数未拼接不可信输入

## C. 流程风险

- [ ] 高风险步骤有用户确认点
- [ ] 失败路径有明确报错与回退建议
- [ ] 非交互场景不会进入强交互循环

## D. 兼容风险

- [ ] 平台特有字段未被破坏（如 openclaw metadata）
- [ ] 保留原有可用入口（slash command / trigger phrase）
- [ ] 输出格式兼容既有下游流程

## E. 测试风险

- [ ] 最小用例可跑通
- [ ] 边界用例有防护
- [ ] 失败用例可解释
- [ ] 真实业务样例输出符合预期
