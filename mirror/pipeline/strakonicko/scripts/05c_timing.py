"""Timing points in the middle of a trip (owner rule: a timing point on the way has no −1, its value is the real time minus 60).
05_schedule types every timed leg as a loop departure here (config all_termini_are_loops: real − 61); a leg marked `tp` in
authoring/set_lines.py (the stop where a through bus waits and changes its number: 259 + 263 at Mysletín, 470 + 471 and 472 + 471 at Kamenice) gets real − 60.
Run by scripts/run.py right after 05_schedule; legs are matched to config.json by line, Simutrans line and order."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived')
C = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8')); P = os.path.join(D, 'schedule.json')
S = json.load(open(P, encoding='utf-8')); n = 0
for L, x in C['lines'].items():
    for i, s in enumerate(x['sim']):
        for j, g in enumerate(s['legs']):
            if not g.get('tp'): continue
            h = S[L]['sim'][i]['legs'][j]; assert h['fr'] == g['fr'] and h['to'] == g['to'] and not h['untimed'], (L, s['name'], j)
            h['set'] = sorted((r - 60) % h['every'] for r in h['real']); h['timing_point'] = True; n += 1
            y = S[L]['sim'][i]; o_ = [k for k in S[L]['sim'][i]['legs'] if k['fr'] == h['fr'] and k is not h and not k['untimed'] and not any(q.get('tp') and q['fr'] == k['fr'] and q['to'] == k['to'] for q in s['legs'])]          # another timed row from the same stop that keeps the − 1
            w = f" {h['fr']} is on the way, so it is typed real − 60 (no − 1)." if not o_ else f" The row from {h['fr']} to {h['to']} is typed real − 60 (no − 1), because the bus is on its way there; the row to {' and '.join(dict.fromkeys(k['to'] for k in o_))} keeps the − 1."
            if w not in (y.get('why') or ''): y['why'] = (y.get('why') or '') + w
json.dump(S, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('timing points on the way (real − 60):', n, 'legs')
