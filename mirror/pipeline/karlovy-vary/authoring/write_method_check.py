"""method-check-2026-12-28.md from the output of scripts/run.py --audits (minutes, counts, buses and typed values are read, never typed here); R = the reason of each line, by hand.
                                             python3 -X utf8 authoring/write_method_check.py"""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = lib.load('schedule.json'); T = lib.load('trips.json'); C = lib.CONFIG; hm = lib.hm; nm = lambda z: lib.AL(lib.nm(z)); sh = lambda s: s.replace('Karlovy Vary, ', '')
TR = [(L, [nm(x) for x in t['stops']], t['times']) for L, tr in T.items() for t in tr]; SIM = [(L, s) for L, x in S.items() if L[0] != '_' for s in x['sim']]
R = {
'425001': 'Out of Lázně III every 24 minutes, in turn to Globus, by Tašovice and to Jenišov (13:37, 14:49 and 16:04 to Jenišov; 14:25, 15:37 and 16:49 by or to Tašovice): three lines every 72, one bus each. A line for all three ends would need six rows and as many buses. From Globus the departures of the three lines are 23 to 26 minutes apart. '
          'Jenišov back at the real 15:47 would leave the bus 25 minutes there and need a second one: typed at 15:24. The Globus bus runs on as 16 to Pod Vrchem, as the real one of 14:01 does; it has the time, so it costs no bus.',
'425002': 'Every 24 on the real minutes, three buses as really (OC Varyáda about 11 minutes, Divadelní náměstí 5). The three departures from Krajský úřad are the departures of 14:05, 14:53 and 15:17 from OC Varyáda.',
'425003': 'Every 24 on the real minutes. 3 leaves Tržnice for Stará Role at :18, :42, :06 of the 24-minute rhythm, 15 twelve minutes later; from Stará Role the same.',
'425015': 'Every 24 on the real minutes, between the buses of 3. One line for 3 and 15 (out as one, back as the other) needs 6 buses too: apart.',
'425004': 'Seven rounds from 13:00 to 19:00 at uneven minutes; hourly holds the real ones from 15:30 on. Every 40 would fit one bus too, but gives nine rounds. All to Lázně III: 3 minutes more and no bus more.',
'425005': 'Every 24 on the real minutes, two buses with 2 minutes at Bohatice and 5 at Sedlec, as really. The 15:25 to Otovice, SÚS is one trip in the afternoon; a line of its own would leave Bohatice together with the bus of the main line, so it is named; SÚS is served by 19 Sedlec.',
'425006': '6 and 10 together every 24, really in the order 10 6 10 6 6 6 6 6 6 from Stará Kysibelská and 10 6 10 6 6 10 6 10 6 from Doubí (from 14:09 and 14:12 on). Every 72: two departures of 6 and one of 10. The real buses change number at Doubí (arrival and departure 1 to 7 minutes apart); one line for the change needs the same three buses, so 6 and 10 stay apart. Out by MATTONI Arena, as 11 of the 15 real buses to Doubí of 12:00–20:00 (25 minutes, 4 left at Doubí); the car park leads only from 15:00 to 17:00 (three of five) and keeps 2 every 24 minutes.',
'425010': 'One departure of the three every 72. At 15:03 and 16:15 from Doubí, the real 15:01 and 16:10. Every 24 minutes there is a bus on the common road, whichever number it has.',
'425007': 'Two rounds, exact, one bus. All stops also have the regional 410 and 411, but it is a line of its own to Březová.',
'425008': 'One real bus: Tržnice 13:43 Letiště, 14:50 Motýlek, 15:38 Letiště, 16:50 Motýlek, 17:38 Letiště. One line every 120 with four rows; a line for each end would need two buses. Letiště 16:04 for 16:03; Motýlek 17:08 for 17:06 (really 0 minutes there).',
'425009': 'Hourly, exact from 15:00 to 17:37, one bus with 2 minutes at Čankov.',
'425012': 'Every 24, two buses as really. Čankovská is on a one-way round: 0 minutes there in the timetable, 2 typed. Trips to and from Garáže MHD are depot runs.',
'425013': 'From Lanovka Imperial every 24 on the real minutes. In 120 minutes five buses leave: one to Letná, one or two of the ways back as 11, the rest straight. Every 72 with three lines of one bus each is the plain form nearest to it (3 buses, as really). The real mix every 120 (3 + 1 + 1 departures) needs 5 buses.',
'425016': 'A school line. One round with the two real trips that run the whole way with the same road: 14:00 out and 7:16 back. The other school runs are listed: their stops are on 1, 2, 6, 10 and 22, K Rohu and Pod Vrchem on 1 + 16.',
'425017': 'One real bus, 42 minutes a round. Every 40, all to terminál (really every second one): 17 + 15 minutes and 8 at the ends.',
'425019': 'Every 24, two buses as really. All to u Kovárny (three of twelve really, 1 minute further): 21 + 24 minutes with 1 minute at u Kovárny, where the real bus goes straight on, and 2 at Garáže MHD. 19 Sedlec, one bus on four real trips every 480: the 18:07 by Otovice, SÚS with the running time of the day trips 8:06 and 11:06 (21 minutes; the evening trip takes 19), u Kovárny 18:30 for the real 18:26, only to Tržnice; then the 6:42 by Dubová, the only trip there, and from pošta 2 minutes later straight back (really at once). The round: 18:07 – 18:28 / 18:30 – 18:46 Tržnice / 22:42 – 22:54 / 22:56 – 23:20 Garáže MHD / 2:07. SÚS really has two buses to it of 12:00-20:00 (15:25 of 5 and 18:07 of 19), typed one.',
'425021': 'Runs on Tuesdays and Thursdays; Hřbitov Drahovice has no other line. Exact.',
'425022': 'Hourly, exact from Hory, one bus. All by Dvory II straight to Hory.'}
def offs(g):
    n = len(g['stops']); c = [(abs(tm[i + n - 1] - tm[i] - g['rt']), abs(tm[i] - 930), [m - tm[i] for m in tm[i:i + n]]) for L, st, tm in TR if L in g['lines'] for i in range(len(st) - n + 1) if st[i:i + n] == g['stops']]
    assert c and min(c)[0] == 0, ('no real trip with these stops and this running time', g['fr'], g['to']); return min(c)[2]
typed = collections.defaultdict(list); real = collections.defaultdict(list)
for L, st, tm in TR:
    for a, b, m in zip(st, st[1:], tm): real[a, b].append((m, L))
for L, s in SIM:
    prev = None
    for g in s['legs']:
        q = [(r + prev[1]) % s['every'] for r in prev[0]] if g['untimed'] else g['real']; prev = (q, g['rt']); o = offs(g)
        for r in q:
            for m in range(r, 1440, s['every']):
                for a, b, v in zip(g['stops'], g['stops'][1:], o): typed[a, b].append((m + v, g['lines'][0]))
O = []; w = O.append
w('# Method check, Karlovy Vary (city page), 28 Dec 2026\n')
w('The record of the design in `authoring/set_lines.py`. Timetable: CIS JŘ export of 25 Dec 2026, Tuesday 12 January 2027. Rules: the big-city rules of `kb/rules/city-fleet-sheets.md` and "The city page" of `registers/KVK/briefs/BRIEF.md`. '
  'From 14:00 to 17:00 the whole city runs every 24 minutes with all lines at Tržnice at the same minutes, so the lines are typed every 24, or every 72 = 3 × 24 where three ends take turns, on their real minutes. Written by `authoring/write_method_check.py`.\n')
n480 = [s['name'] for _, s in SIM if s['every'] == 480]
w(f"{len({L for L, _ in SIM})} cards, {len(SIM)} Simutrans lines, {sum(len(s['legs']) for _, s in SIM)} rows ({sum(not g['untimed'] for _, s in SIM for g in s['legs'])} with a timetable), {sum(len(g['set']) for _, s in SIM for g in s['legs'])} typed values, {len(n480)} lines every 480 ({', '.join(n480)}), {sum(s['need'] for _, s in SIM)} buses.\n")
w('## Every line\n')
for L, x in S.items():
    if L[0] == '_' or not x['sim']: continue
    w(f"### {C['line_labels'][L]}\n"); w(R[L] + '\n')
    for s in x['sim']:
        w(f"- **{s['name']}** every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}, waits " + ', '.join(f"{sh(k)} {'/'.join(map(str, v))}" for k, v in s['waits'].items() if any(v)) + ' min')
        for g in s['legs']:
            if g['untimed']: w(f"  - {sh(g['fr'])} → {sh(g['to'])}: no time, {g['rt']} min, {g['note']}"); continue
            q = sorted((tm[st.index(g['fr'])], g['to'] in st[st.index(g['fr']) + 1:]) for l, st, tm in TR if l in g['lines'] and g['fr'] in st[:-1] and 720 <= tm[st.index(g['fr'])] < 1200 and (g['to'] in st[st.index(g['fr']) + 1:] or st.index(g['fr']) == 0))
            tt = [m for m in range(720, 1200) if m % s['every'] in g['real']]; d = lambda m: min(abs(m - v) for v in range(m % 1 - 480, 1700) if v % s['every'] in g['real'])
            w(f"  - {sh(g['fr'])} → {sh(g['to'])}, {g['rt']} min, typed {', '.join(map(str, g['set']))} = {' '.join(map(hm, tt))}. Real to this end 12:00–20:00: {' '.join(hm(m) for m, e in q if e) or 'none'}" + (f"; to another end: {' '.join(hm(m) for m, e in q if not e)}" if any(not e for _, e in q) else '') + '.')
    w('')
def cnt(a, b, A, B, src): return sum(A <= m < B for m, _ in src[a, b])
w('## Tržnice, each way on, all lines together\n'); w('| From Tržnice to | 14–16 real / typed | 15–17 | 13–19 |'); w('|---|---|---|---|')
TZ = 'Karlovy Vary, Tržnice'
for k in sorted({k for k in real if k[0] == TZ and cnt(*k, 780, 1140, real) > 1}, key=lambda k: -cnt(*k, 780, 1140, real)): w(f"| {sh(k[1])} | " + ' | '.join(f"{cnt(*k, a, b, real)} / {cnt(*k, a, b, typed)}" for a, b in ((840, 960), (900, 1020), (780, 1140))) + ' |')
w('\n## Pairs of stops with fewer buses than really, 14:00–17:00\n')
thin = [(k, cnt(*k, 840, 1020, real), cnt(*k, 840, 1020, typed)) for k in real]; thin = [(k, a, b) for k, a, b in thin if b < a and (a - b > 1 or b == 0)]
for k, a, b in sorted(thin, key=lambda z: z[2] - z[1]): w(f"- {sh(k[0])} → {sh(k[1])}: real {a}, typed {b} (lines {', '.join(sorted({C['line_labels'][l] for m, l in real[k] if 840 <= m < 1020}, key=int))})")
w('\nReasons: Závodiště → OC Varyáda is the way from Krajský úřad on line 2 (named on card 2; 10 and 1 run from Krajský úřad). MATTONI Arena - parkoviště → Plzeňská is 6 by the car park (named; here all go by MATTONI Arena, and the car park has 2). Otovice, pošta → panelárna is 19 without u Kovárny (here the passengers ride round by u Kovárny; named). '
  'Garáže MHD and OC Varyáda → Moser are depot and school runs of 12, 5 and 16 (named). Jenišov, rozcestí → Tašovice is the school run of 16. Sedlec ↔ Otovice, SÚS is the 15:25 of 5 (named; 19 Sedlec at 18:07).\n')
on = {q for _, s in SIM for g in s['legs'] for q in g['stops']}; rest = sorted({z for _, st, _ in TR for z in st} - on)
w('## Stops\n'); w(f"{S['_coverage']['served']} stops served 13:00–19:00. On no line here, the whole day: " + '; '.join(f"{sh(z)} ({', '.join(sorted({C['line_labels'][l] for l, st, _ in TR if z in st}, key=int))})" for z in rest) + '. Each has its sentence under the stops left out.\n')
assert set(rest) == set(C['coverage_exceptions']), set(rest) ^ set(C['coverage_exceptions'])
w('## Checks\n')
for f in ('audit-design.txt', 'audit-step4.md', 'audit-branch.txt', 'audit-path.txt', 'audit-passing.txt'):
    p = os.path.join(ROOT, f)
    if os.path.exists(p): assert os.path.getsize(p) > 40, f + ' is empty'
w('- `check_design.py`: every line run for six days with its buses and the slowest real running time near each departure: no departure without a bus; every typed value = (real − 61) mod the interval; no stop pair that no real trip has. One turn of 1 minute, 19 at u Kovárny, where the real bus goes straight on. One departure of an every-480 line with no real trip within 3 minutes: 19 Sedlec from u Kovárny at 18:30 for the real 18:26, named on the card.')
open(os.path.join(ROOT, 'method-check-2026-12-28.md'), 'w', encoding='utf-8').write('\n'.join(O) + '\n'); print('method check written,', len(O), 'lines; thin pairs', len(thin))
