"""method-check-2026-12-22.md: per public line the real trips 12:00-20:00 each way, what is typed, what is off and why, the hand decisions.
python3 -X utf8 zlinsko/authoring/write_method_check_1222.py   after run.py and measure.py. Numbers come from the data, the reasons from NOTES below."""
import json, os, sys, collections, csv
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); D = os.path.join(ROOT, 'data', 'derived')
src = open(os.path.join(ROOT, 'authoring', 'measure.py'), encoding='utf-8').read().split("if __name__ == '__main__':")[0]
__file__ = os.path.join(ROOT, 'authoring', 'measure.py'); exec(src)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
OLD = {k: v for k, v in json.load(open(os.path.join(PIPE, '_snapshots', 'zlk-2026-12-22', 'zlinsko', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}
Z, K = 'Zlín, autobusové nádraží', 'Valašské Klobouky, autobusová stanice'; LU, SR, SL = 'Luhačovice, autobusová stanice', 'Slavičín, Radnice', 'Slavičín, Lukšín'
VI, UB, BRN = 'Vizovice, náměstí', 'Uherský Brod, dopravní terminál', 'Brno, ÚAN Zvonařka'
# public line: (stop A, stop B) where the line is counted, the reason for its form
L_ = collections.OrderedDict([
 ('160', (Z, 'Otrokovice, náměstí', '7 out (the 13:15 to Baťov counted) and 5 back: every 60, not 80. Minutes of the 15:25 and the 15:40, both exact. With the 18:25 road (55 min) and Kroměříž :22 two buses would do, but all real Kroměříž minutes would be 17 off: 3 buses kept, as many as really run at once.')),
 ('165', ('Kroměříž, autobusové nádraží', 'Otrokovice, Štěrkoviště', 'Every 80 closes the round with 2 buses (78 + 70 min); every 120 would need 2 as well. All by Bělov, as most of the real ones. 165 pneumatikárna types the shift trips to the factories exactly: Kroměříž 13:35 and pneumatikárna 14:18, only 165 stops there. The short buses Otrokovice – Napajedla, hospodářská škola (13:00, 14:03, 18:45, 19:03, 19:50) have no slot: 473 serves the school, 6 each way.')),
 ('170', ('Uherské Hradiště, autobusové nádraží', Z, '9 and 8 trips; every 60 types 8, the ninth from Uherské Hradiště is the fast 14:05 beside the 14:15. Uherské Hradiště – Napajedla has 165 too: 14 typed against 13 real. Napajedla – Zlín has 471, 473, 472 Zlín.')),
 ('471', (Z, 'Halenkovice, Na Kopci', '4 out, 5 back: every 90 (5 each way), 2 buses. Every 120 with 1 bus would be one trip thin from Halenkovice.')),
 ('472', ('Napajedla, spořitelna', 'Žlutava, točna', 'Two ends: Otrokovice every 120 and the Zlín buses exact, because Zlín is an end of its own. One line every 80 from Otrokovice needs 1 bus less but drops the Zlín buses.')),
 ('473', (Z, 'Napajedla, spořitelna', 'Every 80 to Komárov and back takes 36 + 39 min: 1 bus, and the three Komárov trips reach their real end. Road: 13:25 to hospodářská škola (by závod Slávia), 18:10 on to Komárov; back 12:10, from hospodářská škola as the 14:35.')),
 ('474', ('Napajedla, spořitelna', 'Oldřichovice', '4 out (5 with the 14:15 of 473), 3 back at Oldřichovice: every 90, 1 bus. Road out: 13:20 to Napajedla, on as the 12:37; back: 18:45, from Napajedla as the 15:15. The straight road by Prusinky is on 473, so Komárov has two lines and more buses than really.')),
 ('480', (Z, 'Březnice, točna', '7 each way: every 60, 1 bus. Zlín :15 and Březnice :35 (14:15 and 14:35 exact): at :30 and :50 it rode from Březnice, paseky to Zlín 5 minutes from 192, 7 times of 8; 16 minutes of mean wait there now, 22 before and really.')),
 ('460', (Z, 'Karlovice, točna', 'One-way round. 6 trips: every 80, 1 bus. Off by up to 30 at 12:25 only.')),
 ('456', ('Mysločovice', 'Lechotice', 'One trip each way: exact.')),
 ('152', (Z, 'Holešov, železniční stanice', '13 and 10 trips: every 30 (every 40 types 12). Unchanged from 12 Dec, its minutes are exact.')),
 ('153', (Z, 'Žeranovice', 'The hourly line is exact in 14 of 18 trips; every 40 would need the same 2 buses for 12 trips but lose those minutes. The second bus of the peak is typed as it runs (4 rows).')),
 ('154', (Z, 'Mysločovice', '9 each way. Every 60 gives 8, so the peak bus Mysločovice – Zlín stays with its real trips; every 40 would need 3 buses too and types 12. Holešov – Lechotice is an end of its own: exact, 3 trips. Kurovice and Ludslavice are also on 155 (Kroměřížsko), but these trips are 154.')),
 ('130', (Z, 'Všemina, točna', '12 out, 10 back: every 60 to Vsetín (7 real through trips) and every 120 to Všemina. Liptál short trips count on the Vsetín line. The main line by Dešná (road of the 12:00).')),
 ('430', (Z, 'Trnava, škola', '6 (7 at Trnava with the 11:50): every 60, the same 2 buses as every 80. At :00 it does not meet 130 Všemina (:50) on the Lípa road. Every bus goes round Hrobice, out by the road of the 16:50 (50 minutes, by Březová too), back by the road of the 17:45 (45): 432 alone gave Slušovice – Hrobice 4 for 7 out and 4 for 6 back and Hrobice – Trnava none for 2 each way. Same 2 buses and minutes.')),
 ('425', (Z, 'Ostrata, horní zastávka', '6 each way: every 80, 1 bus. No run-on evidence with 432 at all (through.tsv has no row): apart 2 buses for both, the ring of 12 Dec needed 4.')),
 ('432', (Z, 'Hrobice, restaurace', '4 each way: every 120, 1 bus. Back: Ostrata 13:35 to Hrobice, on as the 15:06, so Březová has its bus both ways; the computing centre is on 430.')),
 ('421', (VI, 'Ublo, MŠ', '5 each way: every 90. Run to Zlín it still takes 1 bus, and the Zlín trips reach their real end.')),
 ('431', (VI, 'Zádveřice-Raková, Raková', 'The Raková trips are a round that ends at Zádveřice, Jednota; the bus comes back to Vizovice, so the line takes passengers back. Slušovice is an end of its own: exact. Lázeňská točna, 4 each way (12:00 to 15:59), is on the same bus: three rows every 90 (4 + 4 + 24 minutes), as the real carrier does at 15:55, 15:59 and 16:10; apart it took a bus more.')),
 ('500', (Z, K, '6 out, 4 back: every 80, 2 buses (69 + 70 min).')),
 ('440', (Z, 'Lukov, Domov důchodců', '3 out, 4 back: every 120 to Držková. With 443 six buses each way reach Držková (3 and 4 really).')),
 ('443', (Z, 'Lukov, Domov důchodců', 'Re-judged: it has a card of its own now. Two trips each way: every 240, 1 bus, the 16:40 and the 17:27 exact. The exact form needs 2 buses. 16:00 and 19:30 are within 15 minutes of 440. The regular timetable is read (config regular_not_diversion); the diversion by Dolní Ves ends on 28 February 2027.')),
 ('442', ('Fryšták, náměstí', 'Lukov, Domov důchodců', 'The regular timetable, as 443. Shuttle 7 + 7 and Zlín 3 + 2: every 60 and every 120. Both shuttle rows go round Vítová, whose stop really has 9 buses of 442 in the afternoon. The buses from Zlín go round Dolní Ves as the 14:35 does, because its stops have no other bus. Zlín 14:35 and Lukov 14:43 pass each other, so both exact would take 2 buses: 15:15, 14:43 and 16:43 are kept.')),
 ('445', ('Hvozdná, Osmek', 'Ostrata, horní zastávka', '2 + 2 + 2 trips: exact; the bus from Zlín runs back empty (its passengers have 425).')),
 ('192', (Z, 'Velký Ořechov, autobusová stanice', '9 out, 8 back: every 60 and the 12:45 round Kelníky with its real minutes, back from Dobrkovice 13:30: 9 each way. The 14:25 round Kelníky is the 14:20 of the main line; Kelníky has buses of Uherskohradišťsko too. The way back takes the stops of the 9:20, which calls at Dobrkovice, rozcestí as four afternoon buses do.')),
 ('190', (UB, LU, 'The regular run-on 190 > 520 (15:40, 16:20) makes the round: out as 190 through Luhačovice, back as 190 and 520. Zlín – Uherský Brod 6 real, 6 typed. Uherský Brod – Luhačovice 9 real: 6 here and 4 on 521 + 190.')),
 ('520', (LU, 'Dolní Lhota', 'The way to Zlín is on 190 + 520; the buses to Luhachovice (17:15 from Zlín, 14:12 and 17:10 from Dolní Lhota) need a line of their own: every 240, 1 bus.'.replace('Luhachovice', 'Luhačovice'))),
 ('521', ('Loučka, náves', 'Dolní Lhota', '4 out, 3 to Újezd: every 120. Run on as 190 to Uherský Brod it types both real links (13:40 and 14:15) and fills Uherský Brod – Luhačovice; apart 521 and a 190 shuttle need 2 buses as well. It ends at Slovácké strojírny, the real start of the 14:00, and at Valašské Klobouky, ZŠ, the real start of the 13:35.')),
 ('535', (SR, LU, '535 > 505 three times (14:00, 15:50, 18:00): one line every 120, 2 buses. The way back as 505 and 535 has no link in the timetable; the real buses turn there in 2 to 5 minutes. Short buses Luhačovice – Slavičín exact. ZŠ Vlára is on it because the real 13:30 calls there.')),
 ('505', (K, SR, '5 from Valašské Klobouky to Slavičín, 8 on Štítná – Slavičín: 4 on 535 + 505 and 6 here. Every 90 round Popov, from the railway station to Slavičín, Lukšín, where three real buses out and two in begin or end: 1 bus (46 + 40 min, both turns 2 min).')),
 ('525', (Z, 'Slavičín, Luhačovská', 'Re-judged. 5 out, none back to Zlín. One link 12:00–20:00 with 193 (13:35), two more the other way in the morning and evening (193 6:35 > 525, 193 20:10 > 535): typed, because it is clean: 525 + 193 + 535 every 120 needs 2 buses, as 525 out and 535 back (1) and 193 (1) apart, and saves two rows of typing. The fifth trip (16:10) is on 515 + 525. The 13:15 Slavičín – Dolní Lhota has no slot.')),
 ('515', (SR, Z, 'Re-judged: 2 to Zlín, 1 back, so they are typed exactly. The bus that is missing back is the 16:10 of 525 (switching, everyone changes): 2 buses together, 515 alone 2 with a departure no bus runs.')),
 ('532', (LU, 'Pozlovice, střed', 'Podhradí 3 each way: exact, 2 buses. The run-on Zlín 16:25 > Luhačovice 17:05 > Ludkovice 17:25 > 410 Zlín is one trip in pieces: the round 532 + 410 every 120, 1 bus.')),
 ('410', (Z, 'Březůvky, garáže', '7 out and 6 back past Březůvky, on two roads. By Provodov every 80 (5 and 6 real, three minutes exact out, two back); by hájenka every 120 with the link to 532 of 16:45 (3 and 2 real), so Řetechov keeps 5 of 5 to Luhačovice. With 532 + 410 the way to Zlín has more buses than really. One line there and back by hájenka and Řetechov instead of 410 + 532 and 532 + 410 saves a line and a bus, but the 16:25 of 532 loses its way on to Ludkovice: not taken.')),
 ('411', ('Provodov, Obecní úřad', Z, '4 each way: every 120, 1 bus, all to Luhačovice. Out through the centre of Želechovice as the 13:45 and 14:45 (střed and točna u školy have no other regional bus).')),
 ('522', (LU, 'Podhradí', '6 each way: every 60 with 12 of 14 trips within 5 minutes; every 80 also takes 1 bus and loses those minutes. Řetechov 14:03 and Valaška 14:05 are ends of their own: exact.')),
 ('122', (LU, VI, '3 and 4 trips: every 120, 1 bus. From Vizovice at :05 (16:05 exact): at :25 it left Pozlovice with 535 + 505 every time.')),
 ('510', (Z, 'Vysoké Pole', '8 out, 4 back: every 60, 3 buses. The surplus back is typed because both ends run at one rate. Every bus goes round Drnovice (6 minutes more, the same 3 buses): two real buses each way do, and nothing else runs from Drnovice to Zlín.')),
 ('501', (K, 'Horní Lideč, rozcestí', 'Exact. 11:10 is a real trip whose repeat at 19:10 has no bus: the line needs as many trips out as back. The school bus to Študlov (13:30, back 14:05) is named only.')),
 ('503', ('Nedašova Lhota, točna', 'Nedašov, rozcestí', '8 to Nedašova Lhota, 7 back; 6 from Valašské Klobouky. 511 > 503 twice, 503 > 511 once: one line every 60, 3 buses. From Újezd, škola at :29: at :00 it left Újezd with 521 + 190 every time (mean wait to Valašské Klobouky 21 minutes, now 13).')),
 ('511', (K, 'Tichov, Kamenec', '6 out, 7 back at Tichov. On 503 + 511; every bus runs on to Újezd, škola.')),
 ('504', ('Brumov-Bylnice, MEZ TRIODYN', 'Brumov-Bylnice, Sidonie, střed', '6 out (one from Brumov), 5 back: every 90, 1 bus (42 + 39 min). The first bus before 12:20, so six leave for Sidonie 12:00–20:00; 9 minutes after 505 and 6 before 535 + 505 on the road to Brumov, where the mean wait is still shorter than really.')),
 ('592', ('Horní Lideč, u železniční stanice', 'Valašské Příkazy, obecní úřad', 'Typed since the owner decided on 22 Dec to follow the closure of the S2. Until 8 February 2027. Hourly to Valašské Klobouky, železniční stanice (8 and 8 real) at :19 and :22, every 2 hours to Bylnice (3 and 4) at :36 and :40: the real minutes, each at most 4 off. 2 buses each: the :31 into Horní Lideč cannot take the :22 back, and the two long buses pass each other. The real trips need 3 buses in all, one round for both; that takes two rows more.')),
 ('506', (K, SR, '8 each way: every 60, 1 bus (27 + 29 min), with 506 + 523 9 each way. At :05 it does not leave with the 14:18 of 506 + 523. 506 <> 523: the same bus out and back, typed as it runs.')),
 ('523', (SL, 'Rudimov, točna', '3 + 3 to Rudimov (without the two on 506 + 523) from and to Radnice, and 3 + 3 to Divnice, from and to Lukšín: exact.')),
 ('516', ('Lipová', 'Slavičín, U kostela', '5 out, 4 back: every 90, 1 bus. Lipová – Haluzice has 515 too. Both ways it calls at Slavičín, Lukšín, where two of the real buses in end.')),
 ('193', ('Šanov', SR, '7 each way with the 12:05 from Šanov: two roads, each every 120, together hourly. By Kochavec 1 bus; by Zeveta and Divnice on 525 + 193. Hostětín, obecní úřad has only the 13:45 and 13:58: exact.')),
 ('000435', (Z, 'Kroměříž, autobusové nádraží', 'Once a day: exact, 3 coaches. 2 coaches need Český Krumlov at 13:37 or later, but the 12:35 is a real departure, not a repeat, so it stays.')),
 ('001735', (UB, LU, 'Every 240 is its real pattern.')),
 ('820811', (BRN, 'Hulín, náměstí', 'Taken over from the Brno buses page with the same values: 179 / 339 / 479 and 254 / 289 / 394, 4 coaches. Checked against the timetable of 15 Dec: 12:00, 14:40, 17:00 from Brno, 5:50 and 7:35 from Vsetín, 14:10 from Zlín.')),
 ('820823', (Z, 'Kroměříž, autobusové nádraží', 'Once a day: every 360 keeps both real minutes with 1 coach.')),
 ('823955', (Z, BRN, 'Hourly with 822955 and 824955. 823952 (8:00, one way) is named only: the 8:05 has the same ends.')),
 ('822990', (BRN, 'Uherské Hradiště, autobusové nádraží', '5 and 2 from Brno with 824990 (7 in all), 3 back. Two lines every 120 in turn give the real hourly :30 from Brno; buses for the coaches going home are typed back as well, because both ends run at one rate.')),
 ('824990', (BRN, K, 'See 822990. The whole way to Valašské Klobouky, 3 coaches. Way back: the stops of the 5:08 to Luhačovice and of the 15:05 from there, 46 + 130 = 176 minutes; at the 9:50\'s 185 minutes it takes 4.')),
 ('823971', (Z, 'Vsetín, dopravní terminál', 'Its round as it runs.')),
 ('827971', (Z, 'Vsetín, dopravní terminál', 'One line of 2 coaches: Zlín 6:52 and 14:05, Ostrava 12:00 and 18:15, the 18:15 on from Vsetín to Zlín. The 6:45 is typed 6:52, which saves a coach. The short trips Valašské Meziříčí – Nový Jičín are ends of their own.')),
 ('823975', ('Vsetín, dopravní terminál', VI, 'One way, in the morning: typed because every coach with more than one Czech stop is on a page.')),
 ('823995', (Z, BRN, 'Exact.'))])
IN = lambda m: 720 <= m < 1200
def count(L, a, b):
    r = sum(1 for t in R[L] if a in t['st'] and b in t['st'][t['st'].index(a) + 1:] and IN(t['tm'][t['st'].index(a)])); n = 0
    for nm_, P, ls, st, o, q in runs:
        if L in ls and a in st and b in st[st.index(a) + 1:]:
            n += sum(1 for m in q for d in range(round(m + o[st.index(a)]) % P, 1440, P) if IN(d))
    return r, n
sims = [(L, y) for L, x in S.items() for y in x['sim']]; osims = [(L, y) for L, x in OLD.items() for y in x['sim']]
tot = lambda s: (len(s), sum(len(y['legs']) for _, y in s), sum(len(g.get('set') or []) for _, y in s for g in y['legs']), sum(y['need'] for _, y in s), sum(y['every'] == 480 for _, y in s))
a, b = tot(osims), tot(sims); coach = sum(y['need'] for L, y in sims if len(L) == 6)
out = ['# Method check, Zlínsko, 22 Dec 2026', '',
 'Timetable of Tue 15 Dec 2026. The lines of 12 Dec were redesigned by the rules of 18, 19 and 22 Dec (registers/ZLK/briefs/BRIEF.md, kb/rules/bus-sheets.md "Simplified cards" and "Spacing on a shared road"). This file replaces method-check-2026-12-12.md as the record. '
 'Design: authoring/set_lines.py; texts and To check: authoring/texts.py; distances: authoring/measure.py; run-ons: through-links.tsv.', '',
 '## Totals', '', '| | 12 Dec | now |', '|---|---|---|', f'| Simutrans lines | {a[0]} | {b[0]} |', f'| rows | {a[1]} | {b[1]} |', f'| typed offsets | {a[2]} | {b[2]} |', f'| buses | {a[3]} | {b[3]} (of them coaches {coach}) |', f'| every 480 | {a[4]} | {b[4]} |', '',
 'New since 12 Dec: 380 + 811 (4 coaches, from the Brno buses page), 443, 515, 525 and 823975, which had no line, and the short trips of 971. Later: 592. Real trips under way at once on the lines of this page: up to 92 at 14:45.', '',
 '## Per public line', '', 'Counted at one stretch of the line 12:00–20:00, both ways, the public line\'s own trips against the typed runs that carry its number (through rows too). The road as a whole is checked below.', '',
 '| Line | Counted between | Real | Typed | Simutrans lines (every, buses) | 12 Dec buses | Why this form |', '|---|---|---|---|---|---|---|']
for L, (p, q, why) in L_.items():
    r1, t1 = count(L, p, q); r2, t2 = count(L, q, p)
    ns = []
    for c_, y in sims:
        if any(L in g['lines'] for g in y['legs']): ns.append(f"{y['name']} ({y['every']}, {y['need']})")
    ob = sum(y['need'] for c_, y in osims if any(L in g['lines'] for g in y['legs'])) or '–'
    out.append(f"| {L} | {p} – {q} | {r1} / {r2} | {t1} / {t2} | {'; '.join(ns)} | {ob} | {why} |")
out += ['', '## Real trips more than 15 minutes from a typed departure', '', 'A trip is compared at its first stop on the line with the typed runs of its line (or of the lines that share its road). (–): no typed run on its road.', '']
M = json.load(open(os.path.join(D, 'measure.json'), encoding='utf-8'))
for L in L_:
    far = [t for t in M.get(L, {}).get('trips', []) if t['dev'] is None or t['dev'] > 15]
    if far: out.append(f"- **{L}:** " + '; '.join(f"{hm(t['dep'])} {t['fr']} → {t['to']} ({'–' if t['dev'] is None else t['dev']})" for t in far))
json.dump([L for L in L_], open('/dev/null', 'w'))
links = list(csv.DictReader(open(os.path.join(ROOT, 'through-links.tsv'), encoding='utf-8'), delimiter='\t'))
out += ['', '## Run-ons', '', f"{len(links)} links whose second trip leaves 12:00–20:00 (through-links.tsv): {sum(l['typed_or_dropped'] == 'typed' for l in links)} typed, {sum(l['typed_or_dropped'] == 'dropped' for l in links)} dropped.", '',
 '- Typed: 535 + 505 (3 links), 503 + 511 (3), 190 + 520 (2), 521 + 190 (2, one each way), 410 + 532 and 532 + 410 (3: the 16:45 as 410 on as 532; the 16:25 as 532, on as 532 and 410), 506 + 523 (2, one each way), 380 + 811 (3) and 525 + 193 (1, with a link in the morning and one in the evening the other way; no extra row, bus or every-480 line).',
 '- They add one every-480 line, 506 + 523; 380 + 811 is every 480 with or without the join.',
 '- The joins of 12 Dec re-judged: 190 + 520 stays, as a plain round instead of two one-bus circuits; 505 + 535 stays, one line instead of two; 425 + 432 has no evidence and saves no bus: apart.',
 '- Dropped: one link each, and a line of its own (every 480, 3 to 4 rows, a bus) would stand beside the interval lines of both parts. 14 of the 20 lead to or from a line of this page only, the others to 185, 333, 350, 353, 385, 391, 395 (Uherskohradišťsko) and 502 (Vsetínsko · Valašsko). '.replace('14 of the 20 lead to or from a line of this page only', f"{sum(1 for l in links if l['typed_or_dropped'] == 'dropped' and l['licence1'][3:] in S and l['licence2'][3:] in S)} of the {sum(l['typed_or_dropped'] == 'dropped' for l in links)} join two lines of this page"),
 '- 516 > 525 (13:15 Slavičín – Dolní Lhota): the second trip has no slot; 525 has no other bus that way. A line for it: Újezd – Slavičín – Dolní Lhota, empty back, every 480, 3 rows, 1 bus.', '',
 '## Switching (everyone changes)', '', '- 515 + 525: 2 buses; 515 alone 2 (with a ghost departure from Zlín), and 525 would need a second bus for its fifth trip.', '- 822955 + 823955 + 824955: one hourly coach of three licences, no change of line.', '',
 '## Checks', '']
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n' + open(os.path.join(ROOT, 'authoring', 'method_checks_1222.txt'), encoding='utf-8').read())
print('written', len(out), 'lines'); print('\n'.join(x[:330] for x in out if x.startswith('| ')))
