# Toolkit 更新记录 / Toolkit changelog

[返回首页 / Back to the homepage](README.md)

## 2026-12-07 · 2026.12.07-docs.2 · 七项工具直接放在根目录 / Seven tool folders at the root

按 Eric 的要求，七个工具文件夹从 skills 下完整移到仓库根目录，各自集中存放详细介绍、使用说明、更新记录和流程图。取消中间层，修正首页、返回链接、维护说明和目录示意；原历史记录保留。

At Eric’s request, all seven tool folders have moved from skills to the repository root. Each contains its detailed description, usage guide, changelog and workflow diagrams. The intermediate directory is removed, and homepage links, return navigation, maintenance instructions and the directory illustration are updated. Historical entries are retained.

这是目录与文档调整，七个 ZIP、十四张流程图的内容、执行指令和配套代码没有变化。

This is a directory and documentation change. The seven ZIP files, the contents of all fourteen diagrams, instructions and supporting code are unchanged.

## 2026-12-07 · 2026.12.07-docs.1 · 首页与文档结构 / Homepage and documentation

首页现在先介绍 Eric Yuxiao Zhu 作为 Recruiter 搭建个人 AI native recruitment 系统的缘起，以及不定期公开实用工具的目的。七项工具分别简述设计理念、如何使用、目标和当前局限。详细流程图继续保留在各工具目录，避免首页变成全部说明的长篇堆叠。

The homepage now introduces Eric Yuxiao Zhu’s purpose in building a personal AI-native recruitment system and sharing practical tools from it over time. Each of the seven tools has a short explanation of its design, use, goal and current limitations. Detailed workflow diagrams remain in the tool directories, keeping the homepage focused on orientation.

每项工具新增自己的 `CHANGELOG.md`，并从详细说明链接到更新记录；根目录增加整体更新记录和维护说明。保留原有 `skills/<工具名>/` 结构、中英文同页、当前下载链接及历史 Release。

Each tool now has its own `CHANGELOG.md`, linked from the detailed guide. The root adds this Toolkit history and a maintenance guide. The existing `skills/<tool-name>/` structure, bilingual pages, current downloads and historical Releases are retained.

这是文档更新。七项工具的主指令、配套程序、流程图和 ZIP 均未修改，不需要重新安装。本轮检查文件差异、双语内容及链接；未进行新的模型效果测试。

This is a documentation update. The seven tools’ instructions, supporting code, diagrams and ZIP files are unchanged, so no reinstall is needed. Checks cover file differences, bilingual content and links; no new model-performance test was performed.

## 2026-12-07 · 首次公开 / Initial publication

先公开五项 DeepSeek 招聘研究工具，随后加入中文与英文写作规则。每项都有独立目录、双语说明、流程图、ZIP 和 Release。

Five DeepSeek recruitment research tools were published first, followed by Chinese and English writing instructions. Each has its own directory, bilingual guide, workflow diagrams, ZIP and Release.

研究工具需要配套 DeepSeek API 运行程序；写作规则由使用者自己的 AI 环境加载。公开包清理了原宿主路径或私人写作样本，具体差异和版本见各工具更新记录。原始来源与公开包分别记录，未声称新的模型质量或费用改善。

The research tools require a compatible DeepSeek API runner; the writing instructions are loaded by the user’s own AI environment. Public packages remove source-host paths or private writing samples where applicable. Each tool’s history records its versions and changes. Sources and public packages are tracked separately, without a claim of improved model quality or cost.

## 各工具的更新记录 / Tool histories

- [FS Client Research](fs-client-research/CHANGELOG.md)
- [FS Case Research](fs-case-research/CHANGELOG.md)
- [Talent Mapping](talent-mapping/CHANGELOG.md)
- [Contact Finding](contact-finding/CHANGELOG.md)
- [Candidate Bullet Points](candidate-bullet-points/CHANGELOG.md)
- [Eric 中文写作 / Chinese Writing](eric-writing-zh/CHANGELOG.md)
- [Eric 英文写作 / English Writing](eric-writing-en/CHANGELOG.md)
