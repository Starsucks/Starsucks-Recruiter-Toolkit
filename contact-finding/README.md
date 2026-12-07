# Contact Finding · DeepSeek

[Toolkit 首页 / Toolkit home](../README.md) · [完整更新记录 / Full changelog](CHANGELOG.md)

核对候选人的已有联系渠道，并补充其明确公开的职业或学术联系渠道。

Check a candidate’s existing contact channels and supplement them with explicitly published professional or academic channels.

**[下载当前版本 ZIP / Download the current ZIP](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/contact-finding-2026.12.07/contact-finding.zip)**



## 为什么做这个工具 / Why this tool exists

找到一个页面，不等于已经找到并核实联系方式。这个工具先查获授权的已有记录，再核对身份、渠道原值、来源与日期，帮助猎头区分可以确认的信息和仍需核实的线索。

Finding a page is not the same as finding and verifying a contact detail. This tool checks authorised existing records first, then reviews identity, the actual contact value, source and date so recruiters can separate confirmed information from leads that need more work.

## 什么时候用 / When to use it

适合检查现有渠道是否完整、处理过期或冲突记录，或在身份线索明确时补充公开职业联系渠道。

Use it to check the completeness of existing channels, resolve outdated or conflicting records, or research public professional channels when the person’s identity can be established.

## 需要提供什么 / What to provide

- 目标人物、已知身份线索、需要的渠道和使用目的。
  The target person, known identity clues, required channels and intended use.
- 获授权的已有记录，以及允许查询的资料来源。
  Authorised existing records and the sources you permit the task to consult.
- 已有渠道的原值、遮蔽状态或缺失情况；不需要把真实联系方式放进公开示例。
  Existing values and whether they are visible, masked or missing. Public examples do not need real contact details.

## 会得到什么 / What you receive

- 核实到的联系渠道及来源、日期和身份依据；具体联系值仅交付在获授权的私有结果中。
  Verified channels with sources, dates and identity evidence. Actual contact values belong only in authorised private results.
- 对原值可见、被遮蔽、缺失和未知状态的明确区分。
  Clear distinctions between visible values, masked values, missing information and unknown status.
- 未解决的身份或资料冲突，以及值得继续核实的路径。
  Unresolved identity or evidence conflicts, with worthwhile next steps for verification.

## 工作流程 / Workflow

1. **明确人物与目的 / Define the person and purpose**
   确定目标身份、所需渠道和使用范围。
   Confirm identity clues, channels and permitted use.

2. **先查已有记录 / Check existing records first**
   读取获授权的现有联系资料。
   Read the authorised contact material.

3. **核对身份和原值 / Verify identity and values**
   检查来源、日期及遮蔽或缺失状态。
   Check sources, dates and masked or missing values.

4. **补查具体缺口 / Research specific gaps**
   沿有新证据的职业或学术来源继续核实。
   Follow new professional or academic evidence.

5. **交付渠道与依据 / Deliver channels and evidence**
   在私有结果中说明确认项和未知项。
   Keep confirmed values and unknowns in private results.

![中文流程 / Chinese workflow](assets/contact-finding.zh.png)

![英文流程 / English workflow](assets/contact-finding.en.png)

## 使用示例 / Example

虚构教学示例，并非实际运行结果。Fictional teaching example, not an actual run result.

> 教学示例：请核对虚构人物 D 的已有职业联系渠道。我提供了单位、研究方向和获授权的记录；如果资料被遮蔽，请保留状态，不要猜测。

> Teaching example: check the existing professional contact channels for fictional Person D. I have supplied their organisation, research area and authorised records. Preserve masked values as masked; do not guess.

公开教学示例只展示结构：渠道类型 → 身份匹配依据 → 来源日期 → 原值可见或待核实状态。实际联系值不放在发布页、截图或下载示例里。

The public example shows structure only: channel type → identity evidence → source date → visible or unconfirmed status. Actual contact values do not belong on the release page, in screenshots or in downloadable examples.

## 使用边界 / Boundaries

不猜测被遮蔽的联系值，不把同名人物合并，不自动联系本人或写回 ATS。只有姓名和学校时，可以沿新证据继续研究；反复更换关键词却没有新信息，不算进展。

The tool must not guess masked values, merge people solely because they share a name, contact the person or write to an ATS automatically. A name and school can support further research when new evidence emerges; repeated keyword changes without new information are not progress.

运行准备：这是供 DeepSeek API 配套运行程序加载的 Skill 包。仅下载 ZIP 不会启动研究；还需配置 API、运行程序和获授权的资料工具。API 推理流程不依赖 Codex，但不会因此自动获得浏览器、ATS 或其他数据权限。

Before you run it: this is a Skill package for a compatible DeepSeek API runner. Downloading the ZIP does not start a task. You also need the API configuration, runner and authorised data tools. The API reasoning workflow does not depend on Codex; it does not automatically gain browser, ATS or other data access.

## 当前版本说明 / Current version notes

当前下载包强化了身份和经历上下文、来源独立性、原值核实以及按具体缺口继续研究的要求。方法变更不代表已找到更多可用渠道；渠道是否可用仍要逐条核对。

The current package strengthens requirements for identity and work-history context, source independence, verification of actual values and follow-up research into specific gaps. These method changes do not establish that more usable channels have been found; each channel still needs checking.

来源方法 / Source method: 1.8.12 · DeepSeek runtime: 1.2.1-local.1 · 页面基线 / Page baseline: 1.1.0

ZIP SHA-256: `d4fd445b9d8edf4558cd4165ce92e940c11c06d720c4ece6bd0ab62dcf35d656`

公开发布适配 / Public packaging: 2026.12.07-public.1。清理原宿主本地路径；研究方法和输入要求不变。Source-host local paths have been removed; the research method and required inputs are unchanged.

## 最近的文档更新 / Latest documentation update

2026-12-07 · 2026.12.07-docs.2

本工具的目录已直接移到 Toolkit 根目录，介绍、使用说明、更新记录和流程图集中在这里。原来的 skills 中间层已移除，页面导航和图片链接已相应更新。执行指令、配套代码与已发布 ZIP 没有变化，无需重新下载。

This tool now has its own folder directly under the Toolkit root, containing its description, usage guide, update history and workflow diagrams. The intermediate skills directory has been removed, and navigation and image links have been updated. Instructions, supporting code and published ZIP files are unchanged; no new download is needed.

[查看完整更新记录 / Read the full changelog](CHANGELOG.md)
