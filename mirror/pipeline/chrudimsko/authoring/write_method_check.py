"""Writes method-check-2026-12-22.md: per public line the real trips 12:00-20:00, what is typed, what has no slot of its own and why, the buses of 12 Dec and now, every hand
decision, and the checks with a reason for each flag. Counts come from the design, facts.py and the audit files; the reasons are written here. Rerun after scripts/run.py --audits."""
import collections, re
from facts import *
CF = json.load(open(P_, encoding='utf-8')); LAB = CF['line_labels']; SC = {l: x['name'] for x in json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))['lines'] for l in x['lic']}
S0 = json.load(open(os.path.join(PIPE, '_snapshots', 'pak-2026-12-22', 'chrudimsko', 'data', 'derived', 'schedule.json'), encoding='utf-8')); S1 = lib.load('schedule.json')
A = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
sims = lambda S: [(L, s) for L, x in S.items() if L[0] != '_' for s in x['sim']]
short = lambda z: z.replace('autobusová stanice', 'bus st.').replace('autobusové nádraží', 'bus st.').replace('železniční stanice', 'rail. st.').replace('Chrudim, Dopravní terminál', 'terminál')
def stretch(L):
    """the busiest pair of neighbouring stops of the line served both ways: real and typed departures 12:00-20:00 each way, over all rows that run the line"""
    pr = collections.Counter(); rw = rows_of(L)
    for t in T[L]:
        for a, b, m in zip(t['S'], t['S'][1:], t['times']):
            if a != b and IN(m): pr[a, b] += 1
    re_ = lambda a, b: sum(1 for t in T[L] if a in t['S'] and b in t['S'][t['S'].index(a) + 1:] and IN(t['times'][t['S'].index(a)]))
    def ty(a, b):
        n = 0
        for s, g in rw:
            st = g['stops'][:-1] + [g['to']]
            if a in st and b in st[st.index(a) + 1:]:
                n += sum(1 for q in slots(s['every'], g) for m in range((q + g['_off'][st.index(a)]) % s['every'], 1440, s['every']) if IN(m))
        return n
    twice = {z for t in T[L] for z in t['S'] if t['S'].count(z) > 1}; best = None
    for a, b in pr:
        if len(T[L]) > 5 and twice & {a, b} and L != '238': continue            # a stop one trip passes twice: read elsewhere
        if a > b and (b, a) in pr or (b, a) not in pr: continue
        v = (re_(a, b), re_(b, a), ty(a, b), ty(b, a))
        if min(v[2:]) == 0: continue
        k = (min(v[:2]), sum(v[:2]))
        if best is None or k > best[0]: best = (k, a, b, *v)
    return best
WHY = {
 '625003': 'The town ring: 3 out to Markovice, 5 back round the town, 1 or 4 from the terminal to Na Větrníku. 13 trips each of 3 and 5, so every 30 (16); every 40 gives 12. The export marks 4 → 3 at Na Větrníku as a run-on (:31 / :32, five times 12:00–20:00): one Simutrans line, "3 + 5 + 4". 5 and 1 are switching: joined 4 buses; apart 3 + 5 with an empty run back (105 minutes, 4 buses) and 1 and 4 with one bus each: 6. Turn of 1 minute at Na Větrníku: the marked 16:31 / 16:32. Loop checked by hand: Na Větrníku :02 → Markovice :40, :42 → terminal :33, :48 → Na Větrníku :00.',
 '625001': 'On the card of 3.', '625004': 'On the card of 3.', '625005': 'On the card of 3. The two run-ons of 5 (5:08 on as 2, 6:40 on as 6) are single morning trips: dropped, one sentence on the card. Strojařů has one trip (12:40 from Markovice, 12:49): not typed.',
 '625002': 'Three trips out of the terminal, one back. All start at Průmyslová II here, so the 17:53 and 19:00 are typed too; the empty run terminal – Průmyslová II is the road of the morning 5:25.',
 '625006': 'Left out: its stops are on 3, 5 and 704. Topol gets four buses from the town instead of five (704 at 12:57, 15:07, 16:53, 18:52 and 6 at 14:04), back four for three.',
 '037': 'Exact, unchanged. Hlinsko 11:45 is typed because its trip runs Trhová Kamenice – Pardubice after 12:00; its repeat at 19:45 passes Nasavrky after 20:00. The 13:10 Trhová Kamenice – Chrudim: 750 leaves at 13:05.',
 '750': 'Chrudim – Trhová Kamenice needs four out, Trhová Kamenice – Hlinsko six: every 120 end to end (four each way) and three shuttles each way that run on as 754. Out and back by Veselý Kopec (six real trips take it). Hlinsko :42 is the real 14:42 at nádraží. Pardubice :25 in even hours (review: at the real 12:08 it left Trhová Kamenice for Hlinsko in the minute of 754 Údavy all afternoon; mean wait there real 30, before 34, now 25 minutes).',
 '754': 'Switching at Trhová Kamenice (750 in 12:35 / 754 out 12:36; 17:35 / 17:36): joined 1 bus, apart 1 for the 750 shuttles and 1 for Vršov: 2. Four rows, every time real, with the real turns of 1 minute at Trhová Kamenice; only Vršov 17:53 has no real bus (the 17:36 turns at Horní Bradlo). The 13:50 from Hlinsko takes the road by Veselý Kopec, 7 minutes longer. The road by Údavy every 120 at the real :35 and :10: four each way because Vítanov has four real buses from Hlinsko, one of them the short 778 of 13:45.',
 '702': 'Seven each way on Miřetice – Chrudim, so every 60. Out by Lukavice, škola (the 13:21) and Smrček (the 15:21) and by Tisovec, back by Tisovec and by Dolní Babákov in turn: each of the three has its bus in every direction it really has one. Four rows, 3 buses, as two rows would need. Lukavička: the only bus of the stop Lukavice, Výsonín.',
 '705': 'Four slots because the 11:35 passes Svídnice and Práčov at 12:00: Svídnice has four buses. Out by the road of the 16:05 (nemocnice, Presy, Škrovád, Na Mýtě, 36 minutes), which 11:35, 14:45 and 16:05 take to Škrovád; Lukavice, škola has 702 four times and 702 Lukavička once for four real buses, the stop Lukavice 12 from Slatiňany for 13 (the village 20 for 18). Turns of 1 minute at Šiškovice (the real 14:10 / 14:10 is 0). Back the 14:10 as far as Trpišov and the 12:10 from there, the only one through Kunčí, rybník.',
 '730': '730 every 480 in four rows: Chrudim – Nasavrky and the round Nasavrky – Miřetice, the same number, one bus (on lines apart 2). 15:35 → 15:32 and 16:20 → 16:24 close the turn at Chrudim. 730 Miřetice: the 13:20 through Miřetice and the 14:51. The old switching line 730 + 731 is cut: apart 3 buses with every trip typed, joined at least 8 rows.',
 '731': 'Two roads out: by Hodonín and by Vedralka (no other bus). Every 240 instead of 480 with the same bus keeps two buses to Hodonín.',
 '704': 'Four out, three back, three roads: two rounds every 240 with one bus. Back in the first round the 17:38 as far as Kočí, OSEVA and the 13:45 from there (Topol).',
 '709': 'Exact on two lines, 2 buses. One line with all four trips on to Vejvanovice (1 bus) passes Tuněchody ten minutes late on the way back; the coordinator chose the exact form.', '706': 'Unchanged. The short trips Bojanov – Kovářov are on 708.',
 '707': 'Three out to Seč, one round by Mladoňovice. Every 180 by one road takes the dam or Padrťský mlýn away; two lines every 240, the round through Mladoňovice (62 minutes) in the same bus as the one by Padrťský mlýn.',
 '708': 'Switching at Bojanov, kostel (708 in 13:32 / 706 out 13:38 / 708 out 13:49 at Kovářov): joined 1 bus (102 of 120 minutes), apart 1 for 708 and 1 for the 706 trips: 2.',
 '710': 'Five each way. Every 60 (12 Dec) typed eight with 3 buses; every 90 with 2 keeps the 14:42, 17:42, 14:18 and 17:18.', '711': 'Unchanged but for Heřmanův Městec 15:17, now with a time (the bus arrives 15:15).',
 '712': 'The two halves are one trip of the same number: one row, a loop.', '713': 'Seven each way between Chrudim and Heřmanův Městec, by two roads in turn: 12:44 and 14:44 by Lány, 13:46 and 15:46 by Stolany. Two lines every 120, both to Ronov. Back by Stolany: the 16:47 to Heřmanův Městec and the 14:52 from there. The switching lines 713 + 712, + 714 + 715 and + 720 are cut.',
 '714': 'Five to seven each way; Heřmanův Městec – Třemošnice needs eleven out with 604: every 80 on both. By the works and Skoranov here (14:20, 15:15, 15:38 and 16:30 run by Skoranov, 14:16 by the works), by hájovna on 604. Between ZŠ and Třemošnice the row takes the road of the 604 at 14:54 and 14:28, the only trips by both. The 16:35 is the only one through Lány and Morašice (713 stops there). 714 Ronov: Žlebské Chvalovice has no other line of this sheet; the empty run is the road of 604 from the works.',
 '715': 'The four trips of one bus in their real order (12:55, 14:31, 15:18, 19:55), every 240 with the same bus: Seč – Starý Dvůr four each way for three.',
 '720': 'Five each way to Míčov, three on to Třemošnice. Every 120 with four rows (111 of 120 minutes): Slavkovice needs four, Vlastějov has only the 14:13. Out by the road of the 13:15, 15:15 and 16:05 (Slavkovice, Jetonice, Míčov), on to Ronov as the 18:02; Sušice is on the short round; back the 714 of 19:35 as far as Třemošnice.',
 '606': 'Eight from Pardubice at about :20, eight back at Heřmanův Městec. All to Seč: 3 buses, the same as a second line for the short trips.', '604': 'Six from Pardubice, five on: every 80. By hájovna, as 12:33, 13:02, 16:01, 18:30 and 19:25 run; the works and Skoranov have 714. Out at the afternoon pace: 36 minutes to Heřmanův Městec (12:54, 13:54, 15:54; 30 only from 17:25), 23 on to Třemošnice, 8 to Běstvina: 67, so Běstvina leaves at 16:04 for the real 16:01. 134 of 160 minutes.',
 '751': 'Unchanged: hourly, all real minutes; four rows of one value.', '755': 'Seven from Hlinsko to Kameničky, six to Svratka. Every 120 to Krouna at the real 14:20 and 16:20; every 240 the round to Dědová (14:45 / 15:15) and the road Dědová – Svratka of the 17:10, from Kameničky, pošta by Chlumětín as the 13:06, on to Svratouch, back by Filipov as the 13:00. Krejcar and the stop Kameničky (one bus, 17:41) are given up for it: Chlumětín has six buses from Hlinsko for five.',
 '758': 'Five each way at Studnice with the short round: every 90; every 120 is one short. By škola Smetanova and pošta the 12:10 takes 24 minutes and the 14:35 30: the row has 30, Krucemburk leaves at 12:42 and every 90 (the real 17:15 at 17:12).', '777': 'Five and six on Skuteč – Pokřikov, four and three from end to end: every 80 with one bus instead of two lines.', '778': 'Five each way: every 90. The Skuteč minutes are moved off 832, which shares Kladno – Hlinsko (30 to 60 minutes apart).',
 '832': 'Five out, four back: every 90. Out by Otradov (two real trips) and Rychnov; back by Čachnov, Pec and Kladno (the 12:50), the only bus from there to Hlinsko.', '831': 'Every 60 as before, 2 buses instead of 3: 51 and 50 minutes driven, the real waits at Borová, Proseč and Skuteč (10 and 9 minutes) left out, Žďárec :00 as the real 18:00 and 19:00 instead of :53. All trips of Polička keep their minute, those of Žďárec are at most 7 off; Proseč towards Polička :24 for the real :20 and :25. Miřetín: four each way, every 120 at :05 and :20, 20 to 25 minutes after the main line between Skuteč and Předhradí.',
 '238': 'Two real trips: exact (12 Dec: every 120).', '770': 'Four each way to Krouna, two to Čachnov: every 120 to the end at the real 13:07 and 13:45.', '771': 'Unchanged.', '774': 'Three out, two back. Every 480 was one short outbound; every 240 with the same bus is not.',
 '780': 'Seven and six between Chrudim and Chrast by Vlčnov: hourly at the real :08, by Chacholice in even and by Nová Ves in odd hours. Skuteč :03 is what the 63 minutes by Bítovany leave (turns of 2 minutes). Slatiňany: the three real trips; the 12:38 goes on to Chrast.',
 '781': 'Hourly in reality from 12:35 to 16:40, so hourly here, 1 bus; every 90 is nearer in number (five) but moves half of the trips by 30 minutes. The odd-hour row out takes the road of 14:38, 15:40 and 16:40 (railway station and Smrček); the 12:35 and the 13:04 roads keep Osady Ležáků and Smrček – Chrast.',
 '782': 'Five on Chrast – Rosice, four to Chroustovice, two or three to Uhersko: every 90 with one bus. Back by the road of the 7:00, the only one with both Bor and Brčekoly (the 15:36 starts at Bor).', '783': 'The loop 14:45 is typed in its two halves with Podbor in between; two rounds, one bus. 12 Dec: five rows.', '785': 'Eight from Chrast to Luže: every 60 at :35 and :01. Střemošice: the only 785 there.',
 '651': 'Four to five each way at Luže. Uhersko every 120; Dašice every 160 with the round of 652. Switching at Dašice (651 in 13:14 / 652 out 13:40, back 14:01 / 651 out 14:05): joined 1 bus (151 of 160 minutes), apart 2. From Dašice by Turov and Slepotice, křižovatka, which have only the 15:30.',
 '652': 'On the card of 651.', '703': 'Hourly in reality from 12:36 to 17:36: two lines every 120, because Blížňovice (out only) and Dolní Bezděkov (both ways) do not fit one bus of 120 minutes. Poděčely and Mentour: one trip each way that overlap (14:24 – 15:26, 14:40 – 15:50); with the first at 13:30 one bus runs both. 12 Dec: 3 buses for eight trips.'}
assert set(WHY) == set(D), set(WHY) ^ set(D)
assert all(need(a['every'], a['legs']) == b['need'] for L in D for a, b in zip(D[L]['sims'], S1[L]['sim'])), 'bus counts of design.py and 05_schedule differ'
n0, n1 = sims(S0), sims(S1); rows_ = lambda n: sum(len(s['legs']) for _, s in n); b_ = lambda n: sum(s['need'] for _, s in n); v_ = lambda n: sum(len(g.get('real') or []) for _, s in n for g in s['legs'] if not g.get('untimed')); e_ = lambda n: sum(s['every'] == 480 for _, s in n)
nd = lambda S, L: sum(s['need'] for s in S[L]['sim']) if L in S else 0
o = ['# Method check, Chrudimsko, 22 Dec 2026', '',
 'Timetable: CIS JŘ export of 9 Dec 2026 on Tue 15 Dec 2026. Real trips are those that leave between 12:00 and 20:00; all of them run on all five workdays of that week (the day-specific trips of these licences leave before 12:00, or are not in the Tuesday). '
 'Written by `authoring/write_method_check.py`; the 12 Dec design and its method check are in `_snapshots/pak-2026-12-22/chrudimsko/`.', '', '## Summary', '',
 f'- Public lines {len(D)} (47 licences), Simutrans lines {len(n0)} → {len(n1)}, rows {rows_(n0)} → {rows_(n1)}, typed values {v_(n0)} → {v_(n1)}, every-480 lines {e_(n0)} → {e_(n1)}, buses {b_(n0)} → {b_(n1)}.',
 f'- Rows a line: {", ".join(f"{k}: {v}" for k, v in sorted(collections.Counter(len(s["legs"]) for _, s in n1).items()))}. The longest line has {max(sum(len(g["stops"]) for g in s["legs"]) for _, s in n1)} stop entries.',
 '- Interval: the nearest one that gives at least the real number; hourly where the real buses run hourly for five trips or more in a row and no more buses are needed (703, 781). A long interval is halved where the same bus fits (704, 715, 731, 755 Dědová, 774: every 240; 651 + 652: every 160).',
 '- Minutes were chosen for the whole sheet at once: distance of the real trips from the slots plus the mean wait on every road two or more rows share, both ways; then set by hand to the real minutes most trips keep.',
 '- Joins: `through-links.tsv` (4 → 3 in Chrudim). Switching lines, each in three or four rows and each one bus fewer than apart: 754 + 750, 708 + 706, 651 + 652; the town ring two fewer.', '',
 '## Every line', '', 'Busiest stretch of the line served both ways: real and typed departures 12:00-20:00 each way, all Simutrans lines that run the number together.', '', '| Line | Now | Stretch | Real | Typed | Buses 12 Dec → now |', '|---|---|---|---|---|---|']
for L in D:
    b = stretch(L); now = '; '.join(f"{s['name'].replace('MHD Chrudim ', '')} e{s['every']} {s['need']}b" for s in S1[L]['sim']) or 'on another card'
    o.append(f"| {LAB.get(L, L)} | {now} | " + (f"{short(b[1])} – {short(b[2])} | {b[3]} / {b[4]} | {b[5]} / {b[6]}" if b else '– | – | –') + f" | {nd(S0, L)} → {nd(S1, L)} |")
def road(a, b):
    """trips from a place to a later one on their way, 12:00-20:00 at the first: real, typed (all lines of the sheet)"""
    r = t_ = 0
    for tr in T.values():
        for t in tr:
            i = next((k for k, z in enumerate(t['S']) if a(z)), None)
            if i is not None and any(b(z) for z in t['S'][i + 1:]) and IN(t['times'][i]): r += 1
    for x in D.values():
        for s in x['sims']:
            for g in s['legs']:
                if g.get('untimed'): continue
                i = next((k for k, z in enumerate(g['stops']) if a(z)), None)
                if i is not None and any(b(z) for z in g['stops'][i + 1:]): t_ += sum(1 for q in slots(s['every'], g) for m in range((q + g['_off'][i]) % s['every'], 1440, s['every']) if IN(m))
    return r, t_
W_ = lambda p: (lambda z: z == p or z.startswith(p + ', '))
o += ['', '## Shared roads', '', 'All lines of the sheet together, departures 12:00-20:00 at the first place, real → typed.', '', '| Road | Out | Back |', '|---|---|---|']
SHORT = []
for a, bs in (('Chrudim', ('Slatiňany', 'Kočí', 'Rabštejnská Lhota', 'Sobětuchy', 'Bylany', 'Heřmanův Městec', 'Chrast')), ('Heřmanův Městec, nádraží', ('Kostelec u Heřmanova Městce', 'Třemošnice', 'Načešice', 'Vápenný Podol', 'Míčov-Sušice', 'Pardubice')),
              ('Hlinsko', ('Holetín', 'Raná', 'Kladno', 'Krouna', 'Kameničky', 'Studnice', 'Trhová Kamenice', 'Vítanov')), ('Luže', ('Chroustovice', 'Skuteč', 'Chrast')), ('Skuteč', ('Předhradí', 'Prosetín', 'Miřetice')), ('Chrast', ('Rosice', 'Miřetice'))):
    for b in bs:
        x, y = road(W_(a), W_(b)), road(W_(b), W_(a)); o.append(f"| {a} – {b} | {x[0]} → {x[1]} | {y[0]} → {y[1]} |"); SHORT += [(a, b, x, y)] if x[1] < x[0] or y[1] < y[0] else []
print('shared roads short:', SHORT)
o += ['', '## Line by line', '']
for L in D:
    rows, tr, near, hit = look(L); o.append(f"### {LAB.get(L, L)}" + ('' if L in LAB else ' ' + re.sub(r'\s*-\s*', ' – ', SC.get('620' + L) or SC.get('650' + L) or SC.get('680' + L) or SC.get('700' + L) or '')) + '\n')
    o.append(WHY[L] + '\n'); by = {}
    for t in tr: by.setdefault((short(t['S'][0]), short(t['S'][-1])), []).append(t['dep'])
    o.append(f"- Real trips {len(tr)}: " + '; '.join(f"{a} → {b} {' '.join(map(hm, v))}" for (a, b), v in sorted(by.items(), key=lambda x: -len(x[1]))) + '.')
    for q, (s, g) in enumerate(rows): o.append(f"- **{s['name']}**, every {s['every']}: {short(g['fr'])} → {short(g['to'])}, {g['rt']} min: {' '.join(map(hm, deps(s['every'], g)))}")
    far = [t for t in tr if near[id(t)] is None or abs(near[id(t)][2]) > FAR]; beyond = [t for t in tr if near[id(t)] and abs(near[id(t)][2]) <= FAR and not near[id(t)][3]]
    f = lambda ts: '; '.join(f"{hm(t['dep'])} {short(t['S'][0])} → {short(t['S'][-1])}" for t in ts)
    if L != '625006': o.append((f'- More than {FAR} minutes from a slot, or on another number\'s line: {f(far)}.' if far else f'- All within {FAR} minutes of a slot.') + (f' Near a slot whose row ends elsewhere: {f(beyond)}.' if beyond else ''))
    o.append('')
st4 = re.search(r'Timed legs: .*', A('audit-step4.md')).group(0).split('. (-)')[0]; pt = re.search(r'total (\d+)', A('audit-path.txt')).group(1); ps = A('audit-passing.txt').split('\n')[0]
u = S1['_coverage']
o += ['## Checks', '', f"- Coverage: {u['served']} stops served 13:00-19:00, {u['here']} on a line here, {len(u['uncovered'])} without. Counted over 12:00-20:00 with every call: 15 of 596 stops have fewer calls than really. Chrudim, Strojařů (one trip of 5), Kameničky and Chlumětín, Krejcar (one afternoon trip of 755) have none; "
 'Polička, bus station and Moravany count the arrival and the departure of one bus as two; the rest is a second stop or a second road in a place with enough buses (Řestoky prodejna, Trojovice hřiště, Svobodné Hamry odbočka, odbočka Martinice, Žďárec u Seče, Jetonice, Tylovo náměstí, Pokřikov odbočka) and Lány.',
 '- `simplify_check.py`: LIMIT 0. STOPS: Kameničky and Chlumětín, Krejcar, given up for Chlumětín and paseky (755). SWITCH: the lines above.',
 '- `village_check.py` over the four sheets: Kněžice only. 712 is typed as the loop it is, so a bus that passes Kněžice out and back counts once; really its two halves are two trips.',
 '- `settle_check.py --min 1` over the four sheets: Lány to Chrudim 5 → 4 (the fifth is the 11:16 from Ronov, at Lány at 12:00) and Chotěnice, Morašice from / to Heřmanův Městec 9 → 8 (the 11:46 from Chrudim, there at 12:01); Lány, Morašice and Chotěnice to Třemošnice, Prachovice and Kostelec 1 → 0 (714 of 16:35: now 713 and a change at Heřmanův Městec); '
 'Žlebské Chvalovice from Heřmanův Městec 1 → 0 (19:00: change at Třemošnice); Uhersko from Dašice 1 → 0 (651 of 15:30: change at Chroustovice). Artefacts: Honbice and Libanice from Chrast (the second half of the loop of 783), Skuteč from Předhradí (the check reads Skuteč, Lešany, which 770 passes before Předhradí). '
 'Other pages: Perálec, Zderaz and Proseč from Pardubice and Chrudim at 12:03 (830), Luže and Bílý Kůň to Nové Hrady (923), Uhersko to Dašice (616).',
 '- `oneway_check.py`: 33 stretches. All but Lány and Chotěnice (above) are pairs of stops joined by a second road or a stop passed by some trips only: Václavská-nemocnice – Presy or autoservis – hřebčín between Kalábrie and Slatiňany (23 real, 25 typed over both; autoservis – hřebčín 8 → 7 and hřebčín – střed 5 → 4 since 705 takes the hospital road), 755 with and without Dědová, 651 with and without Jenišovice, 754 + 750 and 750 between Trhová Kamenice and Petrkov, 604 / 714 between Prachovice, ZŠ and Starý Dvůr, 777 with and without Pokřikov.',
 '- `thin_both.py`: 714 at Prachovice, ZŠ – hájovna (604 takes that road, 6 each way), 750 between Hlinsko, nádraží and pošta (its school-side starts; 754 Údavy, 702, 777, 778 and 832 run there).',
 '- `double_check.py` and `spacing_check.py` over the four sheets: no pair with a line of this sheet. By hand: 750 and 754 Údavy at Trhová Kamenice (two roads), 832 and 778, 608 with 782 and 783 at Chrast, 782 with 651 and 703 at Chroustovice: the mean wait is shorter than really in every direction. Before the review 832 and 778 were moved apart at Kladno (they had left together five times), 714 off 604 between Heřmanův Městec and Rozhovice, 831 Miřetín off 831.',
 f'- `audit-step4.md`: {st4}. EMPTY is an interval slot with no real bus within 3 minutes, or a typed trip of an every-480 line that brings the bus back (705, 730, MHD 2, 709); FEWER: rows whose other real trips run on a second line of the number (754 + 750 beside 750).',
 f'- `audit-path.txt`: {pt} slots whose real trip takes another road than the row: 754 + 750 13:10 (by Veselý Kopec), 705 13:35 and 14:45 (by Lukavice, škola) and 15:34, 713 Stolany 16:47 (by Lány), 604 14:54 (by the works and Skoranov), 780 Nová Ves 15:08 (by Chacholice), 780 Slatiňany 12:38 and 16:28, 783 14:45 (the loop), 703 Poděčely 13:30 (nearest the 13:27 by Ostrov) and the like: other rows or lines serve those stops.',
 '- `audit-branch.txt`: legs read at a midpoint; every trip that turns earlier or starts on a side road is named on its card.', f'- `audit-passing.txt`: {ps.split(": ")[-1]}. It lists real trips more than 3 minutes from a slot, which an interval has by design; the counts above decide.',
 '- Turns: at least 2 minutes; 1 where the real bus turns in 0 or 1: Na Větrníku, Trhová Kamenice (754), Šiškovice, Kovářov, Lukavička, Dřenice, Střemošice. Running times checked against the trips of 12:00–18:00: only 604 and 758 had a time from outside the afternoon pace that hid a tight turn (mended); 750 back is the 18:10 (77 minutes, 85 at the pace of 14:35 and 14:26) and still has 18 minutes at Pardubice; 606 has 64 to 66 driven, its 69 to 73 hold a wait at Heřmanův Městec. Full lines: 780 (120 of 120 minutes), 703 and 703 Blížňovice (119), 720 (111), 831 (105 of 120 for each of 2).', '',
 '## Pairs across pages (not typed)', '', '- 608 + 782 at Chrast (14:05 / 14:08, 16:11 / 16:15): 608 has 3 buses on its real minutes (Chrast in :05 and :07, out :50), 782 needs 1. The round Chrast – Uhersko (71 minutes) does not fit the 43 to 45 minutes the 608 stands at Chrast, so joined it is 4 as well, and 782 only every 120.',
 '- 627 + 604 and 605 + 604 at Heřmanův Městec: 604 has 26 of 160 minutes to spare, a round of 627 takes 136 and one of 605 over 100: joined no bus fewer.']
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('method check:', len(o), 'blocks;', len(n0), '→', len(n1), 'lines,', rows_(n0), '→', rows_(n1), 'rows,', v_(n0), '→', v_(n1), 'values,', e_(n0), '→', e_(n1), 'every 480,', b_(n0), '→', b_(n1), 'buses')
