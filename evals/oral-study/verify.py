#!/usr/bin/env python3
"""Reconcile the public reading ledger without downloading papers or claiming rereading."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
COMPLETE = 'reading-complete-at-recorded-scope'
UNRESOLVED = 'source-unresolved'
EXPECTED = {'corl2026': 21, 'rss2026': 210, 'cvpr2026': 141,
            'iclr2026': 224, 'icml2026': 168, 'neurips2025': 87}
MISSING = {'corl2026-004'} | {f'iclr2026-{n:03d}' for n in
    (23, 26, 39, 48, 80, 105, 119, 131, 144, 147, 178, 181, 188, 197, 208)}


def read(relative):
    path = (ROOT / relative).resolve()
    assert path.is_relative_to(ROOT), f'Path outside study: {relative}'
    return json.loads(path.read_text())


def pages(value):
    if isinstance(value, int) and not isinstance(value, bool):
        return [value]
    if isinstance(value, list):
        return [n for child in value for n in pages(child)]
    if isinstance(value, dict):
        return [n for key, child in value.items() if key != 'end' for n in pages(child)]
    return []


def main():
    ledger, coverage = read('sources.json'), read('coverage.json')
    records = ledger['records']
    assert len(records) == ledger['scope_count'] == coverage['scope_count'] == 851
    assert len({r['id'] for r in records}) == 851
    assert dict(Counter(r['id'].split('-')[0] for r in records)) == EXPECTED
    counts, completed, unresolved, visual_records = defaultdict(Counter), set(), set(), 0
    for record in records:
        key, status = record['id'], record['reading_status']
        venue = key.split('-')[0]
        counts[venue]['eligible'] += 1
        counts[venue][status] += 1
        assert record['oral_evidence_urls'] and all(
            x.startswith('https://') for x in record['oral_evidence_urls']), key
        assert status in {COMPLETE, UNRESOLVED}, (key, status)
        if status == UNRESOLVED:
            unresolved.add(key)
            assert record['analysis_file'] is None and record['pdf_sha256'] is None, key
            assert record['unresolved_note'], key
            continue
        completed.add(key)
        assert re.fullmatch(r'[0-9a-f]{64}', record['pdf_sha256']), key
        assert record['retrieved_pdf_url'].startswith('https://'), key
        analysis = read(record['analysis_file'])
        assert analysis['id'] == key and analysis['status'] == COMPLETE, key
        assert analysis['pdf_sha256'] == record['pdf_sha256'], key
        assert analysis['source_url'] == record['retrieved_pdf_url'], key
        assert analysis['source_kind'] == record['source_kind'], key
        for field in ('title', 'abstract_progression', 'introduction_argument',
                      'decisive_connection', 'transferable_lesson', 'limits'):
            assert analysis.get(field), (key, field)
        opening_pages = pages(analysis['abstract_intro_pages'])
        assert opening_pages and all(1 <= n <= record['pdf_page_count'] for n in opening_pages), key
        for figure in analysis['figures']:
            assert figure['visually_inspected'] is True, key
            assert 1 <= figure['page'] <= record['pdf_page_count'], key
            for field in ('reader_question', 'visual_design', 'text_relationship', 'scope_or_issue'):
                assert figure.get(field), (key, field)
            visual_records += 1
        if record['source_identity_decision_file']:
            assert read(record['source_identity_decision_file'])['id'] == key, key
    assert unresolved == MISSING and len(completed) == 835
    assert {p.stem for p in (ROOT / 'analyses').glob('*.json')} == completed
    assert {k: dict(v) for k, v in counts.items()} == coverage['counts_by_venue']
    assert coverage['completed_readings'] == 835 and coverage['source_unresolved'] == 16
    assert coverage['available_reading_pending'] == 0
    contexts = read('retrieval-contexts.json')['contexts']
    assert len(contexts) == 42 and all(c['confirmed_nonpersistent_incognito'] for c in contexts)
    assert not any(p.suffix.lower() in {'.pdf', '.png', '.jpg', '.jpeg'} for p in ROOT.rglob('*'))
    print(json.dumps({'eligible_entries': 851, 'completed_at_recorded_scope': 835,
        'unresolved_sources': 16, 'available_reading_pending': 0,
        'selected_visual_records': visual_records, 'confirmed_retrieval_contexts': len(contexts),
        'verification_scope': 'Public ledger consistency only. Visual records can combine figures or tables; this is not a figure count. No source retrieval, scientific replication or rereading performed.'}, indent=2))


if __name__ == '__main__':
    main()
