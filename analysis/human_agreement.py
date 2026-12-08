"""Agreement between the human reviewer's labels and the AI judges and auditor.

Reads the private review sheet and sampling key (no model calls).
A judge's match counts as a match only if the auditor accepted it (audited),
or regardless of the auditor (raw). Human 'uncertain' labels are excluded.
Weights are the sampling inclusion weights (1/pi), so weighted estimates
represent the 796 schema-valid findings; unweighted estimates describe the
100 sampled findings only.
"""
import csv, collections, sys, os

HUMAN = sys.argv[1]   # review_sheet_completed.csv
KEY = sys.argv[2]     # selection_key.csv
OUT = sys.argv[3]     # output summary csv

human = {r['review_id']: r for r in csv.DictReader(open(HUMAN, encoding='utf-8'))}
key = {r['review_id']: r for r in csv.DictReader(open(KEY, encoding='utf-8'))}
assert set(human) == set(key), 'review ids differ between sheet and key'

def judge_match(k, j, audited):
    cls = k[f'{j}_class']
    if cls != 'match':
        return False
    return (not audited) or k[f'{j}_auditor'] == 'accept'

def stats(rows, pred_fn):
    """rows: list of (weight, human_match, judge_match). Returns dict of rates."""
    out = {}
    def rate(num_pred, den_pred, weighted):
        num = den = 0.0
        for w, h, jm in rows:
            if den_pred(h, jm):
                ww = w if weighted else 1.0
                den += ww
                if num_pred(h, jm):
                    num += ww
        return num / den if den else float('nan')
    for weighted in (False, True):
        tag = 'weighted' if weighted else 'unweighted'
        agree = sum((w if weighted else 1) for w, h, jm in rows if h == jm)
        total = sum((w if weighted else 1) for w, h, jm in rows)
        out[f'agreement_{tag}'] = agree / total
        out[f'false_match_rate_{tag}'] = rate(lambda h, jm: jm, lambda h, jm: not h, weighted)
        out[f'missed_match_rate_{tag}'] = rate(lambda h, jm: not jm, lambda h, jm: h, weighted)
    return out

results = []
for label, judge, audited in [
    ('judge1 (Qwen3-Next), raw', 'judge1', False),
    ('judge1 (Qwen3-Next), audited', 'judge1', True),
    ('judge2 (Pixtral Large), raw', 'judge2', False),
    ('judge2 (Pixtral Large), audited', 'judge2', True),
]:
    rows = []
    for rid, h in human.items():
        if h['human_classification'] == 'uncertain':
            continue
        k = key[rid]
        w = float(k['inclusion_weight'])
        rows.append((w, h['human_classification'] == 'match', judge_match(k, judge, audited)))
    s = stats(rows, None)
    s['comparison'] = label
    s['n_scored'] = len(rows)
    results.append(s)

# Consensus of the two judges (both audited match) vs human
rows = []
for rid, h in human.items():
    if h['human_classification'] == 'uncertain':
        continue
    k = key[rid]
    w = float(k['inclusion_weight'])
    rows.append((w, h['human_classification'] == 'match',
                 judge_match(k, 'judge1', True) and judge_match(k, 'judge2', True)))
s = stats(rows, None); s['comparison'] = 'both judges audited match, vs human'; s['n_scored'] = len(rows)
results.append(s)

cols = ['comparison', 'n_scored', 'agreement_unweighted', 'agreement_weighted',
        'false_match_rate_unweighted', 'false_match_rate_weighted',
        'missed_match_rate_unweighted', 'missed_match_rate_weighted']
with open(OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in results:
        w.writerow({c: (round(r[c], 3) if isinstance(r.get(c), float) else r.get(c)) for c in cols})
for r in results:
    print(r['comparison'], {c: round(r[c], 3) for c in cols[2:]}, r['n_scored'])
