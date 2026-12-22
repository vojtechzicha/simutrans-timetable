"""Kraj-wide check of the regional sheets:  python3 -X utf8 audit/kraj_check.py <sheet> <sheet> ...   (Jihomoravský kraj, 22 Dec 2026)
1. a bus on two sheets or two lines; 2. a public line (licence) typed on two sheets, and real trips typed twice across sheets; 3. a stop no sheet serves that one of them
left to another; 4. Simutrans line names used twice; 5. every line has exactly the buses it needs; 6. rows and limit over all sheets."""
import json, os, sys, collections, re
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SH = sys.argv[1:]
ld = lambda s, f: json.load(open(os.path.join(PIPE, s, 'data', 'derived', f), encoding='utf-8'))
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
S = {s: {k: v for k, v in ld(s, 'schedule.json').items() if k != '_coverage'} for s in SH}; COV = {s: ld(s, 'schedule.json')['_coverage'] for s in SH}
R = {s: ld(s, 'roster.json')['lines'] for s in SH}; bad = 0
where = collections.defaultdict(list)
for s in SH:
    for L, v in R[s].items():
        for b in v: where[b['num']].append((s, L))
tk = os.path.join(PIPE, 'registers', 'JMK', '2026-12-22', 'brno_taken', 'data', 'derived', 'roster.json')
if os.path.exists(tk):
    for b in json.load(open(tk))['lines']['Brno']: where[b['num']].append(('Brno pages', ''))
d = {k: v for k, v in where.items() if len(v) > 1}; bad += len(d); print('1. buses used twice:', len(d)); [print('  ', k, v) for k, v in list(d.items())[:20]]
names = collections.defaultdict(list); slots = collections.defaultdict(list); n = rows = need = 0; over = []
for s in SH:
    for x in S[s].values():
        for y in x['sim']:
            names[y['name']].append(s); n += 1; need += y['need']; rows += len(y['legs'])
            multi = len({q for g in y['legs'] for q in g['lines']}) > 1
            if y['every'] == 480 and len(y['legs']) > (6 if multi else 4): over.append((s, y['name'], len(y['legs'])))
            if len(R[s].get(y['name'], [])) != y['need']: bad += 1; print('5. buses', s, y['name'], 'need', y['need'], 'has', len(R[s].get(y['name'], [])))
            for g in y['legs']:
                if g.get('untimed'): continue
                for q in g['lines']:
                    for m in g.get('real') or []:
                        for t in range(m, 1440, y['every']):
                            if 720 <= t < 1200: slots[q[-3:] if len(q) > 3 and not q.startswith(('835', '745', '815')) else q, g['fr'], t].append((s, y['name'], g['to']))
    for L in set(R[s]) - {y['name'] for x in S[s].values() for y in x['sim']}: bad += 1; print('5. roster has a line that is gone:', s, L)
d = {k: v for k, v in names.items() if len(v) > 1}; bad += len(d); print('4. Simutrans line names used twice:', d)
d = {k: v for k, v in slots.items() if len({a for a, _, _ in v}) > 1}; print('2. departures typed on two sheets:', len(d)); [print('  ', k[0], k[1], hm(k[2]), v) for k, v in sorted(d.items())[:40]]
served = {re.sub(r' \d\.\d$', '', z) for s in SH for x in S[s].values() for y in x['sim'] for g in y['legs'] for z in g.get('stops') or []}
print('3. stops a sheet leaves out that no other sheet serves:')
for s in SH:
    for z, v in COV[s].get('uncovered', {}).items():
        if re.sub(r' \d\.\d$', '', z) not in served: print('  ', s, '|', z, v['lines'], '|', (v.get('why') or '')[:140])
print('6. over the limit:', over); seen = sum(b['src'] == 'seen' for s in SH for v in R[s].values() for b in v); ex = sum(b['num'].startswith('extra') for s in SH for v in R[s].values() for b in v)
print(f'total {n} Simutrans lines, {rows} rows, {need} buses: {seen} recorded on their line, {need - seen - ex} chosen real buses, {ex} extra; problems {bad}')
