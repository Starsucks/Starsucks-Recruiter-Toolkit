#!/usr/bin/env python3
"""Extract explicit contact mentions from a caller-scoped local source manifest.

No network, person assignment, email guessing, or contact-ledger mutation.
Each mention retains the original quote/location and requires a disposition.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

LOCAL=r"[A-Za-z0-9_!#$%&'+/=?^`|.\-]+"
DOMAIN=r'(?:[A-Za-z0-9](?:[A-Za-z0-9\-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,24}'
EMAIL=re.compile(r'(?<![A-Za-z0-9_.+\-])('+LOCAL+r')@('+DOMAIN+r')(?![A-Za-z0-9_\-])')
GROUP=re.compile(r'\{([^{}\n]{1,180})\}\s*@\s*('+DOMAIN+r')')
OBF=re.compile(r'(?<![A-Za-z0-9_.+\-])('+LOCAL+r')\s*(?:(?i:\[at\]|\(at\))|\s+AT\s+)\s*([A-Za-z0-9\-]+(?:(?:\s*(?:(?i:\[dot\]|\(dot\))|\s+DOT\s+)\s*|\.)[A-Za-z0-9\-]+)+)')
WEB_HEADER=re.compile(r'^([^\n]*?) \((https?://[^\n]+)\)\n(cite[^\n]+)',re.M)
LABELLED=re.compile(r'(?i)(?<![A-Za-z0-9])(?:wechat\b|weixin\b|微信|QQ\b|phone\b|mobile\b|telephone\b|tel\b|电话|手机)\s*(?:ID)?\s*[:：=]?\s*([+()\d][\d ()\-.]{5,24}\d|[A-Za-z][A-Za-z0-9_\-]{5,30})')

def pointer_get(obj,pointer):
    if pointer in ('',None):return obj
    if not pointer.startswith('/'):raise ValueError('JSON pointer must start with /')
    for k in pointer[1:].split('/'):
        k=k.replace('~1','/').replace('~0','~')
        obj=obj[int(k)] if isinstance(obj,list) else obj[k]
    return obj

def leaves(obj,pointer=''):
    if isinstance(obj,str):yield pointer,obj
    elif isinstance(obj,dict):
        for k,v in obj.items():yield from leaves(v,pointer+'/'+str(k).replace('~','~0').replace('/','~1'))
    elif isinstance(obj,list):
        for i,v in enumerate(obj):yield from leaves(v,pointer+'/'+str(i))

def mentions(text):
    found=[];group_spans=[]
    for m in GROUP.finditer(text):
        parts=[x.strip() for x in m.group(1).split(',')]
        if len(parts)>12 or not all(re.fullmatch(LOCAL,x) for x in parts):continue
        group_spans.append(m.span())
        for local in parts:found.append((m.start(),m.end(),local+'@'+m.group(2),'email','explicit_named_author_list'))
    for m in EMAIL.finditer(text):
        if any(a<=m.start()<b for a,b in group_spans):continue
        if m.start() and text[m.start()-1]=='*':continue
        found.append((m.start(),m.end(),m.group(0),'email','literal'))
    for m in OBF.finditer(text):
        domain=re.sub(r'\s*(?:\[dot\]|\(dot\)|\s+dot\s+)\s*','.',m.group(2),flags=re.I)
        value=m.group(1)+'@'+domain
        if EMAIL.fullmatch(value):found.append((m.start(),m.end(),value,'email','explicit_at_dot'))
    for m in LABELLED.finditer(text):
        label=m.group(0).lower();value=m.group(1).strip()
        kind='professional_handle' if any(x in label for x in ['wechat','weixin','微信','qq']) else 'phone'
        if value.lower() in {'unavailable','official','offical','followers','account','language'}:continue
        if kind=='phone' and not 7<=len(re.sub(r'\D','',value))<=15:continue
        found.append((m.start(),m.end(),value,kind,'labelled_literal'))
    seen=set()
    for start,end,value,kind,method in sorted(found):
        key=(start,end,value.casefold(),kind)
        if key in seen:continue
        seen.add(key)
        flags=[]
        if kind=='email' and re.match(r'\.\s+[a-z]{2}\b',text[end:]):flags.append('possible_split_domain_do_not_adopt_truncated_value')
        if kind=='email' and ('example.' in value.lower() or 'firstname' in value.lower()):flags.append('possible_format_example_not_a_personal_address')
        yield {'kind':kind,'value':value,'normalization':method,'quote':text[start:end],'format_flags':flags,
            'character_span':[start,end],'line_1based':text.count('\n',0,start)+1,
            'context':text[max(0,start-200):min(len(text),end+220)]}

def extract(manifest):
    output=[];sources=[];seen_docs={}
    for item in manifest:
        path=Path(item['path']).resolve();blob=path.read_bytes();digest=hashlib.sha256(blob).hexdigest()
        if item.get('sha256') and digest!=item['sha256']:raise ValueError('Source hash changed: '+str(path))
        srcid=item.get('source_id',digest[:20]);ptr=item.get('json_pointer')
        text=blob.decode('utf-8');node=pointer_get(json.loads(text),ptr) if ptr is not None else text
        duplicate=seen_docs.get((digest,ptr));seen_docs[(digest,ptr)]=srcid
        count=0
        for leaf,content in leaves(node,ptr or ''):
            headers=list(WEB_HEADER.finditer(content))
            for mention in mentions(content):
                preceding=[h for h in headers if h.start()<=mention['character_span'][0]]
                h=preceding[-1] if preceding else None
                mid=hashlib.sha256(json.dumps([digest,leaf,mention['character_span'],mention['kind'],mention['value']],ensure_ascii=False).encode()).hexdigest()[:24]
                org=bool(re.search(r'/(company|organization|organisation)(/|$)',leaf,re.I))
                mention.update(mention_id=mid,source_id=srcid,source_path=str(path),source_sha256=digest,
                    source_pointer=leaf,candidate_hints=item.get('candidate_ids',[]),
                    source_kind=item.get('source_kind','unknown'),source_scope='organization_field' if org else 'unassigned_context',
                    attribution='unreviewed',retrieval_status=item.get('retrieval_status','cached_unspecified'))
                if h:
                    mention['page_url']=h.group(2).split(' ; rewritten summary')[0]
                    mention['page_title']=h.group(1)
                    mention['retrieval_status']='search_snippet' if re.search(r'turn\w*search\d',h.group(3)) else 'cached_body'
                output.append(mention);count+=1
        sources.append(dict(source_id=srcid,path=str(path),sha256=digest,bytes=len(blob),json_pointer=ptr,
            candidate_ids=item.get('candidate_ids',[]),mentions=count,duplicate_of=duplicate,status='scanned'))
    return {'sources':sources,'mentions':output,'summary':{'sources':len(sources),'mentions':len(output),
        'unique_mentions':len({x['mention_id'] for x in output}),'automatic_assignments':0,'network_calls':0}}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--manifest',required=True);p.add_argument('--output',required=True);a=p.parse_args()
    data=extract(json.loads(Path(a.manifest).read_text()))
    out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(data,ensure_ascii=False,indent=2));out.chmod(0o600)
    print(json.dumps(data['summary']))

if __name__=='__main__':main()
