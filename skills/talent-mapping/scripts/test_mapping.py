import copy,unittest,json,pathlib,tempfile
import mapping as m
from experience import derive
def sample():
    return {"asOf":"2026-10-30","title":"测试公司人员阵列","people":[{"key":"p1","name":"测试记录甲","role":"Software Engineer","region":"测试地区","location":"测试城市","function":"软件／开发","pool":"现任线索","sources":[{"label":"已读职业材料","url":"https://example.org/professional"}],"gllue_ids":[],"education":[],"experience":[]}]}
class MappingTests(unittest.TestCase):
    def test_name_identity(self):
        self.assertNotEqual(m.norm_name("张三"),"")
        self.assertNotEqual(m.norm_name("张三"),m.norm_name("李四"))
        d=sample();x=copy.deepcopy(d["people"][0]);x["key"]="p2";d["people"].append(x)
        self.assertEqual(len(m.plan(d)["possible_duplicate_names"]),1)
        self.assertEqual(len(d["people"]),2)
    def test_profile_normalization(self):
        self.assertEqual(m.profile("https://hk.linkedin.com/in/Sample/?trk=x"),"https://www.linkedin.com/in/sample")
        self.assertIsNone(m.profile("https://www.linkedin.com/talent/profile/opaque"))
    def test_contact_and_credentials_rejected(self):
        for value in ("a@example.org","a[at]example[dot]org","mailto:a%40example.org","https://t.me/user","手机: 13812345678"):
            with self.subTest(value=value),self.assertRaises(ValueError):m.guard(value)
        for key in ("email","api_key","cookie","age","date_of_birth"):
            with self.subTest(key=key),self.assertRaises(ValueError):m.guard({key:"x"})
    def test_gllue_proof_and_vendor_separation(self):
        d=sample();p=d["people"][0];p["gllue_ids"]=["vendor-opaque"]
        with self.assertRaises(ValueError):m.validate(d)
        p["gllue_ids"]=["123"]
        with self.assertRaises(ValueError):m.validate(d)
        p["sources"].append({"label":"Gllue实际记录","url":"https://test.gllue.com/crm/candidate/detail?id=123"})
        m.validate(d);self.assertIn("Gllue #123",m.render(d))
        p["sources"][-1]["url"]="https://test.gllue.com/candidate/123"
        self.assertIn("Gllue #123",m.render(m.validate(d)))
    def test_ambiguous_seniority(self):
        self.assertEqual(m.experience_bucket({}),"unknown")
        self.assertEqual(m.experience_bucket({"experience_profile":{"supported":True,"min_years":2,"max_years":None}}),"unknown")
        self.assertEqual(m.experience_bucket({"experience_profile":{"supported":True,"min_years":2,"max_years":3}}),"unknown")
        for years,bucket in [(0,"0-3"),(3,"3-5"),(5,"5-10"),(10,"10+")]:
            self.assertEqual(m.experience_bucket({"experience_profile":{"supported":True,"min_years":years,"max_years":years}}),bucket)
        self.assertEqual(m.experience_bucket({"experience_profile":{"supported":True,"min_years":12,"max_years":None}}),"10+")
    def test_title_matches_preserve_meaning(self):
        markers=lambda role:[x["id"] for x in m.title_markers({"role":role,"name":"Lead Head"})]
        self.assertEqual(markers("Managing Director"),["managing-director"])
        self.assertNotIn("partner",markers("Senior HR Business Partner"))
        self.assertEqual(markers("Portfolio Manager"),["portfolio-manager"])
        self.assertEqual(markers("Software Engineer"),[])
        self.assertIn("lead",markers("Technical Lead"))
    def test_candidates_are_not_active(self):
        d=sample();d["people"][0]["role"]="C++ Software Engineer - ETF"
        out=m.tag(d);p=out["people"][0]
        ids={t["id"] for t in p["tag_candidates"]}
        self.assertIn("tech-cpp",ids);self.assertIn("product-etf",ids);self.assertNotIn("desk-delta-one",ids)
        self.assertFalse(p.get("tags"));self.assertNotIn('class="tag">C++',m.render(out))
        out=m.review(out,[{"key":"p1","accept":["tech-cpp"],"reason":"岗位明确写C++，核对为该人物岗位；未推定熟练度。"}])
        self.assertIn('class="tag">C++',m.render(out))
    def test_no_company_or_education_inference(self):
        d=sample();p=d["people"][0];p["education"]=["Python course"];p["company_description"]="C++ low latency";p["work"]="does not use C++"
        self.assertNotIn("tech-cpp",{t["id"] for t in m.tag(d)["people"][0]["tag_candidates"]})
        self.assertNotIn("tech-python",{t["id"] for t in m.tag(d)["people"][0]["tag_candidates"]})
    def test_glossary_not_a_person_tag(self):
        d=sample();d["people"][0]["role"]="ML Researcher"
        ids={t["id"] for t in m.tag(d)["people"][0]["tag_candidates"]}
        self.assertIn("method-ml",ids);self.assertNotIn("method-dl",ids)
    def test_escaping_and_unsafe_sources(self):
        d=sample();d["people"][0]["name"]='<img src=x onerror="alert(1)">'
        page=m.render(m.validate(d));self.assertIn("&lt;img",page);self.assertNotIn("<img src=x",page)
        d["people"][0]["sources"][0]["url"]="javascript:alert(1)"
        with self.assertRaises(ValueError):m.validate(d)
    def test_unknown_terms_do_not_become_tags(self):
        d=sample();d["unfamiliar_terms"]=[{"term":"未识别缩写","context":"匿名化职业描述中出现","lookup_status":"当前知识库未匹配","status":"unreviewed"}]
        self.assertEqual(len(m.terms(d)["terms"]),1);self.assertFalse(d["people"][0].get("tags"))
        d["unfamiliar_terms"][0]["person_name"]="某人"
        with self.assertRaises(ValueError):m.terms(d)
    def test_highest_graduation_and_internships(self):
        ed=[{'level':1,'completed':True,'end_earliest':'2016-06-30','end_latest':'2016-06-30','source_url':'https://example.org/cv'}, {'level':3,'completed':True,'end_earliest':'2022-06-30','end_latest':'2022-06-30','source_url':'https://example.org/cv'}]
        def job(a,z,kind):return {'work_type':kind,'start_earliest':a,'start_latest':a,'end_earliest':z,'end_latest':z,'source_url':'https://example.org/cv'}
        jobs=[job('2016-07-01','2022-06-01','formal'),job('2022-07-01','2025-06-01','internship'),job('2022-07-01','2025-06-01','pta'),job('2025-07-01','2026-10-30','formal')]
        e=derive(ed,jobs,'2026-10-30',True);self.assertLess(e['max_years'],2);self.assertEqual(m.experience_bucket({'experience_profile':e}),'0-3')
        self.assertEqual(m.experience_bucket({'experience_profile':derive(ed,jobs,'2026-10-30',False)}),'unknown')
    def test_graduation_not_completed(self):
        ed=[{'level':3,'completed':False,'end_earliest':'2026-01-01','end_latest':'2026-12-31','source_url':'https://example.org/cv'}]
        self.assertFalse(derive(ed,[],'2026-10-30')['supported'])
        ed.append({'level':0,'could_be_higher':True,'source_url':'https://example.org/cv'})
        ed[0]['completed']=True;ed[0]['end_latest']='2026-01-01'
        self.assertFalse(derive(ed,[],'2026-10-30')['supported'])
    def test_parent_filter_does_not_create_person_tags(self):
        p={'tags':[{'id':'convertible'}]};catalog={'tags':[{'id':'convertible','parent_ids':['bond']},{'id':'bond','parent_ids':['fixed-income']},{'id':'fixed-income','parent_ids':['bond']}]}
        self.assertEqual(m.filter_tags(p,catalog),{'convertible','bond','fixed-income'})
        self.assertEqual(p['tags'],[{'id':'convertible'}])
    def test_live_registry_version_and_review_gate(self):
        with tempfile.TemporaryDirectory() as temp:
            root=pathlib.Path(temp);kb=root/'核心知识.json';registry=root/'技能标签.json'
            kb.write_text(json.dumps({'version':'2','entries':[{'id':'TERM-1','definition':'已核定义','boundary':'适用条件'}]}))
            rule={'id':'test','label':'Test instrument','axis':'具体工具','kb_id':'TERM-1','match_pattern_for_review_only':r'\bTest\b','catalogue_enabled':True,'assignable_to_person':False,'parent_ids':[],'context_gate_required':True,'context_gate':'Must identify the financial meaning from this person’s material.'}
            registry.write_text(json.dumps({'knowledge_version':'1','execution_tags':[rule]}))
            with self.assertRaises(ValueError):m.load_catalog(kb)
            registry.write_text(json.dumps({'knowledge_version':'2','execution_tags':[rule],'runtime_authority':'execution_tags'}))
            d=sample();d['people'][0]['role']='Test trader';out=m.tag(d,kb)
            self.assertEqual(out['people'][0]['tag_candidates'][0]['definition'],'已核定义')
            self.assertEqual(out['people'][0]['tag_candidates'][0]['context_gate'],rule['context_gate'])
            with self.assertRaises(ValueError):m.review(out,[{'key':'p1','accept':['test'],'reason':'Keyword alone cannot bypass the registry gate.'}])
    def test_overlapping_formal_jobs_not_double_counted(self):
        ed=[{'level':2,'completed':True,'end_earliest':'2020-01-01','end_latest':'2020-01-01','source_url':'https://example.org/cv'}]
        j={'work_type':'formal','start_earliest':'2020-01-01','start_latest':'2020-01-01','end_earliest':'2022-01-01','end_latest':'2022-01-01','source_url':'https://example.org/cv'}
        self.assertLess(derive(ed,[j,j],'2026-10-30',True)['max_years'],2.01)
if __name__=="__main__":unittest.main()
