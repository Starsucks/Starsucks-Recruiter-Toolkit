#!/usr/bin/env python3
"""Local-only preparation, evidence keyword tags and self-contained HTML export."""
import argparse, collections, copy, datetime, html, json, pathlib, re, unicodedata
from urllib.parse import urlsplit, urlunsplit, parse_qs, unquote
from experience import derive as derive_experience
from artifact_contract import is_imt, write_result

ROOT=pathlib.Path(__file__).resolve().parents[1]
EMAIL=re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|[\w.+-]+\s*(?:\\?\[at\\?\]|\(at\))\s*[\w.-]+\s*(?:\\?\[dot\\?\]|\(dot\))\s*\w+",re.I)
PRIVATE_KEYS={"email","emails","phone","phones","mobile","wechat","whatsapp","cookie","cookies","authorization","api_key","access_token","secret","age","birthdate","date_of_birth","dob"}
TECH="技术"
TITLE_RULES=[('managing-director','Managing Director',r'\bmanaging director\b'),('executive-director','Executive Director',r'\bexecutive director\b'),('director','Director',r'\bdirector\b'),('head','Head',r'\b(?:co[- ]?)?head\b'),('lead','Lead',r'\blead\b'),('partner','Partner',r'\bpartner\b'),('principal','Principal',r'\bprincipal\b'),('portfolio-manager','Portfolio Manager',r'\bportfolio manager\b'),('manager','Manager',r'\bmanager\b'),('senior','Senior',r'\bsenior\b|\bSr\.'),('staff','Staff',r'\bstaff\b'),('vp','Vice President',r'\b(?:senior |executive )?vice president\b|\b(?:SVP|EVP|VP)\b'),('ceo','CEO',r'\bCEO\b|chief executive officer'),('cio','CIO',r'\bCIO\b|chief investment officer'),('cto','CTO',r'\bCTO\b|chief technology officer'),('founder','Founder',r'\b(?:co[- ]?)?founder\b')]

def title_markers(p):
    raw=p.get('role') or '';remaining=raw;out=[]
    for ident,label,pattern in TITLE_RULES:
        if ident=='partner' and re.search(r'\b(?:business|HR|talent|recruiting) partner\b',raw,re.I):continue
        m=re.search(pattern,remaining,re.I)
        if m:out.append({'id':ident,'label':label,'raw':m.group(0)});remaining=remaining[:m.start()]+' '*len(m.group(0))+remaining[m.end():]
    return out

def experience_bucket(p):
    e=p.get('experience_profile') or {}
    if not e.get('supported') or e.get('min_years') is None:return 'unknown'
    lo=e['min_years'];hi=e.get('max_years')
    if lo>=10:return '10+'
    if hi is None:return 'unknown'
    if lo>=0 and hi<3:return '0-3'
    if lo>=3 and hi<5:return '3-5'
    if lo>=5 and hi<10:return '5-10'
    return 'unknown'

def people(d):
    return [p for k in ("people","ats_extra","apollo_preview") for p in d.get(k,[])]

def norm_name(s):
    s=re.sub(r"[,，\s]+(?:CFA|FRM|Ph\.?D\.?)\b.*","",s or "",flags=re.I)
    return "".join(c for c in unicodedata.normalize("NFKC",s).casefold() if c.isalnum())

def url(s):
    u=urlsplit(str(s or ""))
    if u.scheme not in ("https","http") or not u.hostname or u.username or u.password:
        raise ValueError("来源链接必须是无凭据的http/https URL")
    return str(s)

def profile(s):
    u=urlsplit(url(s));host=u.hostname.lower()
    if host=="linkedin.com" or host.endswith(".linkedin.com"):
        if not re.fullmatch(r"/in/[^/]+/?",u.path):return None
        return "https://www.linkedin.com"+u.path.lower().rstrip("/")
    return None

def guard(v,path="root"):
    if isinstance(v,dict):
        for k,x in v.items():
            if k.casefold() in PRIVATE_KEYS:raise ValueError("公共数据含私有字段："+path+"."+k)
            guard(x,path+"."+k)
    elif isinstance(v,list):
        for i,x in enumerate(v):guard(x,path+"["+str(i)+"]")
    elif isinstance(v,str):
        text=unquote(unquote(v))
        if EMAIL.search(text) or re.search(r"mailto:|tel:|https?://(?:wa\.me|t\.me|api\.whatsapp\.com)/",text,re.I):
            raise ValueError("公共数据含直接联络信息："+path)
        if re.search(r"(?:手机|电话|微信|phone|mobile|wechat)\s*[:：]\s*[+\d][\d ()-]{7,}",text,re.I):
            raise ValueError("公共数据含号码："+path)

def validate(d):
    guard(d)
    datetime.date.fromisoformat(d["asOf"][:10])
    keys=set();ats=collections.defaultdict(set)
    for p in people(d):
        if not p.get("key") or not p.get("name"):raise ValueError("人物缺稳定key或姓名")
        if p["key"] in keys:raise ValueError("重复人物key："+p["key"])
        keys.add(p["key"])
        for s in p.get("sources",[]):url(s["url"])
        for ident in p.get("gllue_ids",[]):
            ident=str(ident)
            if not ident.isdecimal():raise ValueError("Gllue候选人ID必须是实际数字ID")
            evidence=False
            for s in p.get("sources",[]):
                u=urlsplit(s["url"])
                if "candidate" in u.path.lower() and (ident in parse_qs(u.query).get("id",[]) or re.search(r"/"+re.escape(ident)+r"(?:/|$)",u.path)):
                    evidence=True
            if not evidence:raise ValueError("Gllue ID缺对应候选人来源："+ident)
            ats[ident].add(p["key"])
        gh=p.get("github")
        if gh:
            u=urlsplit(url(gh["url"]))
            if u.hostname.lower() not in ("github.com","www.github.com") or not re.fullmatch(r"/[A-Za-z0-9-]+/?",u.path):
                raise ValueError("GitHub链接需为用户主页")
        ep=p.get('experience_profile')
        if ep and ep.get('supported'):
            if ep.get('min_years') is None or ep['min_years']<0 or (ep.get('max_years') is not None and ep['max_years']<ep['min_years']):raise ValueError('工作年限区间无效')
            if not ep.get('source_urls') or not ep.get('basis'):raise ValueError('工作年限缺来源或口径')
            for u in ep['source_urls']:url(u)
        for t in p.get("tags",[]):
            if not t.get('reviewed'):raise ValueError('未核对的候选标签不得直接展示')
            if not t.get("evidence"):raise ValueError("标签缺人物证据")
            for e in t["evidence"]:url(e["source_url"])
    if any(len(v)>1 for v in ats.values()):raise ValueError("同一已确认Gllue ID对应多个人物key，需先去重")
    return d

def load(p):
    return validate(json.loads(pathlib.Path(p).read_text(encoding="utf-8")))

def plan(d):
    ids=collections.defaultdict(set);profiles=set();queue=[];names=collections.defaultdict(list);cache=collections.defaultdict(list)
    for p in people(d):
        n=norm_name(p["name"])
        if n:names[n].append(p["key"])
        for provider,field in (("fullenrich","vendorEvidence"),("apollo","apolloEvidence")):
            if p.get(field,{}).get("recordId"):ids[provider].add(str(p[field]["recordId"]))
        for s in p.get("sources",[]):
            canonical=profile(s["url"])
            if canonical:profiles.add(canonical)
            cache[s["url"].split("#")[0]].append(p["key"])
        critical=[];optional=[]
        if not p.get("role") or "未提供" in p.get("role",""):critical.append("岗位")
        if p.get("region") in (None,"","地点待核") or not p.get("location"):critical.append("具体地点")
        if not p.get("period") or any(x in p.get("period","") for x in ("未提供","未展开")):critical.append("任期")
        if p.get("pending"):critical.append("材料冲突／对应待核")
        if not p.get("education") or all("未展示" in x for x in p["education"]):optional.append("教育背景")
        if not p.get("github") and re.search(r"工程|开发|software|engineer|Ph.?D|博士",p.get("role","")+" ".join(p.get("education",[])),re.I):optional.append("本人主页／GitHub")
        if critical or optional:queue.append({"key":p["key"],"name":p["name"],"pool":p.get("pool"),"critical":critical,"optional":optional,"channels":["现有ATS/职业摘要","仅缺项的机构或本人来源"]})
    queue.sort(key=lambda x:(not bool(x["critical"]),x["name"].casefold()))
    return {"asOf":d["asOf"],"exclusions":{"fullenrich_ids":sorted(ids["fullenrich"]),"apollo_ids":sorted(ids["apollo"]),"professional_network_urls":sorted(profiles),"note":"仅查询计划；发送排除条件前重新核对实时接口及授权。"},
            "followup":queue,"possible_duplicate_names":[v for v in names.values() if len(v)>1],
            "source_cache":[{"url":u,"person_keys":sorted(set(v))} for u,v in cache.items()]}

def evidence_units(p):
    units=list(p.get("tag_evidence",[]))
    source=next((s for s in p.get("sources",[]) if "linkedin" in s["url"]),None) or next(iter(p.get("sources",[])),None)
    if not source:return units
    ctx="当前工作（资料自述）" if p.get("pool")=="现任线索" else "既往或未定任期"
    for field in ("role","headline","work"):
        if p.get(field):
            raw=p[field];text=' | '.join(x for x in re.split(r'\s*[|;]\s*',raw) if not re.search(r'Ph\.?D|Doctor of|博士|Master of|Bachelor of',x,re.I)) if field!='work' else raw
            if re.search(r'\brecruit|\btalent|\bHR\b',text,re.I):continue
            units.append({"text":text,"evidence_text":raw if field!='work' else None,"field":field,"context":ctx,"source_url":source["url"],"source_label":source["label"]})
    for raw in p.get("experience",[]):
        text=re.split(r'\s+at\s+|\s+·\s+',raw,1,flags=re.I)[0]
        if re.search(r'\brecruit|\btalent|\bHR\b|\bPh\.?D\b|Doctor of',text,re.I):continue
        context='学术／教学或开源；不等于实盘经验' if re.search(r'teaching|research assistant|professor|student',text,re.I) else '既往或未定任期；按原记录日期理解'
        units.append({"text":text,"evidence_text":raw,"field":"experience","context":context,"source_url":source["url"],"source_label":source["label"]})
    return units

def load_catalog(knowledge_base=None):
    catalog=json.loads((ROOT/"assets/taxonomy.json").read_text())
    if knowledge_base:
        kb=json.loads(pathlib.Path(knowledge_base).read_text());entries={e["id"]:e for e in kb["entries"]}
        registry_path=pathlib.Path(knowledge_base).parent/'技能标签.json'
        if registry_path.exists():
            registry=json.loads(registry_path.read_text())
            if registry.get('knowledge_version')!=kb.get('version'):raise ValueError('知识主档与标签词典版本尚未对齐，请等待内容校验后刷新。')
            previous={t['id']:t for t in catalog['tags']};resolved=[]
            for item in registry.get('execution_tags',[]):
                pattern=item.get('match_pattern_for_review_only') or previous.get(item['id'],{}).get('pattern')
                if not pattern:continue
                re.compile(pattern)
                kid=item.get('kb_id');entry=entries.get(kid,{})
                resolved.append({'id':item['id'],'label':item['label'],'category':item.get('axis') or item.get('category'),'pattern':pattern,'kb_id':kid,'kb_ids':item.get('kb_ids') or ([kid] if kid else []),'definition':item.get('definition') or entry.get('definition'),'boundary':item.get('boundary') or entry.get('boundary'),'parent_ids':item.get('parent_ids') or item.get('parent_tag_ids') or [],'assignable_to_person':item.get('assignable_to_person',False),'catalogue_enabled':item.get('catalogue_enabled',False),'source_reserve_id':item.get('source_reserve_id'),'definition_status':item.get('review_status') or 'knowledge_registry'})
                for key in ('context_gate_required','context_gate','assignment_rule','definition_basis','financial_pack_batch'):
                    if key in item:resolved[-1][key]=copy.deepcopy(item[key])
            catalog['tags']=resolved;catalog['registry_authority']=registry.get('runtime_authority');catalog['unfamiliar_term_queue']=registry.get('unfamiliar_term_queue',[])
        for t in catalog["tags"]:
            if t.get("kb_id"):
                if t["kb_id"] not in entries:raise ValueError("当前知识库缺词条："+t["kb_id"])
                e=entries[t["kb_id"]]
                if not t.get('definition'):t["definition"]=e["definition"]
                if not t.get('boundary'):t["boundary"]=e["boundary"]
        catalog["knowledge_version"]=kb.get("version");catalog["knowledge_as_of"]=kb.get("as_of")
    return catalog

def hydrate(d,knowledge_base):
    out=copy.deepcopy(d);catalog=load_catalog(knowledge_base);index={t['id']:t for t in catalog['tags']}
    for p in people(out):
        for t in p.get('tags',[]):
            if t['id'] in index:
                for k in ('label','category','kb_id','kb_ids','definition','boundary','parent_ids'):t[k]=index[t['id']].get(k)
    out['tag_catalog']=catalog
    return validate(out)

def tag(d,knowledge_base=None):
    catalog=load_catalog(knowledge_base)
    out=copy.deepcopy(d)
    for p in people(out):
        tagged=[]
        for rule in catalog["tags"]:
            if rule.get('catalogue_enabled') is False:continue
            ev=[];seen=set()
            for unit in evidence_units(p):
                text=re.sub(r'https?://\S+','',unit.get("text") or "")
                m=re.search(rule["pattern"],text,re.I)
                if not m:continue
                prefix=text[max(0,m.start()-25):m.start()]
                if re.search(r"(?:\bno|\bnot|\bwithout|\bnot (?:use|using|used|have)|\bno (?:experience|knowledge)(?: of| with| in)?|不会|没有|未使用|不使用|不涉及)\W*$",prefix,re.I):continue
                quote=(unit.get('evidence_text') or text[max(0,m.start()-65):min(len(text),m.end()+100)]).replace("\n"," ")[:260]
                k=(unit.get("source_url"),unit.get("field"),quote)
                if k in seen:continue
                seen.add(k);ev.append({k:unit.get(k,"") for k in ("source_url","source_label","field","context")}|{"quote":quote})
            if ev:
                t={k:v for k,v in rule.items() if k!="pattern"};t["status"]="source_keyword";t["evidence"]=ev[:5];tagged.append(t)
        p["tag_candidates"]=tagged
    out["tag_catalog"]=catalog
    return validate(out)

def review(d,decisions):
    out=copy.deepcopy(d);idx={p['key']:p for p in people(out)}
    for row in decisions:
        p=idx[row['key']];candidates={t['id']:t for t in p.get('tag_candidates',[])}
        approved={t['id']:t for t in p.get('tags',[])}
        for ident in row.get('accept',[]):
            t=copy.deepcopy(candidates[ident])
            if t.get('assignable_to_person') is False:raise ValueError('该候选标签尚未达到知识词典启用条件')
            if not row.get('reason'):raise ValueError('标签审核需记录依据')
            t['reviewed']=True;t['review_note']=row['reason'];approved[ident]=t
        for ident in row.get('reject',[]):approved.pop(ident,None)
        p['tags']=list(approved.values())
    return validate(out)

def terms(d):
    out=[]
    for x in d.get('unfamiliar_terms',[]):
        if not x.get('term') or not x.get('context') or not x.get('lookup_status'):raise ValueError('陌生术语缺词形/匿名上下文/知识库匹配状态')
        if x.get('person_name') or x.get('gllue_id'):raise ValueError('知识交接队列不得含人物标识')
        out.append({k:x.get(k) for k in ('term','context','category_guess','lookup_status','official_source_url','seen_on','status')})
    return {'asOf':d['asOf'],'note':'待核队列，不是已归档词条或已确认标签。人物来源留在Mapping私有记录。','terms':out}

def experience(d):
    out=copy.deepcopy(d)
    for p in people(out):
        p['experience_profile']=derive_experience(p.get('education_evidence',[]),p.get('employment_evidence',[]),out['asOf'],p.get('employment_history_complete') is True)
    return validate(out)

def esc(s):
    return html.escape(str(s or ""),quote=True)

def link(label,u,cls=""):
    return '<a class="'+esc(cls)+'" href="'+esc(url(u))+'" target="_blank" rel="noopener noreferrer">'+esc(label)+'</a>'

def line(label,value):
    if value in (None,"",[]):return ""
    if isinstance(value,list):value="\n".join(str(x) for x in value)
    return '<div class="line"><span class="label">'+esc(label)+'</span><span>'+esc(value)+'</span></div>'

def ats_url(p,ident):
    for s in p.get('sources',[]):
        u=urlsplit(s['url'])
        if 'candidate' in u.path.lower() and (str(ident) in parse_qs(u.query).get('id',[]) or re.search(r'/'+re.escape(str(ident))+r'(?:/|$)',u.path)):return s['url']
    raise ValueError('Gllue候选人来源缺失')

def filter_tags(p,catalog):
    index={t['id']:t for t in catalog.get('tags',[])};ids=set(t['id'] for t in p.get('tags',[]));queue=list(ids)
    while queue:
        ident=queue.pop()
        for parent in index.get(ident,{}).get('parent_ids') or []:
            if parent in index and parent not in ids:ids.add(parent);queue.append(parent)
    return ids

def card(p,catalog=None):
    tags=p.get("tags",[]);tech=[t for t in tags if t["category"]==TECH];biz=[t for t in tags if t["category"]!=TECH]
    priority=['desk-delta-one','product-etf','strategy-statarb','strategy-hft','strategy-index-rebalance','product-options']
    biz.sort(key=lambda t:priority.index(t['id']) if t['id'] in priority else len(priority))
    featured=(tech[:2]+biz[:2]);featured+= [t for t in tags if t not in featured][:max(0,4-len(featured))]
    marks=[]
    for ident in p.get("gllue_ids",[]):
        u=ats_url(p,ident)
        marks.append(link("Gllue #"+str(ident),u))
    for ident in p.get("possible_gllue_ids",[]):
        # Retain an actual supplied source when known; no invented tenant URL.
        src=next((s["url"] for s in p.get("sources",[]) if str(ident) in parse_qs(urlsplit(s["url"]).query).get("id",[])),None)
        marks.append(link("候选对应 #"+str(ident)+" · 待核",src) if src else esc("候选对应 #"+str(ident)+" · 待核"))
    if p.get("github"):marks.append(link("GitHub"+(" · 对应待核" if p["github"].get("pending") else ""),p["github"]["url"],"github"))
    body=line("岗位",p.get("role"))+line("资料状态",p.get("status"))+line("地点",p.get("location") or "具体城市待核")+line("部门／职能",p.get("department") or "正式部门未披露；按岗位归类")+line("已用渠道",p.get("channels"))
    body+=line("任期",p.get("period"))+line("背景",p.get("education"))+line("职业记录",p.get("experience"))+line("职责",p.get("work"))
    ep=p.get('experience_profile') or {};bucket=experience_bucket(p);bucket_label={'0-3':'0–3年','3-5':'3–5年','5-10':'5–10年','10+':'10+年','unknown':'年限未知'}[bucket]
    body+=line('工作年限分组',bucket_label)+line('工作年限证据',ep.get('display') or '最高学历毕业起点或毕业后正式工作证据不足；年限未知。')+line('年限口径',ep.get('basis'))
    if ep.get('source_urls'):body+='<div class="source-links">'+' · '.join(link('年限来源',u) for u in ep['source_urls'])+'</div>'
    marks_title=title_markers(p);body+=line('Title文字标记',[t['raw'] for t in marks_title])+line('Title口径','只识别本卡岗位中的称谓；不自动证明人员管理、合伙人身份或P&L权限。' if marks_title else '')
    if p.get("atsEvidence"):body+=line("ATS任期",p["atsEvidence"].get("period"))+line("ATS日期",p["atsEvidence"].get("sourceDate"))+line("身份对应",p.get("gllue_match"))
    for field,label in (("vendorEvidence","FullEnrich"),("apolloEvidence","Apollo")):
        v=p.get(field)
        if not v:continue
        body+=line(label+"岗位／地点",(v.get("role") or "")+" · "+(v.get("location") or "地点未提供"))+line(label+"记录ID",v.get("recordId"))+line(label+"对应",v.get("matchedBy") or v.get("match"))+line(label+"任期",v.get("jumpPeriod"))+line(label+"履历",v.get("experience"))+line(label+"背景",v.get("education"))+line(label+"日期",v.get("sourceDate"))
    for e in p.get("publicEvidence",[]):body+=line(e.get("channel") or "公开来源",e.get("fact"))+line("来源日期",e.get("sourceDate"))
    if tags:
        body+='<details class="tag-evidence"><summary>标签证据与语境 · '+str(len(tags))+'</summary>'
        for t in tags:
            body+='<div class="tag-proof">'+line("标签",t["category"]+" · "+t["label"])+line("知识词条",t.get("kb_id") or "工作检索扩展；未建立核心词条")
            for e in t["evidence"]:body+=line("语境",e["context"])+line("原文",e["quote"])+line("字段",e["field"])+'<div>'+link(e["source_label"] or "证据来源",e["source_url"])+'</div>'
            body+='</div>'
        body+='</details>'
    body+=line("待核",p.get("pending"))+'<div class="source-links">'+ ' · '.join(link(s["label"],s["url"]) for s in p.get("sources",[]))+'</div>'+line("资料日期",(p.get("sourceDate") or "源更新时间未知")+"；"+(p.get("sourceLevel") or ""))
    def badge_label(t):
        contexts=[e.get('context','') for e in t['evidence']]
        suffix='' if any('当前工作' in x for x in contexts) else '·资料' if any('资料技能词' in x for x in contexts) else '·学术' if all('学术' in x for x in contexts) else '·经历'
        return t['label']+suffix
    badges=''.join('<span class="tag">'+esc(badge_label(t))+'</span>' for t in featured)
    if len(tags)>len(featured):badges+='<span class="tag">+'+str(len(tags)-len(featured))+'</span>'
    title_badges=''.join('<span class="title-tag">'+esc(t['label'])+'</span>' for t in marks_title[:2])
    return '<details class="person" data-key="'+esc(p["key"])+'" data-tags="'+esc(" ".join(sorted(filter_tags(p,catalog or {}))))+'" data-years="'+bucket+'" data-titles="'+esc(' '.join(t['id'] for t in marks_title))+'"><summary><span class="name">'+esc(p["name"])+'</span><span class="marks">'+' · '.join(marks)+'</span><span class="tags">'+title_badges+badges+'</span></summary><div class="body">'+body+'</div></details>'

def render(d):
    pps=people(d);pools=list(dict.fromkeys(p.get("pool","待核") for p in pps))
    if "现任线索" in pools:pools.remove("现任线索");pools.insert(0,"现任线索")
    scope=d.get("scope",{});regions=scope.get("regions") or list(dict.fromkeys(p.get("region") or "地点待核" for p in pps));regions=list(dict.fromkeys(regions+[p.get("region") or "地点待核" for p in pps]))
    sections=[]
    for pool in pools:
        members=[p for p in pps if p.get("pool","待核")==pool];content=""
        for region in regions:
            ps=[p for p in members if (p.get("region") or "地点待核")==region]
            if not ps:continue
            groups=""
            order=scope.get('functions') or ['交易／组合','量化研究','软件／量化开发','硬件／FPGA','基础设施／运维','数据／机器学习','职能支持','职能待核']
            for fn in sorted(dict.fromkeys(p.get("function") or "职能待核" for p in ps),key=lambda x:(order.index(x) if x in order else len(order),x)):
                group=[p for p in ps if (p.get("function") or "职能待核")==fn]
                group.sort(key=lambda p:p["name"].casefold())
                groups+='<div class="function"><h3>'+esc(fn)+' <span class="group-count">'+str(len(group))+'</span></h3><div class="members">'+''.join(card(p,d.get('tag_catalog')) for p in group)+'</div></div>'
            content+='<section class="region"><h2>'+esc(region)+' <span class="region-count">'+str(len(ps))+'</span></h2>'+groups+'</section>'
        if pool=="现任线索":sections.append('<section class="pool primary"><h2 class="pool-title">履历列现任 <span class="pool-count">'+str(len(members))+'</span></h2><div class="regions">'+content+'</div></section>')
        else:sections.append('<details class="pool"><summary>'+esc(pool)+' <span class="pool-count">'+str(len(members))+'</span></summary><div class="regions">'+content+'</div></details>')
    used={t["id"]:t for p in pps for t in p.get("tags",[])}
    catalogue_index={t['id']:t for t in d.get('tag_catalog',{}).get('tags',[])}
    for p in pps:
        for ident in filter_tags(p,d.get('tag_catalog',{})):
            if ident in catalogue_index and ident not in used:used[ident]=catalogue_index[ident]
    def options(technical):
        ts=sorted([t for t in used.values() if (t["category"]==TECH)==technical],key=lambda t:(t["category"],t["label"].casefold()))
        opts='<option value="">全部'+("技术" if technical else "业务／产品／策略")+'</option>'
        for t in ts:
            n=sum(t['id'] in filter_tags(p,d.get('tag_catalog',{})) for p in pps)
            opts+='<option value="'+esc(t["id"])+'">'+esc(t["category"]+" · "+t["label"])+' ('+str(n)+')</option>'
        return opts
    glossary=''.join('<div>'+line(t["category"],t["label"])+line("定义",t.get("definition"))+line("边界",t.get("boundary"))+line("知识ID",t.get("kb_id") or "工作检索扩展")+'</div>' for t in used.values())
    audit=''.join(line(x["channel"],x["result"]) for x in d.get("channelAudit",[]))
    notes=''.join(line("范围",x) for x in d.get("notes",[])+d.get("coverageNotes",[]))
    template=(ROOT/"assets/page.html").read_text()
    title_options='<option value="">全部Title</option>'+''.join('<option value="'+ident+'">'+esc(label)+' ('+str(sum(any(t['id']==ident for t in title_markers(p)) for p in pps))+')</option>' for ident,label,_ in TITLE_RULES if any(any(t['id']==ident for t in title_markers(p)) for p in pps))
    result=template.replace("__TITLE__",esc(d.get("title") or "公司人员 Mapping")).replace("__ASOF__",esc(d["asOf"])).replace("__COUNT__",str(len(pps))).replace("__TECH_OPTIONS__",options(True)).replace("__BUS_OPTIONS__",options(False)).replace('__TITLE_OPTIONS__',title_options).replace("__ARRAY__","".join(sections)).replace("__GLOSSARY__",glossary).replace("__AUDIT__",audit+notes)
    guard(result)
    return result

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("action",choices=("validate","plan","tags","review","terms","experience","render"));ap.add_argument("input");ap.add_argument("--out");ap.add_argument("--knowledge-base");ap.add_argument('--decisions');ap.add_argument('--project-context',choices=('auto','imt','generic'),default='auto');a=ap.parse_args()
    d=load(a.input)
    if a.action=='render' and a.knowledge_base:d=hydrate(d,a.knowledge_base)
    if a.action=="validate":print(json.dumps({"ok":True,"records":len(people(d))}));return
    if not a.out:ap.error("--out is required")
    if a.action=='review' and not a.decisions:ap.error('--decisions is required for review')
    result=plan(d) if a.action=="plan" else tag(d,a.knowledge_base) if a.action=="tags" else review(d,json.loads(pathlib.Path(a.decisions).read_text())) if a.action=='review' else terms(d) if a.action=='terms' else experience(d) if a.action=='experience' else render(d)
    imt=is_imt(a.project_context,a.input,a.out)
    print(json.dumps(write_result(result,d,a.input,a.out,a.action,imt),ensure_ascii=False))

if __name__=="__main__":main()
