"""sheets/zlin.json for the Zlín · Otrokovice city page:  python3 kraj/zlin_spec.py    (then python3 kraj/build.py zlin)
new_spec.py writes the general spec (sections, texts, sheets/zlin.extra.json); this splits its town group into Trolleybuses and Buses, drawn by adapters/zlin.py,
sorted by line number, with the plain number on the badge, joined with the lines that have no card of their own."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); OUT = os.path.join(HERE, 'sheets', 'zlin.json')
subprocess.run([sys.executable, '-X', 'utf8', os.path.join(HERE, 'new_spec.py'), 'zlin', '--force'], check=True)
sp = json.load(open(OUT, encoding='utf-8')); CF = json.load(open(os.path.join(PIPE, 'zlin', 'config.json'), encoding='utf-8'))
C = json.load(open(os.path.join(PIPE, 'zlin', 'data', 'derived', 'line_class.json'), encoding='utf-8')); S = json.load(open(os.path.join(PIPE, 'zlin', 'data', 'derived', 'schedule.json'), encoding='utf-8'))
ST = {k: x.get('mode') for x in json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']['zlin']['lines'] for k in x['lic']}
TITLE = {'002': 'Bartošova Čtvrť – Otrokovice – Jižní Svahy, Kocanda', '009': 'Zlín, Jižní Svahy, Středová – Zlín, Baťova nemocnice – Zlín, Jižní Svahy, Středová'}      # a joint card whose first licence does not name both ends
num = lambda L: int(re.sub(r'\D', '', L)); cards = [c for g in sp['groups'] for c in g['cards']]; tr, bu = [], []
for c in cards:
    L = c[1][2:]; mode = CF['modes'][L]; assert (mode == 'trolleybus') == (ST[C[L]['lics'][0]] == 'T'), (L, mode, 'the plan says otherwise')
    ls = sorted({num(q) for y in S[L]['sim'] for g in y['legs'] for q in g['lines'] if not S.get(q, {}).get('sim')} | {num(L)}, key=lambda n: (n != num(L), n))
    o = dict(c[2] if len(c) > 2 else {}, label=' + '.join(map(str, ls)), **({'title': TITLE[L]} if L in TITLE else {})); (tr if mode == 'trolleybus' else bu).append(['%zlin', c[1], o])
key = lambda c: num(c[1]); by = [dict(id='trolley', label='Trolleybuses', title='Trolleybuses', mode='trolley', cards=sorted(tr, key=key)), dict(id='bus', label='Buses', title='Buses', mode='bus', cards=sorted(bu, key=key))]
sp['groups'] = by; sp['lede'] = 'The trolleybuses and buses of Zlín and Otrokovice.'
sp['eyebrow'] = sp['eyebrow'].split(' · trains')[0]; d_ = 'Tuesday 15 Dec 2026'; assert d_ in sp['eyebrow']; sp['eyebrow'] = sp['eyebrow'].replace(d_, 'Tuesday 12 Jan 2027');          # new_spec.py writes the day of the other pages
sp['how'] = [h.replace('Typing the buses.', 'Typing the lines.').replace('<b>Buses:</b> a green frame is a real bus recorded on the line. A dashed one is chosen: no bus was recorded there, so it is one of the operator\'s, the longest on the busiest lines.',
    '<b>Vehicles:</b> a green frame is a real trolleybus or bus recorded on the line. A dashed one is chosen: none was recorded there, so it is a free one of the same type.') for h in sp['how'] if 'Typing the trains' not in h]
json.dump(sp, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print({g['id']: [c[2]['label'] for c in g['cards']] for g in by})
