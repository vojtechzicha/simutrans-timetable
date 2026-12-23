"""415 and 711 (23 Dec 2026), after 05b_game.py rakovnicko and before 06_render.py rakovnicko: python3 -X utf8 oblasti/rakovnicko/hand_415_711.py
1. schedule.json: a leg with `passes` in lines.json (a row put together from several trips) passes its core points at those minutes; 05_schedule
   takes the median of the real trips, which run other roads. A trip that starts at a knot-read leg's terminal shows its own departure there.
2. game.json: 711's lines in the save are 400711 and 400711T (Ústecký kraj numbers; 05b_game reads 100xxx only), compared here with the card's line
   of the same road, from registers/ULK/save-2026-12-22. 415's Stochov, Slovanka is in the save (the timetable writes Slovanka I)."""
import csv, importlib.util, json, os, re, sys
O = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(O, 'data', 'derived'); PIPE = os.path.dirname(os.path.dirname(os.path.dirname(O)))
rd = lambda p: json.load(open(p, encoding='utf-8'))
def wr(p, x):
    json.dump(x, open(p + '.tmp', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(p + '.tmp', p)
H = rd(os.path.join(O, 'lines.json'))['lines']; S = rd(os.path.join(D, 'schedule.json')); T = rd(os.path.join(D, 'trips.json')); G = rd(os.path.join(D, 'game.json'))
cd = lambda a, b, P: min((a - b) % P, (b - a) % P)
for L in ('415', '711'):
    for y, spec in zip(S[L]['sim'], H[L]['sim']):
        for g, lg in zip(y['legs'], spec['legs']):
            P = y['every']; ks = []
            for c, m in sorted(lg['passes'].items(), key=lambda z: z[1]):
                i = g['stops'].index(c, 1); before, after = set(g['stops'][:i]) - {c}, set(g['stops'][i + 1:]) - {c}
                real = set()
                for t in T[L]:
                    st = t['stops']
                    if c in st:
                        j = st.index(c)
                        if (set(st[j + 1:]) & after) if after else (set(st[:j]) & before): real.add(t['times'][j])
                model = [s + m for s in g['window']['slots']] or [r + m for r in g['real']]
                ks.append(dict(stop=c, rt=m, model=model, dev=[min((abs(t - r) if g['window']['slots'] else cd(t, r, P) for r in real), default=None) for t in model]))
            g['knots'] = ks
            if g.get('knot_stop'):
                for t in g['trips']:
                    if t['fr0'] == g['fr']: t['d'] = t['dep0']; t['dev'] = min(cd(t['d'], r, P) for r in g['real'])
wr(os.path.join(D, 'schedule.json'), S)

sys.path.insert(0, os.path.join(PIPE, 'praha-bus', 'scripts'))
_s = importlib.util.spec_from_file_location('pbcompare', os.path.join(PIPE, 'praha-bus', 'scripts', '03_compare.py')); cmp_ = importlib.util.module_from_spec(_s); _s.loader.exec_module(cmp_)
def key(n): return re.sub(r',\s+', ',', re.sub(r'^Praha,\s*', '', re.sub(r'\s*\[[^\]]*\]', '', n))).strip()
SV = os.path.join(PIPE, 'registers', 'ULK', 'save-2026-12-22')
LN = {r['name']: r for r in csv.DictReader(open(os.path.join(SV, 'ulk_lines.tsv'), encoding='utf-8'), delimiter='\t')}
EN = [ln.rstrip('\n').split('\t') for ln in open(os.path.join(SV, 'ulk_line_entries.tsv'), encoding='utf-8')]
day = {key(x): x for t in T['711'] for x in t['stops']}; rows = []
for pre, sim in (('400711 ', '711'), ('400711T ', '711 Třeboc')):
    name = next(n for n in LN if n.startswith(pre)); model = {key(x): x for y in S['711']['sim'] if y['name'] == sim for g in y['legs'] for x in g['stops']}
    halts = list(dict.fromkeys(e[4] for e in EN if e[1] == name and e[4])); hit = {}; fixes = {}; extra = []
    for h in halts:
        k = next((c for c in cmp_.cands(h) if c in day), None)
        if not k:
            k = next((f for f in (cmp_.fuzzy(c, list(day)) for c in cmp_.cands(h)) if f), None)
            if not k:           # "Rakovník, Československých legií" for "Čs.legií": the same stop, written out
                k = {'Rakovník, Československých legií': 'Rakovník,Čs.legií', 'Rakovník, sídliště Generála Kholla': 'Rakovník,sídliště gen.Kholla',
                     'Rakovník západ [S57] <161> / Rakovník, žel.zast. Západ': 'Rakovník,železniční zastávka západ'}.get(h)
            if k: fixes[h] = day[k]
        if k: hit[k] = h
        else: extra.append(h)
    rows.append(dict(name=name, convoys=int(LN[name]['convoys']), vehicles=int(LN[name]['convoys']), state='ok', stops=len(halts), missing=[model[k] for k in model if k not in hit],
                     extra=extra, fixes=fixes, timetabled=False))
G['711'] = dict(game=rows, build=False)
for r in G['415']['game']:
    if 'Stochov, Slovanka' in r['fixes']: r['missing'] = [z for z in r['missing'] if z != 'Stochov, Slovanka']
wr(os.path.join(D, 'game.json'), G)
print(json.dumps(rows, ensure_ascii=False, indent=1))
