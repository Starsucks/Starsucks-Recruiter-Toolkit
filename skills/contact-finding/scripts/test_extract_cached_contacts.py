import hashlib,json,tempfile,unittest
from pathlib import Path
from extract_cached_contacts import mentions,extract

class CacheRecoveryTests(unittest.TestCase):
    def test_explicit_forms_and_named_authors(self):
        vals=list(mentions('Email: alice [at] lab [dot] edu; Authors {bob,carol}@lab.edu'))
        self.assertEqual({x['value'] for x in vals},{'alice@lab.edu','bob@lab.edu','carol@lab.edu'})
        self.assertTrue(all(x['quote'] for x in vals))
    def test_mask_and_ordinary_language_not_addresses(self):
        self.assertEqual(list(mentions('a****b@gmail.com; results presented at bit.ly/report; Wechat unavailable')),[])
    def test_explicit_handles_and_phone(self):
        vals=list(mentions('微信：sample_handle; Wechat: ExampleHandle; Phone: +1 (212) 555-0100'))
        self.assertEqual({x['kind'] for x in vals},{'professional_handle','phone'})
        self.assertEqual(len(vals),3)
    def test_negation_preserved(self):
        x=list(mentions('~~old@lab.edu~~ no longer available; use current@lab.edu'))[0]
        self.assertEqual(x['value'],'old@lab.edu');self.assertIn('no longer available',x['context'])
    def test_split_domain_is_flagged(self):
        x=list(mentions('Tutor: number@link.university.edu. hk'))[0]
        self.assertIn('possible_split_domain_do_not_adopt_truncated_value',x['format_flags'])
    def test_scoped_pointer_and_no_assignment(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'source.json';p.write_text(json.dumps({'people':[{'description':'Email: person@lab.edu','company':{'description':'hr@company.com'}},{'description':'outofscope@lab.edu'}]}))
            out=extract([{'path':str(p),'json_pointer':'/people/0','candidate_ids':['synthetic-1']}])
            self.assertEqual(len(out['mentions']),2);self.assertTrue(all(m['attribution']=='unreviewed' for m in out['mentions']))
            self.assertEqual(out['summary']['automatic_assignments'],0)
            self.assertEqual(out['mentions'][1]['source_scope'],'organization_field')
    def test_hash_change_fails(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'x.txt';p.write_text('changed')
            with self.assertRaises(ValueError):extract([{'path':str(p),'sha256':hashlib.sha256(b'original').hexdigest()}])
    def test_combined_pages_have_their_own_url(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'pages.txt';p.write_text('First (https://first.example/)\nciteturn1view0\na@lab.edu\n (https://second.example/)\nciteturn2search0\nb@lab.edu')
            ms=extract([{'path':str(p)}])['mentions']
            self.assertEqual([m['page_url'] for m in ms],['https://first.example/','https://second.example/'])
            self.assertEqual(ms[1]['retrieval_status'],'search_snippet')

if __name__=='__main__':unittest.main()
