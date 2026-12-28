"""method-check-2026-12-22.md: per public line the real trips 12:00-20:00 each way, what is typed, what is left off and why, buses, every hand decision.
Reads config.json, data/derived/schedule.json and trips.json.    python3 -X utf8 authoring/write_method_check.py [--table: only the table, to the screen]"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); TABLE = '--table' in sys.argv
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json'); C = lib.CONFIG; CROSS = C.get('cross_trips', {})
for l, p in CROSS.items(): T[l] = json.load(open(lib.rel(p), encoding='utf-8'))[l]
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
hm = lambda m: f'{m // 60}:{m % 60:02d}'; IN = lambda m: 720 <= m < 1200
def way(g):                                              # 1 = there (odd trip numbers), 0 = back, by the real trips on the row's road
    v = [t['sp'] % 2 for l in g['lines'] for t in T[l] if g['fr'] in t['S'] and g['core_to'] in t['S'][t['S'].index(g['fr']) + 1:]]
    return 1 if sum(v) * 2 >= len(v) else 0
def typed(L):                                            # typed departures 12:00-20:00 of the rows that run this line number, there and back, with the row's own start
    o = {1: [], 0: []}; sims = []
    for M, x in S.items():
        for s in x['sim']:
            for g in s['legs']:
                if g['untimed'] or L not in g['lines']: continue
                w = way(dict(g, lines=[L])) if L not in CROSS else 1
                if g['fr'] == g['to'] and g['core_to'] == g['to']: w = 1
                o[w] += [(m, s['name']) for r in g['real'] for m in range(r, 1440, s['every']) if IN(m)]
                if s['name'] not in sims: sims.append(s['name'])
    return o, sims
lab = C['line_labels']; rows = []; out = []; need = {s['name']: (s['need'], s['every'], len(s['legs'])) for x in S.values() for s in x['sim']}
for L in sorted(S):
    re_ = {w: sorted(t['times'][0] for t in T[L] if t['sp'] % 2 == w and IN(t['times'][0])) for w in (1, 0)}; ty, sims = typed(L)
    own = [s['name'] for s in S[L]['sim']]; b = sum(need[n][0] for n in own)
    mins = '; '.join(f"{n}: " + ' / '.join((g['fr'].split(', ')[0] + ' ' + (', '.join(f':{r % 60:02d}' for r in sorted(g['real'])) if s['every'] == 60 else ' '.join(hm(m) for m in sorted(x for r in g['real'] for x in range(r, 1440, s['every']) if IN(x)))[:60])) for g in s['legs'] if not g['untimed']) for s in S[L]['sim'] for n in [f"{s['name']} every {s['every']}"])
    rows.append(f"| {lab.get(L, L)} | {', '.join(f'{n} e{need[n][1]}' for n in own) or 'on ' + ', '.join(sims)} | {mins or '–'} | {b or '–'} | {len(re_[1])} / {len(ty[1])} | {len(re_[0])} / {len(ty[0])} |")
    out.append(f"\n## {lab.get(L, L)} – {S[L]['name']}\n")
    for w, nm in ((1, 'there'), (0, 'back')):
        rt = [t for t in sorted(T[L], key=lambda t: t['times'][0]) if t['sp'] % 2 == w and IN(t['times'][0])]
        if rt: out.append(f"- Real {nm} ({len(rt)}): " + '; '.join(f"{hm(t['times'][0])} {t['S'][0]} > {t['S'][-1]} {hm(t['times'][-1])} [{t['sp']}]" for t in rt))
        if ty[w]: out.append(f"- Typed {nm} ({len(ty[w])}): " + ', '.join(f"{hm(m)} {n}" for m, n in sorted(ty[w])))
    for s in S[L]['sim']: out.append(f"- **{s['name']}**, every {s['every']}, {s['need']} bus(es): {C['lines'][L]['sim'][own.index(s['name'])]['why']}")
    out.append('- ' + S[L]['note'])
    for x in C['owner_checks']:
        if x[0] == lab.get(L, L): out.append(f"- To check: {x[1]} Other way: {x[2]}")
n = [s for x in S.values() for s in x['sim']]
tot = f"{len(S)} public lines, {len(n)} Simutrans lines, {sum(len(s['legs']) for s in n)} rows ({sum(g['untimed'] for s in n for g in s['legs'])} of them empty runs), {sum(s['every'] == 480 for s in n)} lines every 480, {sum(s['need'] for s in n)} buses"
head = '| Line | Simutrans lines | Minutes (12:00-20:00) | Buses | Real / typed there | Real / typed back |\n|---|---|---|---|---|---|\n'
if TABLE: print(tot); print(head + '\n'.join(rows)); sys.exit()
HAND = open(os.path.join(ROOT, 'authoring', 'decisions.md'), encoding='utf-8').read()
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write(
    f"# Havlíčkobrodsko: method check, 22 Dec 2026\n\nTimetable of Tue 12 Jan 2027, export of 22 Dec 2026. {tot}.\nThere / back = odd / even trip numbers of the timetable; a trip counts where it starts.\n\n{HAND}\n\n# Every line in short\n\n{head}" + '\n'.join(rows) + '\n\n# Line by line\n' + '\n'.join(out) + '\n')
print(tot)
