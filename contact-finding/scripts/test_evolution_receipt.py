import copy
import tempfile
import unittest
from pathlib import Path
import json
from evolution_receipt import coverage, validate_round, seal, digest


def contact(kind='personal_email'):
    return dict(kind=kind, source_reviewed=True, identity_confirmed=True,
                owner_confirmed=True, purpose_allowed=True, sql_readback=True,
                source_sha256='a'*64, review_receipt_sha256='b'*64,
                freshness='unknown', value_key='opaque', contact_entry_evidenced=True,
                first_recorded_after_baseline=True, discovery_kind='new_retrieval')


class Tests(unittest.TestCase):
    def cohort(self):
        return dict(cohort_version='frozen-1', included_kinds=['personal_email','social_contact'],
                    people=[dict(id=str(i), baseline_covered=False, pools=['E','Q'] if i==0 else ['E'], contacts=[]) for i in range(5)])

    def test_unique_people_strict_threshold_and_pool_union(self):
        d=self.cohort(); d['people'][0]['contacts']=[contact(),contact(),contact('social_contact')]
        r=coverage(d)
        self.assertEqual(r['covered'],1);self.assertFalse(r['strict_new_over_20_percent'])
        self.assertEqual(r['by_pool']['Q']['covered'],1)
        d['people'][1]['contacts']=[contact('social_contact')]
        r=coverage(d);self.assertTrue(r['strict_new_over_20_percent'])
        self.assertEqual(r['social_or_form_only_people'],1)

    def test_baseline_channels_and_old_value_evidence_are_not_new_people(self):
        d=self.cohort()
        d['people'][0].update(baseline_covered=True, contacts=[contact('social_contact')])
        d['people'][1]['contacts']=[dict(contact(), discovery_kind='old_value_new_source')]
        d['people'][2].update(baseline_covered=None, contacts=[contact()])
        r=coverage(d)
        self.assertEqual(r['covered'],3)
        self.assertEqual(r['newly_covered'],0)
        self.assertFalse(r['strict_new_over_20_percent'])

    def test_unreviewed_profile_historical_and_restricted_not_covered(self):
        d=self.cohort()
        variants=[dict(kind='profile_url'),dict(contact(),owner_confirmed=False),
                  dict(contact(),freshness='historical'),dict(contact(),purpose_allowed=False),
                  dict(contact('social_contact'),contact_entry_evidenced=False)]
        for p,c in zip(d['people'],variants):p['contacts']=[c]
        self.assertEqual(coverage(d)['covered'],0)

    def test_duplicate_cohort_rejected(self):
        d=self.cohort();d['people'].append(d['people'][0])
        with self.assertRaises(ValueError):coverage(d)

    def fixture(self,root):
        p=root/'evidence';p.write_text('synthetic test only')
        d={k:'documented' for k in ['round_id','parent_version','purpose','hypothesis','diagnosis','method','change','procedure','sample','budget','next_hypothesis']}
        d.update(pins=[dict(path=str(p),sha256=digest(p))],decision='reject',
                 recursion=dict(claim='none',target='task_pipeline',epoch='E1',protected_acceptance='fixed contract',inherited_artifact='candidate',invocation_status='not_yet_used'),
                 external_learning=dict(mode='not_needed',reason='Synthetic accounting regression; no new retrieval required',sources=[]),
                 experiment_design=dict(phase='exploratory',baseline='current',variable='route',fixed_conditions='budget',primary_outcome='new people',stopping_rule='fixed 12'),
                 scientific_review=dict(positive=[],negative=['cost'],null_results=['no gain'],uncertain=['small sample'],confounders=[],decision_reason='No supported benefit',next_test=dict(hypothesis='exact works improve identity',minimal_change='route',falsifier='no identity gain')),
                 splits={s:dict(people=[s],source_families=[s],document_hashes=[s]) for s in ['train','development','sealed']},
                 first_pass={'critical_errors':1},after_rework={'critical_errors':0},timing={'unknown':True},results={'benefit':False})
        return d

    def test_leakage_tamper_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);d=self.fixture(root)
            broken=copy.deepcopy(d);broken['splits']['sealed']['people']=['train']
            with self.assertRaises(ValueError):validate_round(broken)
            p=root/'input';p.write_text(json.dumps(d));seal(p,root/'receipt')
            with self.assertRaises(FileExistsError):seal(p,root/'receipt')
            (root/'evidence').write_text('changed')
            with self.assertRaises(ValueError):validate_round(d)

    def test_rework_does_not_erase_first_quality_and_empty_gold(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=self.fixture(Path(tmp));d['decision']='adopt'
            with self.assertRaises(ValueError):validate_round(d)
            d['first_pass']['critical_errors']=0
            with self.assertRaises(ValueError):validate_round(d)

    def test_unrecorded_harm_and_exploration_cannot_be_promoted(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=self.fixture(Path(tmp));del d['scientific_review']['negative']
            with self.assertRaises(ValueError):validate_round(d)
            d=self.fixture(Path(tmp));d['decision']='adopt';d['first_pass']['critical_errors']=0
            d['scientific_review']['positive']=['one discovery']
            d['acceptance']={k:True for k in ['independent_source_review','fresh_sealed_evaluation','quality_nonregression_observed','benefit_confirmed','sql_readback_if_contacts_changed','rollback_recorded']}
            with self.assertRaises(ValueError):validate_round(d)
            d['experiment_design']['phase']='confirmatory'
            self.assertEqual(validate_round(d)['decision'],'adopt')

    def test_external_learning_requires_provenance_and_local_test(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=self.fixture(Path(tmp));d['external_learning']={'mode':'reuse','reason':'reference useful','sources':[]}
            with self.assertRaises(ValueError):validate_round(d)
            d['external_learning']['sources']=[{'url':'https://example.invalid/ref'}]
            with self.assertRaises(ValueError):validate_round(d)

    def test_saved_change_is_not_proof_of_recursive_reuse(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=self.fixture(Path(tmp));r=d['recursion'];r.update(claim='structural',target='improver')
            with self.assertRaises(ValueError):validate_round(d)
            r.update(later_round_id='next-round',invocation_receipt=d['pins'][0])
            self.assertEqual(validate_round(d)['recursion']['claim'],'structural')
            r['later_round_id']=d['round_id']
            with self.assertRaises(ValueError):validate_round(d)

    def test_reuse_does_not_prove_effective_meta_improvement(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=self.fixture(Path(tmp));r=d['recursion'];r.update(claim='effective',target='improver',later_round_id='next',invocation_receipt=d['pins'][0])
            with self.assertRaises(ValueError):validate_round(d)
            r['successor_comparison']={k:True for k in ['comparable_start','matched_total_resources','independent_evaluation','retention_checked','transfer_checked','benefit_observed']}
            r['successor_comparison'].update(receipt=d['pins'][0],uncertainty='synthetic only',scope='fixture')
            validate_round(d)
            r['successor_comparison']['matched_total_resources']=False
            with self.assertRaises(ValueError):validate_round(d)

    def test_evaluator_adoption_cannot_change_epoch_without_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=self.fixture(Path(tmp));d.update(decision='adopt')
            d['experiment_design']['phase']='confirmatory';d['first_pass']['critical_errors']=0
            d['scientific_review']['positive']=['synthetic fixture only']
            d['acceptance']={k:True for k in ['independent_source_review','fresh_sealed_evaluation','quality_nonregression_observed','benefit_confirmed','sql_readback_if_contacts_changed','rollback_recorded']}
            d['recursion']['target']='internal_evaluator'
            with self.assertRaises(ValueError):validate_round(d)
            d['recursion']['evaluator_change']=dict(epoch_boundary=True,rescore_plan='new series, preserve old',independent_anchor_receipt=d['pins'][0])
            validate_round(d)


if __name__=='__main__':unittest.main()
