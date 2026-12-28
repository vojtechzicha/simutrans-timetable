# Run by set_lines.py: the To check list. One entry per line whose typed departures are more than 15 minutes from the real ones: how it is typed, the real trips with no departure near them, the
# departures with no real bus, and the other way with its buses. Worked out from the typed values (scripts/compare.py); OTHER holds the other way where it is a real choice.
sys.path.insert(0, os.path.join(ROOT, 'scripts')); import compare as CMP
FAR = 15; LAB = c['line_labels']
def place(s, other):
    a, *b = s.split(', '); a = a.replace(' (okres Třebíč)', '').replace(' [TR]', ''); return f"{a} ({', '.join(b)})" if b and a == other.split(', ')[0] else a      # both ends in one town: the stop in brackets
def few(xs, what):
    """'Olomouc 12:42, 13:10 and Litovel 14:05' - at most eight, grouped by stop"""
    g = {}
    for k, m in xs[:8]: g.setdefault(k, []).append(hm(m))
    w = [k + ' ' + ', '.join(v) for k, v in g.items()]; s = ' and '.join([', '.join(w[:-1]), w[-1]] if len(w) > 1 else w)
    return s if len(xs) <= 8 else f'{len(xs)} of the {what}'
def every(L):
    P = {}
    for x in LINES.values():
        for y in x['sim']:
            if any(L in g.get('lines', [CURL[id(x)]]) for g in y['legs']): P.setdefault(y['every'], []).append(y['name'])
    w = [f'every {p}' + (f' ({", ".join(n)})' if len(P) > 1 else '') for p, n in P.items()]
    return 'Typed ' + (' and '.join([', '.join(w[:-1]), w[-1]]) if len(w) > 1 else w[0]) + '.'
CURL = {id(x): L for L, x in LINES.items()}
def checks():
    X = CMP.compare(LINES, T); out = []
    for L, x in X.items():
        if L not in LINES or L in SKIP or not LINES[L]['sim'] and L != '383': continue
        far = [a for a in x['trips'] if a['d'] is None or abs(a['d']) > FAR]; empty_ = [s for s in x['slots'] if s['d'] > FAR]
        if not far and not empty_ and L not in OTHER: continue
        n = sum(need(y['every'], y['legs']) for y in LINES[L]['sim']); w = every(L)
        a = sorted(((place(t['t']['S'][0], t['t']['S'][-1]), t['t']['times'][0]) for t in far), key=lambda z: (z[0], z[1])); b = sorted(((place(s['fr'], s['to']), s['m']) for s in empty_), key=lambda z: (z[0], z[1]))
        if a: w += f' Real trips more than {FAR} minutes from a departure here: ' + few(a, f"{len(x['trips'])} real trips") + '.'
        if b: w += f' Departures here with no real bus within {FAR} minutes: ' + few(b, f"{len(x['slots'])} departures") + '.'
        if L not in OTHER and all(y['every'] == 480 for y in LINES[L]['sim']): continue      # on the real minutes: the card says the rest
        o = OTHER.get(L) or (f"the real minutes, every 480, with up to {max(sum(1 for t in x['trips'] if t['t']['sp'] % 2 == k) for k in (0, 1))} times each way: " + (f"at least {x['buses']} buses instead of {n}." if x['buses'] > n else f"about the same {n} bus{'es' if n > 1 else ''}."))
        out.append([LAB.get(L, L), w, o])
    return out
OTHER = {
 '795001': "every 30, as the real buses run from 13:42 to 15:48, the same 2 buses, but 16 trips each way for the 11 real ones.",
 '795004': "every 15, as the real buses run until about 16:15, 5 buses instead of 4.",
 '795005': "every 30 on each road, 6 buses instead of 4.",
 '795010': "once an hour on each road, 4 buses instead of 3.",
 '795011': "every 80, six rounds as in reality, the same bus; then Týn has six buses for eight real ones.",
 '795012': "the real minutes, every 480 with four times each way, 1 bus as here.",
 '795014': "from Za Rybníkem every 30 beside the line by Poušov, as the real buses run until about 16:00, 3 buses instead of 2.",
 '370': "Lhotice and Mladoňovice only by every second bus, as in reality: two lines every 120 instead of one every 60, 1 bus more.",
 '372': "the real minutes, every 480: 372 to Hrotovice (14:43 and 17:43, back 12:38 and 15:48) and 372 Hostim (13:43 and 15:43, back 14:00), 2 buses instead of 1.",
 '373': "the real minutes, every 480 on two lines (Jemnice three times each way, Dešov twice), 3 buses instead of 2.",
 '384': "every 80 without the round of 383, 2 buses, and 383 on a line of its own, 1 bus: 3 buses as here, but up to 37 minutes from the real trips.",
 '105': "every bus of the main line from and to Jitona, as two real trips run: two lines, 3 buses instead of 2.",
 '456': "the real minutes only, every 480 with three times each way, the same bus.",
 '423': "every 90, the same 3 buses with 423 Hroznatín; then the 13:40 is on its minute, but six trips run each way for four real ones out and two back.",
 '450': "every 80, six trips each way, the same 2 buses, but up to 40 minutes from the real trips.",
 '452': "every 90, five trips each way as in reality, the same 2 buses; then the 14:35 and the 16:35 from Třebíč are 30 minutes from a trip.",
 '454': "every 90, five or six trips each way, the same bus, but up to 32 minutes from the real trips.",
 '455': "once an hour on the real minutes of most trips (:35 from Třebíč), the same 4 buses; then three buses leave Třebíč for Hartvíkovice between 14:25 and 14:38, and ten run in the afternoon for seven real ones.",
 '457': "the real minutes, every 480, at least 3 buses instead of 2.",
 '832': "the real minutes, every 480 on two lines: 13:27 and 14:47, back 13:58 and 15:18 by Blanné; 15:47 and 17:47, back 16:46 by Blížkovice; 2 buses instead of 1."}
SKIP = {'453', '383', '421'}                # on the real minutes but for a way back: the card says it
CHECKS = checks() + [
 ['Coaches', "790200, 790200 Jihlava and 172101 are typed on their real minutes. Each makes one round a day with one coach in reality; here the next round starts before the coach is back, so each line has 2.",
  "1 coach on each line, if they leave Třebíč at 5:04 (790200) and 6:18 (172101) and Jihlava at 4:48, 24 to 42 minutes before the real ones."],
 ['Road works', "From March 2027 the road Třebíč – Vladislav is closed; 450, 452, 453, 455 and 456 will run differently. The cards show January. The road Třebíč – Třebenice is to be widened from spring 2027; that can touch 480, 481 and 483.", "a new look in March, when the timetables for the closure are out."]]
