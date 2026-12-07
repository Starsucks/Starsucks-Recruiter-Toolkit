> 独立 DeepSeek 适配：宿主能力、执行角色与修复规则以 `references/deepseek-host.md` 为准；本文保留上游业务方法。源环境的工具/路径/角色不表示本 host 已接通。

# 联系记录与验收口径

用于批量交付、联系池增量或模型输出；可适配现有项目字段，不另建竞争主账本。

## 最小记录

| 字段 | 含义 |
|---|---|
| subject_id / source_record_ids | 原始人物稳定键和原来源记录；不得把新分组ID冒充原记录 |
| contact_type | personal_email / academic_email / work_email / professional_phone / professional_handle / contact_page |
| value / url | 原值、必要规范化值或公开联系页；未取得值保持null，不写猜测值 |
| identity_status | matched / unresolved / conflicting；matched附原始互链或姓名之外的经历依据，不要求机械凑证据条数 |
| source_kind | first_party_professional / official_academic / publication / authorised_record / provider / search_snippet |
| source_id / source_url / source_pointer | 原出处、实际存在的字段或段落位置；本地私有指针仅留私有账本 |
| evidence_quote | 支持归属与联系用途的最短原文；保留否定，不只摘邮箱 |
| retrieved_at / source_date / source_date_kind | 查询日与有据内容日期分开；没有内容日期就null，页脚不替代联系更新时间 |
| retrieval_status | body_read / snippet_only / unreadable / no_result / not_attempted |
| freshness_status | self_reported_preferred / listed_use_unknown / historical / explicitly_retired / conflicting / unknown |
| reachability_status | unknown / provider_claim_only / actual_delivery_evidence / actual_bounce_evidence；初值unknown |
| novelty | new_value / existing_value_new_source / recovered_existing_field / recovered_cached_mention / duplicate_value；缓存首次入表不算新联网发现 |
| decision / reason | candidate_contact / historical_only / review / excluded；排除旧观察不删除来源 |
| cost / query_route | 实际费用、单位、是否未知、路线和重复调用；不写未经测量的模型成本 |
| outreach_preference / evidence | 本人明确外联偏好与原话；收集原值不等于外联许可 |
| coverage_bucket | known_source_contact / review_only / missing_value，按人互斥汇总 |
| school_route_eligibility / matched_school_ids | 是否在用户本轮学校渠道范围及原教育匹配；不是校友账户已存在 |
| institution_policy_source / applicability | 学校规则来源、查阅时间、适用院系／年份、冲突；不据通用规则生成个人未公开邮箱 |

存在性、内容、身份与可用性不可折叠成一个布尔值。`candidate_contact`是顾问可查看的联系线索，不是已可达、允许营销或能力认证。

缓存批次另保留 `mention_id`、原文位置、`observation_key`、入表前后状态和实际表格行。提及表允许未归属，人物联系表允许一人多值；原ID＋类型＋规范化值构成去重键，来源另存多条。未执行的推测方法写 `status=not_executed, count=null`。

执行模型另保留input SHA、provider/model/effort、规则版本、原raw输出、每轮反馈与修复、引用原句、校验错误和guard/worker回执；API与本地推理分别标明。`relation=candidate/other/unknown`只是一条联系线索的归属建议；`listed/historical/withdrawn/unknown`只描述来源状态。`ready_for_semantic_review`不是已采用；`semantic_review=pending`、`adopted=false`、`reachability=unknown`是默认值。取回结果后仍需按原证据进行语义核读，再由原账本owner写增量。模型未处理、输出失败、来源变动和语义未定分别统计。

## 默认分层

- **明确公开线索**：原页已读，职业/学术联系用途清楚，身份对应；无明确失效／冲突。当前使用可未知，但必须显示。新的页面也不能自动标“最新邮箱”。
- **原资料已有**：来源为已授权的CV/ATS/profile正文，说明是否读回公开原页；不算新发现。私人记录无需伪装成公开来源。
- **历史地址**：身份对应，明确来自旧学术／任职阶段；供顾问参考，不混入当前成果。
- **待核**：只有搜索摘要、同名未对应、来源冲突或缺少联系用途。不要给未对应人物挂上可直接使用的邮箱。
- **无结果／读取失败**：分别交付；不是本人没有邮箱。未知不影响候选人岗位评价。

覆盖分桶按每个人最强的已有证据：至少一个明确公开或原授权联系值／职业入口为 `known_source_contact`；只有历史／归属待核联系线索为 `review_only`；完全没有本人联系值为 `missing_value`。某人同时有新个人邮箱与旧学术邮箱，只在主覆盖中计一次，旧值继续作为观察保留。待核人员可再按历史时效、仅摘要／身份未定拆分；可达性始终独立。

## 语义检查例子（均为虚构，不含真实联系值）

1. 候选人的动态转发招聘广告，广告里有HR邮箱：排除为他人联系，不算候选人地址。
2. 同页两位作者只有通讯作者邮箱：只属于其明确标示的作者，不能复制给另一人。
3. 本人主页写旧学校邮箱不可用、列出新个人邮箱：新地址保留明确来源，旧地址标retired；不得把两者都计可用。
4. 原CV已列个人邮箱，本轮又在主页找到：补来源，新增联系值为零。
5. 学者已去公司，本人主页仍列学校邮箱：可保留明确公开线索，使用状态未知；不凭毕业／入职删掉。
6. 原页403，搜索摘要显示地址：snippet_only＋review；不称已读原文，也不称没有地址。
7. 学校只公布`firstname.surname`格式：保留学校规则线索，不实例化某人的邮箱。
8. ATS has_phone=true：仅记录存在性，电话明文和当前可用性仍未知。
9. 同名同校但相差十年的学位／相互矛盾的经历：conflicting，不能借另一人的联系值填缺项。

## 成本与效果

以同一批、同一去重口径计算，按路线分母列出，不把有主页人群的收益外推全池：

- 新增明确公开个人邮箱人数 / 该路线已处理人数。
- 新增明确公开学校邮箱人数单列；历史和待核不混入分子。
- 现有资料回收数、重复值数、原页失败数和同名排除数。
- 每100次原文读取获得的新增明确联系值。
- 可归集的实际总成本 / 新增明确联系值；分母为零时报告“无新增”，不用零单价。云端账单未提供时只报已知成本，不能称完整美元单价。
- 顾问使用后的送达／回复按实际尝试数计算；未外联不报告该指标。
