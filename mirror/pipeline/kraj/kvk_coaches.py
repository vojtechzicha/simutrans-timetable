"""The long-distance coaches of Karlovarský kraj -> data/karlovarsko_coaches.json {cards: {card id: card}, left, point}, in the form adapters/coaches.py draws, and registers/KVK/2026-12-28/coaches_pages.json.
python3 -I kraj/kvk_coaches.py   (28 Dec 2026; export of 25 Dec; reader of karvinsko_coaches.py with the additions of plk_coaches.py)
Own here: multi(): one card with several Simutrans lines, each on its own interval. Every line names the real departures it stands for; the script reads road and running time from the real trip at a typed minute and
counts typed against real departures 12:00-20:00 each way. The register is read by the Coordinate session (registers/_coordinate/register-pages/READ.md); a coach nobody has recorded is left out."""
import collections, datetime as dt, json, os, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path.insert(0, HERE); A_, sys.argv = sys.argv, sys.argv[:1]
import plk_coaches as P
sys.argv = A_; K = P.K; E, hm, mn = K.E, K.hm, K.mn; X = '2026-12-25'
K.ZIPS[X] = zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', X, 'JDF_bus.zip')); D = dt.date(2027, 1, 12); LAY = 10
FIX = {'Karlovy Vary, tržnice': 'Karlovy Vary, Tržnice', 'Most, 1.náměstí': 'Most, 1. náměstí', 'Klášterec n.Ohří, autobusové nádraží': 'Klášterec nad Ohří, autobusové nádraží'}
def nice(s): s = P.nice(s); return FIX.get(s, s)          # as on the bus pages and in the save
def trips(lic):
    """[(start minute, [(stop, arrival, departure)])] of the licence on Tue 12 Jan 2027"""
    return sorted((x[0][2], x) for d, x in ((d, [(nice(s), a, dp) for s, a, dp in P.mono(K.cz_of(t, K.LINE[lic]))]) for d, t in K.czech_trips(lic, K.LINE[lic], K.JSTART)) if d == D)
def multi(c):
    T = trips(c['lic']); need = 0; html = ''; sims = []; op = K.OPS[c['lic']][0]
    for s in c['sims']:
        ends = {'A': (s['a'], s['z']), 'Z': (s['z'], s['a'])}; r = {}
        for k in 'AZ':
            f, t = ends[k]; typed = {(mn(m) - 61) % s['every'] for m in s[k]}; fit = [(m, x) for m, x in T if any(q[0].startswith('Chomutov') for q in x) == ('by' in s) and x[0][0].startswith(f) and x[-1][0].startswith(t) and (m - 61) % s['every'] in typed]; assert fit, (s['name'], k, 'no real trip')
            base = [x for m, x in fit if len(x) == max(len(y) for _, y in fit)]; run = max(x[-1][1] - x[0][2] for x in base); st = [q for q, _, _ in base[0]]; assert all([q for q, _, _ in x] == st for x in base), (s['name'], k, 'two roads', [[q for q, _, _ in x] for x in base])
            r[k] = dict(off=sorted(typed), run=run, stops=st, real=[hm(m) for m, _ in fit], fr=st[0], to=st[-1])
        a, z = r['A'], r['Z']; n, w = K.fleet(s['every'], [(o + 61) % s['every'] for o in a['off']], [(o + 61) % s['every'] for o in z['off']], a['run'], z['run'], LAY); need += n; rows = ''
        for k in 'AZ':
            q = r[k]; cell = lambda o: f'<span class="sv">{o}</span><small class="real">{" · ".join(hm(t) for t in sorted((o + 61 + i * s["every"]) % 1440 for i in range(1440 // s["every"])))}</small>'
            rows += (f'<tr><td>{E(q["fr"])} <span class="arr">→ {E(q["to"])}</span></td><td class="n sv">{s["every"]}</td><td class="n">{cell(q["off"][0])}</td><td>{" ".join(cell(o) for o in q["off"][1:]) or "–"}</td><td class="fit">{E("real on a Tuesday: " + K.andlist(q["real"]) + "; " + str(q["run"]) + " min")}</td></tr>')
        seq = a['stops'][:-1] + z['stops'][:-1]; na = len(a['stops']) - 1; one = set(a['stops']) ^ set(z['stops']); lis = ''.join(f'<li>{"<b>" + E(y) + "</b>" if i in (0, na) else E(y)}{" <small>(only this way)</small>" if y in one else ""}</li>' for i, y in enumerate(seq))
        html += (f'<div class="sched"><h4>Simutrans line {E(s["name"])} · every {s["every"]} min · {n} coach{"es" if n > 1 else ""}</h4><div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{rows}</tbody></table></div>'
                 f'<p class="need">Waits at the ends: {E(a["fr"])} {", ".join(map(str, w["A"]))} min; {E(a["to"])} {", ".join(map(str, w["Z"]))} min.</p><div class="stops"><h5>Stops to build, in order ({len(seq)}) · bold = timed</h5><ol>{lis}</ol><p>Then {E(a["fr"])} again, stop 1.</p></div></div>')
        sims.append(dict(name=s['name'], every=s['every'], need=n, r=r)); print('  ', c['lic'], s['name'], 'every', s['every'], 'coaches', n, 'waits', w, {k: (r[k]['off'], r[k]['run'], r[k]['real']) for k in 'AZ'})
    for k, side in (('out', 0), ('back', 1)):          # typed against real, 12:00-20:00, by the first stop of each way
        real = [m for m, x in T if 720 <= m < 1200 and (x[0][0].startswith('Praha') == (side == 0))]; ty = [m for s in sims for q in ('AZ',) for w_ in 'AZ' if s['r'][w_]['fr'].startswith('Praha') == (side == 0) for o in s['r'][w_]['off'] for m in range((o + 61) % s['every'], 1440, s['every']) if 720 <= m < 1200]
        print('  ', c['lic'], k, 'real', len(real), [hm(m) for m in real], 'typed', len(ty), [hm(m) for m in sorted(ty)])
    v = c['coach']; ve = [dict(num=f'{c["label"]} coach {i + 1}', type=v['type'], len=v['len'], paint=v['paint'], operator=c['op'], garage='', src='chosen', pak=v['pak'], near=False, why='chosen: ' + c['why']) for i in range(need)]
    return dict(lic=c['lic'], label=c['label'], title=c['title'], sub=f'{c["op"]} · licence {c["lic"]} · {c["route"]}', need=need, body=f'<p class="lnote"><b>{len(sims)} Simutrans lines:</b> {E(c["note"])}</p>' + html, vehicles=ve, spare=[], export=X, sims=sims, days=c.get('days', ''))
RJ = P.IRIZAR; FL = P.FLIX; PR, KV, CH = 'Praha, ÚAN Florenc', 'Karlovy Vary, terminál', 'Cheb'
CARDS = [
    dict(lic='141103', label='141103', op='RegioJet', coach=RJ, why='a usual RegioJet coach', title='Praha – Karlovy Vary – Cheb', route='Praha – airport – Karlovy Vary – Sokolov – Cheb',
         note='together one coach an hour Praha – Karlovy Vary, every second one on to Cheb. Praha :30, Karlovy Vary on the hour, as the real coaches leave. The real coaches to Cheb leave Praha at 10:30, 14:30, 16:30 and 18:30; from Cheb they leave at 5:00, 7:00, 15:00 and 19:00. Left out: the extra 16:00 from Praha.',
         sims=[dict(name='141103', every=120, a=PR, z=KV, A=['13:30'], Z=['17:00']), dict(name='141103 Cheb', every=120, a=PR, z=CH, A=['14:30'], Z=['15:00'])]),
    dict(lic='141100', label='141100', op='FlixBus', coach=FL, why='the usual green FlixBus coach', title='Praha – Karlovy Vary – Františkovy Lázně', route='Praha – Karlovy Vary – Sokolov – Cheb – Františkovy Lázně and Praha – Chomutov – Karlovy Vary',
         note='nearly one coach an hour Praha – Karlovy Vary at the real minutes, half an hour from RegioJet; one there and one back every 8 hours runs on to Cheb and Františkovy Lázně, one by Louny, Most, Chomutov and Ostrov. The 17:00 from Praha really ends at Cheb. '
              'The line by Chomutov is your line PHD Flixbus 100. It turns at Chomutov; add Klášterec nad Ohří, Ostrov and Karlovy Vary.',
         sims=[dict(name='141100', every=480, a=PR, z=KV, A=['12:00', '14:00', '15:00', '16:05', '10:00', '11:00'], Z=['12:30', '13:30', '14:30', '17:30', '18:30', '11:30']),
               dict(name='141100 Františkovy Lázně', every=480, a=PR, z='Františkovy Lázně', A=['9:00'], Z=['14:20']), dict(name='141100 Chomutov', every=480, a=PR, z=KV, by='Chomutov', A=['16:00'], Z=['5:55'])]),
]
if __name__ == '__main__':
    L = {'141100', '141103', '421530'}
    for l in L: K.VER.pop(l, None)
    K.load(L, X)
    for l in L: K.newline(l)
    if '--look' in sys.argv:
        for l in sorted(L): print('=====', l); [print('  ', hm(m), x[0][0], '>', x[-1][0], hm(x[-1][1] % 1440), len(x), x[-1][1] - m) for m, x in trips(l)]
    C = {'c-' + c['label']: multi(c) for c in CARDS}
    li = lambda b_, x: f'<li><b>{E(b_)}:</b> {E(x)}</li>'; ON = '141103 (RegioJet) and 141100 (FlixBus) Praha – Karlovy Vary – Cheb are on Karlovarsko'
    LEFT = {'karlovarsko': [li('Coaches to Ukraine', 'it is not known yet whether these still run: 000108 Cheb – Karlovy Vary – Plzeň – Praha – Liberec – Kyjev – Sumy, 000121 Cheb – Karlovy Vary – Kraków – Černovcy, 000255 Karlovy Vary – Kyjev, 000277 Karlovy Vary – Stebnyk, 000331 Karlovy Vary – Plzeň – Praha – Olomouc – Lvov – Zoločiv, 000335 Karlovy Vary – Chomutov – Teplice – Liberec – Záporoží, 000359 Karlovy Vary – Cheb – Tachov – Plzeň – Praha – Ostrava – Zolotonoša, '
                                                    '000398 Karlovy Vary – Praha – Liberec – Charkov, 000451 Cheb – Karlovy Vary – Praha – Ostrava – Cherson, 000473 Karlovy Vary – Plzeň – Praha – Olomouc – Kyjev.'),
                            li('Only at weekends', '421302 Boží Dar – Praha, 421550 Karlovy Vary – Boží Dar – Vejprty and the FlixBus 000495 Karlovy Vary – Praha – Berlin (Friday to Monday).'),
                            li('Only on Saturdays', 'MHD Ostrov 5 Nemocnice – náměstí – Hroznětín (426005).'),
                            li('Only in summer', '411230 Cheb – Karlovy Vary – Boží Dar, 420444 Karlovy Vary – Cheb and 421307 Karlovy Vary – Kyselka – Vojkovice.')],
            'chebsko': [li('Coaches', ON + '. 000074 and 000513 Ostrava – Cheb are on Karvinsko · Orlovsko · Havířovsko.'), li('Only in summer', 'MHD Cheb 9 to Dřenice (416009) and 411230 Cheb – Karlovy Vary – Boží Dar.'), li('Only on Saturdays', 'MHD Mariánské Lázně 5 Panská pole – Kolonáda (417005).'), li('Lines of other pages', '723 Tachov – Planá – Mariánské Lázně is on Tachovsko, 415 Toužim – Teplá – Mariánské Lázně on Karlovarsko.')],
            'sokolovsko': [li('Coaches', ON + '.'), li('Lines of other pages', '100 and 110 are on Chebsko; 202, 222 (Chodov – Karlovy Vary), 301, 306, 307 and 408 on Karlovarsko.')], 'karlovy-vary': [li('Lines of other pages', 'most regional lines and the coaches to Praha are on Karlovarsko; 100 on Chebsko; 219, 304 and 316 on Sokolovsko; 305 on Berounsko · Rakovnicko; 323 on Plzeň-sever · Rokycansko.')]}
    C = json.loads(json.dumps(C, ensure_ascii=False).replace('Sokolov, Těšovice', 'Těšovice'))          # as on Chebsko and Sokolovsko
    os.chdir(HERE); K.write('karlovarsko_coaches', C, {}, {})
    json.dump({p: dict(coaches=[[k, 'karlovarsko_coaches'] for k in C] if p == 'karlovarsko' else [], left=v) for p, v in LEFT.items()}, open(os.path.join(PIPE, 'registers', 'KVK', '2026-12-28', 'coaches_pages.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(C), 'cards,', sum(x['need'] for x in C.values()), 'coaches')
