"""Formations (řazení) of the trains placed in the save against the plans of the timetable year (owner's rule, 28 Dec 2026: kb/rules/rail-sheets.md, "Formations").
python3 razeni.py <day of the save, e.g. 2026-12-28>      reads data/raw/save/<day>/full_export.json and data/razeni/plans_2027.json, writes data/razeni/changes.json, which boards.py puts on every train card
A train counts as the same when it fits any plan of the year: either direction, any of a car's possible types, with or without the cars that don't run every workday, any section of the route, the engine of any section.
HOLD: trains whose difference is not published (reason beside it)."""
import collections, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); DAY = sys.argv[1] if len(sys.argv) > 1 else '2026-12-28'
P = json.load(open(os.path.join(H, 'data', 'razeni', 'plans_2027.json'), encoding='utf-8'))['trains']
E = json.load(open(os.path.join(H, 'data', 'raw', 'save', DAY, 'full_export.json'), encoding='utf-8'))
CAT = {'railjet': 'RJ'}
# the number in the game -> today's train in the same slot (same stations, same minute give or take 7); 'typo': the number was never this train's
NOW = {'R 1236': ('R 1226', '15:00 from Praha Masarykovo nádraží'), 'R 1239': ('R 1229', '15:22 from Rakovník'), 'Os 6456': ('Os 6442', '14:05 from Štětí'), 'Os 17166': ('Os 17148', '13:44 from Kladno'),
       'Os 4023': ('Os 14711', '15:11 from Rájec-Jestřebí'), 'Os 4024': ('Os 14712', '16:13 from Brno hl. n.'), 'Os 3211': ('Os 3209', '6:55 from Olomouc hl. n.'), 'Os 2946': ('Os 3430', '17:06 from Mosty u Jablunkova'),
       'Os 2948': ('Os 3432', '18:07 from Mosty u Jablunkova'), 'Sp 1403': ('Sp 2403', '9:31 from Zábřeh na Moravě'), 'Sp 1409': ('Sp 2409', '15:31 from Zábřeh na Moravě'), 'Sp 1410': ('Sp 2410', '8:59 from Jeseník'),
       'Sp 1414': ('Sp 2414', '4:58 from Jeseník'), 'Sp 1421': ('Sp 2441', '5:29 from Velké Losiny'), 'Sp 1431': ('Sp 2451', '14:06 from Olomouc hl. n.'), 'LE 413': ('LE 1257', '12:23 from Praha hl. n.'), 'LE 410': ('LE 1252', '3:57 from Bohumín')}
TYPO = {'Os 2781': 'Os 2871', 'R 11241': 'R 1124', 'R 1140': 'R 1440'}
GONE = {'LE 412', 'LE 1214', 'LE 1215', 'Sp 1621', 'Sp 1622', 'Sp 1623', 'Sp 1624'}
HOLD = {**dict.fromkeys(('Sp 1621', 'Sp 1622', 'Sp 1623', 'Sp 1624', 'Os 2946', 'Os 2781', 'Os 2868'), 'the line becomes another service, its card says which train goes where (ODIS, KHK, 28 Dec 2026)'),
        **dict.fromkeys(('Os 3421', 'Os 3422', 'Os 3425', 'Os 3426'), 'the line is to be deleted (ODIS, KHK, 28 Dec 2026)'),
        **dict.fromkeys(('Sp 1762', 'Sp 1773'), 'Sp340/2 is to be deleted (IDS JMK, Pardubice, card S6 Sp on Vyškovsko, 28 Dec 2026)'),
        **dict.fromkeys(('RJ 1001', 'RJ 1003', 'RJ 1007', 'RJ 1008', 'RJ 1009', 'RJ 1011', 'RJ 1012', 'RJ 1031', 'RJ 1033', 'RJ 1037', 'RJ 1041', 'RJ 1043', 'RJ 1045'), 'exception: keeps its cars from the game, the short formation of 2027 is temporary (owner, 28 Dec 2026)'),
        **dict.fromkeys(('Os 9019', 'Os 19015'), 'exception: the two trains of 210 Čerčany + Dobříš keep two units (owner, 29 Dec 2026)'),
        'Os 4120': 'goes to S6 Nemotice as it is (IDS JMK, Pardubice, 28 Dec 2026)'}      # the change list of the card already says what becomes of these trains
SAYS = {('128', 'Os 9068'): 'leaves the line. The 754 with its cars is a long train, and every train here also goes to Čisovice. The line has four trains now',
        ('128', 'Os 9069'): 'goes to the new line Os210/3 (card 210 Čerčany + Čisovice, coupled) as it is, with one 847',
        ('128', 'Os 9019'): 'goes to the line Os210/2 (Čerčany + Dobříš) as it is, with both 847s', ('129', 'Os 19010'): 'goes to the line Os210/1 (Čerčany + Čisovice) as it is, with one 847'}      # (line of the save, train) -> own words instead of the comparison (210, owner, 29 Dec 2026: no long trains on both branches)
MISSING = ()      # types a new formation needs that the pakset does not have: ordered from Art, the card says so (Bp100.9, B9mnopuz, Bdmtee265 and 266 are in since 28 Dec 2026)
CARD = {'l2r': ([1523], 'Rájec'), 'l9': ([1148], 'Břeclav'), 'l6': ([711], 'Uherské Hradiště'), 'l56': ([2355, 713], 'Staré Město'), 's12': ([437], 'Poříčany'), 's35': ([1739], 'Turnov'), 'o-s2': ([1794, 2522], 'Mosty'),
        'ld-ex4-warszawa': ([2157, 2625], 'Warszawa'),
        'jex7': ([52], 'Praha'), 'jr17': ([55], 'Praha'), 'jr26': ([224], 'Praha'), 'js66': ([1144], 'Čimelice')}      # cards whose save lines boards.save_map() does not know, and a station of the card: L6 and L9 of the Liberecký kraj have the same ids
PAIR = {'Os091/2 ', 'Os091/2a'}      # S4: the second unit Praha - Kralupy is a line of its own, coupled
ENG = {'193', '384', '380', '162', '186', '362', '362.2', '388.2', '386', '750.7', '754', '1216', '361.1', 'EU44', 'EU200'}
SAME = {'Bdtn757': 'Bdtn756', '6193': '193', 'Bk000_D': 'Bk000', '1293': '193'}      # one object in the pakset, or one engine under two names
SETS = {'640_1': ('640.1', 3), '640_2': ('640.2', 3), '640': ('640', 3), '650_2': ('650.2', 2), '650': ('650', 2), '814': ('814', 2), '847': ('847', 2), '844': ('844', 2), '550': ('550', 2), '690_2': ('690.2', 2), '690_0': ('690.0', 2), '814_2': ('814.2', 3), '530': ('530', 4)}
FIRST = {'640_1': '640_1', '641_1': '640_1', '642_1': '640_1', '640_2': '640_2', '641_2': '640_2', '642_2': '640_2', '640': '640', '641': '640', '642': '640', '650_2': '650_2', '651_2': '650_2', '650': '650', '651': '650', '814_0': '814', '914': '814',
         '814_2': '814_2', '014': '814_2', '847': '847', '847b': '847', '844': '844', '844b': '844', '530': '530', '531': '530', '532': '530', '533': '530', '550': '550', '551': '550', '690_2': '690_2', '691_2': '690_2', '690_0': '690_0', '691_0': '690_0'}
CARS = {'043': 'Btn753', '943': 'Bftn791', '054': 'Bdtn756', '954': 'Bfbrdtn794', '954_2': 'ABfbrdtn795', '010': 'BDtax785', '012': 'BDtax782', '750_7': '750.7', '361_1': '361.1', '386_2': '386', '388_2': '388.2', '841_2': '841.2', '841_3': '841.3',
        '660_0': '660.0', '661_0': '661.0', '662_0': '662.0', '660_1': '660.1', '661_1': '661.1', '662_1': '662.1', '662_2': '662.2', '064_1': '064.1', 'A9emnouz': 'A9mnouz', 'WRmnouz-a': 'WRmnouz', 'Bp200_9': 'Bp200.9', 'Bp100_9': 'Bp100.9'}


def game(cars):
    """object names of a train -> the types vagonweb uses; a unit counts once"""
    out, i = [], 0
    while i < len(cars):
        v = cars[i]; m = re.match(r'VZ-([A-Za-z]+)-([^-]+)-([^-]+)-(.+)', v)
        if not m:
            out.append(v); i += 1; continue
        co, ser, _, t = m.groups(); t = re.sub(r'-(front|rear|reverse|power)$', '', t)
        for pre, name, n in (('Arriva-845', '845', 2), ('Arriva-848', '848', 3), ('Arriva-846', '846', 2), ('RegioJet-655', '655', 3), ('RegioJet-650_2', '650', 2), ('RegioJet-654', '654', 2), ('DieLanderbahnCZ-654', '654', 3), ('KZC-813', '813.2', 2)):
            if pre in v:
                out.append(name); i += n; break
        else:
            t = re.sub(r'-\d+(-\d+)*$', '', t) if not t.isdigit() else t; t = re.sub(r'-R?\d$', '', t)
            if co == 'LeoExpress' and ser == '480':
                t = '480'
            if co in ('ZSSK', 'OBB', 'MAV') and not t[0].isdigit():      # VZ-ZSSK-UIC-Z2-cervenobilasiva-Bmz21-70 -> Bmz
                t = re.sub(r'\d+$', '', t.split('-')[-1])
            if re.fullmatch(r'362_2\d\d', t):
                t = '362.2'
            if t in FIRST and co in ('CeskeDrahy',):
                name, n = SETS[FIRST[t]]; out.append(name); i += n; continue
            out.append(CARS.get(t, t)); i += 1
    return out


norm = lambda t: SAME.get(t, t)
RUNS = [(('471', '071', '971'), '471'), (('971', '071', '471'), '471'), (('660.1', '662.1', '064.1', '662.2', '661.1'), '660.1'), (('661.1', '662.2', '064.1', '662.1', '660.1'), '660.1'), (('660.0', '662.0', '661.0'), '660.0'),
        (('661.0', '662.0', '660.0'), '660.0'), (('665',) * 6, '665'), (('480',) * 5, '480')]      # cars of one unit -> the unit


def units(L):
    """a list of types -> units counted once"""
    out, i = [], 0
    while i < len(L):
        r = next((r for r in RUNS if tuple(L[i:i + len(r[0])]) == r[0]), None)
        out.append(r[1] if r else L[i]); i += len(r[0]) if r else 1
    return out


def NOTE(n):
    return ' (vagonweb: until the new units 666 and 667 come)' if 'Pes' in n else ' (vagonweb: shorter for now, because R9 needs the coaches)' if 'zkrácené' in n else ''


def fits(g, plan):
    secs = sorted({c['sec'] for c in plan if c.get('sec', -1) >= 0}); eng_all = {norm(t) for c in plan for t in c['t'] if norm(t) in ENG}
    ge = [norm(x) for x in g if norm(x) in ENG]; gc = [norm(x) for x in g if norm(x) not in ENG]
    if ge and not set(ge) & eng_all or not ge and eng_all:
        return False
    parts = [plan] + ([[c for c in plan if c.get('sec', -1) in (s, -1)] for s in secs] if len(secs) > 1 else [])
    if len(secs) > 2:
        parts += [[c for c in plan if c.get('sec', -1) in (a, b, -1)] for a, b in zip(secs, secs[1:])]
    for part in parts:
        cs = [([norm(t) for t in c['t']], c.get('opt')) for c in part if norm(c['t'][0]) not in ENG]
        for G in (gc, gc[::-1]):
            reach = {0}
            for al, opt in cs:
                reach = {i + 1 for i in reach if i < len(G) and G[i] in al} | (reach if opt else set())
            if len(G) in reach:
                return True
    return False


def words(L):
    out = []
    for x in L:
        if out and out[-1][0] == x:
            out[-1][1] += 1
        else:
            out.append([x, 1])
    return ', '.join(f'{n}× {x}' if n > 1 else x for x, n in out)


def plan_words(plan):
    return words(units(['/'.join(dict.fromkeys(norm(t) if t != 'Bdtn757' else t for t in c['t'] if t not in ('cd', 'cs', 'sd'))) for c in plan]))


def differ(g, plan):
    """(engine from, engine to), out, in, order: the game's train against one plan without its cars of single days"""
    a = units([norm(x) for x in g]); n = units([norm(c['t'][0]) for c in plan]); al = [[norm(t) for t in c['t']] for c in plan]
    ga, pa = [x for x in a if x not in ENG], [x for x in n if x not in ENG]; ea, ep = [x for x in a if x in ENG], [x for x in n if x in ENG]
    eng = (ea[0], ep[0]) if ea and ep and not set(ea) & {t for x in al for t in x} else None
    ca, cp = collections.Counter(ga), collections.Counter(pa)
    for x in al:      # a car with several possible types that the train has already is no difference
        if len(x) > 1 and x[0] not in ENG and ca[x[0]] < cp[x[0]]:
            hit = next((t for t in x[1:] if ca[t] > cp[t]), None)
            if hit:
                cp[x[0]] -= 1; cp[hit] += 1
    return eng, ca - cp, cp - ca, ga not in (pa, pa[::-1])


def change(g, k):
    """what to change, against the plan that needs the fewest changes"""
    cand = [[c for c in p if not c.get('opt')] for p in P[k]['plans']]; cand = [cand[PICK[k]]] if k in PICK else cand
    cost = lambda p: (lambda d: sum(d[1].values()) + sum(d[2].values()) + bool(d[0]) + bool(d[3] and not d[1] and not d[2]))(differ(g, p))
    plan = min(cand, key=cost); eng, o, i, order = differ(g, plan); a = units([norm(x) for x in g]); n = units([norm(c['t'][0]) for c in plan])
    if len(n) <= 2 or len(a) <= 2:
        return f'{"Talgo set" if "TG6" in a else words(a)} → {plan_words(plan)}'.replace('HStart_', '')
    W = lambda c: ', '.join(f'{v}× {x}' if v > 1 else x for x, v in c.items()); bits = []
    if eng: bits.append(f'engine {eng[0]} → {eng[1]}')
    if o: bits.append('out ' + W(o))
    if i: bits.append('in ' + W(i))
    if order and not o and not i: bits.append('other order of the cars')
    return '; '.join(bits).replace('HStart_', '') + f'. New: {plan_words(plan)}'


PICK = {'EC 101': 1, 'EC 103': 1, 'EC 205': 1, 'EC 131': 1, 'EC 115': 1}      # the plan of the Czech section
C = {c['id']: c for c in E['convoys']}; L = {}; st = collections.Counter(); lack = collections.defaultdict(list); held = []
for l in E['lines']:
    if l['type'] != 'rail' or l['name'].startswith(('<SK>', '[')):
        continue
    for cid in l['convoy_ids']:
        c = C[cid]; m = re.match(r'^\W*([A-Za-z]+)\s?(\d+)', c['name'])
        if not m:
            st['without a number'] += 1; continue
        k = f'{CAT.get(m[1], m[1])} {m[2]}'; g = game([v['name'] for v in c['vehicles']]); add = lambda text: L.setdefault(str(l['id']), {'name': l['name'], 'items': []})['items'].append(text)
        show = k if m[1] != 'railjet' else f'railjet {m[2]}'
        show += (re.match(r'/\d+', c['name'][m.end():]) or [''])[0] if sum(C[x]['name'].startswith(m[0]) for x in l['convoy_ids']) > 1 else ''      # Os 9105 and Os 9105/2: two trains of one number
        if (str(l['id']), k) in SAYS:
            st['own words'] += 1; add(f"{show}: {SAYS[str(l['id']), k]}"); continue
        if k in HOLD:
            st['held back'] += 1; held.append(k); continue
        if k in GONE:
            st['gone'] += 1; add(f'{show}: this train is no longer in the timetable, and no other runs at its time.'); continue
        new, how = (TYPO[k], 'typo') if k in TYPO else NOW.get(k, (None, None))
        q = new or next((x for x in (k, 'R ' + m[2], 'Sp ' + m[2], 'Os ' + m[2]) if x in P and (x == k or k not in P)), k)
        head = f'{show} has the wrong number, the train is {new}' if how == 'typo' else f'{show} is {new} now ({how})' if new else show
        if q not in P:
            st['renumbered, no page' if new else 'no page for 2027'] += 1
            if new: add(f'{head}. There is no 2027 formation of it yet, the cars stay.')
            continue
        if any(fits(g, p) for p in P[q]['plans']) or any(l['name'].startswith(x) for x in PAIR) and g == ['640.2']:
            st['renumbered, same formation' if new else 'same'] += 1
            if new: add(f'{head}. The cars stay.')
            continue
        t = change(g, q); st['renumbered and changed' if new else 'changed'] += 1; add(f'{head}: {t}' + (NOTE(P[q].get('note', ''))))
        no = [x for x in MISSING if x in re.split('New:|→', t)[-1]]; L[str(l['id'])]['items'][-1] += f'. Not in the pakset yet: {", ".join(no)}' if no else ''
        for x in no: lack[x].append(q)
y, mo, d = DAY.split('-')
json.dump({'_when': f'{int(d)} ' + 'January February March April May June July August September October November December'.split()[int(mo) - 1] + f' {y}', 'cards': CARD, 'lines': L}, open(os.path.join(H, 'data', 'razeni', 'changes.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    print(dict(st), '| lines with changes', len(L)); print('held back:', ', '.join(held)); print('objects to order:', {k: sorted(set(v)) for k, v in lack.items()})
    for i, x in L.items():
        print(i, x['name'][:60]); [print('     ', t) for t in x['items']]
