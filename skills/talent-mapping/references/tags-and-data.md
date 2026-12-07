> 独立 DeepSeek 适配：宿主能力、执行角色与修复规则以 `references/deepseek-host.md` 为准；本文保留上游业务方法。源环境的工具/路径/角色不表示本 host 已接通。

# 知识标签与公共数据契约

## 知识来源

在 IMT 工作中先读[本地 SQL 路由](imt-sql-routing.md)，再通过当前登记的 Knowledge 入口取得词义/分类及版本。脚本所需文件是该版本的只读导出，不是另一个可编辑主档。`--knowledge-base` 可读取所需格式的词典导出；缺少适配/权限则明确待接入，不退回旧 JSON 冒充当前词典。词义不能证明人员能力。

在其他环境使用该项目明确的词典；`assets/taxonomy.json` 只是注明日期的离线快照。离线功能保留，不能因此声称已连接 IMT SQL。

## 标签字段

tags为数组。每项有：
- 可用--knowledge-base读取经来源/版本核对的词典导出旁的技能标签.json，execution_tags为执行词义权威；主档与词典版本不同步时不混合刷新。无此环境时用注明版本的技能快照。
- id/label/category：稳定检索键、显示词、技术/资产类别/产品/交易业务/策略/研究方法/职责环节。
- kb_id：对应TERM ID；无现行词条的技术/产品扩展为null。
- definition/boundary：知识定义及边界；不是人物评价。
- evidence：source_url、source_label、field、quote、context。context为当前工作/既往或未定任期/学术开源/资料技能词。
- status：仅标source_keyword；代码匹配后的候选仍需执行者检查，不提供能力等级。
- tags命令只生成tag_candidates，原展示tags不被自动覆盖。review决策为数组，每项含key、accept标签ID数组、reject数组及reason；核对后写reviewed=true才可展示。不得把所有候选不经检查一键批准。
- parent_ids为已核知识分类关系，可用于筛选父类汇总，但不会生成个人父类标签。卡片优先保留有明确证据的具体类型；同一概念别名共用一个ID。
- context_gate_required/context_gate与assignment_rule沿用现行词典的特定审核条件，例如缩写必须从人物上下文中解歧。命中关键词不能绕过这些条件。

标签筛选表示材料出现相关关键词。不得由岗位/雇主推定会C++或做ETF，也不能把学校课程、招聘要求或公司业务转成个人项目经历。不要由标签推当前部门、熟练程度、P&L责任或适岗分数。

同一标签可保留不同语境的证据，当前Jump以外的经历不能自动算当前岗位。供应商skills可作为“资料技能词”，必须展示来源及熟练度未知。机器匹配不适合处理否定、跨人物、复杂引文；先提取可归属该人物的短事实，再运行tags并审阅。

## 共用数据

顶层至少：
- title（可选，公司名也可用于标题）、asOf、people。
- ats_extra、apollo_preview：可选额外/未对应记录，保留其pool。
- channelAudit：可选渠道及实际结果。
- tag_catalog：tags命令生成的规则/词义快照。
- notes/coverageNotes：范围及限制，不放联络地址。

每个人至少：
- key：稳定非空人物键；name；role；region；function；pool；status。
- location、department、period、education[]、experience[]、work。
- sources[]：label、实际http/https URL；sourceDate、sourceLevel。
- gllue_ids[]：真实候选人ID；possible_gllue_ids[]：只作待核对应。confirmed ID须有候选人记录来源；供应商ID在vendorEvidence/apolloEvidence里。
- github：url、pending、status；URL需对应GitHub主页，不是仓库或提交路径。
- vendorEvidence/apolloEvidence/publicEvidence沿用已有形状；保留原始来源与任期冲突。
- tag_evidence[]：只放可归属该人物、已读的短事实，含text、field、context、source_url、source_label。供应商技能词需单独标context，不粘贴整份原始响应。
- tags[]：生成后可审阅/删除不适用项。render只展示已有tags，不重新推断。
- experience_profile：supported、min_years、max_years、display、basis、source_urls。只有证据区间完全落入一组时才分组；max_years未知而下限不足10年保持未知。工作年限从最高学历毕业之后的正式工作计算；毕业前任职、PTA与Internship不计，空档不直接算工作。毕业时间/完成状态不清、日期区间跨组保留未知；不是生理年龄，未知不填0。
- Title从role字段提取，不从人物姓名、历史所有经历或公司介绍提取。Managing Director优先于Director，Portfolio Manager优先于Manager；保留原文，不转换成统一公司职级。
- unfamiliar_terms：term、匿名context、category_guess、lookup_status、official_source_url（可空）、seen_on、status。知识交接导出不得带人物姓名、Gllue ID、个人邮箱或个人主页；个人来源仅留在Mapping私有证据文件。

plan输出：
- exclusions：已见供应商ID与可靠LinkedIn主页，不直接发送接口。
- followup：关键/可选缺项和建议渠道；只为明确缺项排队。
- source_cache：同页来源及关联人物，供一次读取复用。
- possible_duplicate_names：同名提示，不自动合并，不用空归一化键。
- source-date变化不能直接变成已确认换工作。

## 使用

    python3 scripts/mapping.py validate company.json
    python3 scripts/mapping.py plan company.json --out followup.json
    python3 scripts/mapping.py tags company.json --knowledge-base /absolute/核心知识.json --out company-tagged.json
    python3 scripts/mapping.py review company-tagged.json --decisions decisions.json --out company-reviewed.json
    python3 scripts/mapping.py terms company-reviewed.json --out unfamiliar-terms.json
    python3 scripts/mapping.py render company-reviewed.json --knowledge-base /absolute/核心知识.json --out Company-Mapping.html

脚本只读输入与词典，写指定输出。IMT 路径自动标记 JSON 为 `uncommitted_proposal`、HTML 为 `read_only_export`；`database_saved=false`。重复同输入同结果复用文件，不制造 SQL 修订；同名不同结果拒绝覆盖。若输入位于 IMT 根外，调用时使用 `--project-context imt`，不得用 generic 绕过项目范围。正式采用走原owner已登记SQL writer并读回。不要覆盖原始接口回执。公共输入必须已去掉联络地址、原始邮件、cookie、密钥等；校验失败先修正输入或将私有内容移至独立受限文件，不静默剥除关键事实。

HTML预先生成完整人员卡片，JS仅筛标签；离线、禁用JS仍可看完整名单并用原生details展开。技术与业务两个筛选条件取交集，人数按当前显示记录计算，未对应预览仍单列。没有标签的人保留在“全部”。

## 年限计算的可复用证据输入

experience命令只读结构化日期证据，不从title或学历名称猜起止时间：
- 先确认材料属于同一人物；只有同名、相近岗位和地点的供应商关联不足以采用其学历/任职日期。不能为补年限而放宽身份对应。
- education_evidence[]：level=1本科/2硕士/3博士，degree原文、completed、end_earliest/end_latest、source_url。未知的更高学历用level=0且could_be_higher=true，保留未知。最高已列学历尚在读或结束日期未确定时，不退回较低学历计算。
- employment_evidence[]：title、work_type=formal/internship/pta/academic/unknown、start_earliest/start_latest/end_earliest/end_latest、source_url。仅formal可计入；PTA/实习和毕业前区间均剔除。
- 仅有年份时使用该年1月1日至12月31日的区间，不能假装知道具体月份。供应商将仅年份编码为1月1日时仍按年精度处理。
- employment_history_complete默认false。已读正式工作提供下限，毕业后的可用时间只提供上限，不断言缺失期间都在工作。只有确认材料列出了完整适用履历时才设true。并行任职按日期并集计，不重复累计。

    python3 scripts/mapping.py experience company.json --out company-years.json

工作年限、title、技能/产品/策略分别是独立筛选轴。映射或筛选结果不能反向改写知识库的机构/人物事实。
