"""sheets/hradec.json for the Hradec Králové city page:  python3 kraj/hradec_spec.py    (then python3 kraj/build.py hradec)
new_spec.py writes the general spec (sections, texts, sheets/hradec.extra.json); this splits its town group into Trolleybuses and Buses, drawn by adapters/hradec.py, sorted by line number, with readable titles."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); OUT = os.path.join(HERE, 'sheets', 'hradec.json')
subprocess.run([sys.executable, '-X', 'utf8', os.path.join(HERE, 'new_spec.py'), 'hradec', '--force'], check=True)
sp = json.load(open(OUT, encoding='utf-8')); CF = json.load(open(os.path.join(PIPE, 'hradec', 'config.json'), encoding='utf-8'))
TITLE = {'1': 'Terminál HD – Nový Hradec Králové – Kluky, planetárium', '2': 'Terminál HD – Nový Hradec Králové', '3': 'Slezské Předměstí, Cihelna – Hlavní nádraží – Kukleny – Plačice', '4': 'Terminál HD – Pod Strání',
         '5': 'Terminál HD – Slatina / Divec', '6': 'Terminál HD – Slezské Předměstí, Cihelna', '7': 'Terminál HD – Malšovice, U Čechů', '8': 'Terminál HD – Malšovice, U Střelnice', '9': 'Industriální park Plotiště – Terminál HD – Malšovice / Lesní hřbitov',
         '10': 'Terminál HD – Plotiště nad Labem – Industriální park Plotiště', '11': 'Terminál HD – Parlament – Svinary – Malšovice – Terminál HD', '12': 'Březhrad – Hlavní nádraží – Slezské Předměstí, Cihelna / Kingspan', '13': 'Terminál HD – Rusek',
         '14': 'Jungmannova – Magistrát města – Slezské Předměstí, Cihelna', '15': 'Lochenice – Předměřice nad Labem – Terminál HD – Letiště / Správčice', '16': 'Roudnička / Kozlovka – Hlavní nádraží – Stěžery', '17': 'Terminál HD – Malšovice – Svinary – Parlament – Terminál HD',
         '18': 'Podzámčí – Magistrát města – Vysoká nad Labem', '19': 'Terminál HD – Fakultní nemocnice – Terminál HD', '21': 'Plachta – Magistrát města – Plachta', '23': 'Pod Strání – Fakultní nemocnice – Slezské Předměstí, Cihelna', '24': 'Terminál HD – Fakultní nemocnice – Pod Strání',
         '25': 'Podzámčí – Truhlářská / Letiště', '27': 'Pod Strání – Slezské Předměstí, Cihelna'}
num = lambda L: int(re.sub(r'\D', '', L)); tr, bu = [], []
for c in [c for g in sp['groups'] for c in g['cards']]:
    L = c[1][2:]; o = dict(c[2] if len(c) > 2 else {}, title=TITLE[L]); (tr if CF['line_modes'].get(L) == 'trolleybus' else bu).append(['%hradec', c[1], o])
key = lambda c: num(c[1]); sp['groups'] = [dict(id='trolley', label='Trolleybuses', title='Trolleybuses', mode='trolley', cards=sorted(tr, key=key)), dict(id='bus', label='Buses', title='Buses', mode='bus', cards=sorted(bu, key=key))]
sp['lede'] = 'The trolleybuses and buses of Hradec Králové.'; sp['eyebrow'] = sp['eyebrow'].split(' · trains')[0]
sp['how'] = [h.replace('Typing the buses.', 'Typing the lines.').replace('<b>Buses:</b> a green frame is a real bus recorded on the line. A dashed one is chosen: no bus was recorded there, so it is one of the operator\'s, the longest on the busiest lines.',
    '<b>Vehicles:</b> a green frame is a real trolleybus or bus recorded on the line. A dashed one is chosen: none was recorded there, so it is a free one of the same type.') for h in sp['how'] if 'Typing the trains' not in h]
json.dump(sp, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print({g['id']: [c[1][2:] for c in g['cards']] for g in sp['groups']})
