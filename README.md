# Starsucks' Recruiter Toolkit

## 为什么做这个 Toolkit / Why I built this Toolkit

我是 Eric Yuxiao Zhu，一名 Recruiter。这些工具来自我根据自己的工作需要搭建的一套 AI native recruitment 系统。它的起点是招聘中具体的问题：怎样理解一家客户公司，怎样把一个职位需求变成寻访计划，怎样看清团队里的人在做什么，以及怎样向客户说明一位候选人为什么值得见面。

I’m Eric Yuxiao Zhu, a recruiter. These tools come from an AI-native recruitment system I have built around my own work. The starting point is practical: understanding a client, turning a brief into a search plan, making sense of the people in a team and explaining why a candidate is worth meeting.

对我来说，AI native 是围绕这些工作重新组织研究、判断和表达的过程。我希望把反复用到的方法写清楚，让 AI 能沿着有依据的步骤承担工作，也让自己看得清它用了什么资料、哪里还不知道、哪些判断需要我来做。

For me, AI-native recruitment means organising research, reasoning and communication around that work. I want to make the methods I use explicit, so AI can follow them while I can see the evidence, the gaps and the decisions that still need my judgement.

这个 Toolkit 是其中一部分工具的公开集合。我会不定期公开和更新自己设计、日常常用的实用工具，说明它们为什么这样设计、如何使用、想解决什么问题，以及目前还有哪些缺憾。这里分享的是可以分别了解和使用的工具，不是整套个人系统的安装包。

This Toolkit is a public collection of selected tools from that system. From time to time, I will share and update practical tools I have designed for my own work, explaining the choices behind them, how to use them, what they aim to achieve and where they still fall short. These are individual tools to explore and use, rather than an installer for the whole personal system.

## 从哪里开始 / Where to start

先按手头的工作选择工具，进入它的目录阅读详细说明、流程图和示例，再下载该工具的当前 ZIP。每项工具的中文和英文说明都放在同一页，共用一个下载入口。

Choose a tool for the work in front of you. Open its folder for the detailed guide, workflow and examples, then download its current ZIP. Each tool has one bilingual page and one shared download.

目前有五项面向 DeepSeek API 的招聘研究工具，以及两项可供你自己的 AI 环境加载的写作规则。研究工具需要配套运行程序、API 配置和你有权使用的资料来源；写作工具需要你提供材料并加载规则。下载 ZIP 本身不会开始执行任务。

There are currently five recruitment research tools for a compatible DeepSeek API runner and two sets of writing instructions for your own AI environment. Research tools need the runner, API configuration and authorised sources; writing tools need your material and a host that loads their instructions. Downloading a ZIP does not start a task.

## 选择工具 / Choose a tool

### FS Client Research · DeepSeek

理解金融机构的业务、团队与人才需求，为客户沟通和寻访做准备。

Understand a financial institution’s business, teams and talent needs before a client conversation or search.

- **设计理念 / Design**：从团队实际做什么入手，把公司研究、人员 Mapping 和后续分析连起来。
  Start with what teams actually do, connecting company research, people mapping and analysis of the findings.

- **如何使用 / How to use it**：提供公司、地区、研究目的和已有资料，明确关注的业务与人员范围。
  Provide the company, locations, purpose and existing material, with a defined business and people scope.

- **目标 / Goal**：形成有依据的客户认识、人才来源方向和下一次沟通的问题。
  Develop a sourced view of the client, possible talent sources and questions for the next conversation.

- **当前局限 / Current limitations**：公开资料可能过期或不完整；限定范围的 Mapping 不等于完整组织架构，关键判断仍需核实。
  Public material may be incomplete or dated. A scoped people map is not a complete organisation chart, and key findings still need checking.

[详细说明与流程 / Guide and workflow](skills/fs-client-research/) · [更新记录 / Changelog](skills/fs-client-research/CHANGELOG.md) · **[下载当前 ZIP / Download](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/fs-client-research-2026.12.07/fs-client-research.zip)**

### FS Case Research · DeepSeek

把具体招聘需求转成来源公司范围和可以执行的寻访方案。

Turn a search brief into a source-company universe and a practical sourcing plan.

- **设计理念 / Design**：先弄清岗位要完成的工作，覆盖约定的来源市场，再排优先级。
  Clarify the work the role must deliver, cover the agreed source market, then set priorities.

- **如何使用 / How to use it**：提供 JD 或客户 brief、业务背景、已确认要求和市场范围。
  Provide the JD or client brief, business context, confirmed requirements and market scope.

- **目标 / Goal**：让顾问知道去哪些公司找、用什么搜索组合，以及哪些要求还要和客户确认。
  Help recruiters decide where to look, which searches to run and what still needs client clarification.

- **当前局限 / Current limitations**：方案依赖 brief 的质量；建议的检索不等于已经执行，来源公司也不能直接证明个人胜任。
  The plan depends on the brief. Proposed searches are not completed searches, and a source company does not establish individual fit.

[详细说明与流程 / Guide and workflow](skills/fs-case-research/) · [更新记录 / Changelog](skills/fs-case-research/CHANGELOG.md) · **[下载当前 ZIP / Download](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/fs-case-research-2026.12.07/fs-case-research.zip)**

### Talent Mapping · DeepSeek

把分散的人员资料整理成可核对的团队与职能图谱。

Reconcile scattered people records into a team and function map that a recruiter can check.

- **设计理念 / Design**：把身份、实际工作、任职时间和来源一起看，保留尚未解决的冲突。
  Read identity, actual work, employment dates and sources together, keeping unresolved conflicts visible.

- **如何使用 / How to use it**：明确公司、团队、地区与时间范围，提供获授权的名单、ATS 记录或公开资料。
  Define the company, teams, locations and dates, then provide authorised lists, ATS records or public material.

- **目标 / Goal**：去除重复、区分当前与历史任职，并说明已经覆盖的人和仍需补查的缺口。
  Remove duplicates, distinguish current and past roles, and show both coverage and evidence gaps.

- **当前局限 / Current limitations**：同名、过期资料和不完整经历仍需核实；查到的人数不是团队总人数，也不会自动写回 ATS。
  Same-name records, dated material and incomplete histories still need checking. People found are not total headcount, and there is no automatic ATS writeback.

[详细说明与流程 / Guide and workflow](skills/talent-mapping/) · [更新记录 / Changelog](skills/talent-mapping/CHANGELOG.md) · **[下载当前 ZIP / Download](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/talent-mapping-2026.12.07/talent-mapping.zip)**

### Contact Finding · DeepSeek

核对已有联系渠道，并补充本人明确公开的职业或学术联系渠道。

Check existing contact channels and supplement them with explicitly published professional or academic channels.

- **设计理念 / Design**：先查已有记录，再核对人物身份、联系值、来源与日期；不把找到网页当作已经核实渠道。
  Check existing records first, then verify identity, values, sources and dates. Finding a page does not verify a contact channel.

- **如何使用 / How to use it**：提供目标人物、身份线索、所需渠道和获授权的已有记录。
  Provide the person, identity clues, required channels and authorised existing records.

- **目标 / Goal**：交付有依据的联系信息，明确哪些已确认、哪些仍未知，供顾问决定下一步。
  Return supported contact information with confirmed and unknown items clearly separated for the recruiter’s next decision.

- **当前局限 / Current limitations**：不能保证找到可用渠道，不猜测遮蔽值，不自动联系本人；真实联系值只应出现在获授权的私有结果中。
  A usable channel is not guaranteed. The tool does not guess masked values or contact people automatically; actual values belong only in authorised private results.

[详细说明与流程 / Guide and workflow](skills/contact-finding/) · [更新记录 / Changelog](skills/contact-finding/CHANGELOG.md) · **[下载当前 ZIP / Download](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/contact-finding-2026.12.07/contact-finding.zip)**

### Candidate Bullet Points · DeepSeek

把简历与面试笔记写成客户容易读懂的候选人推荐要点。

Turn a CV and interview notes into candidate recommendation bullets a client can read easily.

- **设计理念 / Design**：从候选人的职业身份出发，用具体经历说明值得见面的理由，区分事实、本人陈述和顾问观察。
  Start with professional identity and support the case for a meeting with experience, distinguishing facts, candidate statements and recruiter observations.

- **如何使用 / How to use it**：提供目标职位、简历、获授权的面试笔记和你自己的推荐理由。
  Provide the role, CV, authorised interview notes and your own reasons for recommending a meeting.

- **目标 / Goal**：得到中文短版、英文短版、中文长版和英文长版，供顾问核对后用于客户沟通。
  Produce Chinese short, English short, Chinese long and English long versions for recruiter review and client communication.

- **当前局限 / Current limitations**：材料不足时不能补造业绩或意愿；推荐理由仍由顾问确认，邮件不会自动发送。
  Missing evidence cannot be filled with invented achievements or intentions. The recruiter confirms the recommendation; emails are not sent automatically.

[详细说明与流程 / Guide and workflow](skills/candidate-bullet-points/) · [更新记录 / Changelog](skills/candidate-bullet-points/CHANGELOG.md) · **[下载当前 ZIP / Download](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/candidate-bullet-points-2026.12.07/candidate-bullet-points.zip)**

### Eric 中文写作 / Chinese Writing

按我的中文写作习惯，把邮件、报告和说明写得平实、清楚、有人情味。

Apply my Chinese writing preferences to clear, grounded emails, reports and explanations with warmth.

- **设计理念 / Design**：让具体的人、动作和关系承载意思，保留作者声音与事实的确定程度。
  Let people, actions and relationships carry the meaning, preserving the author’s voice and level of certainty.

- **如何使用 / How to use it**：在自己的 AI 工具中加载写作规则，提供读者、目的、草稿或有依据的材料。
  Load the instructions in your AI tool and provide the reader, purpose and draft or supported material.

- **目标 / Goal**：得到自然的中文稿，减少空话与翻译腔，同时保留原意和必要限定。
  Produce natural Chinese with less padding and translationese while keeping the meaning and necessary qualifications.

- **当前局限 / Current limitations**：规则体现我的个人偏好，不适合所有作者；不替代事实核查，公开包不含私人声音样本，也不包含模型或执行服务。
  The rules reflect my preferences and will not suit every writer. They do not replace fact-checking; the public package excludes private voice samples and includes no model or execution service.

[详细说明与流程 / Guide and workflow](skills/eric-writing-zh/) · [更新记录 / Changelog](skills/eric-writing-zh/CHANGELOG.md) · **[下载当前 ZIP / Download](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/eric-writing-zh-2026.12.07/eric-writing-zh.zip)**

### Eric 英文写作 / English Writing

按我的英文写作习惯，用自然、准确、克制的英文说明工作和判断。

Apply my English writing preferences to explain work and judgement in natural, precise and restrained prose.

- **设计理念 / Design**：按英文读者的理解顺序组织内容，让专业程度体现在准确解释，而不是复杂措辞。
  Organise the material for an English reader, letting expertise show through accurate explanations rather than elaborate wording.

- **如何使用 / How to use it**：加载规则，提供原稿或材料、读者和用途，并说明不能改变的数字、术语与判断。
  Load the instructions and provide the draft or material, audience and purpose, with any figures, terms or judgements that must remain unchanged.

- **目标 / Goal**：得到可审核的英文稿或译稿，保留事实、限定条件和作者声音。
  Produce an English draft or translation for review, preserving facts, qualifications and the author’s voice.

- **当前局限 / Current limitations**：流畅不代表事实正确；专业术语与歧义仍需作者核对。这是写作规则包，未声称已接入 DeepSeek 运行环境。
  Fluency does not establish accuracy; specialist terms and ambiguity still need author review. This is an instruction package, not a claimed DeepSeek runtime integration.

[详细说明与流程 / Guide and workflow](skills/eric-writing-en/) · [更新记录 / Changelog](skills/eric-writing-en/CHANGELOG.md) · **[下载当前 ZIP / Download](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/eric-writing-en-2026.12.07/eric-writing-en.zip)**

## 文件结构 / Repository structure

这个仓库是主文件夹，skills 下每个工具有自己的目录。进入工具目录即可看到详细介绍；流程图、例子与使用边界都放在这里。执行规则与更新记录分别保留，方便比较每次改动。

The repository is the main folder, with a separate directory for each tool under skills. Open a tool directory for its detailed guide, diagrams, examples and boundaries. Instructions and update history are kept separately so changes are easy to follow.

```text
Starsucks-Recruiter-Toolkit/
├── README.md                 # Toolkit introduction / 总介绍
├── CHANGELOG.md              # Toolkit changes / 整体更新记录
├── skills/
│   ├── fs-client-research/
│   ├── fs-case-research/
│   ├── talent-mapping/
│   ├── contact-finding/
│   ├── candidate-bullet-points/
│   ├── eric-writing-zh/
│   └── eric-writing-en/
├── assets/                   # Shared workflow images / 流程图
├── downloads/                # Published ZIP copies / 发布包
└── docs/MAINTAINING.md        # Update procedure / 维护方法

skills/<tool-name>/
├── README.md                 # Bilingual guide / 双语详细说明
├── SKILL.md                  # Instructions for the AI / 执行指令
├── CHANGELOG.md              # Changes to this tool / 本工具更新记录
├── index.html                # HTML guide / HTML 阅读版
└── ...                       # Supporting files, where needed / 所需配套文件
```

## 更新方式 / How updates work

工具会随着我的工作需要和使用反馈不定期更新，没有固定发版周期。每次更新都会在对应目录的 CHANGELOG.md 里说明日期、具体变化、修改原因、对使用的影响，以及检查到了哪一步。只改文字或目录时，会明确标为文档更新，不把它写成新的工具能力。

I will update these tools as my work and feedback call for it, without a fixed release schedule. Each tool’s CHANGELOG.md records the date, what changed, why, the effect on use and what was checked. Copy or folder changes are labelled as documentation updates, not new capabilities.

各工具独立维护版本和下载。历史 Release 保留当时的包，当前目录链接到已确认的版本。想知道某项工具最近改了什么，可以直接读它的更新记录；整个 Toolkit 的结构变化记录在根目录的 CHANGELOG.md。

Each tool maintains its own versions and downloads. Historical Releases retain their packages, while the current tool page links to its confirmed version. Read the tool’s changelog for its recent changes and the root CHANGELOG.md for changes to the Toolkit’s organisation.

[Toolkit 更新记录 / Toolkit changelog](CHANGELOG.md) · [维护方法 / Maintenance guide](docs/MAINTAINING.md)

版本与下载包记录见 [release-manifest.json](release-manifest.json)，文件校验见 [SHA256SUMS](SHA256SUMS)。

See the manifest for versions and package records, and SHA256SUMS for file checksums.
