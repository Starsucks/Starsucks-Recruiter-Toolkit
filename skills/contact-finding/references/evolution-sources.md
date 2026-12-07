> 独立 DeepSeek 适配：宿主能力、执行角色与修复规则以 `references/deepseek-host.md` 为准；本文保留上游业务方法。源环境的工具/路径/角色不表示本 host 已接通。

# 公开研究依据（2026-11-28核读）

- [GEPA](https://arxiv.org/html/2507.19457v2)：利用执行轨迹与反馈提出提示修改，先小样本再扩大验证，保留有互补优势的候选。这里采用“轨迹诊断＋模块修改＋对照验证”的思路，不复制论文分数或声称本任务有相同提升。
- [DAgger](https://proceedings.mlr.press/v15/ross11a.html)：在实际策略访问的状态上积累专家标注并汇总训练。这里从真实失败路径收集经来源裁决的例子，避免只训练容易成功案例；不把Codex无来源判断当专家真值。
- [MLX-LM官方LoRA文档](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/LORA.md)：支持adapter独立保存、训练/测试数据、prompt masking及单独加载。使用本机现有版本核参数；测试困惑度与实际归属质量分开，保持本地且不上传。
- [Splink阻塞规则文档](https://moj-analytical-services.github.io/splink/topic_guides/blocking/performance.html)：召回候选与后续链接判定是不同环节。本任务借鉴多入口候选召回，不因增加短中文名召回就自动合并身份，不引入新的人员自动合并引擎。

这些是流程设计依据，不是已验证的本项目收益。公开论文和文档只指导候选实验，采用依据仍是本地固定口径的真实结果。

## RSI框架与可移植机制

- [The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement](https://arxiv.org/pdf/2609.11873)：2026-11-28获取79页全文，重点核读§1、§2、§3各层评估、§3.6—3.7、§5.4、§6—7。它是分级框架、综述与初步实践，非已证明无限自我改进的算法。借用target/improver/verifier/successor分解、结构递归与有效递归分开、独立锚和epoch、保留/迁移/完整成本/退化的多轮评估。公司自报结果不等于独立复现；HCI后的未来延长线是示意，不能预测本项目收益。
- [GEPA callbacks](https://github.com/gepa-ai/gepa/blob/ce5b0d6e3d6af6c6dbec6de2c54536bbb961d309/docs/docs/guides/callbacks.md)：README和代码搜索片段支持轨迹回调、train/validation分开及调用预算。保留受限候选与反馈记录，不复制云端模型默认设置。当前未运行第三方库。
- [Promptfoo测试入口](https://github.com/promptfoo/promptfoo/blob/8304fbf1967a46b337b571c325abb10cc17565cd/site/docs/getting-started.md)：README及搜索片段支持固定用例/断言比较。费用和延迟断言是完成后检查，不能替代请求前预算或执行停止；不引入外部judge或共享。
- [Dedupe uncertain_pairs](https://github.com/dedupeio/dedupe/blob/3f61e79102910bd355e920a2df7e44c14c9cb247/dedupe/api.py)：README及代码搜索片段支持不确定配对的人审入口。仅借鉴开发样本选择，不自动合并人；主动难例不能当随机全池测试。尚未逐行审计其实现或运行测试。

## 递归核心的实验设计依据

- [NIST实验设计步骤与迭代方法](https://www.itl.nist.gov/div898/handbook/pri/section1/pri14.htm)：用连续小实验逐步回答问题，先检查测量、保持计划条件并保存原始数据和意外情况。本项目据此把正负效果及协议偏离设为每轮必填。
- [NIST确认实验](https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm)：候选最优设置需要再次确认，并核对环境是否变化。本项目使用新样本和一致资源条件复验，不将看过答案的同一批题当新证据，也不机械复制工业重复次数。
- [NIST单因素局限](https://www.itl.nist.gov/div898/handbook/pri/section2/pri212.htm)：只改变单个变量可能漏掉交互作用。因此当召回和身份判定明显耦合时，可做小型组合/消融实验；无必要不扩大为大量参数穷举。
