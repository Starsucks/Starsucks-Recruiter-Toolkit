# Candidate Bullet Points · DeepSeek

[Toolkit 首页 / Toolkit home](../README.md) · [完整更新记录 / Full changelog](CHANGELOG.md)

把候选人的经历与面试笔记，写成客户容易读懂的中英文推荐要点。

Turn a candidate’s experience and interview notes into clear Chinese and English recommendation bullets for a client.

**[下载当前版本 ZIP / Download the current ZIP](https://github.com/Starsucks/Starsucks-Recruiter-Toolkit/releases/download/candidate-bullet-points-2026.12.07/candidate-bullet-points.zip)**



## 为什么做这个工具 / Why this tool exists

推荐语不只是缩短简历。客户需要迅速理解这个人是谁、做过什么，以及为什么值得见面。这个工具围绕有依据的工作经历组织推荐理由，同时保留候选人陈述与猎头观察的区别。

A recommendation is more than a shorter CV. The client needs to understand who the person is, what they have done and why a meeting is worthwhile. This tool builds the case around supported work experience while keeping candidate statements distinct from the recruiter’s observations.

## 什么时候用 / When to use it

适合向客户推荐候选人前准备邮件正文，或把已有推荐稿整理成中英文、长短两套版本。

Use it to prepare the body of a candidate introduction email or produce short and long Chinese and English versions of an existing recommendation.

## 需要提供什么 / What to provide

- 目标职位、客户关心的问题和此次推荐目的。
  The target role, the client’s concerns and the purpose of the recommendation.
- 候选人简历、获授权的访谈记录，以及猎头自己的观察与推荐理由。
  The CV, authorised interview notes and the recruiter’s own observations and reasons for recommending a meeting.
- 已知且适合披露的求职考虑、语言能力、薪酬或其他实际条件。
  Known practical considerations that are appropriate to share, such as career preferences, language ability or compensation.

## 会得到什么 / What you receive

- 按中文短版、英文短版、中文长版、英文长版的顺序交付四个版本。
  Four versions, in this order: Chinese short, English short, Chinese long and English long.
- 第一点交代当前或近期的职业身份，后续用具体经历说明推荐理由。
  An opening bullet that establishes the current or recent professional identity, followed by experience supporting the recommendation.
- 各语言版本保持事实和确定程度一致，供猎头审核后放入客户邮件。
  Consistent facts and levels of certainty across languages, ready for the recruiter to review before using in a client email.

## 工作流程 / Workflow

1. **明确推荐目的 / Define the recommendation**
   理解目标职位与客户关心的问题。
   Understand the role and the client’s questions.

2. **分清材料性质 / Separate types of evidence**
   区分事实、候选人陈述和猎头观察。
   Distinguish facts, candidate statements and observations.

3. **组织推荐理由 / Build the case for a meeting**
   从职业身份出发，以经历支撑见面理由。
   Connect professional identity to supported experience.

4. **撰写四个版本 / Write the four versions**
   依次写中短、英短、中长、英长。
   Produce Chinese short, English short, Chinese long, English long.

5. **核对后交猎头审核 / Check for recruiter review**
   检查事实、实际条件与语气，不自动发送。
   Check facts, practicalities and tone; do not send automatically.

![中文流程 / Chinese workflow](assets/candidate-bullet-points.zh.png)

![英文流程 / English workflow](assets/candidate-bullet-points.en.png)

## 使用示例 / Example

虚构教学示例，并非实际运行结果。Fictional teaching example, not an actual run result.

> 教学示例：请根据虚构候选人 E 的简历和我的面试笔记，为一个研究岗位写中英文长短版推荐要点。个人贡献与团队成果分开写；没有确认的内容不要补。

> Teaching example: use fictional Candidate E’s CV and my interview notes to write short and long recommendations in Chinese and English for a research role. Separate personal contributions from team results, and do not fill gaps with assumptions.

示例结构：近期职业身份 → 有证据的工作与贡献 → 猎头建议客户见面的具体原因 → 已知且相关的实际条件。候选人愿意聊一聊，不能改写成已经决定离职或接受机会。

Example structure: recent professional identity → supported work and contributions → the recruiter’s specific reason to suggest a meeting → known, relevant practical considerations. Willingness to have a conversation must not become a stated decision to resign or accept an opportunity.

## 使用边界 / Boundaries

不编造业绩、语言水平、薪酬或求职意愿，不把团队成果全部归于个人，也不默认附上私人联系方式。最终推荐理由由猎头确认。

Do not invent performance, language ability, compensation or career intentions; attribute team results accurately and omit private contact details by default. The recruiter owns the final reason for recommending a meeting.

运行准备：这是供 DeepSeek API 配套运行程序加载的 Skill 包。仅下载 ZIP 不会启动研究；还需配置 API、运行程序和获授权的资料工具。API 推理流程不依赖 Codex，但不会因此自动获得浏览器、ATS 或其他数据权限。

Before you run it: this is a Skill package for a compatible DeepSeek API runner. Downloading the ZIP does not start a task. You also need the API configuration, runner and authorised data tools. The API reasoning workflow does not depend on Codex; it does not automatically gain browser, ATS or other data access.

## 当前版本说明 / Current version notes

当前下载包本轮只补充了配套运行程序及未接通能力的说明，推荐要点的业务方法没有变化。源 Skill 没有独立版本号，当前以内容指纹记录来源；此次发布页更新不为它虚构版本号。

The latest package change only clarifies the need for a compatible runner and capabilities that are not connected. The recommendation-writing method is unchanged. The source Skill has no independent version number and is tracked by a content fingerprint; this page update does not invent a version for it.

来源方法 / Source method: 内容指纹记录 / Content fingerprint · DeepSeek runtime: 1.2.1-local.1 · 页面基线 / Page baseline: 1.1.0

ZIP SHA-256: `45e7db6c920cccdb3e3cb3e586c9e39cf9da1dfd8c8b61813f11de72cbe813cf`

源内容指纹 / Source fingerprint: `a5f840ddddfb1854b020768fc3a46484432c8a4d2596ddf62647544e15943ef1`

## 最近的文档更新 / Latest documentation update

2026-12-07 · 2026.12.07-docs.2

本工具的目录已直接移到 Toolkit 根目录，介绍、使用说明、更新记录和流程图集中在这里。原来的 skills 中间层已移除，页面导航和图片链接已相应更新。执行指令、配套代码与已发布 ZIP 没有变化，无需重新下载。

This tool now has its own folder directly under the Toolkit root, containing its description, usage guide, update history and workflow diagrams. The intermediate skills directory has been removed, and navigation and image links have been updated. Instructions, supporting code and published ZIP files are unchanged; no new download is needed.

[查看完整更新记录 / Read the full changelog](CHANGELOG.md)
