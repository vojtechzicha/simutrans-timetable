"""pipeline/<sheet>/scope.json for a new per-kraj sheet, from the dry run (data/derived/structure.json):  python3 cr-plan/scripts/scope.py <sheet id>
Same form as svitavsko/scope.json: lic, name, kind (mhd / reg / long = coach), trips and afternoon trips on the service day, operator."""
import json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.dirname(H)
sid = sys.argv[1]; S = json.load(open(os.path.join(H, 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets'][sid]
K = {'mhd': 'mhd', 'reg': 'reg', 'long': 'long', 'intl': 'long'}
out = dict(sheet=S['name'], jdf='cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', service_day='2026-12-15',
           lines=[dict(lic=l['lic'], name=l['name'], kind=K.get(l['cls'], l['cls']), trips=l['trips'], afternoon=l['pm'], operator=l['op'], day=l['day'])
                  for l in S['lines']])
d = os.path.join(P, sid); os.makedirs(d, exist_ok=True); f = os.path.join(d, 'scope.json')
if os.path.exists(f) and '--force' not in sys.argv: sys.exit(f'{f} exists (--force to overwrite)')
json.dump(out, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f, len(out['lines']), 'lines;', ', '.join(sorted({l['kind'] for l in out['lines']})), '; trains of the sheet:', len(S.get('trains', [])))
