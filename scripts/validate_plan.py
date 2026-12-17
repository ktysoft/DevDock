"""Validate starter docs only. No app build, no network, no mutations."""
import csv, json, pathlib, re
root = pathlib.Path(__file__).resolve().parents[1]
required = ['README.md','CLAUDE.md','AGENTS.md','START_PROMPT.md','planning/STATUS.md','planning/DECISIONS.md','planning/RELEASE_CHECKLIST.md','.claude/settings.json']
for name in required:
    assert (root/name).is_file(), name
for i in range(1, 15):
    assert len(list((root/'docs').glob(f'{i:02d}-*.md'))) == 1, i
with (root/'planning/REQUIREMENTS.csv').open(encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f))
assert rows and len({r['id'] for r in rows}) == len(rows)
tests = (root/'docs/11-testing.md').read_text(encoding='utf-8')
for r in rows:
    assert (root/r['spec']).is_file(), r
    assert r['phase'] in {f'P{i}' for i in range(9)}, r
    for t in r['acceptance_tests'].split(','):
        assert re.search(r'\b'+re.escape(t)+r'\b', tests), (r['id'],t)
for p in root.rglob('*.json'):
    json.loads(p.read_text(encoding='utf-8'))
for p in (root/'.claude/skills').glob('*/SKILL.md'):
    assert p.read_text(encoding='utf-8').startswith('---\nname: '+p.parent.name+'\n'), p
print(f'PASS: {len(rows)} requirements; {len(list(root.rglob("SKILL.md")))} skills; plan files and references validated. No application tests run.')
