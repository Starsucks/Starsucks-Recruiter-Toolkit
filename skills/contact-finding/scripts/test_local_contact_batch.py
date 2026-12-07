"""Offline regression tests. All people and contacts are synthetic."""
import contextlib, copy, io, json, os, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import local_contact_batch as b

class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.identity=self.root/'identity.txt';self.identity.write_text('Example Person: Example University, robot planning, degree 2020.')
        self.page=self.root/'page.txt';self.page.write_text('Example Person, Example University, robot planning. Contact: example@example.invalid')
        self.ref={'path':str(self.identity),'sha256':b.digest(self.identity.read_bytes())}
        self.c=[{'id':'T1','subject_key':'synthetic-T1','record_ids':['r1'],'name':'Example Person','identity_sources':[self.ref]}]
        value='example@example.invalid';text=self.page.read_text();lo=text.index(value)
        self.m={'mention_id':'M1','kind':'email','value':value,'source_path':str(self.page),'source_sha256':b.digest(self.page.read_bytes()),'character_span':[lo,lo+len(value)],'quote':value,'context':text,'candidate_hints':['T1']}
    def prepare(self,mentions=None,candidates=None):
        b.save(self.root/'c.json',candidates or self.c);b.save(self.root/'m.json',{'mentions':mentions if mentions is not None else [self.m]})
        with contextlib.redirect_stdout(io.StringIO()):b.prepare(NS(output=str(self.root/'batch'),candidates=str(self.root/'c.json'),mentions=str(self.root/'m.json')))
        return b.queue_checked(self.root/'batch/queue.json')
    def answer(self):return {'owner':{'source_id':'S2','quote':'Example Person'},'identity_basis':'education_details','relation':'candidate','freshness':'listed','evidence':[{'source_id':'S1','quote':self.identity.read_text()},{'source_id':'S2','quote':self.page.read_text()}],'reason':'姓名与具体研究经历相符，仅确认来源列出。'}
    def test_dedup_and_closed_dispositions(self):
        closed={**self.m,'mention_id':'M3','disposition':'linked_existing_or_reviewed_observation'}
        q=self.prepare([self.m,{**self.m,'mention_id':'M2'},closed]);self.assertEqual(len(q['tasks']),1)
        self.assertEqual(q['tasks'][0]['mention_ids'],['M1','M2']);self.assertEqual(len(q['tasks'][0]['payload']['sources']),2)
    def test_literal_evidence_is_not_semantic_acceptance(self):
        task=self.prepare()['tasks'][0];v=b.validate(json.dumps(self.answer()),task)
        self.assertFalse(v['adopted']);self.assertEqual(v['semantic_review'],'pending');self.assertEqual(v['reachability'],'unknown')
    def test_invented_quote_or_source_rejected(self):
        task=self.prepare()['tasks'][0]
        for change in [{'source_id':'S99','quote':'Example Person'},{'source_id':'S1','quote':'invented employment'}]:
            v=self.answer();v['evidence'][0]=change
            with self.assertRaises(ValueError):b.validate(json.dumps(v),task)
    def test_one_sided_identity_not_accepted(self):
        task=self.prepare()['tasks'][0];v=self.answer();v['evidence']=v['evidence'][1:]
        with self.assertRaises(ValueError):b.validate(json.dumps(v),task)
    def test_unknown_is_preserved(self):
        t=self.prepare()['tasks'][0];v=b.validate(json.dumps({'owner':None,'identity_basis':'unknown','relation':'unknown','freshness':'unknown','evidence':[],'reason':'依据不足'}),t)
        self.assertEqual(v['relation'],'unknown');self.assertFalse(v['adopted'])
    def test_changed_input_not_silently_used(self):
        t=self.prepare()['tasks'][0];t['payload']['candidate_name']='Changed Person'
        with self.assertRaises(ValueError):b.check_tasks([t])
        self.identity.write_text('changed source')
        with self.assertRaises(ValueError):b.ref_text(self.ref,{})
    def test_hold_defers(self):
        c=copy.deepcopy(self.c);c[0]['hold']=True
        self.assertEqual(self.prepare(candidates=c)['tasks'],[])
    def test_failed_outputs_are_checkpointed(self):
        t=self.prepare()['tasks'][0];pin={'adapter':None};run=self.root/'batch/runs/001';run.mkdir(parents=True)
        result={'id':t['id'],'input_sha256':t['input_sha256'],'model_pin':pin,'error':'bad_schema'}
        (run/'results.jsonl').write_text(json.dumps(result)+'\n'+'partial')
        self.assertEqual(len(b.prior_results(self.root/'batch',pin)),1)
        self.assertEqual(b.prior_results(self.root/'batch',{'adapter':'changed'}),{})
    def test_worker_requires_real_guard_before_loading(self):
        b.save(self.root/'request.json',{'batch_root':str(self.root)})
        with patch.dict(os.environ,{},clear=True), self.assertRaisesRegex(ValueError,'existing_guard_required'):
            b.worker(NS(request=str(self.root/'request.json'),output=str(self.root/'run')))
    def test_stop_prevents_dispatch(self):
        self.prepare();(self.root/'batch/STOP').touch()
        with patch.object(b.subprocess,'run') as p, self.assertRaisesRegex(ValueError,'batch_stopped'):
            b.run(NS(batch=str(self.root/'batch')))
        p.assert_not_called()
    def test_name_only_candidate_is_downgraded(self):
        t=self.prepare()['tasks'][0];v=self.answer();v['identity_basis']='name_only'
        self.assertEqual(b.validate(json.dumps(v),t)['proposed_relation'],'unknown')
    def test_nonmatching_literal_owner_is_not_accepted(self):
        t=self.prepare()['tasks'][0];v=self.answer();v['owner']['quote']='Example'
        self.assertEqual(b.validate(json.dumps(v),t)['proposed_relation'],'unknown')
    def test_conflict_is_not_proof_of_another_owner(self):
        t=self.prepare()['tasks'][0];v=self.answer();v.update(owner=None,relation='other',identity_basis='conflicting')
        self.assertEqual(b.validate(json.dumps(v),t)['proposed_relation'],'unknown')
    def test_retirement_marker_is_not_automatic_retirement(self):
        t=self.prepare()['tasks'][0];t['payload']['sources'][1]['text']+=' My old address is no longer available.'
        v=b.validate(json.dumps(self.answer()),t)
        self.assertTrue(v['source_warnings']);self.assertEqual(v['freshness'],'listed');self.assertFalse(v['adopted'])

if __name__=='__main__':unittest.main()
