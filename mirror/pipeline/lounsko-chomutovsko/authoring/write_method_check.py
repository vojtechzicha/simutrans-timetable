"""method-check-2026-12-22.md: per public line the real trips 12:00-20:00 each way, what is typed each way, buses, what is off and why, and the hand decision.  python3 -X utf8 authoring/write_method_check.py   after run.py and measure.py.
--table prints the table for the report. A direction is the parity of the trip numbers of the export (odd = away, even = back)."""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); TAB = '--table' in sys.argv
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
T = lib.load('trips.json'); S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; M = lib.load('measure.json'); C = lib.CONFIG; lab = lambda L: C['line_labels'].get(L, L); hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
R = {L: [([lib.AL(lib.nm(x)) for x in t['stops']], t['times'], t['sp']) for t in tr] for L, tr in T.items()}; IN = lambda m: 720 <= m < 1200
def parity(L, g):
    v = collections.Counter()
    for st, tm, sp in R[L]:
        i = [st.index(x) for x in g['stops'] if x in st]
        if len(i) > 1: v[sp % 2] += sum(b > a for a, b in zip(i, i[1:])) - sum(b < a for a, b in zip(i, i[1:]))
    return v.most_common(1)[0][0] if v else 1
typed = collections.defaultdict(lambda: [0, 0]); by = collections.defaultdict(list)
for K, x in S.items():
    for y in x['sim']:
        for g in y['legs']:
            for L in g['lines']:
                if y not in by[L]: by[L].append(y)
                if not g['untimed']: typed[L][1 - parity(L, g)] += sum(IN(t) for r in g['real'] for t in range(r, 1440, y['every']))
def clocks(P, r): return ' '.join(':%02d' % v for v in sorted({a % 60 for a in r})) if 60 % P == 0 else ' '.join(hm(t) for t in range(720, 1200) if t % P in r)
def sh(s): p = s.split(', '); return p[0] if len(p) == 1 or p[-1] in ('autobusové nádraží', 'náměstí', 'autobusová stanice') and p[0] not in ('Klášterec nad Ohří',) else p[-1] if len(p) > 1 else s
D = {  # the hand decision of every line
 '526001': 'One bus alternates between two roads, as the real one: circuit of four rows every 160, three rounds on each road. Two plain lines would need two buses; one road for all would leave either U Nádraží or Pošta without this line.',
 '526002': 'Seven trips each way: every 60 (every 80 gives six). U Hřbitova put into both rows, 2 to 3 minutes.',
 '526003': 'Exact. Both buses leave Jungmanova (the school); the 15:50 starts at koupaliště really. Back extended from koupaliště to Jungmanova by 2 minutes so that no empty run is needed.',
 '527356': 'Eight loops: every 60, set to the train U2 (in :53) and U51 to Ústí (out S:37) instead of the mean of the real minutes.',
 '527357': 'Shift bus. The 14:47 7 minutes and the 15:37 2 minutes later, else two buses.',
 '565001': 'Pairs of ends: town 10/11 with Obora 4/4. Every 60 in the town and every 120 to Obora from EPL, 12 each way. Obora in the even hours: its real trips lie around 14:00 - 15:00.',
 '565002': '15/12: two lines every 60 (EPL and Vršovice). The loop by Cítolibská and the end at Březno, rozcestí skanzen (one bus a day each) go into the first one, at no extra bus. Vršovice :33 / :04 leaves 1 to 2 minutes at the slowest real running times (30 and 28), 5 at the usual ones.',
 '565003': '4 out, 9 back: every 60 both ways. With line 2 on the same road 24 typed against 19 and 21 real.',
 '566001': 'The licence is a Žatec town line (all its stops are in Žatec), not Louny. 11/11: every 60 to Bezděkov and every 120 by Velichov, set to R25. STOP SHOP, Záhoří and Mostecká are in the rows.',
 '566002': 'Žatec, as 566001. Three loops to SEPAP, exact, one row.',
 '560': 'Real minutes; only the 13:44 is 10 minutes off.', '561': 'Real minutes; the last bus back runs to Chomutov.',
 '565': 'Read at Chomutov: one bus an hour each way, a different end each time. Even hours from Most and all of its trips: one line Most - Radonice every 120 (3 buses; to Chbany only it would need 2, but the Radonice trip and the road Chbany - Libědice would be typed nowhere). '
        'Between them Chbany every 120 (Vysoká Pec 12:08, Chbany 13:08: the 13:06, 17:06 and 19:13 from Chbany within 5 minutes, one bus), Nechranice and Tušimice exact every 480. 11 each way for 11. The 17:42 Chomutov - Vysoká Pec is the 17:35 of 565 Chbany. Komořany works: on 732 Komořany. Litvínov 17:27 is on 732. The slowest real trips to Chbany and back take 63 to 66 minutes because they stand 5 to 8 minutes at Chomutov; without that 3 and 5 minutes are spare.',
 '568': 'Six trips each way, five of them hourly: every 60, two buses. Jirkov 5 minutes earlier, Chomutov 2 minutes later than the usual real minute, else three buses.',
 '569': '5/4: every 90, one bus (every 60 needs two and types 8). Its phase keeps it apart from town line 317 (Chomutov - Jirkov page, every 90 too) and 732 at Přečaply.',
 '570': 'Shift traffic: exact, two lines for the two ends. The Jirkov buses are 240 apart both ways, so one value each on every 240.', '578': 'Real minutes, hourly.',
 '580': '4/3 on two roads, two buses as in reality. By Kadaň and straight back every 180: 14:15, 15:13 and 18:13 exact, the 17:10 leaves at 17:15, the 12:13 is a ghost. The shift bus by Verne exact, every 480. One line every 120 for both would need one bus, but it takes 23 minutes longer back and Vernéřov loses its two buses to Chomutov.',
 '582': 'Two trips each way, exact.', '586': 'Every 120; the fourth bus out is the 19:03 of 587. Kryštofovy Hamry in both rows.', '587': 'Real minutes, hourly.',
 '588': 'Every 120; the last pair (18:38, 19:24) is bent by up to an hour. Czech part only.', '590': 'Real minutes, hourly. Czech part only; version 1008 (diversion in Annaberg to 30 June 2027).',
 '591': 'Read at Kadaň: Perštejn and Okounov in turn, each every 120 on the real minutes with one bus; the Kadaň - Klášterec buses by Verne exact, with the 13:30 and 14:26 moved by 1 and 5 minutes (one bus instead of two). From Okounov by Vernéřov, as the 13:36 and the 19:31 run; the 15:36, which goes by Verne, has its Klášterec - Kadaň part as the 16:00 of 591 Verne (the 15:30 out is a ghost), no extra bus. Vernéřov to Kadaň 8 for 7, IP Verne to Kadaň 4 for 4; the 17:56 from Verne is the 18:20.',
 '593': 'Three trips each way on a two-hour pattern: every 120 (the 18:12 is a ghost) instead of six values every 480; the minutes are the same.',
 '598': 'Every 120 the whole way; two of four real buses turn at Vilémov.', '599': '5/5 at the same minute of the hour: every 60 keeps them and the half hour to 578; every 90 (one bus) would run together with 578 every third hour.',
 '702': 'Real minutes, hourly.', '703': 'The shift bus runs through from Třebívlice, so it is typed the whole way: every 240, exact from Triangle-jih, 2 minutes off from Třebívlice (12:34 and 16:38 are 244 apart). The other four and three trips exact on a line of their own, one ghost back (16:20). An hourly line would double the shift bus four times in eight hours.',
 '704': 'Real minutes; extended to EPL (2 minutes), where one bus each way really starts and ends. Volenice only on call.', '705': 'Hourly on the real minutes; every bus to Telce and to EPL, no extra bus. Kystra in the row out.',
 '716': '5/4: every 90 keeps six of nine minutes, one bus.', '717': 'School bus, exact.', '718': 'Real minutes. Drahomyšl, kaplička on call, on the road.',
 '721': 'Most hourly, Počerady every 120 with one bus, both on their real minutes: Louny - Elna 4 typed for 4 real each way (13:20, 15:20 and 14:07, 16:07, 18:07 exact), Louny - Lenešice 12 typed, 10 and 11 real. Every 60 to Počerady would type 8 for 4 and need two buses.',
 '726': 'Three loops two hours apart: every 120, one value.', '731': 'Shift traffic, exact. The 18:08 ends at the bus station instead of Červený hrádek.',
 '732': 'Hourly on the real minutes; the two extra trips Žatec - Chomutov have no slot of their own, the count holds (8/8). The works at Komořany: a shift line of its own, which also stands for the 13:06 of 565.',
 '733': 'Hourly on the real minutes. Minice and Truzenice in the row out (2 minutes). The two fast buses are single trips, so named, not typed.', '734': 'Real minutes, hourly.',
 '735': 'Two lines, one bus each, as the two real buses. From Žatec every 120: 13:40, 15:40 out and 12:39 (the 12:59 from Bitozeves, škola), 14:39, 16:39 back are the real minutes, the times at Bitozeves, škola and Výškov too; only the 12:30 to Bitozeves, škola has no bus near it. By Nehasice exact, every 480.', '738': 'Exact. Levonice on call is a detour of 3 minutes and has 726: left out.', '739': 'Real minutes, hourly.',
 '741': '4 out, 3 back, half of them only to Nečemice: every 120 the whole way, one bus. The first pair is 55 minutes off; the exact form needs a second bus for the 18:20.',
 '743': 'Every 120 on the real minutes, by Letov (its only line towards Podbořany); Očihov has 764. The Libořice bus after school exact out, 24 minutes earlier back (one bus instead of two).',
 '744': 'Every 120 on the real minutes, by Milčeves and Bílenec. 15:28 + 16:00 is one trip in two pieces. The buses after school change number in Žatec (745 in, 744 out), which saves one bus against the lines apart. The 19:00 from Podbořany is two more rows of 744 + 745: that bus is free from 15:29 to 22:33; it is back at 20:24 (the 19:40 from Blatno is a ghost).',
 '745': 'One circuit of four rows every 120, each on one value; Pražská 3 minutes earlier, else three buses. Libyně in two of the rows.',
 '750': 'Real minutes.', '751': 'Every 120; extended to Kadaňský Rohozec (one real bus) in the time the bus stands at Radonice. The Radonice - Libědice shuttle has no slot: 565 passes 15 and 8 minutes from it.',
 '752': 'Exact; both back by Žabokliky, whose only bus it is.', '755': 'Exact.', '762': 'Exact.', '764': 'Three out, two back on a two-hour pattern: every 120.', '766': 'Every 120; Kralovice 2 minutes earlier, else two buses.',
 '767': 'Exact, four rows: the two roads in turn, so that Skytaly and Vrbička keep a bus each way.', '768': 'One bus alternates between two ends every hour: circuit of four rows every 120.',
 '152101': '7 out, 5 back: by Most and straight, each every 120, 8 each way, six coaches as in reality. Back from Chomutov every hour, four of the five real minutes exact.', '156100': 'One coach a day each way, exact but for 6 minutes at Žatec (one coach instead of two).',
 '421530': 'One coach a day each way in the afternoon, exact, every 480 with one coach: 25 minutes at Chomutov, back at Zličín at 20:03 for the 23:40. Neither 152101 (Florenc, by Most or straight from Louny, not by Postoloprty and Žatec) nor 156100 (Hradčanská, ends at Žatec, another operator) has a row it could run on. The morning pair Praha 6:40, Žatec 8:25 is only named.'}
out = []; rows = []
tot = collections.Counter()
for L in sorted(T, key=lambda L: (len(L) > 3, L)):
    r = [sum(IN(t['dep']) for t in T[L] if t['sp'] % 2 == p) for p in (1, 0)]
    if L not in S: continue
    ty = typed[L]; ms = [t for t in M[L]['trips']]; off = [t for t in ms if t['dev'] is not None and t['dev'] > 5]; no = [t for t in ms if t['dev'] is None]
    one = L in ('527356', '566002', '726')
    for y in S[L]['sim']:
        tot['sim'] += 1; tot['buses'] += y['need']; tot['rows'] += len(y['legs']); tot['val'] += sum(len(g['set']) for g in y['legs'] if not g['untimed']); tot['480'] += y['every'] == 480
        rows.append((lab(L), y['name'], y['every'], ' / '.join(f"{sh(g['fr'])} {clocks(y['every'], g['real'])}" for g in y['legs'] if not g['untimed']), y['need'], f'{r[0]}' + ('' if one else f' / {r[1]}'), f'{ty[0] + (ty[1] if one else 0)}' + ('' if one else f' / {ty[1]}')))
    out += [f'## {lab(L)}  ({", ".join(C_["lics"]) if (C_ := lib.load("line_class.json")[L]) else ""})', '',
            f'Real 12:00–20:00: {r[0]} away, {r[1]} back. Typed: {ty[0]} away, {ty[1]} back.', '']
    out += [f"- **{y['name']}**, every {y['every']}, {y['need']} bus{'es' if y['need'] > 1 else ''}: " + '; '.join((f"{g['fr']} → {g['to']} {clocks(y['every'], g['real'])} ({g['rt']} min" + (f", as {lab(g['lines'][0])}" if g['lines'][0] != L else '') + ')') if not g['untimed'] else f"empty {g['fr']} → {g['to']} ({g['rt']} min)" for g in y['legs']) for y in S[L]['sim']]
    out += ['', 'Decision: ' + D[L]]
    if off: out.append('More than 5 minutes from a typed bus: ' + ', '.join(f"{hm(t['dep'])} {sh(t['fr'])} – {sh(t['to'])} ({t['dev']})" for t in off) + '.')
    if no: out.append('On no typed row of the line over its whole road: ' + ', '.join(f"{hm(t['dep'])} {sh(t['fr'])} – {sh(t['to'])}" for t in no) + '.')
    out.append('')
assert set(D) == set(S), set(D) ^ set(S)
head = ['# Lounsko · Chomutovsko: method check', '', f"Timetable of Tuesday 12 January 2027 (export of 21 December 2026). {len(S)} public lines on {tot['sim']} Simutrans lines, {tot['rows']} rows, {tot['val']} typed values, {tot['buses']} buses and coaches, {tot['480']} lines every 480.",
        'Lines typed on other pages: 389 and 708 (Kladensko), 415 and 711 (Berounsko · Rakovnicko). "Away" and "back" are the two directions of the export. A stop on call is not counted as service: Počedělice, Volenice (704), Lipno, Drahomyšl, kaplička (718), Žatec, Milčeves on one trip of 745, Děčany, Lukohořany and rozcestí 0.5 on the 12:34 of 703, Postoloprty, Levonice on the 15:30 of 738.',
        'Guaranteed connections kept: 745 → 743 and 767 → 744 + 745 at Podbořany, 745 → 460345 at Lubenec, 661 ↔ 702 at Libčeves, 706 → 703 at Třebívlice.', '']
if not TAB: open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(head + out)); print(dict(tot), len(S))
else:
    print('| Line | Simutrans line | Every | Minutes at the ends | Buses | Real 12–20 | Typed 12–20 |\n|---|---|---|---|---|---|---|'); prev = None
    for a in rows: print('| ' + ' | '.join([a[0] if a[0] != prev else '', a[1], str(a[2]), a[3], str(a[4]), a[5] if a[0] != prev else '', a[6] if a[0] != prev else '']) + ' |'); prev = a[0]
