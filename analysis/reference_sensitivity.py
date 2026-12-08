"""How much of the existing match data depends on the reference items the reviewer edited.

No model calls. Reads the audit file (judge decisions, auditor verdicts) and the
completed human review sheet, and reports the share of matches that cite an
item the reviewer edited in v1. This bounds how far v1 scores could differ
from v0 scores; it is not a v1 score.

Usage: python3 reference_sensitivity.py <audit.csv> <review_sheet_completed.csv> <out.csv>
"""
import csv, sys, collections

AUDIT, HUMAN, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
EDITED = {'R-A01', 'R-A03', 'R-A05', 'R-A06', 'R-A08', 'R-A10',
          'R-A11', 'R-A12', 'R-A14', 'R-A15', 'R-A16'}

def ids(s):
    return {x.strip() for x in s.replace(';', ',').split(',') if x.strip()}

audit = list(csv.DictReader(open(AUDIT, encoding='utf-8')))
matched = [r for r in audit if r['judge_classification'] == 'match' and r['auditor_verdict'] == 'accept']
by_trial = collections.defaultdict(set)
for r in matched:
    by_trial[(r['judge'], r['file'])] |= ids(r['judge_matched_ref'])
unique_pairs = sum(len(v) for v in by_trial.values())
edited_pairs = sum(len(v & EDITED) for v in by_trial.values())
cite_edited = sum(1 for r in matched if ids(r['judge_matched_ref']) & EDITED)

human = list(csv.DictReader(open(HUMAN, encoding='utf-8')))
human_matches = [h for h in human if h['human_classification'] == 'match']
human_on_edited = [h for h in human_matches if h['human_match_reference_id'] in EDITED]

rows = [
    ('audited judge matches citing an edited item', cite_edited, len(matched)),
    ('unique (judge, trial, item) matches on an edited item', edited_pairs, unique_pairs),
    ('reviewer matches on an edited item', len(human_on_edited), len(human_matches)),
]
with open(OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['measure', 'count_on_edited_items', 'total', 'share'])
    for name, n, tot in rows:
        w.writerow([name, n, tot, round(n / tot, 3)])
for name, n, tot in rows:
    print(f'{name}: {n} of {tot} ({n / tot:.1%})')
