# FS Client Research · DeepSeek

[Toolkit 首页 / Toolkit home](../README.md) · [完整更新记录 / Full changelog](CHANGELOG.md)

看懂一家金融机构的业务、团队和人才需求，为客户沟通与寻访做准备。

Understand a financial institution’s business, teams and talent needs before a client meeting or search.

**[下载当前版本 ZIP / Download the current ZIP](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/fs-client-research-2026.12.07/fs-client-research.zip)**



## 为什么做这个工具 / Why this tool exists

公司品牌和业务介绍只能回答一部分问题。猎头还需要知道：哪些团队实际做什么，区域之间怎样分工，哪些经历值得进一步了解。这个工具把公司研究、限定范围的人员 Mapping 和后续分析放在同一条工作流程中。

A company name and business overview tell a recruiter only so much. You also need to understand what teams do, how work differs by location and which experience may be relevant. This tool brings company research, scoped people mapping and analysis of the findings into one workflow.

## 什么时候用 / When to use it

适合客户拜访前准备、进入新的金融业务领域，或需要重新理解客户团队时使用。只问一个概念或查一段已有资料时，可以缩小任务，不必每次都做完整研究。

Use it to prepare for a client meeting, explore an unfamiliar financial business or reassess a client team. A narrow question about a concept or existing document can stay a narrow task; it does not require a full research exercise.

## 需要提供什么 / What to provide

- 公司名称、关注地区、研究用途和资料截止日期。
  The company, locations, research purpose and information cutoff date.
- 重点业务或团队，以及已获授权使用的公司资料、访谈记录和已有研究。
  Priority businesses or teams, plus company material, interview notes and research you are authorised to use.
- 人员 Mapping 的范围，以及是否允许补充公开资料。
  The scope of people mapping and whether additional public research is permitted.

## 会得到什么 / What you receive

- 公司业务与区域分工的解释，附主要依据。
  An explanation of the business and regional responsibilities, with supporting sources.
- 约定范围内的团队与人员 Mapping，以及 Mapping 之后的业务和人才分析。
  A team and people map within the agreed scope, followed by analysis of what it means for the business and talent search.
- 对客户沟通、来源团队选择的启发，以及仍需核实的问题。
  Implications for client conversations and source teams, with questions that remain open.

## 工作流程 / Workflow

1. **确定研究范围 / Set the scope**
   明确公司、地区、用途和重点团队。
   Define the company, locations, purpose and teams.

2. **核对已有资料 / Review existing material**
   先读现有研究，检查来源与日期。
   Check the available research, sources and dates.

3. **梳理业务与人员 / Map businesses and people**
   围绕重点业务做限定范围的 Mapping。
   Map people within the agreed business scope.

4. **解释人才启发 / Explain search implications**
   分析团队分工、工作关系和寻访意义。
   Connect team responsibilities to sourcing decisions.

5. **交付并校准 / Deliver and refine**
   给出依据、缺口及下一次客户沟通问题。
   Show evidence, gaps and questions for the client.

![中文流程 / Chinese workflow](assets/fs-client-research.zh.png)

![英文流程 / English workflow](assets/fs-client-research.en.png)

## 使用示例 / Example

虚构教学示例，并非实际运行结果。Fictional teaching example, not an actual run result.

> 教学示例：我准备拜访虚构的 A 资管公司，重点了解其香港股票投资团队。请依据所附资料梳理业务、团队和人才来源，标明未知信息。

> Teaching example: I am meeting fictional firm A Asset Management to discuss its Hong Kong equities team. Use the supplied material to explain the business, teams and possible talent sources. Identify what is unknown.

应看到这样的结构：业务与地区分工 → 已有证据支持的团队和人员表 → 对寻访的启发 → 向客户核实的问题。若资料未说明汇报关系，应写“待核实”，不能补成完整组织架构。

Expected structure: business and regional responsibilities → sourced team and people map → implications for the search → questions for the client. If reporting lines are not documented, mark them as unconfirmed rather than completing an organisation chart.

## 使用边界 / Boundaries

人员 Mapping 只覆盖约定范围，不代表全公司员工普查。公司层面的判断也不能直接替代对某位候选人的判断。

People mapping covers the agreed scope, not every employee. A finding about a company does not establish whether an individual candidate is suitable.

运行准备：这是供 DeepSeek API 配套运行程序加载的 Skill 包。仅下载 ZIP 不会启动研究；还需配置 API、运行程序和获授权的资料工具。API 推理流程不依赖 Codex，但不会因此自动获得浏览器、ATS 或其他数据权限。

Before you run it: this is a Skill package for a compatible DeepSeek API runner. Downloading the ZIP does not start a task. You also need the API configuration, runner and authorised data tools. The API reasoning workflow does not depend on Codex; it does not automatically gain browser, ATS or other data access.

## 当前版本说明 / Current version notes

当前下载包沿用 FS Client Research 2.0.3 的业务方法。本轮包内补充了运行说明：需要配套运行程序；后台任务管理、业务保存委派和完成回调尚未接通。此次发布页基线另行改写中英文介绍并增加流程图，未改动 Skill 包，也未验证新的研究效果。

The current package retains the business method from FS Client Research 2.0.3. Its latest package change clarifies that a compatible runner is required; background task management, delegated business saving and completion callbacks are not connected. This separate page baseline rewrites the Chinese and English descriptions and adds workflow diagrams. It does not change the Skill package or demonstrate improved research results.

来源方法 / Source method: 2.0.3 · DeepSeek runtime: 1.2.1-local.1 · 页面基线 / Page baseline: 1.1.0

ZIP SHA-256: `3b919c450c206c815d31e74935d94f9b596f690c2ea965d57125e1ec2052696e`

## 最近的文档更新 / Latest documentation update

2026-12-07 · 2026.12.07-docs.2

本工具的目录已直接移到 Toolkit 根目录，介绍、使用说明、更新记录和流程图集中在这里。原来的 skills 中间层已移除，页面导航和图片链接已相应更新。执行指令、配套代码与已发布 ZIP 没有变化，无需重新下载。

This tool now has its own folder directly under the Toolkit root, containing its description, usage guide, update history and workflow diagrams. The intermediate skills directory has been removed, and navigation and image links have been updated. Instructions, supporting code and published ZIP files are unchanged; no new download is needed.

[查看完整更新记录 / Read the full changelog](CHANGELOG.md)
