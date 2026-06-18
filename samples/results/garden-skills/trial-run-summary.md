# garden-skills 试跑总结

来源：`https://github.com/ConardLi/garden-skills`

本次实际发现 `skills/` 下有 5 个 skill，而不是 4 个：

- `web-video-presentation`
- `web-design-engineer`
- `gpt-image-2`
- `kb-retriever`
- `beautiful-article`

## 1. 仓库自带校验

命令：

```bash
npm run validate
```

结果：

- `npm run list` 通过，5 个 skill 均为 `OK`
- `npm run pack:all` 失败
- 失败原因：打包脚本调用系统 `zip`，当前 Windows 环境没有可用 GNU zip
- 结论：这是环境依赖问题，不是 skill 结构失败

作者脚本列出的版本：

| skill | version | repo status |
|---|---:|---|
| `beautiful-article` | `0.1.0` | OK |
| `gpt-image-2` | `1.0.4` | OK |
| `kb-retriever` | `1.0.1` | OK |
| `web-design-engineer` | `1.2.2` | OK |
| `web-video-presentation` | `1.2.2` | OK |

## 2. 本地逆向工具链试跑

每个 skill 均完成：

- `detect_skill.py`
- `extract_skill_ir.py`
- `validate_skill.py`

结果文件位于：

```text
samples/results/garden-skills/<skill>/
  detect.json
  ir.json
  validate.json
```

## 3. 校验结果

| skill | detect | IR 抽取 | 静态校验 | 主要告警 |
|---|---|---|---|---|
| `web-video-presentation` | generic | 成功 | warning | 运行时工作文件缺失提示、`rm -rf` 示例命令、API key/token 关键词 |
| `web-design-engineer` | generic | 成功 | warning | `brand-spec.md` 属于用户项目运行时文件、token 关键词 |
| `gpt-image-2` | generic | 成功 | warning | API key 关键词；脚本目录存在 |
| `kb-retriever` | generic | 成功 | warning | `data_structure.md` 属于用户知识库约定文件、token 关键词 |
| `beautiful-article` | generic | 成功 | warning | `source.md` / `extraction-notes.md` 属于运行时产物、token 关键词 |

## 4. 重要发现

### 4.1 仓库实际有 5 个 skill

README 的安装文案里写“all four skills”，但当前 `skills/` 目录实际包含 5 个。试跑时按实际目录全量跑了 5 个。

### 4.2 当前平台识别仍以 generic 为主

这批 skill 都是 Agent Skills 标准格式，且并没有强平台专属 frontmatter。因此检测器统一判为 `generic` 是合理结果。

后续可把 `manifest.json`、`.claude-plugin/marketplace.json`、README compatibility 信息纳入识别，提高 `claude-code/cursor/codex` 置信度。

### 4.3 风险检查抓到了一个值得保留的真实风险

`web-video-presentation/SKILL.md` 中存在：

```bash
rm -rf presentation/src/chapters/01-example
```

上下文是删除脚手架 demo 章节，不是恶意命令。但对非技术用户来说，这类命令必须要求二次确认，不能直接自动执行。

### 4.4 引用校验需要区分“skill 包文件”和“运行时工作文件”

以下路径不一定是 skill 包缺文件，而是运行时由用户提供或生成：

- `brand-spec.md`
- `data_structure.md`
- `source.md`
- `source.en.md`
- `source.zh.md`
- `extraction-notes.md`
- `article.md`
- `outline.md`
- `script.md`

本次已优化 `validate_skill.py`，减少了对 `<id>`、`*.md`、示例命令、子目录引用的误报。

## 5. 结论

- 5 个 skill 的 `SKILL.md` 结构都能解析。
- 5 个 skill 都能成功抽取统一 IR。
- 仓库自带 `list` 校验全部 OK。
- 仓库自带完整 `validate` 卡在 Windows 缺少 `zip`，属于环境问题。
- 本地风险校验没有发现 frontmatter 级错误，但对运行时文件、敏感关键词和危险命令给出 warning。

## 6. 下一步建议

- 给 `validate_skill.py` 增加“运行时工作文件 allowlist”，避免把预期生成文件当成缺失引用。
- 给 `detect_skill.py` 增加 `manifest.json` / `.claude-plugin` 支持。
- 对 `web-video-presentation` 增加专门规则：命中 `rm -rf` 时必须输出“人工确认后执行”。
