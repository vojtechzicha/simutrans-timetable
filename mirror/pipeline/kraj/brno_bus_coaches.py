"""The coaches of "Brno: buses" -> data/brno-bus_coaches.json {card id: card} for adapters/brno-bus.py and brno_bus_spec.py, and
data/brno-bus_coaches_decisions.json.   python3 -I kraj/brno_bus_coaches.py   (18 Dec 2026; the cards redesigned 22 Dec 2026; 031, 063 and 329 added and 380 + 811 moved to Zlínsko the same night)

Reader (18 Dec): CIS JŘ bus export of 11 Dec 2026, the version valid on the day; stops in timetable order with their state code, so a stop
abroad is never taken for a Czech one; customs points are not stops; a trip is placed on the day of its first Czech call; code X = working
days, + = Sundays and holidays. 802 is read from the export of 21 Dec 2026 (a version valid from 17 Dec). Coach rule (owner,
11 Dec 2026): every coach with more than one stop in Czechia is on a sheet; here the coaches the plan gives this page, plus
the foreign coaches with Brno as their last Czech stop that the plan does not know (000031, 000063, 000329; 000038 and 000145 since 28 Dec 2026, their records in registers/STC/2026-12-17/records_cr.txt and registers/_coordinate/register-pages/READ.md; those with no coach recorded for a year or ever, 000446 too, are in ABROAD).

Cards (22 Dec, kb/rules/bus-sheets.md "Simplified cards"): two rows, there and back between the first and last Czech stop, set by hand in
CARDS; the script reads the real departures and days, proves that each slot is a real minute, that both ends have the same rate, that no wait
is under 5 min and that 12:00–20:00 is not thinner than reality, and counts the slots with no real coach inside the coach's own hours.
Real coaches: registers/JMK/2026-12-22/coaches.txt, most often recorded first, one coach on one line. Day: Tue 15 Dec 2026, else the next
day it runs. 101 has no stop in Brno (Vysočina); 391 is dead (LEFT). 802 has another timetable every day it runs and none on a Tuesday: typed
from Thursday, one line per road (road_trips). 031 and 063 are read from a week of January 2027 (NEWYEAR). An object is "in the pak" when the pak file the game loads has it, whatever coaches.txt says; a CZR- one always."""
import collections, csv, datetime as dt, glob, io, json, math, os, re, sys, zipfile, html
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
E = lambda s: html.escape(str(s), quote=True)
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
EXPORT = collections.defaultdict(lambda: '2026-12-11', {'800802': '2026-12-22'})     # licence -> the export it is read from
ZIPS = {x: zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', x, 'JDF_bus.zip')) for x in ('2026-12-11', '2026-12-22')}
HOL = {dt.date(2026, 12, 24), dt.date(2026, 12, 25), dt.date(2026, 12, 26), dt.date(2027, 1, 1)}
ST = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']['brno-bus']
COACH = [l for l in ST['lines'] if l['cls'] == 'long'] + \
        [dict(no=l[3:], lic=[l], op='', name=n, xborder=True, cz=[(t, '', '') for t in ('Plzeň', 'Praha', 'Brno')]) for l, n in (('000031', 'Praha - Roma'), ('000038', 'Praha - Budapest'), ('000063', 'Plzeň - Rachiv'), ('000145', 'Praha - Černovcy'), ('000329', 'Plzeň - Chişinău'))]     # 000329 gives no state codes
WANT = {k for l in COACH for k in l['lic']}
def rows(b_): return list(csv.reader(io.StringIO(b_.decode('cp1250', 'replace').replace(';\r\n', '\n').replace(';\n', '\n'))))
def d8(s):
    try: return dt.date(int(s[4:8]), int(s[2:4]), int(s[:2]))
    except Exception: return None
VER = collections.defaultdict(list); RESTR = {}     # (licence, trip, stop) -> {'(' alighting only, ')' boarding only} (JDF fixed codes 21 / 22)
for x, n in [(x, n) for x, z_ in ZIPS.items() for n in z_.namelist()]:
    try: i = zipfile.ZipFile(io.BytesIO(ZIPS[x].read(n)))
    except zipfile.BadZipFile: continue
    F = {x.lower(): x for x in i.namelist()}
    if 'linky.txt' not in F: continue
    for L in rows(i.read(F['linky.txt'])):
        if L and L[0] in WANT and EXPORT[L[0]] == x:
            ds = [x for x in (d8(c) for c in L[3:] if len(c) == 8 and c.isdigit()) if x and 2000 < x.year < 2100]
            if len(ds) >= 2: VER[L[0]].append((ds[0], ds[1], n, L[1]))
def version(lic, day):
    ok = [v for v in VER.get(lic, []) if v[0] <= day <= v[1]]
    ok.sort(key=lambda v: (-v[0].toordinal(), v[1].toordinal())); return ok[0] if ok else None
def mins(s): return int(s[:2]) * 60 + int(s[2:]) if len(s) == 4 and s.isdigit() else None
def trips(lic, day):
    v = version(lic, day)
    if not v: return None, []
    i = zipfile.ZipFile(io.BytesIO(ZIPS[EXPORT[lic]].read(v[2]))); F = {x.lower(): x for x in i.namelist()}; g = lambda k: rows(i.read(F[k])) if k in F else []
    zst = {r[0]: (','.join(x for x in r[1:4] if x), r[5] if len(r) > 5 else '', r[4] if len(r) > 4 else '') for r in g('zastavky.txt')}
    pk = {r[0]: r[1] for r in g('pevnykod.txt') if len(r) > 1}
    ck = collections.defaultdict(list)
    for r in g('caskody.txt'):
        if len(r) > 6: ck[r[1]].append((r[4], d8(r[5]), d8(r[6]) or d8(r[5])))
    def runs(sp):
        days = [pk.get(x, '') for x in sp[2:12] if x]; days = [x for x in days if x and (x in ('X', '+') or x in '1234567')]
        ok = not days or ('X' in days and day.isoweekday() <= 5 and day not in HOL) or ('+' in days and (day.isoweekday() == 7 or day in HOL)) or str(day.isoweekday()) in days
        T = ck.get(sp[1], []); inr = lambda t: t[1] and t[2] and t[1] <= day <= t[2]
        if any(t[0] == '3' for t in T): return any(inr(t) for t in T if t[0] == '3')
        if any(inr(t) for t in T if t[0] == '2'): return True
        if any(t[0] == '1' for t in T) and not any(inr(t) for t in T if t[0] == '1'): return False
        return ok and not any(inr(t) for t in T if t[0] == '4')
    go = {sp[1]: sp for sp in g('spoje.txt') if len(sp) > 2 and runs(sp)}
    call = collections.defaultdict(list)
    for r in g('zasspoje.txt'):
        if len(r) < 9 or r[1] not in go: continue
        ia, idp = (10, 11) if len(r) >= 15 else (9, 10) if len(r) >= 12 else (8, 9)     # as the tram lib reads JDF 1.8 / 1.10 / 1.11
        a_, d_ = mins(r[ia]) if ia < len(r) else None, mins(r[idp]) if idp < len(r) else None
        if (a_ is None and d_ is None) or r[3] not in zst: continue
        call[r[1]].append((int(r[2]), zst[r[3]][0], a_ if a_ is not None else d_, d_ if d_ is not None else a_, zst[r[3]][1], zst[r[3]][2])); RESTR[(lic, r[1], zst[r[3]][0])] = {pk.get(c, '') for c in r[6:9] if c} & {'(', ')'}
    out = []
    for sp, vv in call.items():
        vv.sort(key=lambda x: x[0] if int(sp) % 2 else -x[0])
        out.append(dict(sp=int(sp), raw=[(s, a, dpt) for _, s, a, dpt, _, _ in vv], cc={s: (c, o) for _, s, _, _, c, o in vv}))
    return v, out
def turned(raw):
    """the timetable's stop order and the direction of the trip disagree (read from the whole trip: of two Czech stops over midnight, Praha 23:00 - Brno 1:30, either order has one step back at most)"""
    back = lambda r: sum(1 for x, y in zip(r, r[1:]) if y[1] < x[2]); return back(raw[::-1]) < back(raw)
def mono(raw):
    """times of a run of stops in the trip's own direction, running on past midnight (only over Czech stops: abroad the timetable gives local times)"""
    seq = []; off = 0; last = None
    for s, a, dpt in raw:
        if last is not None and a + off < last: off += 1440
        ta = a + off; td = dpt + off
        if td < ta: td += 1440; off += 1440
        seq.append((s, ta, td)); last = td
    return seq
NOTCZ = ('Dubno', 'Krakovec')     # the plan's Czech-stop list (cr-plan 07_structure czstops) takes these Ukrainian stops for Czech ones
def czech(s, line):
    if re.search(r'\b(CLO|ZOLL)\b', s) or s.startswith(NOTCZ): return False
    if not line.get('xborder'): return True
    return any(s.startswith(t) and (not p or p in s) and (not n or n in s) for t, p, n in line['cz'])
def nice(s):
    s = re.sub(r',(?=\S)', ', ', s.replace(',,', ','))
    for a, b_ in (('aut.nádr.', 'autobusové nádraží'), ('aut. nádr.', 'autobusové nádraží'), ('aut.st.', 'autobusové stanoviště'), ('hl.nádr.', 'hlavní nádraží'), ('Mor.Ostrava', 'Moravská Ostrava'),
                  ('n.Vlt.', 'nad Vltavou'), ('n.Sáz.', 'nad Sázavou'), ('n.Doubr.', 'nad Doubravou'), ('n.Nisou', 'nad Nisou'), ('n.Moravicí', 'nad Moravicí'), ('n.Svit.', 'nad Svitavou'),
                  ('rozc.k žel.st.0.4', 'rozcestí k železniční stanici'), ('žel.st.', 'železniční stanice'), ('žel.zast.', 'železniční zastávka'), ('Fakultní nem.', 'Fakultní nemocnice'), ('křiž.', 'křižovatka'), ('rozc.', 'rozcestí'),
                  ('třída hotel', 'třída, hotel'), ('tř.hotel', 'třída, hotel'), ('tř.', 'třída '), ('sídl.', 'sídliště'), ('nám.', 'náměstí'), ('Hlinsko, nádr.', 'Hlinsko, nádraží')):
        s = s.replace(a, b_)
    return re.sub(r'\s+', ' ', s).strip()
ALL = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']
OK = {o: i for i, s in ALL.items() for o in s['ok']}
def sheet_of(okr):
    i = OK.get(okr) or ('zdarsko' if okr == 'ZR' else 'sumpersko-jesenicko' if okr == 'SU' else None)
    return {'ostrava-bus': 'karvinsko'}.get(i, i)
def cz_of(t, line):
    """the Czech calls of a trip: by the stop's state code where the timetable gives one (JDF 1.11), else the plan's list"""
    def ok(s):
        if re.search(r'\b(CLO|ZOLL)\b', s) or s.startswith(NOTCZ): return False    # customs points (the timetable's fixed code 23 is on them, not on "st.hr." stops)
        c = t['cc'].get(s, ('', ''))[0]
        return c == 'CZ' if c else czech(s, line)
    raw = t['raw'][::-1] if turned(t['raw']) else t['raw']; return [x for x in raw if ok(x[0])]
DAYS = [dt.date(2026, 12, 15) + dt.timedelta(k) for k in range(7)]             # Czech days looked at, from Tue 15 Dec
STARTS = [dt.date(2026, 12, 11) + dt.timedelta(k) for k in range(11)]           # first-stop days that can reach them (and 14-20 Dec; Odesa – Brno takes two nights)
JAN = [dt.date(2027, 1, 11) + dt.timedelta(k) for k in range(7)]                 # a plain week for 802 (its version of 17 Dec)
NEWYEAR = {'000031', '000063'}                                    # read from the same week: 031 has extra coaches around Christmas; 063 runs only on Sundays from Plzeň until 31 Dec 2026 (its other trips carry "not from 25 Jan to 31 Dec 2026")
def cz_off(t, line):
    """days from the trip's first stop to its first Czech call"""
    raw = t['raw']; back = lambda r: sum(1 for x, y in zip(r, r[1:]) if y[1] < x[2])
    if back(raw[::-1]) < back(raw): raw = raw[::-1]          # as mono(): the trip's own direction
    cz = {s for s, _, _ in cz_of(t, line)}; off = 0; last = None
    for s, a, dpt in raw:
        if last is not None and a < last - 180: off += 1
        if s in cz: return off
        if dpt < a - 180: off += 1                             # leaves that stop after midnight
        last = dpt
    return off
_TR = {}
def czech_trips(lic, line):
    """[(Czech day, trip)] of every trip with two Czech calls, over the first-stop days STARTS (JAN: 802; JAN and the two days before it: NEWYEAR)"""
    if lic not in _TR:
        _TR[lic] = [(d + dt.timedelta(cz_off(t, line)), t) for d in (JAN if lic == '800802' else [JAN[0] - dt.timedelta(k) for k in (2, 1)] + JAN if lic in NEWYEAR else STARTS) for t in trips(lic, d)[1] if len(cz_of(t, line)) >= 2]
    return _TR[lic]
# ---------------------------------------------------------------------------- the cards (22 Dec 2026)
# A = from Brno, Z = to Brno; the slots are real minutes. `far` = how the other Czech end's stop begins, `label` = the badge.
# Interval: the one the real departures keep, else the plain one with about the real number of departures over the coach's own hours, at the
# minute most of them keep; every 480 with the real departures for a coach with one to three trips a day each way.
CARDS = [
    dict(cid='c-000031', lic='000031', label='031', far='Praha', every=480, A=['6:40'], Z=['18:30'], op='STUDENT AGENCY (RegioJet)', route='Praha – Brno – Wien – Venezia – Roma',
         weekis=({400: [3]}, {1110: [0]}), per='1 real coach a week each way', lead='every 8 hours at the real minutes.', slot='Every real coach has a slot.',
         tail='It runs on to Wien, Venezia and Roma; only the stops in Czechia are typed. On its way back it stops in Brno only to let passengers off, so Brno – Praha can\'t really be ridden on it.',
         days=' from Praha on Mondays, from Brno on Thursdays; around Christmas also from Praha on Fridays (18 and 25 Dec, 1 Jan) and from Brno on Mondays (21 and 28 Dec, 4 Jan).'),
    dict(cid='c-000032', lic='000032', label='032', far='Praha', every=240, A=['10:00'], Z=['7:00'], op='STUDENT AGENCY (RegioJet)', route='Praha – Brno – Wien',
         lead='every 4 hours, as most of the real coaches run.', cover={'Z': {'18:00': '309'}},
         slot='No slot for the real 21:20 from Brno; the 18:00 from Praha has one on 309.', tail='It runs on to Wien; only the stops in Czechia are typed.'),
    dict(cid='c-000038', lic='000038', label='038', far='Praha', every=480, A=['3:30'], Z=['9:30'], op='STUDENT AGENCY (RegioJet)', route='Praha – Brno – Bratislava – Budapest',
         lead='every 8 hours at the real minutes.', cover={'A': {'16:00': '309'}, 'Z': {'23:00': '032'}},
         slot='Every real coach has a slot: the 16:00 from Brno has one on 309, the 23:00 from Praha one on 032.', tail='It runs on to Bratislava and Budapest; only the stops in Czechia are typed.'),
    dict(cid='c-000063', lic='000063', label='063', far='Plzeň', every=480, A=['2:25'], Z=['13:20'], op='REGABUS', route='Plzeň – Praha – Brno – Rachiv',
         weekis=({145: list(range(7))}, {800: list(range(7))}), lead='every 8 hours at the real minutes.', slot='Every real coach has a slot.',
         tail='It runs on to Rachiv; only the stops in Czechia are typed. On Wednesdays from Plzeň and on Sundays from Brno the timetable has the trip twice, once for each of its two operators; one is typed. Its timetable forbids rides within one country, so Plzeň – Praha – Brno can\'t really be ridden on it.',
         days=' every day from 1 January 2027; the timetable of 2026 has only the Sunday coach from Plzeň (see To check).'),
    dict(cid='c-172100', lic='172100', label='100', far='Praha', every=120, A=['12:10'], Z=['11:35'], op='FlixBus', route='', plain=dict(type='Scania Irizar 15M', paint='FlixBus green', pak='CZR-Flixbus-ScaniaIrizar_15M', why='Chosen, not recorded: the FlixBus coach in the pak'),
         lead='simplified to every 2 hours, as the real times wander.', tail='4 of the 7 each way skip Jihlava; the 8:40 from Brno and the 20:35 from Praha also stop at Praha, Roztyly.'),
    # 145: out it ends at Florenc, back it starts at Želivského: `turn` = the stop where the typed way out ends too, minutes on from the real last stop; `cut`: the way back is read to that town only (Wednesday and Friday it goes on by Olomouc)
    dict(cid='c-000145', lic='000145', label='145', far='Praha', every=480, A=['3:30'], Z=['15:15'], op='REGABUS', route='Praha – Brno – Černivci', turn=('Praha, Želivského', 45), cut='Brno',
         lead='every 8 hours at the real minutes.', slot='Every real coach has a slot.', tail='The real coach ends at ÚAN Florenc and starts its way back at Želivského; here it drives on to Želivského and waits there. Beyond Brno it goes on to Černivci, on Wednesdays and Fridays by Olomouc; only the stops from Praha to Brno are typed.',
         fitA='1 real coach on a Tuesday: 3:30. 170 min to Praha, ÚAN Florenc, then 45 min on to Želivského.'),
    dict(cid='c-721308-olomouc', lic='721308', label='308 Olomouc', far='Olomouc', every=240, A=['13:30'], Z=['14:00'], op='STUDENT AGENCY (RegioJet)', route='Brno – Ostrava',
         lead='every 4 hours, between the coaches of 308 Ostrava and 308 Frýdek-Místek, which stop in Olomouc too.',
         cover={'A': {'8:30': '308 Ostrava', '11:30': '308 Ostrava', '15:30': '308 Frýdek-Místek'}}, tail='The three from Brno are slots of those two cards.'),
    dict(cid='c-721308-ostrava', lic='721308', label='308 Ostrava', far='Ostrava', every=480, A=['10:30', '16:30', '19:30'], Z=['5:30', '7:00', '14:00'], op='STUDENT AGENCY (RegioJet)', route='Brno – Ostrava',
         lead='every 8 hours at the real minutes.'),
    dict(cid='c-721308-frydek', lic='721308', label='308 Frýdek-Místek', far='Frýdek-Místek', every=480, A=['6:30', '7:30'], Z=['10:35', '11:35'], op='STUDENT AGENCY (RegioJet)', route='Brno – Ostrava',
         lead='every 8 hours at the real minutes.'),
    dict(cid='c-721309', lic='721309', label='309', far='Praha', every=240, A=['7:00', '9:00', '12:00'], Z=['8:00', '10:00', '13:00'], op='STUDENT AGENCY (RegioJet)', route='Brno – Jihlava – Praha',
         lead='three coaches every 4 hours; 032 runs in the fourth hour, so together they leave both ends every hour.', cover={'Z': {'19:00': '032'}}, lent={'A': {'16:00': '038'}, 'Z': {'18:00': '032'}},
         slot='No slot for the real 5:30 from Brno. From Praha each has the minute the other lacks: 032 the real 19:00 of 309, 309 the real 18:00 of 032.', tail='The real 12:00 from Brno skips Jihlava.'),
    dict(cid='c-721310', lic='721310', label='310', far='Praha', every=180, A=['10:00'], Z=['13:00'], op='STUDENT AGENCY (RegioJet)', route='airport line', away='the airport',
         lead='simplified to every 3 hours, as the real times wander.', twice={'14:45': '14:45 or 15:00'}, tail='The 1:40 from Brno and the 22:30 from the airport also stop at Praha, Hlavní nádraží.'),
    dict(cid='c-721311', lic='721311', label='311', far='Zlín', every=480, A=['9:00', '14:00', '19:00'], Z=['6:00', '11:30', '16:30'], op='STUDENT AGENCY (RegioJet)', route='Brno – Zlín',
         lead='every 8 hours at the real minutes.'),
    dict(cid='c-000329', lic='000329', label='329', far='Plzeň', every=480, A=['10:30'], Z=['8:00'], op='Katev Travel & Commercial', route='Plzeň – Praha – Brno – Bălți – Chișinău',
         weekis=({630: list(range(7))}, {480: list(range(7))}), lead='every 8 hours at the real minutes.',
         tail='It runs on to Bălți and Chișinău; only the stops in Czechia are typed. Its timetable forbids rides within Czechia, so Plzeň – Praha – Brno can\'t really be ridden on it.'),
    dict(cid='c-721341', lic='721341', label='341', far='Olomouc', every=60, A=['7:15'], Z=['5:35'], op='ARRIVA autobusy', route='Brno – Prostějov – Olomouc', lead='every hour, as in reality.', weekend='; 12 on Sunday too, fewer on Saturday'),
    dict(cid='c-721370', lic='721370', label='370', far='Ostrava', every=360, A=['7:30'], Z=['10:30'], op='PG-BUS (Pavel Gajdičiar)', route='Brno – Přerov – Ostrava',
         lead='every 6 hours, as the one real coach runs.', slot='Every real coach has a slot.', days=' Monday, Thursday and Friday; on Sunday only the 13:30 from Brno and the 16:30 from Ostrava.',
         weekis=({450: [0, 3, 4], 810: [0, 3, 4, 6]}, {630: [0, 3, 4], 990: [0, 3, 4, 6]})),
    dict(cid='c-721371', lic='721371', label='371', far='Hradec Králové', every=480, A=['9:30'], Z=['14:45'], op='PG-BUS (Pavel Gajdičiar)', route='Brno – Hradec Králové', lead='every 8 hours at the real minutes.'),
    dict(cid='c-721375', lic='721375', label='375', far='Opava', every=480, A=['16:30'], Z=['19:05'], op='Štěpán Kučák', route='Brno – Opava', lead='every 8 hours at the real minutes.',
         tail='The real vehicle is an 8-seat van (see To check).'),
    # 802, by road: `via` the stop that marks it, `at` the stop the way back is read at (few coaches start in Valašské Klobouky), `known` = the real departures by
    # weekday (0 = Monday) the texts below were written from (from Brno; towards Brno at `at`)
    dict(cid='c-800802-zlin', lic='800802', label='802 Zlín', far='Valašské Klobouky', every=480, A=['13:00', '15:00', '17:00'], Z=['9:05', '11:05', '13:05'], op='BOBOSPED', route='via Zlín and Luhačovice', via='Zlín', at='Zlín, autobusové nádraží', ref=3, dtxt='valid from 17 Dec 2026',
         known=({490: [0], 630: [0, 4, 5], 780: [0, 3, 4], 900: [0, 2, 3, 4, 6], 1020: [3, 4, 6], 1105: [0, 6]}, {475: [0, 4], 630: [3, 4], 750: [3, 4], 870: [3, 4], 865: [6], 1035: [0, 6]}),
         per='3 real coaches each way on a Thursday', lead='every 8 hours at the real minutes.',
         slot='Every one has a slot. The real 13:00 from Brno ends in Zlín and the 17:00 in Uherský Brod.',
         days=' every day but Tuesday (back also not on Wednesday and Saturday), with another timetable each day; typed from Thursday and Friday. No slot for the real 8:10 (Monday), 10:30 (Monday, Friday and Saturday) and 18:25 (Monday and Sunday) from Brno and 7:55 (Monday and Friday) and 17:15 (Monday and Sunday) from Zlín.',
         fitA='3 real coaches on a Thursday: 13:00 (to Zlín), 15:00 and 17:00 (to Uherský Brod). {run} min to {to}. All 3 slots 13:00–17:00 have a real coach.',
         fitZ='3 real coaches on a Thursday, all from a nearer stop: Zlín 10:30 (from Uherský Brod 9:50), 12:30 and 14:30. {run} min to {to}. The slots 9:05, 11:05 and 13:05 are set for them; the 13:05 is real on Sundays.'),
    dict(cid='c-800802-ub', lic='800802', label='802 Uherský Brod', far='Valašské Klobouky', every=480, A=['13:00', '17:05'], Z=['6:40', '10:00'], op='BOBOSPED', more='BUS B0B04', route='via Uherské Hradiště and Uherský Brod', via='Uherský Brod', at='Slavičín, Radnice', ref=3, dtxt='valid from 17 Dec 2026',
         known=({780: [3, 4], 1025: [3, 4]}, {420: [0, 2, 3, 4, 5], 620: [0, 3, 4, 6], 970: [6]}),
         per='2 real coaches each way on a Thursday', lead='every 8 hours at the real minutes, for the stops that 802 Zlín does not reach.',
         slot='Every one has a slot. The real 13:00 from Brno goes straight to Uherský Brod, and the 10:20 from Slavičín goes by Luhačovice.',
         days=' from Brno on Thursday and Friday only, back every day but Tuesday. The Sunday 15:50 from Valašské Klobouky has no slot.',
         fitA='2 real coaches on a Thursday: 13:00 and 17:05. {run} min to {to}. Both slots 13:00–17:05 have a real coach.',
         fitZ='2 real coaches on a Thursday: 6:40 and 10:20 from Slavičín; the 10:00 is set for that one. {run} min to {to}.'),
]
LEFT = {'172101': 'no stop in Brno before 1 July 2027 (Praha – Třebíč): Třebíčsko', '721391': 'timetable of March 2017, no coach recorded, the last timetables of the operator\'s two other licences are from 2017 and 2018'}
ELSEWHERE = {'721380': 'Zlínsko, card 380 + 811; its extra Friday pair on Kroměřížsko, card 144 + 380', '820811': 'Zlínsko, card 380 + 811'}
# foreign coaches with Brno as their last Czech stop and no coach recorded for a year or more (registers/PAK/2026-12-22/raw_2026-12-22.txt; 000008, 000013, 000352, 000449, 000470, 000472: registers/STC/2026-12-17/records_cr.txt; 000129, 000164, 000175, 000177, 000194: registers/_coordinate/register-pages/READ.md): group -> licence -> (route, the last record where the page names it)
ABROAD = {'to Ukraine': {'000013': ('Praha – Izmail', ''), '000449': ('Praha – Kušnitsja', ''), '000470': ('Praha – Mukačevo', ''), '000472': ('Praha – Tjačiv', 'February 2025'), '000129': ('Praha – Charkov', ''), '000164': ('Praha – Dubove', ''), '000194': ('Praha – Chust', '19 Aug 2023'), '000049': ('Teplice – Drahovo', ''), '000093': ('Praha – Kyjev', ''), '000133': ('Liberec – Vinnica', ''), '000187': ('Turnov – Tjačiv', ''), '000255': ('Karlovy Vary – Kyjev', ''), '000282': ('Liberec – Tjačiv', ''),
                         '000293': ('Liberec – Odesa', ''), '000295': ('Praha – Drahovo', '26 Nov 2025'), '000302': ('České Budějovice – Drahovo', ''), '000437': ('Praha – Drahovo', ''), '000444': ('Liberec – Rachiv', ''), '000446': ('Jablonec nad Nisou – Praha – Brno – Odesa', ''),
                         '000509': ('Praha – Siněvir', ''), '000512': ('Praha – Svaljava', '')},
          'to Moldova': {'000175': ('Praha – Orhei', '4 Mar 2022'), '000143': ('Praha – Chișinău', ''), '000150': ('Praha – Chișinău', ''), '000237': ('Plzeň – Chișinău', ''), '000304': ('Praha – Chișinău', '')},
          'others': {'000177': ('Praha – Bratislava', ''), '000008': ('Praha – Banská Bystrica', ''), '000352': ('Praha – Siófok', ''), '000154': ('Praha – Ohrid', ''), '000206': ('Praha – Heiligenblut', '10 Dec 2025'), '000260': ('Ivano-Frankivsk – Praha – Frankfurt am Main', '17 Mar 2024')},
          'FlixBus': {'000192': ('Sarajevo – Praha – Bremen', ''), '000269': ('Praha – Budapest', '')}}
UNREAD = {}                                                     # licence -> route of coaches nobody has looked up yet: named so under Left out (none since 28 Dec 2026)
LAY = 5                                                        # the least wait at an end, min
WD = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
WEEK = [dt.date(2026, 12, 14) + dt.timedelta(k) for k in range(7)]
REF = [dt.date(2026, 12, 15) + dt.timedelta(k) for k in range(6)]           # Tuesday, else the nearest day it runs
REFJ = JAN[1:] + JAN[:1]                                          # the same in January (NEWYEAR)
mn = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
def andlist(xs): xs = list(xs); return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]
def days_text(ds, on=False):
    ds = sorted(ds)
    if len(ds) == 7: return 'every day'
    if len(ds) == 1 and on: return f'on {WD[ds[0]]}s'
    if len(ds) >= 3 and ds == list(range(ds[0], ds[-1] + 1)): return f'{WD[ds[0]]}–{WD[ds[-1]]}'
    if len(ds) >= 5 and ds[-1] == 6 and ds[:-1] == list(range(ds[0], ds[-2] + 1)): return f'{WD[ds[0]]}–{WD[ds[-2]]} and Sunday'
    return andlist(WD[d] for d in ds)

# ---- the recorded coaches (registers/JMK/2026-12-22/coaches.txt)
PAINT = {'Regiojet, žlutá': 'RegioJet yellow', '(silver-yellow, paint empty in the register)': 'RegioJet silver-yellow', 'Regiojet yellow, advert on the rear': 'RegioJet yellow, advert on the rear',
         'red wrap': 'red', 'Arriva, světle modrá': 'Arriva light blue', 'bílá': 'white', 'white with blue stripes (ex ČSAD Tišnov)': 'white with blue stripes',
         'green landscape graphics': 'green landscape picture', 'ČSAD Vsetín, white with a green and a grey stripe': 'white with a green and a grey stripe'}
OPN = {'STUDENT AGENCY': 'RegioJet', 'Pavel Gajdičiar - PG-BUS': 'PG-BUS'}
LEN = [('Setra S 531 DT', '14 m'), ('Irizar i8 15M', '15 m'), ('Irizar i6s', '15.4 m'), ('Lion\'s Coach L', '13.9 m'), ('Evadys H 12,8M', '12.8 m'), ('Evadys 13M', '13 m'), ('Scania Irizar 15M', '15 m'), ('Crossway', '12 m'), ('Tourismo', '12.1 m')]
def length(t): return next((l for k, l in LEN if k in t), '')
REC = collections.defaultdict(list)
for r in open(os.path.join(PIPE, 'registers', 'JMK', '2026-12-22', 'coaches.txt'), encoding='utf-8'):
    if r.startswith('#') or not r.strip(): continue
    lic, plate, n, typ, op, paint, pak = r.rstrip('\n').split('|')
    ls = re.search(r'last seen ([^)]+)', pak)
    m_ = re.match(r'\d+ (\w{3}) (\d{4})$', ls.group(1)) if ls else None; last = f"{dt.datetime.strptime(m_.group(1), '%b').month}/{m_.group(2)}" if m_ else ls.group(1) if ls else ''
    REC[lic].append(dict(plate=plate, n=int(n) if n.isdigit() else None, last=last, type=typ.replace(' 211 CDI', ''), op=OPN.get(op, op), paint=PAINT.get(paint, paint), pak=re.sub(r'\s*\([^)]*\)$', '', pak)))
for k in REC: REC[k].sort(key=lambda c: (c['type'] == 'type not read', -(c['n'] or 0)))      # stable: the file's order on a tie; a coach whose type is not read comes last
PAKB = os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-custom-czech-pak128/build'); assert glob.glob(os.path.join(PAKB, 'VZ-*')), 'no pak build folder'
def pakof(s):
    """(object name or '', is it in the pak, the text a card shows) of a pak column: a name, "to draw: <planned name>", "to draw", "type not read" """
    m = re.search(r'\b(?:VZ|CZR)-[^\s,]+-[^\s,]+', s); name = m.group(0) if m else ''
    if name and name.startswith('CZR-'): return name, True, name      # an old CZR- object: installed
    if name and glob.glob(os.path.join(PAKB, 'VZ-*', name + '.dat')):     # drawn; in the game only when the installed pak file has it (22 Dec 2026)
        f = os.path.join(os.path.expanduser('~/Library/CloudStorage/OneDrive-Personal/Games/Simutrans/pak128.cs'), '-'.join(name.split('-')[:2]) + '-bus.pak')
        if os.path.exists(f) and name.encode() + b'-' in open(f, 'rb').read(): return name, True, name
        return name, False, 'drawn, not installed yet: ' + name
    return name, False, s if not name else 'to draw: ' + name
for l_ in ELSEWHERE: REC.pop(l_)                                  # 380 + 811 and its coaches are on Zlínsko
ALLREC = {'800802', '000031', '000038', '000063', '000145', '000329'}                # counted over all records of the line, not since 1 Sep
_pl = [c['plate'] for v in REC.values() for c in v]; assert len(_pl) == len(set(_pl)), 'a coach recorded on two lines'
assert [c['label'] for c in CARDS if not REC.get(c['lic'])] == ['100'], 'a card of a line with no recorded coach'     # only FlixBus, whose records are on a page of their own; its card names the coach (plain)

# ---- one card
def ref_trips(card, line):
    """per direction (A from Brno, Z to Brno): the day read, its trips with the most common pair of ends, and every day's departures"""
    CT = [(d, t, [(nice(s), a, dp) for s, a, dp in mono(cz_of(t, line))]) for d, t in czech_trips(card['lic'], line)]
    if card.get('cut'): CT = [(d, t, c[:max(i for i, x in enumerate(c) if x[0].startswith(card['cut'])) + 1] if not c[0][0].startswith(card['cut']) else c) for d, t, c in CT]
    out = {}; ref, week = (REFJ, JAN) if card['lic'] in NEWYEAR else (REF, WEEK)
    for k in 'AZ':
        mine = [(d, c) for d, t, c in CT if (c[0][0].startswith('Brno') and c[-1][0].startswith(card['far'])) == (k == 'A') and {c[0][0].split(',')[0], c[-1][0].split(',')[0]} == {'Brno', FAR[card['cid']]}]
        day = next(d for d in ref if any(x == d for x, _ in mine)); L = [c for d, c in mine if d == day]
        ends = collections.Counter((c[0][0], c[-1][0]) for c in L).most_common(1)[0][0]
        L = [c for c in L if (c[0][0], c[-1][0]) == ends]
        pat = collections.Counter(tuple(s for s, _, _ in c) for c in {c[0][2]: c for c in L}.values()); top = max(pat, key=lambda p: (pat[p], len(p)))      # the stops most coaches have; a tie: the longer list
        run = collections.Counter(c[-1][1] - c[0][2] for c in L if tuple(s for s, _, _ in c) == top).most_common(1)[0][0]
        wk = collections.defaultdict(set)                                    # departure -> weekdays, trips of any day with this pair of ends
        for d, c in mine:
            if d in week and (c[0][0], c[-1][0]) == ends: wk[c[0][2] % 1440].add(d.weekday())
        out[k] = dict(day=day, fr=ends[0], to=ends[1], stops=list(top), run=run, deps=sorted({c[0][2] % 1440 for c in L}), week={m: sorted(v) for m, v in sorted(wk.items())})
    if card.get('turn'): st_, m_ = card['turn']; out['A']['stops'].append(st_); out['A']['to'] = st_; out['A']['run'] += m_
    return out
def road_trips(card, line):
    """as ref_trips, for 802 (one road, whatever the other end): the trips of the weekday `ref`; the way back in minutes of the far end, worked back from `at`"""
    CT = [(d, [(nice(s), a, dp) for s, a, dp in mono(cz_of(t, line))]) for d, t in czech_trips(card['lic'], line)]; REFD = JAN[card['ref']]; out = {}
    CT = [(d, c) for d, c in CT if d in JAN and 'Brno' in (c[0][0][:4], c[-1][0][:4])]
    has = lambda c, x: any(s.startswith(x) for s, _, _ in c)
    CT = [(d, c) for d, c in CT if (has(c, 'Zlín') if card['via'] == 'Zlín' else has(c, card['via']) and not has(c, 'Zlín'))]
    for k in 'AZ':
        mine = [(d, c) for d, c in CT if c[0][0].startswith('Brno') == (k == 'A')]; vk = lambda c: c[-1 if k == 'A' else 0][0].startswith(card['far'])
        full = max(((d, c) for d, c in mine if vk(c)), key=lambda x: (len(x[1]), x[0] == REFD)); day, c = full; pos = lambda c: next((dp for s, _, dp in c if s == card['at']), None)
        back = 0 if k == 'A' else pos(c) - c[0][2]; wk = collections.defaultdict(set)
        for d, x in mine:
            m = x[0][2] if k == 'A' else pos(x)
            if m is not None: wk[m % 1440].add(d.weekday())
        assert {m: sorted(v) for m, v in wk.items()} == card['known'][k == 'Z'], (card['cid'], k, 'the timetable is not the one the texts were written from', {m: sorted(v) for m, v in wk.items()})
        out[k] = dict(day=day, fr=c[0][0], to=c[-1][0], stops=[s for s, _, _ in c], run=c[-1][1] - c[0][2], deps=sorted(m - back for m, v in wk.items() if card['ref'] in v), week={m - back: sorted(v) for m, v in sorted(wk.items())})
    return out
FAR = {c['cid']: c['far'] for c in CARDS}
def fleet(P, sa, sz, ra, rz):
    """coaches of a repeating pattern: each takes the next free slot at least LAY min after it came in; (coaches, the waits at each end)"""
    ev = sorted([(m + k * P, e) for e, sl in (('A', sa), ('Z', sz)) for m in sl for k in range(20 * 1440 // P)])
    at = {'A': [], 'Z': []}; n = 0; w = {'A': [], 'Z': []}
    for tm, e in ev:
        ok = sorted(x for x in at[e] if x + LAY <= tm)
        if ok: at[e].remove(ok[0]); w[e].append((tm, tm - ok[0]))
        else: n += 1
        at['Z' if e == 'A' else 'A'].append(tm + (ra if e == 'A' else rz))
    late = {e: sorted({x for t, x in v if t > 10 * 1440}) for e, v in w.items()}
    tot = len(sa) * ra + len(sz) * rz + sum(x for e, v in w.items() for t, x in v if 10 * 1440 <= t < 10 * 1440 + P)
    assert tot == n * P, (tot, n, P)
    return n, late
OUT = {}; DEC = []; LINE = {l['lic'][0]: l for l in COACH}; PASS = {}
free = {k: list(v) for k, v in REC.items()}
order = sorted(CARDS, key=lambda c: (c['lic'], -len(c['A']) * 1440 // c['every']))     # 308: its busiest line takes the coaches seen most
BUSES = {}
for c in order:
    r = (road_trips if c.get('at') else ref_trips)(c, LINE[c['lic']]); P = c['every']; a, z = r['A'], r['Z']
    assert P in (60, 120, 180, 240, 360, 480), P
    need, waits = fleet(P, [mn(x) % P for x in c['A']], [mn(x) % P for x in c['Z']], a['run'], z['run'])
    assert min(waits['A'] + waits['Z']) >= LAY
    c.update(r=r, need=need, waits=waits)
    lr = c['lic']; take = free.get(lr, [])[:need]; free[lr] = free.get(lr, [])[need:]
    bs = [dict(b_, id=b_['plate'], chosen=False) for b_ in take]
    if len(bs) < need:
        base = next(b_ for b_ in REC[lr] if b_['plate'] == c.get('more', REC[lr][0]['plate'])) if REC.get(lr) else dict(c['plain'], op=c['op'])
        bs += [dict(base, id=f'{c["label"]} coach {k + 1}', plate=f'coach {k + 1}', chosen=True, plain=not REC.get(lr)) for k in range(len(bs), need)]
    BUSES[c['cid']] = bs
for c in CARDS:
    r, P, need = c['r'], c['every'], c['need']; line = LINE[c['lic']]; rows_ = ''; st = {}; miss = {}; other = []; gone = []
    if c.get('weekis'): assert (r['A']['week'], r['Z']['week']) == c['weekis'], (c['cid'], r['A']['week'], r['Z']['week'])
    if c.get('weekend'): assert [[sum(1 for d in r[k]['week'].values() if w in d) for k in 'AZ'] for w in (1, 6)] == [[12, 12], [12, 12]] and all(sum(1 for d in r[k]['week'].values() if 5 in d) < 12 for k in 'AZ')
    for k in 'AZ':
        g = r[k]; S = [mn(x) for x in c[k]]; real = set(g['deps']); allr = {m: d for m, d in g['week'].items()}
        for m in S: assert m in allr, (c['cid'], k, hm(m), 'no real coach at this minute')
        assert len({m % P for m in S}) == len(S) <= 8
        lo, hi = min(real), max(real); on = lambda m: any((m - s) % P == 0 for s in S)
        slots = [m for m in range(lo, hi + 1) if on(m)]; empty = [m for m in slots if m not in real]
        lent = c.get('lent', {}).get(k, {}); cover = c.get('cover', {}).get(k, {}); assert {mn(x) for x in lent} <= set(empty)
        empty = [m for m in empty if hm(m) not in lent]
        miss[k] = [m for m in g['deps'] if not on(m)]; assert {mn(x) for x in cover} <= set(miss[k]), (c['cid'], cover)
        gone += [(m, g['fr'], d) for m, d in allr.items() if m not in real and not on(m)]
        extra = [(m, d) for m, d in allr.items() if m not in real and on(m)]
        refd = WD[g['day'].weekday()]; rd = {x for m in real for x in allr[m]} | {x for _, d in extra for x in d}; few = len(rd) < 7; wd = f'{WD[min(rd)]}s only' if len(rd) == 1 else 'runs ' + days_text(rd)
        part = [m for m in g['deps'] if set(allr[m]) != rd]; one = lambda m: c.get('twice', {}).get(hm(m), hm(m)) + (f' ({days_text(allr[m])})' if m in part and len(part) <= 3 else '')
        off = sorted(((m - 61) % P, m) for m in S)
        def cell(o, m, first):
            t = [x for x in range(lo, hi + 1) if (x - m) % P == 0] or [m]
            txt = f'{hm(t[0])}, then every hour' if P == 60 else ' · '.join(hm(x) for x in t)
            return f'<span class="sv">{o}</span><small class="real">{txt}</small>'
        fit = (f'{len(real)} real coach{"es" if len(real) > 1 else ""} on a {refd}: {", ".join(one(m) for m in g["deps"])}' + (f'; {wd}' if few else '') + c.get('weekend', '')
               + (f'; also {andlist(f"{andlist(hm(m) for m, d in extra if d == e)} on {days_text(e)}" for e in [list(y) for y in dict.fromkeys(tuple(d) for _, d in extra)])}' if extra else '') + f'. {g["run"]} min to {E(g["to"])}.'
               + (f' {"Both" if len(slots) == 2 else "All " + str(len(slots))} slots {hm(lo)}–{hm(hi)} have a real coach.' if not empty and len(slots) > 1 else '' if not empty else
                  f' {len(empty)} of the {len(slots)} slots {hm(lo)}–{hm(hi)} ha{"s" if len(empty) == 1 else "ve"} no real coach on a {refd}: {", ".join(hm(m) for m in empty)}.')
               + "".join(f' The {x} slot is the real {x} of {y}.' for x, y in lent.items()))
        if c.get('fit' + k): fit = c['fit' + k].format(run=g['run'], to=E(g['to']))
        rows_ += (f'<tr><td><b>{E(g["fr"])}</b> <span class="arr">→ {E(g["to"])}</span><br><small>turn −1 min</small></td><td class="n sv">{P}</td><td class="n">{cell(*off[0], True)}</td>'
                  f'<td>{" ".join(cell(*x, False) for x in off[1:]) or "–"}</td><td class="fit">{fit}</td></tr>')
        st[k] = dict(slots=[hm(m) for m in slots], empty=[hm(m) for m in empty], off=[o for o, _ in off], miss=[c.get('twice', {}).get(hm(m), hm(m)) for m in miss[k] if hm(m) not in cover])
    if c.get('miss_z'): st['Z']['miss'] = []
    a, z = r['A'], r['Z']; assert (a['fr'], a['to']) == (z['to'], z['fr']), (c['cid'], a['fr'], a['to'], z['fr'], z['to'])
    n1, n2 = len(a['deps']), len(z['deps']); tail_ = lambda s: s.split(',')[0]
    nm = {'A': 'Brno', 'Z': c.get('away', tail_(z['fr']))}
    ms = [f'{andlist(c.get("twice", {}).get(hm(m), hm(m)) for m in miss[k])} from {nm[k]}' for k in 'AZ' if miss[k]]
    gl = [andlist(f'{hm(m)} ({days_text(d)})' for m, f, d in sorted(gone) if f == r[k]['fr']) + f' from {nm[k]}' for k in 'AZ' if any(f == r[k]['fr'] for _, f, _ in gone)]
    slot_ = c['slot'] if c.get('slot') else ('Every Monday–Friday coach has a slot.' if c.get('days') else 'Every real coach has a slot.' if not ms and not gone else
             f'Every real coach has a slot but {" and ".join(gl)}.' if not ms else 'No slot for the real ' + ' and '.join(ms) + '.')
    assert c.get('slot') or not (ms and gone), c['cid']
    da, dz = ({x for d in r[k]['week'].values() for x in d} for k in 'AZ')
    days = '' if len(da) == len(dz) == 7 else f' {days_text(da, True)}{" only" if len(da) < 5 else ""}.' if da == dz else f' from {tail_(a["fr"])} {days_text(da, True)}{" only" if len(da) < 5 else ""}, from {tail_(z["fr"])} {days_text(dz, True)}.'
    if c.get('days'): days = c['days']
    per = f'{n1} real coach{"es" if n1 > 1 else ""} a day each way' if n1 == n2 else f'{n1} real coaches a day from Brno, {n2} back'
    per = c.get('per', per)
    c['slot_'], c['days_'] = slot_, days.strip()
    note = (f'<p class="lnote"><b>{per[0].upper() + per[1:]}, 1 Simutrans line:</b> {c["lead"]} {slot_}{(" " + c["tail"]) if c.get("tail") else ""}</p>' + (f'<p class="lnote"><b>Run days:</b>{days}</p>' if days else ''))
    seq = [(s, i == 0) for i, s in enumerate(a['stops'])] + [(s, i == 0) for i, s in enumerate(z['stops'][:-1])]; seq.pop(len(a['stops']) - 1)      # Brno … far end (timed as the start of the way back) … Brno
    li = ''.join(f'<li>{"<b>" + E(s) + "</b>" if t else E(s)}</li>' for s, t in seq); fmt = lambda d: d.strftime('%a ') + str(d.day) + d.strftime(' %b %Y')
    daytxt = c['dtxt'] if c.get('dtxt') else fmt(a['day']) if a['day'] == z['day'] else f'{fmt(z["day"])}, from {tail_(a["fr"])} {fmt(a["day"])}'
    mw = min(c['waits']['A'] + c['waits']['Z']); co = lambda n: f'{n} coach{"es" if n != 1 else ""}'
    ndt = f'{co(need)}: {a["run"]} min out, {z["run"]} min back, at least {mw} min at each end'
    def veh(b_, cls):
        vt = ' · '.join(x for x in (b_['type'], length(b_['type']), b_['paint']) if x)      # type not read: the two others are empty
        name, inpak, txt = pakof(b_['pak'])
        pak = f'<span class="pak">{E(name)}</span>' if inpak else f'<span class="pak subst"><em>{E(txt.split(":")[0])}</em>{E(txt[len(txt.split(":")[0]):])}</span>'
        if b_['chosen']: why = b_['why'] if b_['plain'] else f'Chosen, not recorded: one more of a type recorded on {c["label"].split()[0]}'
        elif c['lic'] in ALLREC:
            why = f'recorded {b_["n"]} time{"s" if b_["n"] != 1 else ""}' + (f', last in {b_["last"]}' if b_['last'] else '')
        elif b_['n'] is None: why = f'recorded on {c["label"].split()[0]} since 1 Sep 2026' + (f', last on {b_["last"]}' if b_['last'] else '')
        else: why = f'recorded on {c["label"].split()[0]} {b_["n"]} time{"s" if b_["n"] != 1 else ""} since 1 Sep 2026'
        return (f'<li class="v {cls}"><span class="num veh" data-v="{E(b_["id"])}"><b>{E(b_["plate"])}</b> · {E(b_["op"].split(" (")[0])}</span><span class="vt">{E(vt)}</span>{pak}'
                f'<span class="addn"{"" if b_["chosen"] or cls == "spare" else " style=" + chr(34) + "color:var(--ok)" + chr(34)}>{E(why)}</span></li>')
    spare = free.get(c['lic'], []) if not c['lic'] == '721308' else []
    body = (note + f'<div class="sched"><h4>Simutrans line {E(c["label"])} · {E(a["fr"])} – {E(a["to"])}</h4><div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{rows_}</tbody></table></div>'
            + f'<p class="need">{E(ndt)}</p><div class="stops"><h5>Stops to build, in order ({len(seq)}) · timetable {'' if c.get('dtxt') else 'of '}{daytxt} · bold = timed</h5><ol>{li}</ol><p>Then {E(a["fr"])} again, stop 1.</p></div></div>'
            + f'<p class="brsub">Coaches on {E(c["label"])}</p><ul class="vs">{"".join(veh(b_, "added" if b_["chosen"] else "seen") for b_ in BUSES[c["cid"]])}</ul>'
            + (f'<details class="nn"><summary>{len(spare)} more recorded, not needed</summary><ul class="vs">{"".join(veh(dict(b_, chosen=False, id=b_["plate"]), "spare") for b_ in spare)}</ul></details>' if spare else ''))
    route = '' if not c['route'] or c['route'] == f'{tail_(a["fr"])} – {tail_(a["to"])}' else ' · ' + c['route']
    OUT[c['cid']] = dict(lic=c['lic'], cid=c['cid'], label=c['label'], title=f'{a["fr"]} – {a["to"]}', sub=f'{c["op"]} · licence {c["lic"]}{route}', need=need, body=body, every=P, op=c['op'].split(' (')[0],
                         slots=st, deps={k: [hm(m) for m in r[k]['deps']] for k in 'AZ'}, week={k: {hm(m): d for m, d in r[k]['week'].items()} for k in 'AZ'}, run=[a['run'], z['run']], waits=c['waits'], days=c['days_'], slot_text=slot_, miss_extra=c.get('miss_z', ''),
                         stops=[s for s, _ in seq], coaches=[dict({k: b_[k] for k in ('id', 'plate', 'type', 'op', 'paint', 'chosen')}, length=length(b_['type']), **dict(zip(('pak', 'inpak', 'paktext'), pakof(b_['pak'])))) for b_ in BUSES[c['cid']]], spare=[b_['plate'] for b_ in spare])
    DEC.append(dict(lic=c['lic'], no=c['label'], decision='card here', cid=c['cid'], every=P, need=need, legs=f'{a["fr"]} / {a["to"]}', real={k: OUT[c['cid']]['deps'][k] for k in 'AZ'}, typed={'A': c['A'], 'Z': c['Z']}, no_slot={k: st[k]['miss'] for k in 'AZ'}, no_coach={k: st[k]['empty'] for k in 'AZ'}))

# ---- never thinner than reality 12:00–20:00 (the three 308 lines together at Olomouc and Brno), and no two 308 coaches at one minute
def typed_day(c, k, plus=0): return [m + plus for m in range(-1440, 2880) if any((m - mn(x)) % c['every'] == 0 for x in c[k]) and 0 <= m + plus < 1440]
def real_day(c, k, plus=0): return [m + plus for m in c['r'][k]['deps']]
def oloff(c):                                                    # minutes from the start of the way back to Olomouc, hlavní nádraží
    if c['far'] == 'Olomouc': return 0
    for d, t in czech_trips(c['lic'], LINE[c['lic']]):
        x = mono(cz_of(t, LINE[c['lic']])); n = [nice(s) for s, _, _ in x]
        if n[0].startswith(c['far']) and n[-1].startswith('Brno'): return x[n.index('Olomouc, hlavní nádraží')][2] - x[0][2]
RJ = sorted(m % 240 for c in CARDS if c['lic'] in ('721309', '000032') for m in typed_day(c, 'A')); assert set(RJ) == {0, 60, 120, 180} and len(RJ) == 24     # 309 + 032 leave Brno every hour, once
RJ = sorted(m % 240 for c in CARDS if c['lic'] in ('721309', '000032') for m in typed_day(c, 'Z')); assert set(RJ) == {0, 60, 120, 180} and len(RJ) == 24     # and Praha
G308 = [c for c in CARDS if c['lic'] == '721308']; G802 = [c for c in CARDS if c['lic'] == '800802']; cnt = lambda xs: sum(1 for m in xs if 720 <= m < 1200)
for grp, off in [([c], {c['cid']: 0}) for c in CARDS if c['lic'] not in ('721308', '800802')] + [(G308, {c['cid']: oloff(c) for c in G308}), (G802, {c['cid']: 0 for c in G802})]:
    for k in 'AZ':
        pl = lambda c: off[c['cid']] if k == 'Z' else 0
        ty = [m for c in grp for m in typed_day(c, k, pl(c))]; re_ = [m for c in grp for m in real_day(c, k, pl(c))]
        assert cnt(ty) >= cnt(re_), (grp[0]['cid'], k, 'thinner than reality', cnt(ty), cnt(re_))
        if len(grp) > 1:
            dbl = {m for m in ty if ty.count(m) > 1 and m in re_}; assert dbl <= {m for m in re_ if re_.count(m) > 1} and len(ty) - len(set(ty)) <= 3 * len(dbl), ('two coaches of one line at one minute', grp[0]['lic'], k)
            lo, hi = min(re_), max(re_); sl = sorted(m for m in ty if lo <= m <= hi)
            print(grp[0]['label'].split()[0], 'together', k, len(re_), 'real,', len(sl), 'slots; no slot at', [hm(m) for m in sorted(re_) if m not in sl], '; no coach at', [hm(m) for m in sl if m not in re_])
assert RESTR[('000031', '2', 'Brno,Benešova tř.hotel GRAND')] == {'('}, 'the card of 031 says that its way back only lets passengers off in Brno'
for lic, why in ELSEWHERE.items(): DEC.append(dict(lic=lic, no=lic[3:], decision='on another page', why=why))
for grp, L in ABROAD.items():
    for lic, (route, last) in L.items(): DEC.append(dict(lic=lic, no=lic, decision='left out', group=grp, route=route, last=last, why='no coach recorded for a year or more' if grp != 'FlixBus' else 'no coach could be found'))
for lic, route in UNREAD.items(): DEC.append(dict(lic=lic, no=lic, decision='not known', route=route, why='its records are not read yet'))
for lic, why in LEFT.items(): DEC.append(dict(lic=lic, no=LINE[lic]['no'], decision='left out', why=why))
json.dump(OUT, open(os.path.join(HERE, 'data', 'brno-bus_coaches.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(DEC, open(os.path.join(HERE, 'data', 'brno-bus_coaches_decisions.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for x in OUT.values():
    print(x['label'], '| every', x['every'], x['slots']['A']['off'], x['slots']['Z']['off'], '| need', x['need'], '| run', x['run'], '| waits', x['waits'], '\n    real', x['deps'], '\n    no slot', x['slots']['A']['miss'], x['slots']['Z']['miss'], '| no coach', x['slots']['A']['empty'], 'of', len(x['slots']['A']['slots']), x['slots']['Z']['empty'], 'of', len(x['slots']['Z']['slots']),
          '\n    ', x['days'], '|', [b_['plate'] + (' (chosen)' if b_['chosen'] else '') for b_ in x['coaches']], 'spare', x['spare'])
print(len(OUT), 'cards,', sum(x['need'] for x in OUT.values()), 'coaches; slots in the coaches\' own hours with no real coach:', sum(len(x['slots'][k]['empty']) for x in OUT.values() for k in 'AZ'), 'of', sum(len(x['slots'][k]['slots']) for x in OUT.values() for k in 'AZ'))
