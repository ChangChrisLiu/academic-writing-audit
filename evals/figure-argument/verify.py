#!/usr/bin/env python3
"""Check saved trial artifacts, not writing quality or actual visual inspection."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    checked = 0
    for condition in ('baseline', 'guided'):
        folder = ROOT / condition
        frozen = json.loads((folder / 'freeze.json').read_text())
        mapping = json.loads((folder / 'snapshot-paths.json').read_text())['mapping']
        for name, expected in frozen['files'].items():
            assert digest(folder / mapping.get(name, name)) == expected, (condition, name)
            checked += 1
        for name in ('figure-test-request.md', 'figure-test-rubric.md'):
            assert (folder / name).read_bytes() == (ROOT / name).read_bytes()
    baseline = (ROOT / 'baseline/answer.md').read_text()
    blinded_baseline = '\n'.join(line for line in baseline.splitlines()
        if not line.startswith('I read the supplied request and the frozen')) + '\n'
    blinded_baseline = blinded_baseline.replace(
        ' The initial missing request path was resolved before reading or generating this answer.', '')
    guided = (ROOT / 'guided/answer.md').read_text()
    for number, expected in ((1, {'A': guided, 'B': blinded_baseline}),
                             (2, {'A': blinded_baseline, 'B': guided})):
        folder = ROOT / f'blind-{number}'
        for label, answer in expected.items():
            assert (folder / f'output-{label}.md').read_text() == answer
        for name in ('figure-test-request.md', 'figure-test-rubric.md'):
            assert (folder / name).read_bytes() == (ROOT / name).read_bytes()
        scores = json.loads((folder / 'scores.json').read_text())
        for label in ('A', 'B'):
            output = scores['outputs'][label]
            dimensions = list(output['cases'].values())
            assert sorted(map(len, dimensions)) == [4, 4, 5, 5, 5]
            assert all(value in (0, 1, 2) for values in dimensions for value in values)
            assert sum(map(sum, dimensions)) == output['total'] == 46
            assert output['fatal_errors'] == []
        assert scores['winner'] == 'tie'
    assert not list(ROOT.rglob('SKILL.md'))
    print(json.dumps({'frozen_files_checked': checked, 'generations': 2,
        'independent_assessments': 2, 'result': 'Both46/46; tie; no fatal errors',
        'scope': 'Saved artifact and score consistency only'}, indent=2))


if __name__ == '__main__':
    main()
