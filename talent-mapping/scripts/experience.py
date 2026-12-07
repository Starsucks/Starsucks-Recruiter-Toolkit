"""Conservative post-highest-graduation professional experience intervals."""
import datetime
def day(s):return datetime.date.fromisoformat(s)
def union_days(intervals):
    merged=[]
    for a,z in sorted(intervals):
        if z<=a:continue
        if merged and a<=merged[-1][1]:merged[-1]=(merged[-1][0],max(z,merged[-1][1]))
        else:merged.append((a,z))
    return sum((z-a).days for a,z in merged)
def derive(educations,jobs,as_of,complete=False):
    now=day(as_of[:10]);unknown={"supported":False,"display":"最高学历毕业日期、完成状态或毕业后正式工作证据不足；年限未知。","basis":"从已读材料最高学历毕业后累计正式工作；PTA/Internship/实习及毕业前经历不计。"}
    degrees=[e for e in educations if e.get("level") in (1,2,3)]
    if not degrees:return unknown
    highest=max(e["level"] for e in degrees);tops=[e for e in degrees if e["level"]==highest]
    if any(e.get("completed") is not True or not e.get("end_earliest") or not e.get("end_latest") for e in tops):return unknown
    # A later same-level degree also changes the user's highest-degree graduation origin.
    g0=max(day(e["end_earliest"]) for e in tops);g1=max(day(e["end_latest"]) for e in tops)
    if g1>now or g0>g1:return unknown
    if any(e.get("level")==0 and e.get("could_be_higher") for e in educations):return unknown
    lower=[];upper=[];sources=[e["source_url"] for e in tops if e.get("source_url")]
    for j in jobs:
        if j.get("work_type")!="formal":continue
        if not all(j.get(k) for k in ("start_earliest","start_latest","end_earliest","end_latest")):continue
        a0,a1,z0,z1=(day(j[k]) for k in ("start_earliest","start_latest","end_earliest","end_latest"))
        lower.append((max(g1,a1),min(now,z0)));upper.append((max(g0,a0),min(now,z1)))
        if j.get("source_url"):sources.append(j["source_url"])
    lo=union_days(lower)/365.25
    # If the source is incomplete, hidden post-graduation work remains possible.
    hi=union_days(upper)/365.25 if complete else max(0,(now-g0).days/365.25)
    if hi<lo:hi=lo
    if not sources:return unknown
    return {"supported":True,"min_years":round(lo,4),"max_years":round(hi,4),
            "display":"可确认的毕业后正式工作累计至少约"+str(round(lo,1))+"年；结合日期精度与材料完整性，可能范围约"+str(round(lo,1))+"–"+str(round(hi,1))+"年。上限不是已确认工作时长；区间跨组时保持未知。",
            "basis":"最高已列学历毕业起点区间 "+g0.isoformat()+" 至 "+g1.isoformat()+"；只累计该起点之后的明确正式任职，PTA/Internship/实习/在读经历不计，重叠工作不重复累计。"+("来源完整时按任职区间计上下限。" if complete else "履历不保证完整，未显示工作可能存在，上限仅以毕业后可用时间约束，不把空档断言为工作。"),
            "source_urls":list(dict.fromkeys(sources))}
