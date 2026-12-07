# 维护这个 Toolkit / Maintaining this Toolkit

[首页 / Home](../README.md) · [整体更新记录 / Toolkit history](../CHANGELOG.md)

主页面解释整个 Toolkit 的目的，并帮助 Recruiter 选择工具。每项工具在 `<工具名>/` 中维护自己的双语详细说明、AI 执行指令、流程图、例子和更新记录。不要按中文或英文拆成两个产品页或两个 Release。

The homepage explains the Toolkit’s purpose and helps recruiters choose a tool. Each tool maintains its bilingual guide, AI instructions, workflow diagrams, examples and changelog under `<tool-name>/`. Do not split a tool into separate Chinese and English product pages or Releases.

## 一次更新怎样完成 / How to make an update

1. **说明实际问题。** 写清楚为什么要改，哪些使用场景受影响。区分方法、代码、公开封装和文档变化。
   **Describe the actual problem.** Explain why the change is needed and which uses it affects. Distinguish method, code, public packaging and documentation changes.

2. **修改对应工具目录。** 更新详细说明中受影响的输入、步骤、输出、例子或局限。流程变了就同步流程图；保持中英文意思和确定程度一致。
   **Update the relevant tool directory.** Adjust affected inputs, steps, outputs, examples or limitations. Update diagrams when the workflow changes, keeping both languages consistent in meaning and certainty.

3. **追加本工具的更新记录。** 在 `CHANGELOG.md` 顶部增加日期和版本，说明原来的问题、具体变化、修改理由、对使用者的影响、完成的检查和仍未知的效果。保留旧记录。
   **Add to the tool’s history.** Add the date and version at the top of `CHANGELOG.md`. Explain the previous problem, the change, the reason, the user impact, completed checks and remaining uncertainty. Retain earlier entries.

4. **判断是否需要新下载包。** 只修改仓库介绍或文档导航时，记录文档修订，不重新封装相同的 ZIP。执行指令或包内内容确有变化时，按该工具的实际版本发布新包，并说明是否需要重新加载或调整配置。真正发布新包时随包附上该次更新记录，不回填或替换历史包。
   **Decide whether a new package is needed.** Repository copy or navigation edits get a documentation revision; do not rebuild an unchanged ZIP. When instructions or package contents change, release the tool’s new version and explain whether users need to reload it or change configuration. Include the matching changelog when releasing a new package; do not retrofit or replace historical packages.

5. **更新该工具的下载与版本记录。** 为真正的新包核对文件与附件，记录实际 Release、ZIP 地址和哈希。历史 Release 保留原包；每项独立更新，不能用整仓库的 latest 链接推定每项工具的最新版。
   **Update that tool’s download and version record.** Check the new package and assets, then record its actual Release, ZIP URL and hash. Keep historical Release packages. Tools update independently; the repository-wide latest link is not each tool’s latest version.

6. **检查首页与其他目录。** 只有用途、用法、目标、局限或工具清单变化时才改首页对应内容。新增工具直接在仓库根目录建立独立文件夹，不再套一层 skills；保留已有七项以及将来新增的其他工具，不以旧的五项导览覆盖全仓。整体结构变化写入根目录 `CHANGELOG.md`。
   **Check the homepage and other directories.** Update the relevant summary when purpose, use, goals, limitations or the tool list changes. Add new tools in their own folders directly at the repository root, without an intermediate skills directory. Preserve all existing tools, including the two writing tools and any future additions; never overwrite the whole catalogue with an older five-tool overview. Record structural changes in the root changelog.

7. **检查后再发布并读回。** 核对双语正文、相对链接、图片和对应下载，更新 `SHA256SUMS`。发布后确认线上内容和附件与本次修改相符；文件检查通过不代表研究效果已经提高。
   **Check, publish and read back.** Review bilingual copy, relative links, images and matching downloads, and update `SHA256SUMS`. After publication, confirm that the online content and assets match the intended change. File checks do not demonstrate better research results.

## 更新记录的最小格式 / A simple changelog entry

每次更新说明以下内容即可，细节多少取决于实际变化，不必为了填格式写空话。中文与英文放在同一条记录中。

Use the following points, with detail proportionate to the change. Do not add filler just to complete a template. Keep Chinese and English in the same entry.

- **日期、版本、类型 / Date, version and type**：方法、程序、公开封装或文档。Method, code, packaging or documentation.
- **为什么改 / Why**：具体遇到什么问题。The concrete problem encountered.
- **改了什么 / What changed**：变化前后的行为或文字。The previous and new behaviour or copy.
- **怎么影响使用 / User impact**：是否需要下载、重新加载或调整输入。Whether a download, reload or input change is needed.
- **检查与局限 / Checks and limits**：真实完成的检查，以及仍未验证的效果。Checks actually completed and effects not yet verified.
- **对应版本 / Matching release**：有新包才附该版本 Release 和 ZIP；文档更新沿用原包。Link the versioned Release and ZIP when there is a new package; documentation updates retain the existing one.

更新由实际需要触发，不设置固定巡航或发版周期。

Updates follow actual needs, without a scheduled polling or release cycle.
