# Talent Mapping · DeepSeek

[Toolkit 首页 / Toolkit home](../README.md) · [完整更新记录 / Full changelog](CHANGELOG.md)

把分散的人员资料整理成有依据、可核对的团队人才图谱。

Turn scattered people records into a sourced team map that a recruiter can check and use.

**[下载当前版本 ZIP / Download the current ZIP](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/talent-mapping-2026.12.07/talent-mapping.zip)**



## 为什么做这个工具 / Why this tool exists

名单里的重复姓名、过期职位和模糊经历会影响寻访判断。这个工具把身份、工作内容和时间放在一起核对，帮助猎头看清已经掌握哪些人、还有哪些空白。

Duplicate names, outdated roles and unclear work histories can distort a search. This tool checks identity, actual work and timing together, so recruiters can see whom they have covered and where the gaps remain.

## 什么时候用 / When to use it

适合梳理指定公司或团队、接续已有 Mapping，或整理多来源人员资料时使用。

Use it to map a named company or team, continue an existing mapping exercise or reconcile people records from several sources.

## 需要提供什么 / What to provide

- 公司、团队、地区与时间范围，以及此次 Mapping 的用途。
  The company, teams, locations, time period and purpose of the mapping exercise.
- 已获授权的 ATS 记录、职业资料、网页或已有名单。
  Authorised ATS records, professional profiles, web material or existing lists.
- 必须保留的原始字段、已知疑点，以及是否允许补充检索。
  Fields that must be preserved, known uncertainties and permission for any additional research.

## 会得到什么 / What you receive

- 去重后的人员与职能表，保留身份、实际工作、时间和来源依据。
  A deduplicated people and function table with identity, actual work, dates and supporting sources.
- 明确区分在职、历史任职、实习、非雇佣关系及尚不确定的记录。
  Clear distinctions between current employment, past employment, internships, non-employment relationships and uncertain records.
- 已覆盖范围、资料缺口和有依据的下一步核实建议。
  Coverage, evidence gaps and justified next steps for verification.

## 工作流程 / Workflow

1. **界定 Mapping 范围 / Set the mapping scope**
   明确公司、团队、地区和时间。
   Define the company, teams, locations and dates.

2. **读完整授权资料 / Read the authorised material**
   保留经历上下文，区分未读与不存在。
   Keep work-history context; track what is unread.

3. **核实身份并去重 / Check identities and duplicates**
   核对同名记录和重复来源。
   Resolve names and repeated source records.

4. **理解工作与时间 / Understand work and timing**
   确认实际职能及当前或历史关系。
   Check functions and current or past relationships.

5. **交付图谱与缺口 / Deliver the map and gaps**
   说明覆盖范围及下一步核实方向。
   Explain coverage and the next verification steps.

![中文流程 / Chinese workflow](assets/talent-mapping.zh.png)

![英文流程 / English workflow](assets/talent-mapping.en.png)

## 使用示例 / Example

虚构教学示例，并非实际运行结果。Fictional teaching example, not an actual run result.

> 教学示例：请整理虚构公司 C 的上海研究团队，合并所附三份名单。区分当前与历史任职，保留同名待核实项，并说明资料还缺什么。

> Teaching example: reconcile three supplied lists of fictional Company C’s Shanghai research team. Separate current and past roles, retain unresolved same-name records and explain what information is missing.

应看到这样的结构：人员表 → 每人对应的工作、时间与证据 → 未解决的同名或经历冲突 → 覆盖缺口。三份名单出现同一条转载资料，不能算作三份独立佐证。

Expected structure: people table → each person’s work, dates and evidence → unresolved identity or history conflicts → coverage gaps. The same profile copied across three lists is not three independent confirmations.

## 使用边界 / Boundaries

查到的人数不代表团队总人数。除非另有授权，任务不自动扩展为联系方式查找，也不自动写回 ATS 或数据库。

The number of people found is not the team’s total headcount. Unless separately authorised, the task does not expand into contact research or write records back to an ATS or database.

运行准备：这是供 DeepSeek API 配套运行程序加载的 Skill 包。仅下载 ZIP 不会启动研究；还需配置 API、运行程序和获授权的资料工具。API 推理流程不依赖 Codex，但不会因此自动获得浏览器、ATS 或其他数据权限。

Before you run it: this is a Skill package for a compatible DeepSeek API runner. Downloading the ZIP does not start a task. You also need the API configuration, runner and authorised data tools. The API reasoning workflow does not depend on Codex; it does not automatically gain browser, ATS or other data access.

## 当前版本说明 / Current version notes

当前下载包吸收了通用研究中的方法改进：完整理解经历，区分资料未读取与信息不存在，检查来源是否独立，并让下一步检索围绕具体证据缺口展开。这些是已写入的方法要求；实际质量、时间和成本改善仍需结合使用记录判断。

The current package incorporates research-method updates: read work histories in context, distinguish unread material from absent information, check source independence and choose follow-up research around specific evidence gaps. These are documented method changes; any improvement in quality, time or cost still needs evidence from actual use.

来源方法 / Source method: 1.4.8 · DeepSeek runtime: 1.2.1-local.1 · 页面基线 / Page baseline: 1.1.0

ZIP SHA-256: `9184f40a6af09ac98912bfbb93d36ce01f9b1c91e5a7b4d5d5884cfcf0bb0eb1`

公开发布适配 / Public packaging: 2026.12.07-public.1。清理原宿主本地路径；研究方法和输入要求不变。Source-host local paths have been removed; the research method and required inputs are unchanged.

## 最近的文档更新 / Latest documentation update

2026-12-07 · 2026.12.07-docs.2

本工具的目录已直接移到 Toolkit 根目录，介绍、使用说明、更新记录和流程图集中在这里。原来的 skills 中间层已移除，页面导航和图片链接已相应更新。执行指令、配套代码与已发布 ZIP 没有变化，无需重新下载。

This tool now has its own folder directly under the Toolkit root, containing its description, usage guide, update history and workflow diagrams. The intermediate skills directory has been removed, and navigation and image links have been updated. Instructions, supporting code and published ZIP files are unchanged; no new download is needed.

[查看完整更新记录 / Read the full changelog](CHANGELOG.md)
