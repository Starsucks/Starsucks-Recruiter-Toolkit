# FS Case Research · DeepSeek

[Toolkit 首页 / Toolkit home](../README.md) · [完整更新记录 / Full changelog](CHANGELOG.md)

把一项金融招聘需求拆成清楚的工作要求、来源公司范围和可执行的寻访方案。

Turn a financial-services search brief into clear work requirements, a source-company universe and a practical search plan.

**[下载当前版本 ZIP / Download the current ZIP](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/fs-case-research-2026.12.07/fs-case-research.zip)**



## 为什么做这个工具 / Why this tool exists

相同职位名称可能对应不同工作。这个工具先理解客户要解决什么问题，再覆盖双方约定的来源公司范围，最后把研究转成可实际使用的检索组合。

The same job title can describe very different work. This tool starts with the problem the client needs to solve, covers the agreed source-company universe and turns the research into search combinations a recruiter can use.

## 什么时候用 / When to use it

适合新职位启动、客户需求还不清楚，或已有寻访方向需要重新校准时使用。

Use it when starting a search, clarifying an incomplete brief or reassessing a sourcing approach.

## 需要提供什么 / What to provide

- JD 或客户 brief，以及已确认的职责、交付物和硬性要求。
  The JD or client brief, with confirmed responsibilities, deliverables and essential requirements.
- 客户业务背景、招聘地区、时间要求和已掌握的资料。
  Client business context, hiring locations, timing and available research.
- 约定的市场与来源公司范围，以及仍待客户确认的假设。
  The agreed market and source-company scope, plus assumptions still awaiting client confirmation.

## 会得到什么 / What you receive

- 客户分析与职位分析，区分已确认要求和待验证假设。
  Client and role analysis that separates confirmed requirements from assumptions.
- 约定范围内完整的来源公司清单、覆盖缺口及排除理由；完成这一层后再排优先级，并区分 Global 与 Local。
  The full source-company list within the agreed scope, with coverage gaps and reasons for exclusions. Priority tiers follow this work; Global and Local sources remain distinct.
- 适用于 LinkedIn、猎聘等平台的具体搜索组合、备用路径和后续验证问题。
  Specific search combinations for platforms such as LinkedIn and Liepin, with fallback routes and questions to verify.

## 工作流程 / Workflow

1. **理解实际工作 / Understand the actual work**
   把职位名称拆成职责、交付物和要求。
   Translate the title into duties and deliverables.

2. **分析客户背景 / Analyse the client context**
   理解业务、团队及招聘问题。
   Understand the business, team and hiring problem.

3. **覆盖来源公司 / Cover the source companies**
   先覆盖约定市场，再确定优先级。
   Cover the agreed market before setting priorities.

4. **制定检索方案 / Build the search plan**
   按平台组合公司、职能和工作关键词。
   Combine company, function and work terms by platform.

5. **反馈与校准 / Review and refine**
   用客户反馈和检索结果检验关键假设。
   Test assumptions against feedback and search results.

![中文流程 / Chinese workflow](assets/fs-case-research.zh.png)

![英文流程 / English workflow](assets/fs-case-research.en.png)

## 使用示例 / Example

虚构教学示例，并非实际运行结果。Fictional teaching example, not an actual run result.

> 教学示例：虚构的 B 银行要招聘一名香港风险岗位负责人。请先核对 JD 中实际工作和硬性要求，再梳理约定市场内的来源公司，并给出 LinkedIn 与猎聘的检索方案。

> Teaching example: fictional Bank B is hiring a risk leader in Hong Kong. Review the actual work and essential requirements in the JD, map source companies across the agreed market, then propose LinkedIn and Liepin searches.

应看到这样的结构：客户为什么招聘 → 这个岗位要完成什么 → 约定市场的来源公司及覆盖缺口 → 优先顺序 → 分平台搜索组合。没有实际运行搜索时，应明确标为建议方案。

Expected structure: why the client is hiring → what the role must deliver → source companies and coverage gaps → priorities → platform-specific searches. Searches that have not been run must be labelled as proposals.

## 使用边界 / Boundaries

少数知名公司不能替代约定范围的完整来源公司清单。公司品牌不等于个人胜任；缺少资料也不等于不符合要求。

A few familiar companies do not constitute full coverage of the agreed universe. Company reputation does not prove individual fit, and missing information does not establish a mismatch.

运行准备：这是供 DeepSeek API 配套运行程序加载的 Skill 包。仅下载 ZIP 不会启动研究；还需配置 API、运行程序和获授权的资料工具。API 推理流程不依赖 Codex，但不会因此自动获得浏览器、ATS 或其他数据权限。

Before you run it: this is a Skill package for a compatible DeepSeek API runner. Downloading the ZIP does not start a task. You also need the API configuration, runner and authorised data tools. The API reasoning workflow does not depend on Codex; it does not automatically gain browser, ATS or other data access.

## 当前版本说明 / Current version notes

当前下载包沿用 FS Case Research 1.2.0 的业务方法。本轮包内只补充运行边界说明，尚未接通后台任务管理、业务保存委派和完成回调。此次文案和流程图更新不会把“建议的搜索方案”表述为“已经完成搜索”。

The current package retains the business method from FS Case Research 1.2.0. Its latest package change only clarifies operating boundaries; background task management, delegated business saving and completion callbacks are not connected. The new page copy and diagrams keep proposed searches distinct from searches that have actually been run.

来源方法 / Source method: 1.2.0 · DeepSeek runtime: 1.2.1-local.1 · 页面基线 / Page baseline: 1.1.0

ZIP SHA-256: `3a53f370d8239732219ffd3e3c26b1364d49286fc8d156228cc5e448b55955a4`

## 最近的文档更新 / Latest documentation update

2026-12-07 · 2026.12.07-docs.2

本工具的目录已直接移到 Toolkit 根目录，介绍、使用说明、更新记录和流程图集中在这里。原来的 skills 中间层已移除，页面导航和图片链接已相应更新。执行指令、配套代码与已发布 ZIP 没有变化，无需重新下载。

This tool now has its own folder directly under the Toolkit root, containing its description, usage guide, update history and workflow diagrams. The intermediate skills directory has been removed, and navigation and image links have been updated. Instructions, supporting code and published ZIP files are unchanged; no new download is needed.

[查看完整更新记录 / Read the full changelog](CHANGELOG.md)
