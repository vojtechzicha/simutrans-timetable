"""Two operators on one line number: data/derived/line_class.json gets 'ops' (kraj/regional.py prints them on the card; without it only the operator scope.json names for the line).
The operator of a licence is the one of its area in config.json (authoring/set_config.py). Run by scripts/run.py after 05_schedule."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'data', 'derived', 'line_class.json')
c = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8')); N = {a['id']: a['operator'] for a in c['areas']}; A = {l: N.get(a) for l, a in c['jdf']['extra_lics'].items()}
C = json.load(open(P, encoding='utf-8')); n = {}
for L, x in C.items():
    x.pop('ops', None); o = list(dict.fromkeys(A[l] for l in x['lics'] if A.get(l)))
    if len(o) > 1: x['ops'] = n[L] = o
json.dump(C, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('two operators:', n)
