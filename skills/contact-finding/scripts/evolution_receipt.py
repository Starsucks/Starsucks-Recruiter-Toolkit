"""CPU-only contact coverage accounting and immutable experiment receipts.

Inputs contain opaque person keys and adjudicated metadata, not contact values.
This validates accounting, not the truth of owner/source judgements.
"""
import argparse
import hashlib
import json
from pathlib import Path

KINDS = {'personal_email', 'academic_email', 'professional_email', 'phone',
         'social_contact', 'contact_form'}
REQUIRED_ROUND = {'round_id', 'parent_version', 'purpose', 'hypothesis',
                  'diagnosis', 'method', 'change', 'procedure', 'sample',
                  'budget', 'pins', 'splits', 'first_pass', 'after_rework',
                  'timing', 'results', 'decision', 'next_hypothesis',
                  'experiment_design', 'scientific_review', 'external_learning', 'recursion'}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def coverage(data):
    if not data.get('cohort_version'):
        raise ValueError('Missing cohort version')
    people = data['people']
    ids = [p['id'] for p in people]
    if not ids or len(ids) != len(set(ids)):
        raise ValueError('Empty or duplicate cohort person IDs')
    allowed = set(data['included_kinds'])
    if not allowed or not allowed <= KINDS:
        raise ValueError('Explicit supported included_kinds required')
    channels = {k: set() for k in KINDS}
    covered, direct, historical, pending, profiles = (set() for _ in range(5))
    baseline = {p['id'] for p in people if p.get('baseline_covered') is True}
    baseline_unknown = {p['id'] for p in people if type(p.get('baseline_covered')) is not bool}
    new_evidence_people = set()
    for p in people:
        pid = p['id']
        for c in p.get('contacts', []):
            kind = c.get('kind')
            if kind == 'profile_url':
                profiles.add(pid)
                continue
            if c.get('freshness') in {'historical', 'invalid', 'superseded'}:
                historical.add(pid)
                continue
            # Source review and SQL readback are explicit assertions by the owner.
            required = ('source_reviewed', 'identity_confirmed', 'owner_confirmed',
                        'purpose_allowed', 'sql_readback')
            valid = (kind in allowed and all(c.get(k) is True for k in required)
                     and c.get('source_sha256') and c.get('review_receipt_sha256')
                     and c.get('freshness') in {'listed_current', 'unknown'}
                     and bool(c.get('value_key')))
            if kind in {'social_contact', 'contact_form'}:
                valid = valid and c.get('contact_entry_evidenced') is True
            if not valid:
                pending.add(pid)
                continue
            covered.add(pid)
            if (c.get('first_recorded_after_baseline') is True
                    and c.get('discovery_kind') in {'new_retrieval', 'cache_recovery'}):
                new_evidence_people.add(pid)
            channels[kind].add(pid)
            if kind not in {'social_contact', 'contact_form'}:
                direct.add(pid)
    n = len(ids)
    newly_covered = (covered & new_evidence_people) - baseline - baseline_unknown
    def summary(subset):
        count = len(subset)
        have = len(covered & subset)
        gain = len(newly_covered & subset)
        return {'people': count, 'covered': have,
                'coverage': have / count if count else None,
                'baseline_covered': len(baseline & subset),
                'baseline_unknown': len(baseline_unknown & subset),
                'newly_covered': gain,
                'new_coverage_fraction': gain / count if count else None,
                'strict_new_over_20_percent': gain * 5 > count if count else False,
                'required_new_for_strict_over_20_percent': count // 5 + 1 if count else None}
    pools = sorted({x for p in people for x in p.get('pools', [])})
    return {'cohort_version': data['cohort_version'], **summary(set(ids)),
            'direct_channel_people': len(direct),
            'social_or_form_only_people': len(covered - direct),
            'by_channel_people': {k: len(v) for k, v in sorted(channels.items())},
            'by_pool': {pool: summary({p['id'] for p in people if pool in p.get('pools', [])}) for pool in pools},
            'uncovered_people': n - len(covered),
            'historical_only_people': len(historical - covered - pending),
            'pending_without_accepted_people': len(pending - covered),
            'has_profile_url_people': len(profiles),
            'reachability_verified': 'not_established_by_this_accounting',
            'assertions_independently_checked_by_script': False}


def validate_round(data):
    missing = REQUIRED_ROUND - data.keys()
    if missing:
        raise ValueError('Missing round fields: ' + ', '.join(sorted(missing)))
    if data['decision'] not in {'adopt', 'reject', 'inconclusive', 'blocked'}:
        raise ValueError('Unknown decision')
    for key in ('round_id', 'parent_version', 'purpose', 'hypothesis', 'diagnosis',
                'method', 'change', 'procedure', 'sample', 'budget', 'pins',
                'first_pass', 'after_rework', 'timing', 'results', 'next_hypothesis'):
        if not data[key]:
            raise ValueError('Empty field: ' + key)
    for pin in data['pins']:
        path = Path(pin['path'])
        if not path.is_absolute() or digest(path) != pin['sha256']:
            raise ValueError('Source pin mismatch: ' + str(path))
    design = data['experiment_design']
    if not isinstance(design, dict) or design.get('phase') not in {'exploratory', 'confirmatory', 'retrospective'}:
        raise ValueError('Explicit exploratory/confirmatory/retrospective design required')
    for key in ('baseline', 'variable', 'fixed_conditions', 'primary_outcome', 'stopping_rule'):
        if not design.get(key):
            raise ValueError('Missing experiment design: ' + key)
    review = data['scientific_review']
    if not isinstance(review, dict):
        raise ValueError('Missing four-sided scientific review')
    for key in ('positive', 'negative', 'null_results', 'uncertain', 'confounders'):
        if not isinstance(review.get(key), list):
            raise ValueError('Explicit evidence list required: ' + key)
    if not review.get('decision_reason'):
        raise ValueError('Missing evidence-based decision reason')
    next_test = review.get('next_test', {})
    if not isinstance(next_test, dict) or not all(next_test.get(k) for k in ('hypothesis', 'minimal_change', 'falsifier')):
        raise ValueError('Next test needs hypothesis, minimal change and falsifier')
    learning = data['external_learning']
    if not isinstance(learning, dict) or learning.get('mode') not in {'new_lookup', 'reuse', 'not_needed'}:
        raise ValueError('External learning needs lookup/reuse/not_needed disposition')
    if not learning.get('reason') or not isinstance(learning.get('sources'), list):
        raise ValueError('External learning needs reason and explicit source list')
    if learning['mode'] in {'new_lookup','reuse'} and not learning['sources']:
        raise ValueError('Lookup/reuse needs traceable sources')
    for source in learning['sources']:
        if not all(source.get(k) for k in ('url','version_or_read_date','take','leave','local_test')):
            raise ValueError('Learning source needs provenance, take/leave and local test')
    validate_recursion(data)
    seen = {'people': set(), 'source_families': set(), 'document_hashes': set()}
    if set(data['splits']) != {'train', 'development', 'sealed'}:
        raise ValueError('Explicit train/development/sealed splits required')
    for split, fields in data['splits'].items():
        for dim in seen:
            values = set(fields[dim])
            if seen[dim] & values:
                raise ValueError('Cross-split leakage: ' + dim)
            seen[dim] |= values
    if data['decision'] == 'adopt':
        if design['phase'] != 'confirmatory':
            raise ValueError('Exploration or retrospective analysis cannot authorize adoption')
        if not review['positive']:
            raise ValueError('Adoption requires recorded positive evidence')
        if data['first_pass'].get('critical_errors') != 0:
            raise ValueError('Cannot adopt after critical first-pass errors')
        checks = data.get('acceptance', {})
        required = ['independent_source_review', 'fresh_sealed_evaluation',
                    'quality_nonregression_observed', 'benefit_confirmed',
                    'sql_readback_if_contacts_changed', 'rollback_recorded']
        if not all(checks.get(k) is True for k in required):
            raise ValueError('Missing adoption evidence')
        if not data['splits']['sealed']['people']:
            raise ValueError('Adoption needs independent sealed people')
    return data


def validate_recursion(data):
    """Validate declared RSI evidence links; cannot certify causal or semantic truth."""
    r = data['recursion']
    if not isinstance(r, dict) or r.get('claim') not in {'none', 'structural', 'effective'}:
        raise ValueError('Explicit recursion evidence level required')
    if r.get('target') not in {'task_pipeline', 'improver', 'internal_evaluator'}:
        raise ValueError('Explicit improvement target required')
    for k in ('epoch', 'protected_acceptance', 'inherited_artifact', 'invocation_status'):
        if not r.get(k):
            raise ValueError('Missing recursion provenance: ' + k)
    def checked_pin(pin):
        if not isinstance(pin, dict) or not pin.get('path') or not pin.get('sha256'):
            raise ValueError('Missing recursion evidence pin')
        path = Path(pin['path'])
        if not path.is_absolute() or digest(path) != pin['sha256']:
            raise ValueError('Recursion evidence pin mismatch')
    if r['claim'] in {'structural', 'effective'}:
        if r['target'] == 'task_pipeline':
            raise ValueError('Task improvement alone is not meta-improvement')
        if not r.get('later_round_id') or r['later_round_id'] == data['round_id']:
            raise ValueError('Recursion needs a later round invocation')
        checked_pin(r.get('invocation_receipt'))
    if r['claim'] == 'effective':
        c = r.get('successor_comparison', {})
        for k in ('comparable_start', 'matched_total_resources', 'independent_evaluation',
                  'retention_checked', 'transfer_checked', 'benefit_observed'):
            if c.get(k) is not True:
                raise ValueError('Effective recursion lacks comparison: ' + k)
        if not c.get('uncertainty') or not c.get('scope'):
            raise ValueError('Effective recursion needs uncertainty and scope')
        checked_pin(c.get('receipt'))
    if r['target'] == 'internal_evaluator' and data['decision'] == 'adopt':
        e = r.get('evaluator_change', {})
        if e.get('epoch_boundary') is not True or not e.get('rescore_plan'):
            raise ValueError('Evaluator change needs epoch boundary and rescore plan')
        checked_pin(e.get('independent_anchor_receipt'))


def seal(source, output):
    source, output = Path(source), Path(output)
    raw = source.read_bytes()
    data = validate_round(json.loads(raw))
    record = {'schema': 'contact-evolution-receipt-v1',
              'input_sha256': hashlib.sha256(raw).hexdigest(), 'round': data,
              'verification_scope': 'schema, file pins, split overlap and declared gates; not semantic review'}
    encoded = (json.dumps(record, ensure_ascii=False, indent=2) + '\n').encode()
    # Never overwrite a historical result, even with an identical round_id.
    with output.open('xb') as f:
        f.write(encoded)
        f.flush()
        import os
        os.fsync(f.fileno())
    if output.read_bytes() != encoded:
        raise ValueError('Receipt readback failed')
    return {'receipt': str(output), 'sha256': digest(output), 'round_id': data['round_id']}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest='command', required=True)
    c = subs.add_parser('coverage'); c.add_argument('input', type=Path)
    s = subs.add_parser('seal'); s.add_argument('input', type=Path); s.add_argument('output', type=Path)
    args = parser.parse_args()
    result = coverage(json.loads(args.input.read_text())) if args.command == 'coverage' else seal(args.input, args.output)
    print(json.dumps(result, ensure_ascii=False, indent=2))
