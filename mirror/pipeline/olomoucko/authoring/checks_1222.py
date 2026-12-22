# Run by set_lines.py: the To check list. One entry per line whose typed departures are more than 15 minutes from the real ones: how it is typed, the real trips with no slot, the slots with no
# real bus, and the other way with its buses. Worked out from the typed values (scripts/compare.py); OTHER holds the lines where the other way is a real choice.
sys.path.insert(0, os.path.join(ROOT, 'scripts')); import compare as CMP
FAR = 15
def place(s, other):
    a, *b = s.split(', '); return f"{a} ({', '.join(b)})" if b and a == other.split(', ')[0] else a      # both ends in one town: the stop in brackets
def few(xs, what):
    """'Olomouc 12:42, 13:10 and Litovel 14:05' - at most six, grouped by stop"""
    g = {}
    for k, m in xs[:6]: g.setdefault(k, []).append(hm(m))
    w = [k + ' ' + ', '.join(m + (' (two)' if v.count(m) > 1 else '') for m in dict.fromkeys(v)) for k, v in g.items()]; s = ' and '.join([', '.join(w[:-1]), w[-1]] if len(w) > 1 else w)
    return s if len(xs) <= 6 else f'{len(xs)} of the {what}, among them {s}'
def every(L):
    P = {}
    for x in LINES.values():
        for y in x['sim']:
            if any(L in g.get('lines', [CURL[id(x)]]) for g in y['legs']): P.setdefault(y['every'], []).append(y['name'])
    w = [f'every {p}' + (f' ({", ".join(n)})' if len(P) > 1 else '') for p, n in P.items()]
    return 'Typed ' + (' and '.join([', '.join(w[:-1]), w[-1]]) if len(w) > 1 else w[0]) + '.'
CURL = {id(x): L for L, x in LINES.items()}
OTHER = {
 '302': 'every 60 on the main road, 2 buses instead of 3: 8 buses each way on it, where 11 really run out and 9 back.',
 '329': 'an hour earlier, from Šternberk at 12:45 and from Benátky at 13:25, the same bus: closer to the real 12:45, 14:50 and 13:25, 15:30, but then it runs a few minutes before 313 from Lužice to Šternberk all afternoon.',
 '378': 'the 14:26 from Luběnice and the 15:00 from Těšetice to Olomouc on a line of their own, every 480, 1 bus more.',
 '346': 'without the change of number: 346 once an hour, 2 buses, and 364 to Žerotín every two hours, 1 bus; the same 3 buses, but passengers change at Olomouc, hlavní nádraží.',
 '371': 'every 120, 1 bus as now; with it 4 buses run out where the real line has 6.',
 '921': 'without 921 Chabičov, 1 bus fewer; Hlásnice and Chabičov then have two buses of this page each way instead of four.',
 '923': 'without 923 Moravský Beroun, 1 bus fewer; the 11:35, 13:50 and 16:55 from Moravský Beroun and the 14:25 from Šternberk to Olomouc are then left out.'}
def checks():
    X = CMP.compare(LINES, T); out = []
    for L, x in X.items():
        if L not in LINES: continue
        far = [a for a in x['trips'] if a['d'] is None or abs(a['d']) > FAR]; empty_ = [s for s in x['slots'] if s['d'] > FAR]
        if not far and not empty_ and L not in OTHER: continue
        n = sum(need(y['every'], y['legs']) for y in LINES[L]['sim']); w = every(L)
        a = sorted(((place(t['t']['S'][0], t['t']['S'][-1]), t['t']['times'][0]) for t in far), key=lambda z: (z[0], z[1])); b = sorted(((place(s['fr'], s['to']), s['m']) for s in empty_), key=lambda z: (z[0], z[1]))
        if a: w += f' Real trips more than {FAR} minutes from a slot: ' + few(a, f"{len(x['trips'])} real trips") + '.'
        if b: w += f' Slots with no real bus within {FAR} minutes: ' + few(b, f"{len(x['slots'])} slots") + '.'
        if L not in OTHER and all(y['every'] == 480 for y in LINES[L]['sim']): continue      # on the real minutes: the card says the rest
        o = OTHER.get(L) or (f"the real minutes, every 480, with up to {max(sum(1 for t in x['trips'] if t['t']['sp'] % 2 == k) for k in (0, 1))} times each way: " + (f"at least {x['buses']} buses instead of {n}." if x['buses'] > n else f"about the same {n} bus{'es' if n > 1 else ''}."))
        out.append([{'721308': '308 Zlín'}.get(L, L), w, o])
    return out
