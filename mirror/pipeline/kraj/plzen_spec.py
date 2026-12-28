"""sheets/plzen-city.json for the Plzeň city page:  python3 kraj/plzen_spec.py    (then python3 kraj/build.py plzen-city)
new_spec.py writes the general spec (sections, texts, sheets/plzen-city.extra.json); the national plan calls the page 'plzen', its folder is plzen-city (plzen/ holds the old tram sheet), so the two lookups are pointed there.
This splits the town group into Trams, Trolleybuses and Buses, drawn by adapters/plzen.py, sorted by line number, with titles written by hand."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); ID = 'plzen-city'; OUT = os.path.join(HERE, 'sheets', ID + '.json')
src = open(os.path.join(HERE, 'new_spec.py'), encoding='utf-8').read()
for a, b in [("me = ST[sid]", "ST[sid] = ST.pop('plzen'); me = ST[sid]"), ("['S'][sid]", "['S']['plzen']")]: assert src.count(a) == 1, a; src = src.replace(a, b)
argv, sys.argv = sys.argv, ['new_spec.py', ID, '--force']; exec(compile(src, os.path.join(HERE, 'new_spec.py'), 'exec'), {'__file__': os.path.join(HERE, 'new_spec.py'), '__name__': 'new_spec'}); sys.argv = argv
sp = json.load(open(OUT, encoding='utf-8')); CF = json.load(open(os.path.join(PIPE, ID, 'config.json'), encoding='utf-8')); S = json.load(open(os.path.join(PIPE, ID, 'data', 'derived', 'schedule.json'), encoding='utf-8'))
TITLE = json.load(open(os.path.join(PIPE, 'registers', 'PLK', 'pages.json'), encoding='utf-8')).get('names_page', {}).get(ID, {})
G = {'tram': dict(id='tram', label='Trams', title='Trams', mode='tram', cards=[]), 'trolleybus': dict(id='trolley', label='Trolleybuses', title='Trolleybuses', mode='trolley', cards=[]), 'bus': dict(id='bus', label='Buses', title='Buses', mode='bus', cards=[])}
for c in [c for g in sp['groups'] for c in g['cards']]:
    L = c[1][2:]; more = sorted({q for y in S[L]['sim'] for g in y['legs'] for q in g['lines'] if not S.get(q, {}).get('sim')} - {L}, key=lambda q: int(re.sub(r'\D', '', q) or 0)); o = dict(c[2] if len(c) > 2 else {})
    lab = CF.get('line_labels', {}).get(L, L)
    if more: o['label'] = ' + '.join([lab, *more])
    if L in TITLE: o['title'] = TITLE[L]
    G[CF['line_modes'].get(L, 'bus')]['cards'].append(['%plzen', c[1], o])
num = lambda c: (len(re.sub(r'\D', '', c[1])) > 3, int(re.sub(r'\D', '', c[1]) or 0))
for g in G.values(): g['cards'].sort(key=num)
sp['groups'] = [g for g in G.values() if g['cards']]; sp['lede'] = 'The trams, trolleybuses and buses of Plzeň.'; sp['eyebrow'] = sp['eyebrow'].split(' · trains')[0]
A = 'Typing the buses.'; B = '<b>Buses:</b> a green frame is a real bus recorded on the line. A dashed one is chosen: no bus was recorded there, so it is one of the operator\'s, the longest on the busiest lines.'
assert sum(A in h for h in sp['how']) == 1 and sum(B in h for h in sp['how']) == 1
sp['how'] = [h.replace(A, 'Typing the lines.').replace(B, '<b>Vehicles:</b> a green frame is a real vehicle recorded on the line. A dashed one is chosen: none was recorded there, so it is a free one of the same type. Trolleybuses and buses are numbered apart: 605 is one of each.') for h in sp['how'] if 'Typing the trains' not in h]
json.dump(sp, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print({g['id']: [c[1][2:] for c in g['cards']] for g in sp['groups']})
