"""The line designs of the Most · Litvínov (city) page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed 28 Dec 2026 on the timetable of Tuesday 12 January 2027 (registers/ULK/briefs, kb/rules/city-fleet-sheets.md): each line at its own busiest two hours of the
afternoon; the lines with single irregular trips over 12:00-20:00. The reasoning is in method-check-2026-12-22.md. Edit and rerun scripts/run.py --audits.

A leg is built from real trips: seg(line, 'H:MM', from, to) is a piece of the trip that leaves its first stop at that time; run(...) joins the
pieces into one leg, with their stops and their running time, so the stop list is always the road of the trips named in the call.
The trips are those of data/derived/trips.json: trams cut at Litvínov, nádraží, the bus of the tram trips as NAD (config.closure)."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def S(key):
    """a full stop name, or the only stop that contains the key"""
    if key in ALL: return key
    hit = [s for s in ALL if key in s]; assert len(hit) == 1, (key, hit); return hit[0]
def seg(L, at, fr=None, to=None):
    """a real trip of line L that leaves its first stop at `at` (cut to fr .. to): (stops, times)"""
    hit = [t for t in T[L] if lib.hm(t['dep']) == at and (fr is None or t['S'][0] == S(fr))]
    assert len(hit) == 1, (L, at, [(t['S'][0], t['S'][-1]) for t in hit]); t = hit[0]; s, m = t['S'], t['times']
    j = len(s) - 1 - s[::-1].index(S(to)) if to else len(s) - 1
    return s[:j + 1], m[:j + 1]
def tail(sg, fr):
    """the piece from stop fr on"""
    i = sg[0].index(S(fr)); return sg[0][i:], sg[1][i:]
def ins(stops, after, *new, last=False):
    """a stop list with stops put in after `after` (last: after its last pass, on a road that comes by twice)"""
    i = len(stops) - 1 - stops[::-1].index(S(after)) if last else stops.index(S(after)); return stops[:i + 1] + [S(x) for x in new] + stops[i + 1:]
def run(lines, at, sg, **k):
    """one leg over a real trip. `lines` = lines whose trips are read on it, the number shown first"""
    st, tm = list(sg[0]), list(sg[1]); d = dict(fr=st[0], to=st[-1], lines=lines, stops=k.pop('stops', st), rt=k.pop('rt', tm[-1] - tm[0]))
    if at is not None: d['at'] = at if isinstance(at, list) else [at]
    for x in ('via', 'notvia'):
        if x in k: k[x] = [S(v) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x])
    if at is None and 'knot_at' not in k: d['untimed'] = True
    d.update(k); return d
def sim(name, every, why, *legs, window=('14:00', '16:00')): return dict(name=name, every=every, legs=list(legs), why=why, window=list(window))
def line(L, core, note, *sims, anchor='14:30'): LINES[L] = dict(core=[S(x) for x in core], note=note, sim=list(sims), anchor=anchor)

M, LI = 'Most, ', 'Litvínov, '
NA, OD, N1, DP, VEL = M + 'nádraží', M + 'Obchodní dům PRIOR', M + '1. náměstí', M + 'Dopravní podnik', M + 'Velebudická'
LN, CH, CIT, POL = LI + 'nádraží', LI + 'Záluží, CHEMOPETROL', LI + 'Citadela', LI + 'poliklinika'
JAN, LIB, OSK, CSA, KRI = LI + 'Janov, otočka', 'Lom, Loučná, Libkovická', 'Osek, Kolonie', 'Lom, Československé armády', LI + 'Křížatky'
W15, W13 = ('15:00', '17:00'), ('13:00', '15:00')

# ================================================================================================ trams
CLOSED = 'Until the works in Litvínov end in summer 2027 the trams turn at nádraží and buses go on to Citadela (Tram bus Litvínov); then this line runs to Citadela again.'
line('001', [DP, N1, OD, CH, LN],
 'Tram 1, the shift tram of the Chempark: at the shift change (13:08 to 15:08 from Dopravní podnik, back 13:05 to 15:35) nine trams each way, mostly 15 minutes apart, otherwise only in the morning. Here one '
 'coupled pair runs every hour on the minutes of the shift. The first five real trams start at Velebudická and the first two go back there; 2 serves that road. ' + CLOSED,
 sim('Tram 1', 60, 'From Litvínov the pair leaves 2 minutes later than the real tram, so it has time to turn.',
     run(['001'], '15:08', seg('001', '15:08')), run(['001'], '14:37', seg('001', '14:35', LN)), window=W13), anchor='13:30')
line('002', [NA, OD, N1, DP, VEL],
 'Tram 2 across Most, every 15 minutes from 4:35 to 19:22, then every 30. At Velebudická the tram goes round the loop and leaves a minute after it comes, as in the timetable. '
 'Velebudická škola is served only towards Velebudická.',
 sim('Tram 2', 15, '', run(['002'], '15:05', seg('002', '15:05')), run(['002'], '15:07', seg('002', '15:07')), window=W15), anchor='15:30')
line('003', [NA, M + 'Souš', CH, LN],
 'Tram 3 runs only in the morning, every 15 minutes (from Most 5:00 to 6:30, from Litvínov 5:05 to 6:05), and is typed with those minutes; in the game it runs all day. It is the only tram on the road by '
 'Chomutovská. ' + CLOSED,
 sim('Tram 3', 15, 'From Litvínov it leaves 2 minutes later than the real tram, so it has time to turn.',
     run(['003'], '5:30', seg('003', '5:30')), run(['003'], '5:37', seg('003', '5:35')), window=('5:00', '6:15')), anchor='5:30')
line('004', [DP, N1, OD, CH, LN],
 'Tram 4, the main line Most – Litvínov, every 15 minutes from 4:17 to 19:32, then every 30. ' + CLOSED,
 sim('Tram 4', 15, 'From Litvínov it leaves 2 minutes later than the real tram, so it has time to turn and the bus from Citadela is there before it.',
     run(['004'], '15:02', seg('004', '15:02')), run(['004'], '15:01', seg('004', '14:59')), window=W15), anchor='15:30')
line('NAD', [LN, POL, CIT],
 'The bus that runs instead of the trams between Litvínov, nádraží and Citadela until summer 2027; delete it when the trams go to Citadela again. The timetable prints it as a part of the trips of '
 'trams 1, 3 and 4, and it has no number of its own. It stops at náměstí Míru, where the trams have 9. května. Every typed tram of 4 '
 'and of 1 has its bus: it leaves nádraží 2 minutes after the tram has come and is there 2 minutes before the next one leaves. The '
 'buses of tram 3, only in the morning, are not typed.',
 sim('Tram bus Litvínov 4', 15, 'For tram 4.', run(['NAD'], '15:01', seg('NAD', '14:59')), run(['NAD'], '15:06', seg('NAD', '15:06')), window=W15),
 sim('Tram bus Litvínov 1', 60, 'For tram 1.', run(['NAD'], '14:37', seg('NAD', '14:35')), run(['NAD'], '14:27', seg('NAD', '14:27')), window=W13), anchor='15:30')

# ================================================================================================ Most: buses
line('005', [NA, OD, N1, M + 'Okružní SHELL', M + 'Zázvorová'],
 'Bus 5 goes in turn to Okružní Shell and to Zázvorová, each every 30 minutes from about 13:20 to 17:50, so the road from nádraží to 18. základní škola has a bus every 15 minutes. '
 'Before and after there is one every 30 minutes. The 19:22 goes on to Vtelno, Na Gruntě, where 25 runs until 19:25.',
 sim('MHD Most 5 Okružní', 30, '', run(['005'], '15:07', seg('005', '15:07')), run(['005'], '15:10', seg('005', '15:10')), window=W15),
 sim('MHD Most 5 Zázvorová', 30, '', run(['005'], '15:22', seg('005', '15:22')), run(['005'], '15:24', seg('005', '15:24')), window=W15), anchor='15:30')
line('009', [DP, M + 'Čepirohy, okály'],
 'Bus 9, a round from Dopravní podnik by Čepirohy and Pionýrů, 9 minutes. The real one leaves at 12:01, 13:01, 14:01, 14:46, 15:46, 16:16, 17:01, 18:01 and 19:01; here every '
 '45 minutes, on the minute at 14:01, 14:46, 16:16 and 17:01.',
 sim('MHD Most 9', 45, 'One round: Dopravní podnik – Čepirohy, okály – Dopravní podnik.', run(['009'], '14:01', seg('009', '14:01'), core_to=M + 'Čepirohy, okály'), window=('14:00', '18:00')), anchor='14:30')
OB, ZLA, RUD, KOU = 'Obrnice, sídliště', 'Obrnice, České Zlatníky', M + 'Rudolice, náměstí', 'Obrnice, koupaliště'
b1, b2 = seg('010', '13:48', OB), seg('010', '15:34', OB)
line('010', [NA, M + 'Rudolice, rozcestí', RUD, OB],
 'Bus 10 Most – Obrnice, 16 trips each way between 12:00 and 20:00 at uneven minutes. The real buses go straight, by Rudolice, náměstí (about every second one), by České Zlatníky '
 '(six to Obrnice, three back) or by both. Here one line goes by České Zlatníky every hour and one by Rudolice, náměstí every 30 minutes, so three buses leave Most every hour, as between '
 '13:26 and 15:41. The 13:30 is a school trip from Velebudice, škola.',
 sim('MHD Most 10 Zlatníky', 60, 'On the minutes of the real 13:26, 14:26, 16:26, 18:26 and 19:26 from Most and 13:48 from Obrnice.',
     run(['010'], '14:26', seg('010', '14:26')), run(['010'], '13:48', b1), window=('12:00', '20:00')),
 sim('MHD Most 10 Rudolice', 30, 'On the minutes of the real 12:11, 13:41, 14:11, 14:41, 15:11, 15:41 and 17:11 from Most and 15:34 and 17:34 from Obrnice.',
     run(['010'], '15:41', seg('010', '15:41')), run(['010'], '15:34', b2), window=('12:00', '20:00')), anchor='14:30')
OBR, DUK = M + 'Komořany, Obránců míru', M + 'Komořany, DUK'
# out: the road of the 6:00, the only trip from nádraží to the Chempark with DUK and Obránců míru; back: the 15:21 with DUK put in as on the 18:05 from Obránců míru, 2 minutes more
o12, z12 = seg('012', '6:00', NA), seg('012', '15:21')
line('012', [NA, OD, M + 'Souš, Matylda', OBR, CH],
 'Bus 12, the works line Most – Komořany – Dolní Jiřetín – Chempark, here every 30 minutes as at the end of the shift. The real ones leave the Chempark at 13:21, 14:26, 14:51, 15:21, 15:51, 17:21 '
 'and 18:31. To the Chempark they leave nádraží at 12:44, 13:19, 13:58, 14:38, 15:08, 16:34 and 17:59. All go round by Obránců míru and by DUK here; most real ones go by Obránců míru, four stop at DUK. Four real '
 'trips start at Dopravní podnik, on the road of 17 and 30. Single trips end in Komořany or start there: 16:54 from nádraží, 14:05, 14:10 and 18:05 back, and a 14:10 to '
 'Dolní Jiřetín.',
 sim('MHD Most 12', 30, '', run(['012'], '14:38', o12), run(['012'], '15:21', z12, stops=ins(z12[0], M + 'Komořany', DUK, last=True), rt=39), window=('13:55', '15:55')), anchor='14:25')
line('016', [NA, OD, M + 'Městský hřbitov', M + 'Jezero Most'],
 'Bus 16 from nádraží by the centre to the cemetery and back, every 30 minutes. Every second one starts and ends at Jezero Most, until 16:31; after that only the one from nádraží '
 'runs, about every hour.',
 sim('MHD Most 16', 60, 'One round: nádraží – Městský hřbitov – nádraží.', run(['016'], '15:11', seg('016', '15:11'), core_to=M + 'Městský hřbitov', starts=True), window=W15),
 sim('MHD Most 16 Jezero Most', 60, 'One round: Jezero Most – nádraží – Městský hřbitov – nádraží – Jezero Most.', run(['016'], '15:31', seg('016', '15:31'), core_to=M + 'Městský hřbitov'), window=W15), anchor='15:30')
line('017', [DP, N1, OD, M + 'Zahražany', M + 'Luna'],
 'Bus 17, a round from Dopravní podnik through the centre to Zahražany and back, every 15 minutes from 5:13 to 18:28, then every 30. A school trip starts at Československé armády at 13:40.',
 sim('MHD Most 17', 15, 'One round, 42 minutes.', run(['017'], '15:13', seg('017', '15:13'), core_to=M + 'Zahražany'), window=W15), anchor='15:30')
line('020', [NA, OD, M + 'Nemocnice', M + 'Muzeum'],
 'Bus 20 nádraží – centre – Nemocnice – Zahražany – Muzeum, every 30 minutes from 13:20 to 17:45, every hour around midday and in the evening. With 22 there is a bus every 15 minutes from nádraží to '
 'Pod Resslem. The 13:35 starts at Československé armády, and in the evening the buses turn at Gymnázium or there.',
 sim('MHD Most 20', 30, '', run(['020'], '15:15', seg('020', '15:15')), run(['020'], '15:20', seg('020', '15:20')), window=W15), anchor='15:30')
line('022', [NA, OD, M + 'Nemocnice', M + 'Souš, Matylda'],
 'Bus 22 nádraží – centre – Nemocnice – Souš, Matylda, every 30 minutes from 13:00 to 18:00, every hour around midday and in the evening. From nádraží it leaves halfway between the buses of 20.',
 sim('MHD Most 22', 30, '', run(['022'], '15:00', seg('022', '15:00')), run(['022'], '15:04', seg('022', '15:04')), window=W15), anchor='15:30')
line('025', [M + 'Báňská', N1, VEL, M + 'Vtelno, Na Gruntě'],
 'Bus 25 Báňská – centre – Velebudice – Vtelno, every 30 minutes from 13:28 to 19:25, every hour around midday.',
 sim('MHD Most 25', 30, '', run(['025'], '15:28', seg('025', '15:28')), run(['025'], '15:25', seg('025', '15:25')), window=W15), anchor='15:30')
line('030', [NA, M + 'Krym', N1, OD, M + 'Nemocnice'],
 'Bus 30, the busiest one: a round from nádraží by Krym, Kahan and the centre to Nemocnice and back, every 7 or 8 minutes from 5:51 to 18:06, then every 15. It does not go to Jezero Most in '
 'winter; 16 does.',
 sim('MHD Most 30', 15, 'One round, 50 minutes. Two departures in 15 minutes, 7 and 8 apart.', run(['030'], ['15:06', '15:13'], seg('030', '15:06'), core_to=M + 'Nemocnice'), window=W15), anchor='15:30')
SAB, ALT, DOM, NEM, HRA, HV = 'Havraň, Saběnice', M + 'Čepihory, areál ALTAMEX', 'Bylany, DOMES', 'Malé Březno [MO], Nemilkov, rozcestí 1.0', M + 'Čepihory, Hrabák', 'Havraň, škola'
o31, z31 = seg('031', '17:05', NA), seg('031', '18:18', 'Havraň, JOSEPH II')
line('031', [NA, OD, DP, ALT, 'Havraň', 'Havraň, JOSEPH II'],
 'Bus 31 to the industrial zone JOSEPH near Havraň, four trips each way between 12:00 and 20:00 for the shifts: from Most 13:05, 14:05, 16:05 and 17:05, back 14:13, 14:37, 16:39 and '
 '18:18. Here every 2 hours. Single real buses also call at Saběnice (14:05 and 16:05, only on the way out), ALTAMEX (17:05) and Bylany, DOMES (14:37 and 18:18, only on the '
 'way back). Here every bus calls at ALTAMEX and Saběnice on the way out and at DOMES and ALTAMEX on the way back, so it takes 8 minutes longer to JOSEPH and 6 back. Two short trips from ALTAMEX, 14:18 and 18:18, are not modelled.',
 sim('MHD Most 31', 120, '', run(['031'], '17:05', o31, stops=ins(o31[0], HV, SAB), rt=36), run(['031'], '18:18', z31, stops=ins(z31[0], DOM, ALT), rt=34), window=('12:00', '20:00')), anchor='14:30')

# ================================================================================================ Litvínov: buses
NB = 'The real buses stand 3 minutes at Litvínov, nádraží. In the game they don\'t, so there is more time at the ends than the 1 minute shown. From Osek it leaves a minute before the real bus (:01, :31).'
line('013', [JAN, LN, CIT, LIB, OSK, CSA, KRI],
 'Bus 13 across Litvínov: Janov – Hamr – nádraží – Citadela – Loučná, every 15 minutes both ways. Beyond Loučná the buses go in turn to Osek, to Lom, Československé armády, or no further. '
 'So there are three Simutrans lines; together they leave Janov, otočka every 15 minutes. The real ones go to Osek every 30 minutes from 13:13 to 14:43 and once more at 15:43 and '
 '17:13, to Lom, Československé armády once an hour, and from Janov on to Křížatky four times (12:28, 14:28, 15:58, 17:28 from otočka). Before 13:00 every second bus turned at Koldům.',
 sim('MHD Litvínov 13 Osek', 30, NB, run(['013'], '14:43', seg('013', '14:43', JAN), rt=45), run(['013'], '15:00', seg('013', '15:01', OSK), window=['13:45', '15:45']), window=('13:00', '15:00')),
 sim('MHD Litvínov 13 Lom', 60, '', run(['013'], '14:28', seg('013', '14:28', JAN)), run(['013'], '14:14', seg('013', '14:14', CSA)), window=('13:00', '19:00')),
 sim('MHD Litvínov 13 Křížatky', 60, 'Loučná – Janov – Křížatky and back.',
     run(['013'], '13:57', seg('013', '13:57', LIB), core_to=JAN, notvia=[OSK, CSA]),
     run(['013'], None, seg('013', '14:47', KRI), knot=JAN, knot_at=['14:58'], knot_rt=11, notvia=[OSK, CSA]), window=('13:00', '19:00')), anchor='13:30')
MOS = 'Horní Jiřetín, Mostecká'
line('014', [LN, LI + 'Hamr, škola', LI + 'Janov, Janovská', 'Horní Jiřetín, Černice, otočka', MOS],
 'Bus 14 Litvínov – Hamr – Horní Jiřetín, every 30 minutes from 13:01 to 17:01, every hour around midday and in the evening. Černice has a bus once an hour each way: one bus goes '
 'there on the way back, the other on the way out, so there are two Simutrans lines. At Mostecká the bus leaves a minute after it comes, as in the timetable.',
 sim('MHD Litvínov 14', 60, 'Straight to Mostecká, back by Černice.', run(['014'], '15:01', seg('014', '15:01')), run(['014'], '15:26', seg('014', '15:26')), window=('14:30', '16:30')),
 sim('MHD Litvínov 14 Černice', 60, 'By Černice to Mostecká, straight back.', run(['014'], '15:31', seg('014', '15:31')), run(['014'], '15:03', seg('014', '15:03')), window=('14:30', '16:30')), anchor='15:00')
line('015', [LN, LI + 'Hamr, škola', LI + 'Janov, nákupní centrum'],
 'Bus 15, a round Litvínov, nádraží – Hamr – Janov, nákupní centrum and back, every 15 minutes, but only from 13:35 to 16:05 and in the morning.',
 sim('MHD Litvínov 15', 15, 'One round, 28 minutes.', run(['015'], '14:35', seg('015', '14:35'), core_to=LI + 'Janov, nákupní centrum'), window=('13:30', '15:30')), anchor='14:00')
line('023', [LN, POL, 'Meziboří, náměstí 8. května', 'Meziboří, městský úřad'],
 'Bus 23 to Meziboří and back, every 15 minutes until 19:00. From 4 January to 26 September 2027 it starts and ends at Litvínov, nádraží instead of poliklinika and goes by 9. května; '
 'it is typed so. When that ends, cut the line back to poliklinika; then one round takes 18 minutes.',
 sim('MHD Litvínov 23', 15, 'One round: nádraží – poliklinika – Meziboří – poliklinika – nádraží, 25 minutes.', run(['023'], '15:00', seg('023', '15:00'), core_to='Meziboří, městský úřad'), window=W15), anchor='15:30')
line('027', [LN, LI + 'Šumná, konečná'],
 'Bus 27 to Šumná, four trips each way between 12:00 and 20:00: 13:35, 14:52, 15:52 and 17:52, back 13:45, 15:02, 16:02 and 18:15. Here every hour with the same one bus.',
 sim('MHD Litvínov 27', 60, '', run(['027'], '14:52', seg('027', '14:52')), run(['027'], '15:02', seg('027', '15:02')), window=('14:30', '16:30')), anchor='15:00')
TRI = 'Horní Jiřetín, Triola'
line('028', [CH, MOS, TRI, 'Horní Jiřetín, Černice, otočka'],
 'Bus 28, the shift bus Chempark – Horní Jiřetín. The afternoon has three trips with one bus, all typed: 14:25 to Triola, 14:43 back at once, and 15:25 by Černice to rozcestí. The other '
 'five run between 4:55 and 7:08.',
 sim('MHD Litvínov 28', 480, 'At rozcestí everyone gets off and the bus goes back empty.',
     run(['028'], '14:25', seg('028', '14:25'), only=['14:25']), run(['028'], '14:43', seg('028', '14:43'), lay=0), run(['028'], '15:25', seg('028', '15:25'), only=['15:25']),
     dict(fr='Horní Jiřetín, rozcestí', to=CH, lines=['028'], untimed=True, rt=20, stops=['Horní Jiřetín, rozcestí', CH], note='empty'), window=('14:00', '16:00')), anchor='14:30')

c['lines'] = LINES
c['unmodelled'] = {
 '840': 'The night tram, four trips between 23:18 and 3:51. Every stop is on 2, 3 or 4 and the tram bus.',
 '008': 'Single trips for the industrial zone, 3 minutes long: 14:40, 17:30 and 18:10 in the afternoon. The regional buses 501 and 524 stop there every hour both ways.',
 '018': 'Extra buses after school beside 30, only on school days and only one way: Obchodní dům PRIOR 14:08 to 15:38, every 15 minutes. Every stop is on 30.',
 '021': 'Four works trips to the Chempark at 5:03 and 6:03 from Loučná and Janov.',
 '050': 'One school trip at 7:25.', '051': 'One school trip at 7:17.', '053': 'Two school trips at 7:15 and 7:24. The stop 10. základní škola has only 51 and 53, no bus in the afternoon.',
 '060': 'The school line of Litvínov: in the afternoon 13:15 and 14:00 from základní škola Podkrušnohorská to Janov, and 13:19 and 14:04 from Hamr, škola to nádraží. Základní škola Ruská has school buses in the morning only. '
        'Every other stop is on 13, 14 or 15.'}
c['coverage_exceptions'] = {
 LI + 'Jiráskova': 'Bus 8 only, single trips. The regional buses 501 and 524 stop there every hour.',
 LI + 'průmyslová zóna': 'Bus 8 only, single trips. The regional buses 501 and 524 stop there every hour.',
 LI + 'základní škola Podkrušnohorská': 'School trips only, 13:15 and 14:00; Citadela is the next stop.',
 'Horní Jiřetín, rozcestí 0.2': ''}
c['coverage_exceptions'].pop('Horní Jiřetín, rozcestí 0.2')
c['owner_checks'] = [
 ['001', 'One coupled pair every hour. At the shift change the real line has four trams an hour, nine each way between 13:00 and 15:40.', 'Every 15 minutes with the same first minutes, 4 pairs; its tram bus every 15 minutes too, one bus more.'],
 ['003', 'It runs all day in the game, really only from 5:00 to 6:30. Once an hour it runs together with tram 1 between Souš and Litvínov, and both stand at Litvínov, nádraží from :35 to :37, so two trams need room there.', 'Leave it out, 3 trams less; then no tram uses the road by Chomutovská.'],
 ['004', 'From Litvínov, nádraží 2 minutes later than really, with 4 trams.', 'On the real minutes (:14, :29, :44, :59) with 5 trams, which then stand 15 minutes at nádraží.'],
 ['NAD', 'Tram 1 has a bus of its own, which stands 42 minutes at Citadela.', 'Without it, one bus less; from tram 1 to the bus of tram 4 it is 11 minutes, the other way 8.'],
 ['009', 'Every 45 minutes: four of the nine real trips are on the minute, the other five 15 minutes off.', 'Every 60 minutes at :01, also one bus, on the minute at 12:01, 13:01, 14:01, 17:01, 18:01 and 19:01, but one trip fewer than really between 12:00 and 20:00.'],
 ['010', 'Three buses an hour, as at the busiest time; between 12:00 and 20:00 that is 24 trips each way for 16 real ones. Four real ones from Most (:56) are 15 minutes off, the other twelve are on the minute; from Obrnice the 13:19 is 15 minutes off, the others up to 13.',
  'Both lines every hour, together every 30 minutes (Rudolice :56 from Most, :19 from Obrnice), one bus less; then four buses run for six between 13:15 and 15:15.'],
 ['012', 'Every 30 minutes, as from 14:26 to 15:51 from the Chempark; between 12:00 and 20:00 that is 16 trips each way for seven real ones over the whole road. From the Chempark the real ones are up to 10 minutes off, from nádraží up to 11.',
  'Every 60 minutes, nádraží :03 and Chempark :21, with 2 buses; then the 14:51 and the 15:51 are missing.'],
 ['018', 'Left out: seven extra buses after school from Obchodní dům PRIOR to 14. základní škola, 14:08 to 15:38, on school days only.', 'A line every 15 minutes one way, back empty, 2 buses.'],
 ['013', 'Osek has a bus every 30 minutes, as from 13:13 to 14:43; between 12:00 and 20:00 the real line has six there and seven back.', 'Osek every hour (:43) and a fourth line Janov – Loučná every hour (:13), one bus more.'],
 ['013', 'Křížatky has a bus every hour; the real line has four each way between 12:00 and 20:00.', 'Two lines every 120 minutes, one to Křížatky and one only to Janov, one bus each.'],
 ['027', 'Every hour, eight trips each way for four real ones, because the one bus has the time. The first pair (13:35, back 13:45) is 17 minutes off, the 18:15 back 13.', 'Every 120 minutes at 12:52, 14:52, 16:52 and 18:52, also one bus; then only the 14:52 is on the minute.'],
 ['031', 'Every 2 hours. From Most the 13:05 and 17:05 are on the minute, the 14:05 and 16:05 an hour off; from JOSEPH the 14:13 and 18:18 are within 5 minutes, the 14:37 and 16:39 19 and 21 off.',
  'Every hour with 2 buses, :05 from Most and :18 from JOSEPH: from Most all four are on the minute, from JOSEPH nothing changes; that is eight trips each way for four real ones. '
  'Or every 90 minutes with one bus, 13:05, 14:35, 16:05 and 17:35 from Most and 13:48, 15:18, 16:48 and 18:18 from JOSEPH: from Most the 13:05 and 16:05 are on the minute, the 14:05 and 17:05 '
  '30 minutes off; from JOSEPH the 18:18 is on the minute, the 14:13, 14:37 and 16:39 are 25, 41 and 9 minutes off; that is five trips from Most and six from JOSEPH.']]
c['network_state'] = [
 ['in', 'Trams end at Litvínov, nádraží until summer 2027', 'The track to Citadela is being rebuilt. A bus without a number runs there (Tram bus Litvínov). When the trams go to Citadela again, 1, 3 and 4 run to Citadela and the two tram bus lines are deleted.'],
 ['in', 'Bus 23 to Litvínov, nádraží from 4 January to 26 September 2027', 'The bus loop at poliklinika is closed.'],
 ['in', 'Timetables valid from 13 December 2026, read on Tuesday 12 January 2027', 'Bus 23 has its own from 4 January.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))
