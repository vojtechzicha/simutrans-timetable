"""Helpers for the two line files of Havířovsko / Karvinsko / Orlovsko (22 Dec 2026): karvinsko/authoring/set_config.py (regional lines, Karviná and
Orlová town lines) and havirov-karvina-orlova/havirov/authoring/set_config.py (Havířov town lines). Both sheets run on odis-regional-hko/scripts.
row(a, b, slots, ...)  a timed leg; a slot written 'f18:40' is a filler: no real bus, the bus comes back in service (listed under To check)
thru(a, b, line, rt)   the same bus runs on under another number with its passengers ("bez přestupu" in the timetable): no timetable
empty(a, b, rt)        everyone gets off at a, the bus goes to b empty: no timetable
sim(name, every, *legs, why='', window=None)"""
import json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(H)
OLD = json.load(open(os.path.join(PIPE, 'odis-regional-hko', 'config.json'), encoding='utf-8'))
EXPAND = [['nám.Svobody', 'náměstí Svobody'], ['Petrovice u Karv.', 'Petrovice u Karviné'], ['sad B.Němcové', 'sad Boženy Němcové'], ['Mor.Ostrava', 'Moravská Ostrava'],
          ['NH hl.brána', 'NH hlavní brána'], ['Nová Ves Pramen', 'Nová Ves pramen'], ['Šumbark, U Nádraží', 'Šumbark, U nádraží']] + OLD['stop_name_expansions']
LINES = {}
def row(a, b, at, line=None, **k):
    g = dict(fr=a, to=b); f = [x[1:] for x in at if isinstance(x, str) and x.startswith('f')]
    g['at'] = [x[1:] if isinstance(x, str) and x.startswith('f') else x for x in at]
    if f: g['fill'] = f
    if line: g['lines'] = line if isinstance(line, list) else [line]
    g.update(k); return g
def thru(a, b, line, rt=None, **k):
    g = dict(fr=a, to=b, untimed=True, lines=[line], through=True, note=f'the same bus runs on as {line}, passengers stay on')
    if rt: g['rt'] = rt
    g.update(k); return g
def empty(a, b, rt, **k): return dict(fr=a, to=b, untimed=True, rt=rt, stops=[a, b], empty=True, note='empty, everyone gets off before', **k)
def sim(name, every, *legs, why='', window=None, **k):
    s = dict(name=name, every=every, legs=list(legs), why=why, **k)
    s['window'] = window or (['12:00', '20:00'] if every >= 240 else ['14:00', '18:00'])
    return s
def line(L, note, *sims, core=None, **k):
    """k: title (else the timetable's name), badge (else the line number), with (other public lines on the same card)"""
    assert L not in LINES, L
    LINES[L] = dict(k, core=core or list(dict.fromkeys(x for s in sims for g in s['legs'] for x in (g['fr'], g['to']))), note=note, sim=list(sims))
    for s in sims:
        for g in s['legs']: g.setdefault('lines', [L])
def base(root, **k):
    """the common part of a config.json; zip and other paths are relative to the sheet folder"""
    up = os.path.relpath(PIPE, root)
    c = dict(snapshot='2026-10-20', vehicle_day='2026-12-15', vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='15 Dec 2026',
             jdf=dict(zip=f'{up}/cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 11 Dec 2026, timetable of Tue 15 Dec 2026', operator_ic='45192081'),
             live=dict(OLD['live'], dir=f'{up}/havirov-karvina-orlova/data/raw/2026-10-20/live', fleet=f'{up}/havirov-karvina-orlova/data/derived/fleet.json'),
             fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True, stop_name_expansions=EXPAND, stop_name_fixed={}, terminus_alias={},
             terminus_alias_why='none: Podlesí, Těšínská and Podlesí, autobusové nádraží keep their own names (a bus sets down at one and leaves from the other)',
             pak=OLD['pak'], other_sheets={}, owner_checks=[], unmodelled={}, network_state=[], coverage_exceptions={})
    c.update(k); c['lines'] = LINES; return c
def nm(s):                                                # as odis-regional-hko/scripts/lib.py nm
    s = re.sub(r',\s*,', ',', s)
    if ',' in s and ', ' not in s: s = s.replace(',', ', ')
    for a, b in EXPAND: s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).replace(' ,', ',').strip()
def write(root, c):
    """config.json; a leg's stops_of [(line, 'H:MM'), ...] becomes the stop list of those real trips, one after the other (trips.json of 02_timetable)"""
    tf = os.path.join(root, 'data', 'derived', 'trips.json'); T = json.load(open(tf, encoding='utf-8')) if os.path.exists(tf) else None
    if T and any(L not in T for x in c['lines'].values() for s_ in x['sim'] for g in s_['legs'] for L, _ in g.get('stops_of', [])): T = None      # trips of an older config
    for x in c['lines'].values():
        for s_ in x['sim']:
            for g in s_['legs']:
                if 'stops_of' not in g: continue
                if not T: print('no trips.json yet: run 02_timetable.py, then this script again'); g.pop('stops_of'); continue
                st = []
                src = g.pop('stops_of')
                for k, (L, t0) in enumerate(src):
                    m = int(t0.split(':')[0]) * 60 + int(t0.split(':')[1])
                    t = [t for t in T[L] if t['dep'] == m and nm(t['stops'][0]) == (st[-1] if st else g['fr'])]
                    if len(t) > 1 and k == len(src) - 1: t = [x_ for x_ in t if nm(x_['stops'][-1]) == g['to']]
                    assert len(t) == 1, (L, t0, len(t), g['fr'])
                    st += [nm(q) for q in t[0]['stops']][1 if st else 0:]
                st = [q for i, q in enumerate(st) if not i or q != st[i - 1]]            # a stop written twice in a row (582 at Horní Suchá, dvůr)
                assert st[0] == g['fr'] and st[-1] == g['to'], (s_['name'], st[0], st[-1])
                g['stops'] = st
    names = [y['name'] for x in c['lines'].values() for y in x['sim']]; assert len(names) == len(set(names)), 'a Simutrans line name twice'
    json.dump(c, open(os.path.join(root, 'config.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    lf = os.path.join(root, 'data', 'derived', 'line_class.json')                     # scope.json and the empty roster.json kraj/regional.py reads
    if os.path.exists(lf):
        C = json.load(open(lf, encoding='utf-8')); mhd = {a['id'] for a in c['areas'] if a.get('kind') == 'mhd'}
        json.dump(dict(sheet=c['title'], jdf='cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', service_day=c['vehicle_day'],
                       lines=[dict(lic=[k], name=x['name'], kind='mhd' if set(x['areas']) & mhd else 'reg', operator='Transdev Slezsko a.s.', trips=x['trips']) for L, x in C.items() for k in x['lics']]),
                  open(os.path.join(root, 'scope.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(dict(lines={n: [] for n in names}), open(os.path.join(root, 'data', 'derived', 'roster.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(os.path.basename(root), 'config.json:', len(c['lines']), 'lines,', len(names), 'Simutrans lines')
