# Skill Doctor Explain Report：beautiful-article

## 1. 一句话解释

这是一个“把网页 URL、PDF、DOCX、Markdown、纯文本或截图素材，改写并设计成一篇可分享的单文件 HTML 长文”的 Skill。

你可以把它理解成：一个“文章编辑 + 网页设计 + 质量审查 + HTML 交付”的自动化工作流。

## 2. Skill 用途

- 它帮你完成：把原始素材变成漂亮、可离线打开、可分享的 HTML 网页文章。
- 它不负责：后台、表单、dashboard、产品原型、通用 Web App。
- 它最核心的价值：不是简单排版，而是把素材整理成有结构、有主题、有视觉层次的文章。

## 3. 整体流程（小白版）

```text
用户提供素材
  ↓
判断是不是文章任务
  ↓
把素材转成 Markdown
  ↓
制定文章计划
  ↓
让用户确认文章类型、主题、版式、配图、封面
  ↓
先做首屏和第一节
  ↓
让用户确认视觉方向
  ↓
生成完整 HTML 文章
  ↓
终审和修复
  ↓
交付 article.html
```

## 4. 流程图

```mermaid
flowchart TD
  Input[用户素材] --> Intake[判断是否进入本 Skill]
  Intake --> Source[素材转 Markdown]
  Source --> Plan[制定文章计划]
  Plan --> Checkpoint1[确认文章类型和视觉方向]
  Checkpoint1 --> FirstSpread[制作首屏和第一节]
  FirstSpread --> Checkpoint2[确认首屏效果]
  Checkpoint2 --> Build[生成完整文章]
  Build --> Review[终审]
  Review --> Repair[必要时修复]
  Repair --> Delivery[交付 HTML 文章]
```

## 5. 分步骤解释

### 步骤 1：判断是否适合使用这个 Skill

- **这一步在干嘛**：判断用户要的是文章，还是网页应用。
- **输入**：用户给的 URL、PDF、DOCX、文本、截图或文章材料。
- **输出**：是否进入 Beautiful Article 流程。
- **对应文件**：`SKILL.md`
- **可改方向**：如果你想让它支持“小红书图文”或“公众号文章”，这里要先改任务边界。

### 步骤 2：素材转 Markdown

- **这一步在干嘛**：把任意来源统一整理成 `source/source.md`。
- **输入**：URL、PDF、DOCX、Markdown、纯文本、截图。
- **输出**：`source/source.md`、`source/extraction-notes.md`。
- **对应文件**：
  - `references/source-to-markdown.md`
  - `scripts/source-to-markdown.py`
  - `scripts/source-to-markdown-markitdown.py`
- **可改方向**：如果你想增加“飞书文档/微信公众号链接/本地知识库”，主要改这里。

### 步骤 3：制定文章计划

- **这一步在干嘛**：不直接写文章，而是先生成计划。
- **输入**：整理后的 `source.md`。
- **输出**：`plan/plan.md`。
- **对应文件**：
  - `references/plan-template.md`
  - `references/article-types.md`
  - `references/information-density.md`
  - `references/theme-selection.md`
- **可改方向**：如果你想改文章类型、保留比例、主题、结构，就改这一层。

### 步骤 4：第一次用户确认

- **这一步在干嘛**：让用户确认 5 件事：文章类型、主题、版式、配图模式、封面。
- **输入**：文章计划。
- **输出**：用户确认后的方向。
- **对应文件**：`SKILL.md`
- **可改方向**：如果你觉得确认太多，可以合并；如果你怕 AI 自作主张，可以增加确认项。

### 步骤 5：制作首屏和第一节

- **这一步在干嘛**：先做一个小样，验证视觉方向和组件用法。
- **输入**：确认后的计划。
- **输出**：首屏、第一节、一个代表性视觉块。
- **对应文件**：
  - `references/scaffold.md`
  - `references/section-build.md`
  - `references/component-policy.md`
  - `references/raw-policy.md`
- **可改方向**：如果你想让文章更像“公众号封面 + 正文”，主要改首屏和组件策略。

### 步骤 6：生成完整文章

- **这一步在干嘛**：把整篇文章做成 Reacticle 组件结构，再产出 HTML。
- **输入**：确认后的首屏方向、完整 source、文章计划。
- **输出**：完整网页文章。
- **对应文件**：
  - `references/section-build.md`
  - `references/html-output.md`
  - `theme-profiles/*.md`
- **可改方向**：如果你想改文章风格、组件使用比例、图片策略、信息保留比例，主要改这里。

### 步骤 7：终审和修复

- **这一步在干嘛**：从编辑、视觉、技术三个角度检查文章。
- **输入**：完整文章。
- **输出**：`review/final-review.md`、必要时的 `repair-log.md`。
- **对应文件**：
  - `references/review-checklist.md`
  - `references/repair-policy.md`
- **可改方向**：如果你想降低“AI 味”或增加人工审稿标准，主要改终审清单。

### 步骤 8：交付

- **这一步在干嘛**：最终交付 `article.html` 和简短编辑说明。
- **输入**：通过终审的文章。
- **输出**：可分享的单文件 HTML。
- **对应文件**：`references/html-output.md`
- **可改方向**：如果你要公众号 Markdown、PDF、小红书图文，就要增加新的交付格式。

## 6. Prompt 逻辑

这个 Skill 的 Prompt 不是集中在一个 `prompt.md`，而是拆成很多 reference 文件。可以理解成“分阶段 Prompt”。

| Prompt/Reference 文件 | 人话解释 | 输入 | 输出 | 可改方向 |
|---|---|---|---|---|
| `references/source-to-markdown.md` | 教 Agent 怎么把原始素材整理成 Markdown | URL/PDF/DOCX/文本 | `source.md` | 增加素材来源、改提取规则 |
| `references/plan-template.md` | 教 Agent 怎么做文章计划 | `source.md` | `plan.md` | 改文章结构、保留比例、目标读者 |
| `references/article-types.md` | 定义文章类型 | 用户目标 | 文章类型选择 | 增加“公众号”“小红书”等类型 |
| `references/theme-selection.md` | 选择视觉主题 | 文章内容与语气 | 主题建议 | 改成你的品牌风格 |
| `references/component-policy.md` | 规定用哪些组件 | 文章计划 | Reacticle 组件结构 | 改组件边界和排版规则 |
| `references/review-checklist.md` | 终审规则 | 完整文章 | 审稿意见 | 增加“去 AI 味”“公众号感”检查 |

## 7. Workflow 逻辑

- **入口**：`SKILL.md`
- **主线流程**：source → plan → confirm → first spread → confirm → build → review → repair → delivery
- **关键分支**：
  - 如果用户要的是应用，不进入本 Skill。
  - 如果素材复杂/低置信，才启用 Source Reviewer。
  - 如果用户要求 PDF，才读取 `references/pdf-output.md`。
- **人工确认点**：
  - Checkpoint 1：确认文章类型、主题、版式、配图、封面。
  - Checkpoint 2：确认首屏和第一节。
  - Checkpoint 3：确认最终交付。
- **失败处理**：
  - 提取不准：写入 `extraction-notes.md`。
  - 首屏不合格：先修首屏，再继续。
  - 终审失败：最小切片修复。

## 8. 输入输出

- **用户需要提供什么**：URL、PDF、DOCX、Markdown、纯文本、截图或粘贴材料。
- **中间产物**：`source.md`、`plan.md`、首屏样张、review 文件。
- **最终交付物**：`article.html`。

## 9. 可配置项

| 可配置项 | 当前行为 | 修改后影响 | 小白推荐改法 |
|---|---|---|---|
| 文章类型 | longform / tutorial / explainer 等 | 决定信息保留比例和结构 | 增加“公众号长文”类型 |
| 信息保留比例 | 默认长文 100% | 决定文章长短 | 如果嫌长，改成 briefing 或自定义 50%-70% |
| 主题 | tufte / press 等 | 决定视觉风格 | 增加你的品牌主题 |
| 配图模式 | none / user-assets / placeholders / ai-generated | 决定是否有图 | 公众号可改成“封面图 + 正文配图” |
| 确认点 | 3 个硬确认点 | 决定用户控制感 | 不懂代码建议保留 |
| 交付格式 | HTML 为主 | 决定最终产物 | 可新增 Markdown / 公众号格式 / PDF |

## 10. 修改风险点

| 风险点 | 为什么有风险 | 可能影响 | 安全改法 |
|---|---|---|---|
| 删除确认点 | 这个 Skill 很依赖用户确认方向 | AI 可能自作主张 | 只合并低风险确认，不删除关键确认 |
| 改信息保留比例 | 直接影响文章完整度 | 文章变短但信息丢失 | 加“保留核心观点和案例”的规则 |
| 增加 AI 配图 | 需要外部生成能力 | 成本、版权、风格一致性风险 | 先做占位图策略，再接图像工具 |
| 改交付格式 | 当前主产物是 HTML | 可能破坏组件体系 | 新增格式，不替换 HTML 主线 |
| 改脚本 | 涉及文件转换和构建 | 运行失败风险 | 先改 Prompt/Reference，最后改脚本 |

## 11. 依赖关系

- **依赖文件**：`references/*`、`theme-profiles/*`
- **依赖脚本**：`scripts/scaffold.sh`、`scripts/source-to-markdown.py`、`scripts/html-to-pdf.sh`
- **依赖工具/API**：可能依赖 MarkItDown、React/Vite 构建、可选 PDF 工具
- **依赖环境变量**：主流程未强制要求 API key，但若接入 AI 配图或外部服务会新增

## 12. 如果你想改成“公众号文章 Skill”

最适合先改：

1. **文章类型**：新增 `wechat-article`。
2. **风格规则**：在 `references/article-types.md` 或新增 `references/article-types/wechat-article.md`。
3. **输出格式**：新增 Markdown / 公众号 HTML 交付说明。
4. **审稿规则**：在 `references/review-checklist.md` 增加“公众号感、标题吸引力、案例密度、AI 味”。
5. **不要先改脚本**：脚本放最后。
