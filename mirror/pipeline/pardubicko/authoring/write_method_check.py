"""Writes method-check-2026-12-22.md: per line the real trips 12:00-20:00 each way, what is typed, what is left off and why, the buses of 12 Dec and now, every hand decision, and every flag of the
checks with its reason (a flag with no reason stops the run). Counts come from schedule.json, facts.py and the checks themselves. Rerun after scripts/run.py --audits."""
import collections, json, os, re, subprocess, sys
from facts import *
D_ = os.path.join(ROOT, 'data', 'derived'); OLD = os.path.join(PIPE, '_snapshots', 'pak-2026-12-22', 'pardubicko', 'data', 'derived', 'schedule.json')
S1 = json.load(open(os.path.join(D_, 'schedule.json'), encoding='utf-8')); S0 = json.load(open(OLD, encoding='utf-8')); CF = json.load(open(P_, encoding='utf-8')); LAB = CF['line_labels']
A = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
def check(name, *cmd):
    """run one check from pipeline/, keep its output beside the audits"""
    r = subprocess.run([sys.executable, '-X', 'utf8', *cmd], cwd=PIPE, capture_output=True, text=True); assert r.returncode == 0 and r.stdout.strip(), (name, r.stderr[-400:])
    open(os.path.join(ROOT, f'audit-{name}.txt'), 'w', encoding='utf-8').write(r.stdout); return r.stdout.strip().split('\n')
KRAJ = ['pardubicko', 'chrudimsko', 'svitavsko', 'orlickoustecko']
settle = check('settle', 'registers/PAK/settle_check.py', '--min', '1', *KRAJ); one = check('oneway', 'registers/PAK/oneway_check.py', 'pardubicko'); thin = check('thin', 'audit/thin_both.py', 'pardubicko', '1')
village = check('village', 'audit/village_check.py', *KRAJ); double = check('double', 'audit/double_check.py', 'pardubicko'); spacing = check('spacing', 'audit/spacing_check.py', *KRAJ)
own = set()
for tr in T.values():
    for t in tr:
        for raw in t['stops']:
            p = re.sub(r'\s*\[\w+\]', '', raw).split(','); own.add(p[0] if len(p) < 3 or not p[1].strip() else p[0] + ' - ' + p[1])
short = lambda z: z.replace('autobusové nádraží', 'bus st.').replace('autobusová stanice', 'bus st.').replace('železniční stanice', 'rail. st.').replace('Pardubice, Hlavní nádraží', 'Pardubice').replace('Hradec Králové, Terminál HD', 'Hradec Králové')
def stretch(L):
    """the busiest pair of neighbouring stops of the line: real and typed departures each way (all Simutrans lines of the number)"""
    st_t = [(t['S'], t['times']) for t in T[L]]; pairs = collections.Counter()
    for st, tm in st_t:
        for a, b, m in zip(st, st[1:], tm):
            if a != b and IN(m): pairs[a, b] += 1
    legs = [(s['every'], g, sl) for s in D[L]['sims'] for g, sl in zip(s['legs'], slots(s['every'], s['legs'])) if not g.get('untimed')]
    ov = lambda a, b: sum(1 for st, tm in st_t if a in st and b in st[st.index(a) + 1:] and IN(tm[st.index(a)]))
    ty = lambda a, b: sum(1 for P, g, sl in legs if a in g['stops'] and b in g['stops'][g['stops'].index(a) + 1:] for q in sl for m in range((q + g['_off'][g['stops'].index(a)]) % P, 1440, P) if IN(m))
    best = None
    for a, b in pairs:
        ra, rb, ta, tb = ov(a, b), ov(b, a), ty(a, b), ty(b, a)
        if ta + tb == 0: continue
        k = (min(ra, rb), ra + rb, a < b)
        if best is None or k > best[0]: best = (k, a, b, ra, rb, ta, tb)
    return best
WHY = {
 '600': 'Unchanged: a plain hourly line at the real minutes. The three peak extras (14:05 out, 14:10 and 15:10 back) are off; eight are typed each way against eight and seven.',
 '601': 'Hourly as before, now on the road of the 16:40 (through Staré Hradiště, hostinec and Kunětice) and back as the 14:45, so Kunětice has its bus back. Three buses: 65 + 66 minutes. It leaves Pardubice in the same minute as 600, as the real buses do (12:35, 13:35, 14:32 / 14:35, 15:35); the two only share four stops.',
 '602': 'Four each way: every 120. Out by Staré Hradiště, hostinec, the road of the 11:45 and of four of the five real trips; Ohrazenice has city lines 13, 17 and 30. The real sequence 602 + 635 in one line had ten rows; joined every 120 it needs two buses, as many as apart.',
 '617': 'Two each way: exact. The 15:10 is taken on to Čeperka in the 17 minutes it stands at Opatovice, so that two rows are enough.',
 '700': 'Seventeen each way: every 30 gives 16, so every 20. Pardubice :10 / :30 / :50 are the real minutes of 15:10 to 16:10; Chrudim :00 / :20 / :40 closes the round with three buses. 716 and 701 on the same road are typed apart.',
 '701': 'Unchanged.', '716': 'Unchanged: exact, one round trip in the afternoon.',
 '200': 'Every 120 with two buses as before; Pardubice moved from :10 to :07, the middle of the real 12:05, 14:07, 16:10 and 18:07.',
 '610': 'The real buses leave Pardubice at :32 every hour and at :02 in odd hours, and Holice at :47 every hour and at :17 in even hours: 610 and 610 Holice are these two patterns, with their roads (Časy out / Choteč back and the reverse). 610 goes to Horní Jelení, where seven of the eleven end. 200 fills the :07 of even hours. '
        'The number changes to 611, 613 and 615 at Holice and Horní Jelení are apart: the 610 buses have 8 minutes of rest in two hours.',
 '603': 'Seven real buses out on six different roads: two lines every 120, one bus each, hourly together. 603 (odd hours) goes out by Lukovna, as the 15:20 and the 17:22, and from Rokytno by Borek, as the 13:47; 603 Bělečko (even hours) by Severní and Choteč, odbočka, as the 14:50, 16:18 and 18:22. 610 Holice takes Severní in odd hours, so pošta and Severní have a bus every hour. The school pairs Sezemice – Bukovina and Sezemice – Býšť, škola are exact: four rows, one bus.',
 '680': 'Five real loops at 12:50, 13:40, 14:40, 15:35 and 17:42: hourly to within ten minutes, so every 60 and not every 90; one bus either way. By škola as three of the five. It was strung with 603 in three lines of 10 rows.',
 '650': 'Six out and five to seven back at Vysoké Chvojno: two lines every 120. The straight one runs from Dašice, because three real buses go from Holice to Dašice, two of them from Hradec Králové; towards Dašice it goes by Prachovice as the 15:30, the only bus of that stop in that direction. The other one goes out by Bělečko as the 12:45, 13:45 and 18:35. Three buses as before.',
 '609': 'Seven each way at Dašice: every 60 with two buses, all to Horní Jelení (59 + 56 minutes). Out by Prachovice as the 13:35 and the 15:35, back by Horní Roveň, škola as the 12:40 and the 14:38. The 609 buses that go on as 611 to Holice are apart; the 12 Dec line 609 + 611 with its empty return is gone.',
 '608': 'Six out, five back on two roads: every 120 on each, hourly together, at the real :10 and :50. As one line of four rows (out by one road, back by the other) it takes three buses; two lines there and back would need four at these minutes, or two with every trip 8 to 10 minutes off. Really three buses are out at once. The number change to 782 at Chrast saves nothing.',
 '611': 'One out, three towards Holice. Exact; the 14:29 from Jaroslav is typed from Vysoké Mýto, and the 13:45 brings the bus. The 16:25 from Ostřetín, motorest is a 609 bus on its way to Holice.',
 '612': 'The real afternoon of one bus in four rows: Holice – Horní Jelení, back as 615 at 15:00, Holice – Borohrádek and back. The 12:16 / 12:33 to Koudelka is a line of its own with one bus: with it the first line would have six rows.',
 '613': 'Five each way at 13:15, 14:18, 15:22, 16:20 and 17:18: hourly to within 5 minutes, so every 60 and not every 90; one bus either way.',
 '614': 'Exact: Radhošť has no other line in the whole export. The short trips by Jaroslav count with 609 (2 + 2 out, 3 + 4 back, typed eight each way). Two versions of the timetable are valid on the day; both have this round trip. In one of them the short trips differ, and on Tuesdays a bus also runs from Horní Jelení to Radhošť (16:09) and back.',
 '615': 'Unchanged. Three each way beyond Horní Jelení, four typed. Between Holice and Horní Jelení 610 and 615 together have twelve each way against nine and eight.',
 '616': 'Unchanged rows; the way back now takes the road of the 13:50 with all stops of Dolní Roveň. Four each way at Uhersko, five or six typed. Čeradice keeps its noon trip.',
 '607': 'Unchanged: hourly at the real minutes, three buses.',
 '635': 'Three and four trips between Rohovládova Bělá and Syrovátka, two and one beyond: every 120 with one bus.',
 '620': 'Five each way and one more to Lázně Bohdaneč: two lines every 120, hourly together at the real :40. Out by Přelovice and by Mělice by turns; back all by Břehy, one of them by Přelovice. One bus each only because the rounds are 119 and 120 minutes long. The way back from Mělice exists only as short trips (620 and the town line): exact, one bus.',
 '628': 'Five out, five back, six at Sopřeč towards Rohovládova Bělá: every 80 with one bus, by the road of four of the five real trips. Strašov then has 622 alone, five each way against six and five; the sixth is the 19:30 of 628.',
 '605': 'Five each way at Pardubice: two lines every 120, one to each end. Out as the 14:37 (Svojšice, Turkovice) and the 15:40, back as the 16:38 and the 12:50 (Jeníkovice). 604 is no longer here; 604 and 605 in one line would not save a bus.',
 '627': 'Six out, five or six back on two roads: one bus every 160 through both roads both ways, four rows with one value each. Two two-row lines would need a second bus.',
 '621': 'Seven each way, by turns to two ends: as before every 120 each. Now by the railway station both ways, 2 minutes later than the real :25. Back from Labské Chrčice by Řečany, for the trips Labské Chrčice – Řečany and Selmice – Řečany.',
 '622': 'Five each way: every 90 with one bus (41 + 44 minutes) instead of two buses every 60. Káranice: the real round trip, exact.',
 '623': 'The shift trips to Staré Čívice exact, with Kojice. The rest every 120 with one bus: three out, two back, and a short round Řečany – Zdechovice. It was one bus with six rows.',
 '624': 'Exact: Benešovice and Valy, Veselská have no other bus. Four rows with one bus; two lines would be two buses.',
 '625': 'The two loops fit one bus every 120 and give four buses each way on both roads: out by Lipiny as the 12:55, 15:23 and 18:25, by Podhořany, home by Pelechov and Brloh; and the 17:25 the other way round. 625 Semtěš and 625 Lipoltice are exact. The 14:22 loop is on 625 Lipoltice, because its bus is free then: otherwise two buses would leave at 15:25 for one real one while the 14:22 had no slot. Škudly and Kozašice keep the 14:10 of their two buses.',
 '655101': 'One bus, every 60, three rows instead of three without Štěpánov: the real 15:25, 15:46 and 16:08. The marked run-on 14:36 / 14:37 at Jihlavská is one trip of the town line in two parts (Jaselská 14:24 to the railway station 14:49); it is the :08 to Lipiny and back here.',
 '000174': 'Unchanged. It runs on Tuesdays, Thursdays and Saturdays: fewer than four workdays, kept as a coach.'}
assert set(WHY) == set(D)
SET = [   # settlement rows: (pattern, reason)
 (r'(to|from) Choteč:|^Choteč from', 'Choteč, odbočka is a crossroads stop next to Sezemice. 603 passes it by the Lukovna road both ways, 603 Bělečko calls there both ways; Sezemice, Rokytno and Býšť have their real number.'),
 (r' to Holice: ', '603 at 15:20 and 17:22 end at Holice: two buses that go home (none back in the afternoon, three from Holice in the morning). 610, 200 and 650 run to Holice 16 and 8 times.'),
 (r'from Dašice: ', '649 at 11:57, left out: its other trip is in the morning, and 651 (Chrudimsko) has every stop.'),
 (r'^Hlavečník to', 'The 19:15 starts at Hlavečník; here the bus from Přelouč goes on to Bílé Vchynice and turns there, 5 minutes later it is on its way back.'),
 (r'^(Lipoltice|Poběžovice u Přelouče) to Heřmanův Městec', '605 at 12:20 from Choltice, one trip a day.'), (r'^Jedousov to Přelouč', 'On 627 Jedousov has its real three, and Loděnice the 15:42 of 625.'),
 (r'^Sovolusky from Přelouč', 'Four instead of five: the 14:22 loop goes by Sovolusky on the way home, the loop typed here by Semtěš. 605 comes four times too.'),
 (r'^Stéblová from', 'The 11:45 from Pardubice passes at 12:01. Four leave Pardubice between 12:00 and 20:00 and four are typed.'), (r'^Uhersko to Dašice', '616 at 16:41, the end of the 16:20 from Holice, one trip a day.'),
 (r'^Pardubice - Ohrazenice|(to|from) Pardubice - Ohrazenice', 'Three trips out of Pardubice (two of 601, one of 602). The road is on city lines 13, 17 and 30; 600, 601 and 602 take the other one, as most real buses.'),
 (r'^Strašov', '628 at 19:30 goes by Strašov once a day; 622 has its five each way.'),
 (r'^Veselí to Pardubice', '605 at 14:32 from Heřmanův Městec goes by Veselí, one trip a day; Veselí has 627.')]
rows = [l for l in settle if ' | real ' in l and re.split(r' (?:to|from) ', l)[0] in own]
mine = [l for l in rows if any(x in T for x in re.findall(r'(\S+)/\d+', l.split(' | ')[1]))]; other = len(rows) - len(mine); got = collections.defaultdict(list)
for l in mine:
    r = next((why for pat, why in SET if re.search(pat, l)), None); assert r, 'settlement row with no reason: ' + l
    got[r].append(re.sub(r' \| .*', '', l).replace(' -> ', ' → '))
calls = [l.strip().replace(' -> ', ' → ') for l in settle if re.match(r'  .*: \d+ -> \d+$', l) and l.strip().rsplit(':', 1)[0] in {z for tr in T.values() for t in tr for z in ()} | {re.split(r' (?:to|from) ', l)[0] for l in mine} | {'Doudleby n.Orl.', 'Kostelec n.Orl.', 'Lupenice', 'Vamberk', 'Zdelov', 'Kladruby n.L.', 'Selmice', 'Srch', 'Sovolusky'}]
# one-way stretches: the reasons, in the order they are tried
ONE = [
 (r'^Přelouč, (Jaselská|hřbitov|železniční|Štěpánov)|-> Přelouč, (Jaselská|Lipiny|Jihlavská)', 'Stops inside Přelouč. School-time trips start or end at Jaselská, hřbitov or Lipiny; the town line, 627 and 625 Semtěš serve them.'),
 (r'Strašov', 'One trip each by Strašov: 628 at 19:30, 622 at 13:40 by Semín.'),
 (r'Škudly|Kozašice|Lhota', 'Two trips of 625 leave the town by Škudly and Kozašice, three by Lipiny; the loop takes Lipiny, the 14:10 to Semtěš Škudly.'),
 (r'Poděbradská|Staré Hradiště', 'Three trips go out by Ohrazenice (601 at 13:35 and 15:35, 602 at 13:40), where city lines 13, 17 and 30 run; the others by Staré Hradiště, hostinec, as here.'),
 (r'Choteč, odbočka|Sezemice, |Rokytno, ', 'Roads of single 603 and 610 trips between Sezemice and Býšť, and stops inside Sezemice; every village on them has its real number.'),
 (r'^Sovolusky|^Turkovice|Sovoluská Lhota|^Brloh|Tupesy|^Lipoltice', 'Links of single 625 and 605 trips between the villages south of Přelouč.'),
 (r'^Dašice|Dolní Roveň, Komárov', 'Dašice, Mrazírny and Prachovice towards Holice: roads of single trips; all other stops of Dašice are on 609.'),
 (r'Barchov|Starý Mateřov', '605 at 17:15 and 19:09 take the main road past Staré Jesenčany and Dubany; here every bus out goes through them. The stops on that road in Pardubice have city buses.'),
 (r'^Srch', 'The 11:45 of 602 passes at 12:00.'), (r'^Moravany', '649 at 11:57, left out.'), (r'^Rychnov|^Zdelov|^Borohrádek', '200 at 17:02 from Rychnov ends at Borohrádek and does not come back: five that way, four the other.'),
 (r'Hrochův Týnec', 'Two ways through Hrochův Týnec, one trip each.'), (r'^Choltice, škola', '605 at 12:20 from Choltice, one trip a day.'), (r'^Uhersko', '616: the 13:18 from the railway station and the 16:41 to Dašice, one trip a day each.'),
 (r'^Býšť, Koliba', '650 at 14:25 goes back from Koliba by škola, one trip.'), (r'^Chvojenec', 'Nine to Holice, two of them 603 buses going home; eight typed.'), (r'^Veselí', '605 at 14:32, one trip a day.'), (r'^Horní Jelení', '609 at 14:38 leaves by Miroslavská, one trip.'),
 (r'^Ostřetín', '611 at 16:25, the 609 bus on its way to Holice.'), (r'^Chvaletice', 'The 18:52 starts at parkoviště, one minute from the next stop.'), (r'^Tetov', 'The 19:15 from Hlavečník.')]
og = collections.OrderedDict()
for l in one[:-1]:
    r = next((why for pat, why in ONE if re.search(pat, l.split(':')[0])), None); assert r, 'one-way stretch with no reason: ' + l
    og.setdefault(r, []).append(re.sub(r' \(\d+ stops\): real (\d+).*typed (\d+).*', r' \1 / \2', l))
THIN = {'609': 'Dašice, Mrazírny: two out, one back, the other road through Dašice; 814 stops there.', '614': 'Its short trips are on the road of 609.', '615': '', '620': '', '621': '', '622': '', '625': '', '655101': '', '628': '', '623': '', '627': ''}
for l in thin:
    k = l.split()[0]; assert k in THIN, l
    if not THIN[k]: assert 'Jaselská' in l, l
assert re.match(r'1 pairs', double[-1]) and '600 (e60) + 601 (e60)' in double[0], double
assert not [l for l in village[:-1] if l.split(':')[0] in own], village
_few = [l for l in A('audit-step4.md').split('\n') if '| FEWER |' in l]; assert len(_few) == 2, _few
FEW = next(l.split('|')[2].strip() + ' at ' + l.split('|')[4].split('→')[0].strip().split(',')[0] for l in _few if not l.startswith('| 600')) + ': a real bus more in the two hours read'
out = []; W = out.append
n1 = [(L, s) for L, x in S1.items() if L[0] != '_' for s in x['sim']]; n0 = [(L, s) for L, x in S0.items() if L[0] != '_' for s in x['sim']]
nv = lambda X: sum(len(g.get('real') or []) for _, s in X for g in s['legs']); nr = lambda X: sum(not g['untimed'] for _, s in X for g in s['legs']); nb = lambda X: sum(s['need'] for _, s in X)
W('# Method check, Pardubicko, 22 Dec 2026\n'); W('Timetable: CIS JŘ export of 11 Dec 2026 on Tuesday 15 Dec 2026, 37 licences. Real trips are those that leave between 12:00 and 20:00. Written by `authoring/write_method_check.py`. The design of 12 Dec is in `_snapshots/pak-2026-12-22/pardubicko/`.\n')
W('## Summary\n'); W('| | 12 Dec | now |\n|---|---|---|')
W(f'| Simutrans lines | {len(n0)} | {len(n1)} |\n| rows with a time | {nr(n0)} | {nr(n1)} |\n| empty runs | {sum(g["untimed"] for _, s in n0 for g in s["legs"])} | {sum(g["untimed"] for _, s in n1 for g in s["legs"])} |\n| typed values | {nv(n0)} | {nv(n1)} |\n| lines every 480 | {sum(s["every"] == 480 for _, s in n0)} | {sum(s["every"] == 480 for _, s in n1)} |\n| most rows on one line | {max(len(s["legs"]) for _, s in n0)} | {max(len(s["legs"]) for _, s in n1)} |\n| buses | {nb(n0)} | {nb(n1)} |')
W(f'\n- The 12 Dec counts hold 604 and 782 legs that are now Chrudimsko\'s; 650604, 620782 and 650652 are out of scope.json, and so is coach 000273 (Ostrava buses).\n- The real afternoon trips of these lines need at least {real_need([t for L in D for t in T[L] if IN(t["dep"])])} buses at one moment, if every bus could change lines freely, turn at once and drive empty where it has to.\n- One Simutrans line changes number (612 out, 615 back). Every number change of the 12 Dec design was counted apart first (Joins below).\n- Minutes were chosen by road, both directions together: 200, 610 and 603 between Pardubice and Sezemice; 620, 621, 622 and 628 between Přelouč and Břehy; 610 and 615 between Holice and Horní Jelení; 650 and 603 between Holice and Býšť; 607 and 635 at Lázně Bohdaneč.\n')
W('## Every line\n'); W('Busiest stretch of the line served both ways: real and typed departures 12:00–20:00 each way, all Simutrans lines of the number.\n'); W('| Line | Now | Stretch | Real | Typed | Buses 12 Dec → now |\n|---|---|---|---|---|---|')
for L in D:
    b = stretch(L); o = sum(s['need'] for s in S0.get(L, {}).get('sim', []))
    W(f"| {LAB.get(L, L)} | " + '; '.join(f"{s['name']} every {s['every']}, {need(s['every'], s['legs'])} b." for s in D[L]['sims']) + ' | ' + (f'{short(b[1])} – {short(b[2])} | {b[3]} / {b[4]} | {b[5]} / {b[6]}' if b else 'morning coach | – | –') + f" | {o} → {sum(need(s['every'], s['legs']) for s in D[L]['sims'])} |")
W('\n12 Dec buses of joint lines are counted at the line whose card they were on (603 + 680 at 603, 610 + 613 + 611 and 610 + 615 at 610, 625 + 624 at 625, 602 + 635 at 602, 609 + 611 at 609, 612 + 615 at 612, 604 + 605 at 605, 627 + 605 + 604 at 627, 608 + 782 at 608).\n')
W('## Line by line\n')
for L in D:
    R_, tr, near, hit = look(L); W(f'### {LAB.get(L, L)}\n')
    for q, (s, g, sl) in enumerate(R_):
        if g.get('untimed'): W(f"- {s['name']}: {short(g['fr'])} → {short(g['to'])} empty, {g['rt']} min"); continue
        W(f"- {s['name']}: {short(g['fr'])} → {short(g['to'])}, {g['rt']} min, every {s['every']}: {' '.join(map(hm, dep(s['every'], sl))) or 'outside 12:00–20:00'}")
    by = collections.OrderedDict()
    for t in tr: by.setdefault((short(t['S'][0]), short(t['S'][-1])), []).append(t)
    W(f'- Real ({len(tr)}): ' + '; '.join(f"{a} → {b} {' '.join(hm(t['dep']) for t in v)}" for (a, b), v in by.items()) + '.')
    off = [f"{hm(t['dep'])} {short(t['S'][0])} → {short(t['S'][-1])}" for t in tr if near[id(t)] is None or abs(near[id(t)][1]) > FAR]
    W(f"- More than {FAR} minutes from every slot, or on no row ({len(off)}): " + ('; '.join(off) if off else 'none') + '.'); W(f'- {WHY[L]}\n')
W('## Joins\n'); W('| Pair | Joined | Apart | Now |\n|---|---|---|---|')
for r in (('603 → 680 → 603 at Sezemice', '603 and 603 Bělečko fill 116 and 98 of 120 minutes, the loop is 26: no bus less', '4 (603 two, 603 Bukovina, 680)', 'apart'), ('610 → 615 / 613 / 611 at Horní Jelení and Holice', '610 fills 120 minutes of every 120: no bus less', '610 three, 611, 613, 615 one each', 'apart'),
          ('609 → 611 at Jaroslav and Ostřetín', '609 fills 119 of 120 minutes: no bus less', '609 two, 611 one', 'apart'), ('612 → 615 at Horní Jelení (14:55 / 15:00)', '1, four rows', '1 with an empty run back, and the 15:00 on no line', 'joined: the only line that changes number'), ('602 → 635 at Syrovátka', '2 every 120 (179 minutes and the turns)', '1 + 1', 'apart: a tie'),
          ('625 → 624 at Přelouč', '1 with eight rows', '2 (624 four rows, 625 Semtěš four rows)', 'apart: over the limit of rows'), ('627 → 605 at Choltice', '627 fills 136 of 160 minutes: no bus less', '627 one, 605 two', 'apart'), ('650 → 609 at Dašice (13:35 / 13:40)', '650 runs both ways to Dašice now', '3 + 2', 'apart'),
          ('town line 14:36 / 14:37 at Jihlavská', '–', '–', 'one trip of 655101 in two parts, not a join')): W('| ' + ' | '.join(r) + ' |')
W('\nAcross pages, not typed: 608 + 782 at Chrast (the 608 buses stand there 43 to 45 minutes; 782 to Uhersko and back takes over 60: no bus less), 604 + 605 at Heřmanův Městec (605 Heřmanův Městec closes its round with one bus in 116 of 120 minutes; out as one line and back as the other needs one bus a round too), 627 + 604 (627 has 24 free minutes in 160, Heřmanův Městec – Pardubice and back takes over 60: 2 buses, apart 1 + 1). None saves a bus.\n')
W('## Left off\n')
for r in ('649 and 653: only morning trips and the 11:57 (Left out on the page).', '200: Rychnov 17:02 → Borohrádek. 616: Uhersko 16:41 → Dašice and Uhersko, railway station 13:18 → Holice. 611: Ostřetín 16:25 → Holice. 605: Choltice 12:20 → Heřmanův Městec by Lipoltice. 623: Řečany 14:24 → Zdechovice and back.',
          'Short trips on the road of another line: 614 at 13:57, 15:58 and 16:06 (609); 615 at 17:34 and 19:35 (610); 601, 603, 605, 609, 621, 622, 628 and 635 short trips count with the line they lie on.', 'Stops on no line: ' + '; '.join(f'{k} – {v}' for k, v in CF['coverage_exceptions'].items())): W('- ' + r)
W('\n## Checks\n')
W('- **simplify_check:** LIMIT 0 (before 10), SWITCH 1 (612 with the 615 back). STOPS: 22, of which 19 of 604 and 782, which moved to Chrudimsko, and three on the Ohrazenice road, served by the city lines. THIN by number: 614 alone, whose short trips count with 609 on the same road.')
W(f'- **thin_both:** {len([l for l in thin if "gap" in l])} rows at gap 1 or 2: ' + '; '.join(f"{l.split()[0]} {re.search(r'[|] (.*?): real', l).group(1)}" for l in thin if 'gap' in l) + '. The Jaselská rows: school-time trips start or end one stop beyond the railway station. 609: ' + THIN['609'] + ' 614: ' + THIN['614'])
W(f'- **village_check** (four pages): no village of this page. **double_check:** 600 + 601 leave Pardubice at :35 together, as the real buses do; both stay on their real minute. **spacing_check** (Pardubicko, Chrudimsko, Svitavsko, Orlickoústecko): no shift for a line of this page. The loops (680, 625, the town line) were measured by hand: they share no road with another interval line for four stops. The mean wait was measured on 35 roads, real against typed: longer than really only from Pardubice to Srch (602, 53 minutes against 49).')
W('- **step4:** the interval rows with bent minutes come out EMPTY (a slot of the model window with no real trip within 3 minutes) and two rows FEWER (600 at Hradec Králové: the 14:10 and 15:10 extras; '+FEW+'). Expected in the interval form; the slots and the real trips are listed above. **branch:** 603 (trips of the other 603 roads are read at Býšť), and five rows whose trips start or end one stop beyond the terminal (Jaselská, 625 loops). '
  '**path:** 601 (the 15:35 itself goes by Ohrazenice). Not flagged but true: the 16:25 of 625 itself goes by Škudly. **passing:** EACH WAY for 700, 605, 622 and 628: trips more than a few minutes from a bent slot; none is a branch without a slot.')
W(f'- **settle_check** (each settlement towards and from every hub, `--min 1`, four pages as they are now): {len(mine)} rows with a trip of this page, every one with its reason; at `--min 2` {sum(1 for l in mine if (lambda a: int(a[1]) - int(a[2]) >= 2)(re.search(r": (\d+) -> (\d+)", l)))} of them. {other} more rows of our places are trips of the other pages.')
for r, v in got.items(): W(f'  - {"; ".join(v)}. {r}')
W(f'- **oneway_check:** {len(one) - 1} stretches with fewer typed than real buses one way (193 before), real / typed:')
for r, v in og.items(): W(f'  - {"; ".join(v)}. {r}')
W('\n## Hand decisions\n')
for r in ('Every 60 instead of every 90 for 613 and 680: the real buses are hourly to within 5 and 10 minutes, and it is one bus either way.', 'Every 90 for 622 and every 80 for 628: the nearest interval that is not thinner, one bus each.', '608 at its real minutes with three buses, one line of four rows.', '610 Holice ends at Holice, although the 13:02 and 15:02 go on: Horní Jelení already has 610 every hour and 615.',
          '650 every second bus from Dašice, for the three trips Holice – Dašice and the two from Hradec Králové.', '612 Koudelka as a line of its own (one bus) for the 12:16 and the 12:33.', '625 Lipoltice (one bus) for the stops that only the 15:42 serves, with the 14:22 loop as a third row.', '620 Mělice also stands for the 12:48 / 12:58 of the town line: same road, same stops.',
          'The roads of 603, 603 Bělečko, 608 (first row), 609, 620, 621, 623, 625, 627, 628 back, 635 back, 650 and 680 are put together from two or three real trips that meet at a stop.', '614: the version of the timetable whose trips run every workday.'): W('- ' + r)
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('method check:', len(out), 'lines;', len(mine), 'settlement rows,', len(one) - 1, 'one-way stretches, all with a reason')
SRC = [l.rstrip('\n').split('\t') for l in open(os.path.join(PIPE, 'registers', 'PAK', 'through.tsv'), encoding='utf-8')]; H = SRC[0]; LN = [dict(zip(H, r)) for r in SRC[1:] if 'pardubicko' in r[:2]]
DEC = {('655101', '23'): 'typed as one trip: the town line, :08 to Lipiny and :25 back', ('611607', '2'): 'dropped: once, in the morning; one sentence on the card of 607'}
with open(os.path.join(ROOT, 'through-links.tsv'), 'w', encoding='utf-8') as f:
    f.write('line\ttrip\tfrom\tdep\tto\tarr\truns on as\ttrip\tdep\tto\tarr\tmark\tsecond leaves 12-20\ttyped or dropped\n')
    for r in sorted(LN, key=lambda r: (r['second_leaves_12_20'] != 'yes', tmin(r['dep1']))):
        f.write('\t'.join([r['licence1'], r['trip1'], r['from1'], r['dep1'], r['to1'], r['arr1'], r['licence2'], r['trip2'], r['dep2'], r['to2'], r['arr2'], r['evidence'], r['second_leaves_12_20'] or 'no',
                            DEC.get((r['licence1'], r['trip1'])) or 'morning only: one trip of the town line in two parts']) + '\n')
print('through-links.tsv:', len(LN), 'links')
