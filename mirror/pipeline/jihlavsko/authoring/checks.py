# Run by texts.py: the To check list. One entry per line whose typed departures are more than FAR minutes from the real ones: how it is typed, the real trips with no departure near them, the departures
# with no real bus, and the other way with its buses. Worked out from the typed values (scripts/compare.py). OTHER holds the lines where the other way is a real choice.
FAR = 14
ELSEWHERE = {('195', 13), ('195', 20)}                                        # typed on another page
def place(s, other):
    a, *b = s.split(', '); return f"{a} ({', '.join(b)})" if b and a == other.split(', ')[0] else a      # both ends in one town: the stop in brackets
def few(xs, what):
    """'Olomouc 12:42, 13:10 and Litovel 14:05', grouped by stop; at most eight"""
    g = {}
    for k, m in xs[:8]: g.setdefault(k, []).append(hm(m))
    w = [k + ' ' + ', '.join(dict.fromkeys(v)) for k, v in g.items()]; s = ' and '.join([', '.join(w[:-1]), w[-1]] if len(w) > 1 else w)
    return s if len(xs) <= 8 else f'{len(xs)} of the {what}, among them {s}'
def every(L):
    P = {}
    for l, x in LINES.items():
        for y in x['sim']:
            if any(L in g.get('lines', [l]) for g in y['legs']): P.setdefault(y['every'], []).append(y['name'])
    w = [f'every {p}' + (f' ({", ".join(n)})' if len(P) > 1 else '') for p, n in P.items()]
    return 'Typed ' + (' and '.join([', '.join(w[:-1]), w[-1]]) if len(w) > 1 else w[0]) + '.'
OTHER = {
 '100': 'the extra buses to and from Měřín every hour, 100 Měřín with 4 buses instead of 2: then 16 buses run each way between Velká Bíteš and Brno, 14 and 11 in reality.',
 '181': 'a line 181 Polná with the 14:11 and the 14:31 from Jihlava, 2 buses more.',
 '186': 'a line 186 Janovice with the 13:22 and the 13:37 back, 1 bus more.',
 '202': 'a line 202 Nadějov with the 13:40 and the 14:20 back by the short road, 1 bus more.',
 '261': 'every hour on the real minutes with the same 2 buses, 8 buses each way for 6 and 5. After 30 April 2027 the regular timetable has a bus at Šimanov, rozcestí Trojan and needs 5 minutes less between Hlávkov and Šimanov.',
 '331': 'a line 331 Spělov with the 14:40 from Jihlava to Lovětín and the 15:55 back, 1 bus more.',
 '333': 'two lines every two hours on the real minutes, one for each road, 2 buses instead of 1 and 8 buses each way for 5 and 4.',
 '336': 'the real minutes, every 480 with four departures a row, the same 1 bus.',
 '337': 'the 15:05 from Třešť to Radonín on a line of its own, every 480, 1 bus more.',
 '338': 'every hour on the real minutes with the same bus, 8 buses each way for 5 and 4.',
 '402': 'every hour on the real minutes from Jihlava with the same 2 buses, 8 buses each way for 4 and 3 between Jihlava and Stonařov.',
 '410': 'every hour on the real minutes, 3 buses instead of 2, 8 buses each way for 5.',
 '412': 'two lines every two hours, 2 buses instead of 1, 8 buses each way for 5 and 4.',
 '413': 'the real minutes, every 480 with up to five departures a row, 2 buses instead of 1.',
 '420': 'a line 420 Znojemská with the 14:08 and the 14:38 from Jihlava, 2 buses more.',
 '470': 'a line 470 Měřín with the 16:43 and the 17:43 from Jihlava and the 17:54 and the 18:54 back, 2 buses more.',
 '472': 'the real trips only, every 480, with a line 471 of its own beside them, 1 bus more in all.'}
NOT = {'330', '409'}                                                  # the card says it all: single short trips within half an hour, one trip before noon
def checks():
    X = CMP.compare(LINES, T); out = []
    for L, x in X.items():
        if L not in LINES or not LINES[L]['sim'] or L in NOT: continue
        far = [a for a in x['trips'] if (a['d'] is None or abs(a['d']) > FAR) and (L, a['t']['sp']) not in ELSEWHERE]; none = [s for s in x['slots'] if s['d'] > FAR]
        if L in ('195',): none = []
        if not far and L not in OTHER: continue             # every real trip has a departure; the card shows the departures with no real bus
        n = sum(need(y['every'], y['legs']) for y in LINES[L]['sim']); w = every(L) + (' The card has the timetable of the bridge closure at Hlávkov, valid until 30 April 2027.' if L == '261' else '')
        a = sorted(((place(t['t']['S'][0], t['t']['S'][-1]), t['t']['times'][1 if t['t']['S'][0] == 'Telč, Hradecká škola' else 0]) for t in far), key=lambda z: (z[0], z[1])); b = sorted(((place(s['fr'], s['to']), s['m']) for s in none), key=lambda z: (z[0], z[1]))
        if a: w += f' Real trips more than {FAR} minutes from a departure: ' + few(a, f"{len(x['trips'])} real trips") + '.'
        if b: w += f' Departures with no real bus within {FAR} minutes: ' + few(b, f"{len(x['slots'])} departures") + '.'
        if L not in OTHER and all(y['every'] == 480 for y in LINES[L]['sim']): continue      # on the real minutes: the card says the rest
        o = OTHER.get(L) or (f"the real minutes, every 480, with up to {max(sum(1 for t in x['trips'] if t['t']['sp'] % 2 == k) for k in (0, 1))} trips each way: " + (f"at least {x['buses']} buses instead of {n}." if x['buses'] > n else f"about the same {n} bus{'es' if n > 1 else ''}."))
        out.append([L, w, o])
    return out
