# Eric 中文写作 / Chinese Writing

[Toolkit 首页 / Toolkit home](../README.md) · [完整更新记录 / Full changelog](CHANGELOG.md)

把中文写得平实、清楚、有人情味，同时保留事实、判断和必要限定。

Write clear, grounded Chinese with warmth, while preserving facts, judgement and necessary qualifications.

**[下载当前版本 ZIP / Download the current ZIP](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/eric-writing-zh-2026.12.07/eric-writing-zh.zip)**

## 为什么做这个工具 / Why this tool exists

同一段内容，词语堆得很满，读者却可能不知道你在说什么。这套规则把注意力放回具体的人、工作和关系，帮助 AI 按 Eric 的中文习惯起草和编辑。

Dense wording can leave a reader unsure what a passage means. These instructions bring attention back to people, work and relationships, helping an AI draft and edit in Eric’s Chinese voice.

## 什么时候用 / When to use it

- 写客户邮件、报告分析、项目说明或进度更新。
  Writing client emails, report analysis, project notes or progress updates.
- 润色中文草稿，或把译文改成自然的中文。
  Editing a Chinese draft or making a translation read naturally in Chinese.
- 写序言和个人表达，需要保留作者自己的声音。
  Writing a foreword or personal piece that should retain the author’s voice.

## 需要提供什么 / What to provide

- 要写给谁、希望对方理解什么，以及需要的文体和长度。
  The reader, intended message, format and preferred length.
- 草稿或已有事实、观点、来源；不能改的数字、术语和原话。
  A draft or supported facts, views and sources; any locked figures, terms or quotations.
- 可选：你有权使用的声音样本。没有样本时，使用包内规则。
  Optional: a voice sample you have permission to use. Otherwise, use the included guidance.

## 会得到什么 / What you receive

- 可供你审核的中文稿；已清楚准确的句子可以保留。
  A Chinese draft for your review; clear, accurate sentences may remain unchanged.
- 原文有歧义时，只指出影响意思的待确认处；不会替你编理由。
  Focused questions where ambiguity affects meaning, without invented explanations.
- 如有要求，提供原文、修改建议及对原意的影响。
  On request, the original wording, proposed changes and their effect on meaning.

## 工作流程 / Workflow

1. **明确读者和目的 / Set the reader and purpose**
   先分清起草、润色还是翻译。
   Identify drafting, editing or translation.

2. **守住事实和限定 / Protect facts and qualifications**
   保留数字、主体、条件和确定程度。
   Keep figures, actors, conditions and certainty.

3. **理顺段落关系 / Connect the paragraphs**
   让每段推进一个意思，衔接有依据。
   Advance one point at a time, with supported links.

4. **写成自然中文 / Write natural Chinese**
   用准确的日常词，说清人和动作。
   Use accurate, familiar words and clear actions.

5. **通读并核对原意 / Read and check meaning**
   检查节奏与术语，交作者审核。
   Review rhythm and terms before author review.

![中文流程 / Chinese workflow](assets/eric-writing-zh.zh.png)

![英文流程 / English workflow](assets/eric-writing-zh.en.png)

## 使用示例 / Example

虚构教学示例，并非实际运行结果。Fictional teaching example, not an actual run result.

> 请润色：团队计划对部分岗位的招聘需求进行分析，结果尚未确认。

> Polish this Chinese sentence: 团队计划对部分岗位的招聘需求进行分析，结果尚未确认。 It says the team plans to analyse demand for some roles and the findings are not yet confirmed.

可写为：团队计划分析部分岗位的招聘需求，结果尚未确认。只去掉多余的“进行”，保留“计划”“部分”和“尚未确认”。不能改成“团队已确认招聘需求增长”。

The shorter Chinese version removes only the redundant wording around ‘analyse’. It retains the planned status, limited scope and unconfirmed findings. It must not become a claim that hiring demand has already increased.

## 使用边界 / Boundaries

写作规则负责表达，不替代事实研究、业务判断或数字重估。温暖不靠虚构经历，流畅不能改变原意。报告、邮件和个人文章不必使用同一种结构；项目特定的术语和金额口径仍由原项目决定。

The skill edits expression; it does not replace research, business decisions or numerical review. Warmth must not come from invented experience, and fluency must not change meaning. Reports, emails and personal pieces need not share one structure. Project-specific terms and measurement conventions remain with their original project.

使用方法：在支持 Skill 的环境中加载 SKILL.md，或让你自己的 AI 工具按其中规则处理草稿；需要声音校准时再读 references/voice-and-examples.md。包内包含写作指令，不含模型、API Key 或执行服务。DeepSeek API 调用方须自行加载指令和获授权的材料。本包不捆绑 Humanizer；即使没有该扩展，也可执行本包的原意与语言检查。

How to use it: load SKILL.md in a compatible skill host, or ask your own AI tool to apply its instructions to a draft. Read references/voice-and-examples.md when voice calibration is needed. The package contains writing instructions, not a model, API key or execution service. A DeepSeek API caller must load the instructions and authorised material itself. Humanizer is not bundled; the package’s own language and fidelity checks remain usable without it.

## 当前版本说明 / Current version notes

首次公开封装，沿用中文写作规则 1.0.0。公开包保留主规则、界面元数据和可公开的编辑例子；不含私人声音原文和未发布报告的项目细节。原安装版不变。本次核对文件、引用和示例保真，未做新的模型效果测试。

First public package, based on Chinese writing rules 1.0.0. It includes the main instructions, UI metadata and public editorial examples, excluding private voice passages and unpublished report details. The installed source is unchanged. This pass checks files, references and example fidelity; it does not test new model performance.

来源方法 / Source method: 1.0.0 · 公开封装 / Public package: 2026.12.07-public.1

ZIP SHA-256: `ad6f8a00ac41c33f4271c8a5fdbac256e74d0069d52598087ff7435ffbcf2080`

## 最近的文档更新 / Latest documentation update

2026-12-07 · 2026.12.07-docs.2

本工具的目录已直接移到 Toolkit 根目录，介绍、使用说明、更新记录和流程图集中在这里。原来的 skills 中间层已移除，页面导航和图片链接已相应更新。执行指令、配套代码与已发布 ZIP 没有变化，无需重新下载。

This tool now has its own folder directly under the Toolkit root, containing its description, usage guide, update history and workflow diagrams. The intermediate skills directory has been removed, and navigation and image links have been updated. Instructions, supporting code and published ZIP files are unchanged; no new download is needed.

[查看完整更新记录 / Read the full changelog](CHANGELOG.md)
