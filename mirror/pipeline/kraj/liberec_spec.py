"""sheets/liberec.json for the Liberec city page:  python3 kraj/liberec_spec.py    (then registers/LBK/pages.py goes on; kraj/build.py liberec builds the page)
new_spec.py writes the general spec (sections, texts, sheets/liberec.extra.json). This splits its town group into Trams and Buses, drawn by adapters/liberec.py, sorted by line number, with titles written by hand (registers/LBK/pages.json). After kraj/plzen_spec.py (28 Dec 2026)."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); ID = 'liberec'; OUT = os.path.join(HERE, 'sheets', ID + '.json')
src = open(os.path.join(HERE, 'new_spec.py'), encoding='utf-8').read()
argv, sys.argv = sys.argv, ['new_spec.py', ID, '--force']; exec(compile(src, os.path.join(HERE, 'new_spec.py'), 'exec'), {'__file__': os.path.join(HERE, 'new_spec.py'), '__name__': 'new_spec'}); sys.argv = argv
ld = lambda *p: json.load(open(os.path.join(PIPE, *p), encoding='utf-8')); sp = ld('kraj', 'sheets', ID + '.json'); CF = ld(ID, 'config.json'); S = ld(ID, 'data', 'derived', 'schedule.json'); LB = CF.get('line_labels', {})
TITLE = ld('registers', 'LBK', 'pages.json').get('names_page', {}).get(ID, {}); G = {'tram': dict(id='tram', label='Trams', title='Trams', mode='tram', cards=[]), 'bus': dict(id='bus', label='Buses', title='Buses', mode='bus', cards=[])}
for c in [c for g in sp['groups'] for c in g['cards']]:
    L = c[1][2:]; more = sorted({q for y in S[L]['sim'] for g in y['legs'] for q in g['lines'] if not S.get(q, {}).get('sim')} - {L}); o = dict(c[2] if len(c) > 2 else {})          # a joined line without a card of its own shows its number on the badge
    if more: o['label'] = ' + '.join(LB.get(q, q) for q in [L, *more])
    if TITLE.get(L): o['title'] = TITLE[L]
    G['tram' if CF['line_modes'].get(L) == 'tram' else 'bus']['cards'].append(['%liberec', c[1], o])
for g in G.values(): g['cards'].sort(key=lambda c: int(LB.get(c[1][2:], c[1][2:]).split()[0]))
sp['groups'] = [g for g in G.values() if g['cards']]; sp['lede'] = 'The trams and buses of Liberec.'; sp['eyebrow'] = sp['eyebrow'].split(' · trains')[0]
A = 'Typing the buses.'; B = '<b>Buses:</b> a green frame is'; assert sum(A in h for h in sp['how']) == 1 and sum(h.startswith(B) for h in sp['how']) == 1
sp['how'] = [('<b>Vehicles:</b> no source says which tram or bus ran on which line, so all are chosen from the fleet in service: single tram cars, the long buses on the busiest lines, vehicles in the green, yellow and white of the operator first.' if h.startswith(B) else h.replace(A, 'Typing the lines.')) for h in sp['how'] if 'Typing the trains' not in h]
json.dump(sp, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print({g['id']: [LB.get(c[1][2:], c[1][2:]) for c in g['cards']] for g in sp['groups']}); miss = [LB.get(c[1][2:], c[1]) for g in sp['groups'] for c in g['cards'] if not c[2].get('title')]
if miss: print('no title in pages.json (the timetable\'s own name stands):', miss)
