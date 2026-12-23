"""method-check-2026-12-22.md from the finished schedule (numbers) and the hand decisions below (texts).   python3 -X utf8 authoring/method_check_1222.py [table]"""
import collections, csv, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); W = sys.argv[1:]
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
TR = lib.load('trips.json'); S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; CF = lib.CONFIG; hm = lib.hm; OLD = {k: v for k, v in json.load(open(os.path.join(PIPE, '_snapshots', 'zlk-2026-12-22', 'slovacko', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}
for tr in TR.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
lab = CF['line_labels']; L_ = lambda l: lab.get(l, l); IN = lambda m: 720 <= m < 1200
def parity(L, a, b, st):
    """odd or even trip numbers: the direction of a row on line L"""
    c = collections.Counter()
    for t in TR[L]:
        k = [t['S'].index(z) for z in st if z in t['S']]
        up = sum(y > x for x, y in zip(k, k[1:])) - sum(y < x for x, y in zip(k, k[1:]))
        if len(k) > 1: c[t['sp'] % 2] += up
    return max((1, 0), key=lambda p: c[p])
typed = collections.defaultdict(lambda: [0, 0]); real = {L: [sum(IN(t['dep']) and t['sp'] % 2 == p for t in tr) for p in (1, 0)] for L, tr in TR.items()}
for x in S.values():
    for y in x['sim']:
        G = y['legs']; prev = None
        for g in G:
            if g['untimed'] and g['note'].startswith('empty'): prev = None; continue
            q = [m for r in (g['real'] if not g['untimed'] else [z + prev[1] for z in prev[0]]) for m in range(r % y['every'], 1440, y['every'])]
            n = sum(IN(m) for m in q); L = g['lines'][0]
            typed[L][0 if parity(L, g['fr'], g['to'], g['stops']) == 1 else 1] += n; prev = (g['real'] if not g['untimed'] else [z + prev[1] for z in prev[0]], g['rt'])
def tot(S): return dict(lines=sum(len(x['sim']) for x in S.values()), rows=sum(len(y['legs']) for x in S.values() for y in x['sim']), values=sum(1 + len(g['real']) for x in S.values() for y in x['sim'] for g in y['legs'] if not g['untimed']),
                        buses=sum(y['need'] for x in S.values() for y in x['sim']), e480=sum(y['every'] == 480 for x in S.values() for y in x['sim']))
A, B = tot(OLD), tot(S)
def mins(y):
    o = []
    for g in y['legs']:
        if g['untimed']: o.append('E' if g['note'].startswith('empty') else 'T as ' + L_(g['lines'][0])); continue
        o.append(' '.join(':%02d' % (r % 60) for r in g['real']) if 60 % y['every'] == 0 else ' '.join(hm(t) for t in range(720, 1200) if t % y['every'] in g['real'] and (y['every'] == 480 or t < 720 + y['every'])))
    return ' / '.join(o)
T = ['| Public line | Real 12–20 (odd / even trips) | Typed 12–20 | Simutrans line | Every | Rows | Buses | First departures from 12:00, row by row |', '|---|---|---|---|---|---|---|---|']
for L in sorted(TR, key=lambda l: (len(l) > 3, l)):
    sims = S.get(L, {}).get('sim', []); r = f"{real[L][0]} / {real[L][1]}"; ty = f"{typed[L][0]} / {typed[L][1]}"
    if not sims: T.append(f"| {L_(L)} | {r} | {ty} | {'on other cards' if sum(typed[L]) else 'left out'} | | | | |"); continue
    for i, y in enumerate(sims): T.append(f"| {L_(L) if not i else ''} | {r if not i else ''} | {ty if not i else ''} | {y['name']} | {y['every']} | {len(y['legs'])} | {y['need']} | {mins(y)} |")
if W and W[0] == 'table': print('\n'.join(T)); print(A, B); sys.exit()
K = list(csv.reader(open(os.path.join(ROOT, 'through-links.tsv'), encoding='utf-8'), delimiter='\t'))[1:]; ty_ = [k for k in K if k[7] == 'typed']; dr = [k for k in K if k[7] == 'dropped']
txt = f"""# Method check, Uherskohradišťsko, 22 Dec 2026

It replaces `method-check-2026-12-12.md` as the record and holds the design after the independent review (evening of 22 Dec). Timetable: CIS JŘ export of 11 Dec 2026, Tue 15 Dec 2026; the coaches 801 and 59 of Fri 18 Dec, because they don't run on Tuesdays. All 56 lines of `scope.json` are read; coach 260 has no stop here, coach 59 came in.
No bus line of the page is built in the game. The designs are in `authoring/set_lines.py`; `scripts/06_checks.py` writes the To check entries, `scripts/07_links.py` the run-on ledger `through-links.tsv`.

## Totals

| | 12 Dec draft | Now |
|---|---|---|
| Simutrans lines | {A['lines']} | {B['lines']} |
| Rows | {A['rows']} | {B['rows']} |
| Typed values (Every, Offset, Also at) | {A['values']} | {B['values']} |
| Buses | {A['buses']} | {B['buses']} |
| Lines every 480 | {A['e480']} | {B['e480']} |

Before the review the design had 71 lines, 167 rows, 347 values, 92 buses and 32 lines every 480.
Real trips leaving 12:00–20:00: 715. 365 have a departure of the page at their minute or one off, 574 within 10 minutes, 668 within 20, 11 are more than 30 minutes off.

## Per public line

Real = trips leaving their first stop 12:00–20:00, odd and even trip numbers. Typed = departures of the rows run under that number, also on other cards. T = the same bus runs straight on, E = empty.

""" + '\n'.join(T) + f"""

## Run-ons (rule 8)

{len(K)} run-ons of the page leave 12:00–20:00; {len(ty_)} are typed ({sum(k[0] == k[2] for k in ty_)} of them one number going on), {len(dr)} dropped. The ledger has each with its side effect and what typing it would take.
Two or more links 12:00–20:00: 185 ⇄ 385 (5), 382 → 185 (2), 353 ⇄ 351 (3), 360 ⇄ 361 (2). One part has no other line: 346 → 353. Clean: 382 → 381 (382 has no interval line).
The run-ons add two every-480 lines beside interval lines: 382 + 185 and 353 + 351. 385 + 185 is the interval line of 385 itself; 360 + 361, 382 + 381 and 346 + 353 are the only lines of 360, 382 and 346.
Dropped after the review: 180 → 185 (19:00) and 381 → 385 (11:55), one link each in the afternoon.
Not a run-on but one line by rule 9 (the bus changes number, everyone gets off, a bus is saved): 351 + 356 at Kunovice, Let (3 buses, apart 4); 323 + 322 at the Uherský Brod terminal; 333 + 343 at Volenov (out as 333, back as 343) and 333 + 343 Nivnice.

## Hand decisions

- **Interval:** the nearest plain interval with at least the real departures, counted on the road with every line of the page; the busier direction decides. Denser than that, each without one more bus: 397 every 90 (120 would do; 90 is closer to the minutes), 321 every 60, 333 + 343 every 60 (Suchá Loz has 8 real buses each way, two of them of 330 and 331, which here run straight), 331 every 80 (the 12:25, 15:05 and 18:30 are exact) and 956 every 40 (carries the trips to Uherský Ostroh too). 351 is every 90 and not 120, because seven real buses run Uherské Hradiště – Vlčnov and only two are on 351 Uherský Brod.
- **Three or fewer, exact:** 181, 350, 360, 371, 382, 341, 346, 351 Uherský Brod, 353 Hluk, 366 Hostějov, 355 škola, 356 Let, 374 Let, 361 Chabaně, 330 Vápenice, 395 Hribovny, 397 Bzová, 900 Nemotice, MHD Uherské Hradiště 14 (shift trip). Where a row needs one more slot than there are real trips: a real trip 8 hours earlier or later (350 5:05, 351 9:05, 395 11:34), else a departure that only brings the bus back, named on the card (382 16:05, 341 13:49, 353 Hluk 15:45, 374 Let 14:00 / 16:55).
- **Bent to save a bus:** 360 12:15 → 12:10 and 13:00 → 13:05; 346 14:45 → 14:56; 353 + 351 14:45 → 14:47; 341 14:25 → 14:26; 351 + 356 15:50 → 16:02; 366 Hostějov 13:05 → 13:55.
- **321** (factory line) keeps the plain interval, from Slovácké strojírny at :41 (real 13:43, 14:38, 15:35). The exact form is one line every 480 with 12 values and the same bus; it is under To check with its values.
- **385 + 185** every 120 with one bus: Velký Ořechov 12:52, Otrokovice 13:56, and 185 from Otrokovice at 12:20 (15:00 exact). With Velký Ořechov 12:45 and Otrokovice 13:49 it would pass Topolná at 14:17 and 18:17, a minute from 185 at 14:18 and 18:18.
- **382 + 185** has five rows: out as 382 and 185 (15:05, 18:10 from Pašovice), back as 185 and 385 (16:10, 19:05), one bus, four run-ons, to and from Otrokovice, Baťov, out with the stops of 185/9 by the station. An empty run back from Otrokovice would leave the 16:17 and 19:05 run-ons untyped.
- **333 + 343** comes back from Volenov at :35 (the real 15:35), not at :30: at :30 it would reach Uherský Brod together with all four buses of 390, and with 330 twice.
- **300** stays one line of four rows every 60: exact half-hourly minutes, 3 buses, each runs both branches; two lines need 4. The evening (all to Petříkovec from 17:35) cannot be typed in a day that repeats every 8 hours.
- **361:** the Chabaně trips 14:30 and 16:15 have their own line; the 13:30, which only calls at the crossroads and dědina, counts on the main line.
- **351** runs by Popovice both ways (as 351/29 18:15 out and 351/2 4:30 back): from Popovice towards Uherské Hradiště the real buses are 13:00, 13:42 (350), 14:25 and 15:30.
- **381** runs out by Bílovice, točna and back by Částkov, as the real 13:52 and 19:05.
- **185** goes round by Mistřice, Javorovec both ways, as every second real trip; the out road is 185/19 to Napajedla (Komárov is on it) and 185/9 from there (it calls at the Otrokovice station and runs on to Baťov).
- **390** is one line all the way by Rudice: the real bus of 13:05 Šumice – Rudice – 13:25 Bojkovice and of 16:08 Bojkovice – Rudice – 16:35 Uherský Brod does it.
- **330** every 80 with one bus needs the straight road at Starý Hrozenkov; the customs house (celnice) is left out for that.
- **356** leaves both ends at :10: from Hluk, Autopal as the real 14:10 after the shift; from Uherské Hradiště, because at :02 it would leave 2 minutes after 956 every two hours.
- **Spacing (rule 7):** the offsets of the lines sharing Uherský Brod – Bánov (330, 331, 333), Uherský Brod – Nivnice (340, 341, 342, 345), Uherské Hradiště – Bílovice (180, 185, 380, 381), – Zlechov (361, 366), – Huštěnovice (376, 377), – Ostrožská Nová Ves (356, 956), – Hluk (352, 355), – Jalubí (374, 374 Tovární) and Bílovice – Otrokovice (185, 385 + 185, 382 + 185) were chosen together, both directions. Joined lines and rings were compared stop by stop with every other line, by their own running times.
- **Coaches:** 391 Praha 12:05 (Fridays and Sundays 10:05) and Brno 20:10 → Praha run through to and from Trenčín without a stop in this area; not typed, named on the card (2 more coaches). 801 on a Friday: Uherský Brod 12:50 and Brno 15:00 with one coach. 59 + 801: coach 59 comes from Brno at 10:40 (Uherský Brod 12:15), goes to Trenčín and is back at 15:00; its minutes at Uherský Brod (15:00), Uherské Hradiště (15:22) and Staré Město (15:25) are those of the 15:00 of 801, the operator is the same (IČO 02850354): most likely one coach, a round of exactly 8 hours.

## Left out, with the reason

175 (no trip starts between 11:00 and 21:00; its road is on 165, 170 and 265), MHD Uherské Hradiště 2 (afternoon trips on the roads of lines 1 and 6, no stop of its own), MHD Uherské Hradiště 10 (two trips of the line 3 buses), MHD Uherské Hradiště 15 (one afternoon trip, no stop of its own), MHD Uherské Hradiště 16 (one trip at 5:05), coach 260 (no stop here; no record for over a year), coach 804 (Sundays only), 322 and 343 (on the cards of 323 and 333), 59 (on the card of 801).
Single trips named on their card: 371 12:05, 18:00, 18:10; 360 14:50 / 15:20; 351 12:15 and 16:15; 350 13:42; 346 15:56; 355 18:23; 333 + 343 14:15; coach 391 as above.
Stops left out: Močidla, Bánov Obecní úřad, Buchlovice Zahrady, Polešovice škola, Bratří Mrštíků, Fučíkova čtvrť, Kostelany rozcestí 0.5, Starý Hrozenkov celnice, Otrokovice Štěrkoviště (reasons in `coverage_exceptions`). Named on its card: Březolupy škola (380, one call at 12:38).

## Checks

- `simplify_check.py`: LIMIT 0; SWITCH 11 lines: the six joins above, the four rule-9 lines and coach 59 + 801. STOPS 21: 17 are stops of 175 and coach 260, on other pages; Kelníky is on the rows without a time of 385 + 185 and 382 + 185 (the check skips such rows); Kostelany rozcestí 0.5, Starý Hrozenkov celnice and Otrokovice Štěrkoviště are left out on purpose. THIN 390: one typed departure stands for two real part trips.
- `thin_both.py`, eight rows: 181 (Mistřice loop, on 185), 300 (Petříkovec 8 instead of 11), 320 (Osvoboditelů, on 321), 352 and 355 (Hluk, Autopal, on 356 every 60), 365 (the crossroads stop), 371 (station trips), 397 (Starý Hrozenkov – Vyškovec, on 330).
- `village_check.py`: Nezdenice 9 of 16 and Rudice 8 of 12: the typed buses run through where the real ones end and start again, so one typed bus stands for two trips. Counted per direction every road there has at least the real number, but for Šumice → Nezdenice (4 of 5 without the coach).
- `registers/PLK/settle_check.py` (settlement, big place and direction, 23 Dec): 185 from Otrokovice had passed Kněžpole without a stop, because the row had the stops of the 15:00, the only trip that does; now it stops there (Otrokovice → Kněžpole 0 → 6, really 4). `audit/share_check.py`: Hostějov had two of its three buses; now three with the same bus (366 Hostějov: 12:35 exact, the real 13:05 at 13:55). Nezdenice stays on the list only because the typed 390 runs through where the real buses end and start again. What is left is on purpose: MHD Uherské Hradiště 2 (change at the bus station), Starý Hrozenkov celnice, and the 181 that leaves Uherské Hradiště before noon.
- `spacing_check.py`: no line to move. Own check with joined lines and rings: no joined line or ring rides with another line; the pairs that do are town lines on the operator's own minutes (1 + 3, 3 + 6) or short town stretches with many lines, where the wait is shorter than really.
- Own count of every directed stretch, all lines together: eight village pairs have one bus fewer than really, none two: Boršice crossroads ⇄ Buchlovice, Praha → Brno and Staré Město → Brno (coaches; in Staré Město 59 and 801 have the same minutes, most likely one coach), Staré Hutě → Stupava (the 19:16, 4 stops), Staré Město → Kostelany (two real buses at 12:55), Vlčnov → Dolní Němčí (once a day), Šumice → Nezdenice. A direct ride that is gone: Suchá Loz → Bystřice (18:30 of 330 and 19:10 of 331), named on the card of 330.
- Own follow of the buses through the typed slots with the real running times: 87 buses, every slot used once; turns under 2 minutes only where the timetable has them (MHD Uherské Hradiště 4, 5, 6, Kunovice Let, Uherský Brod terminal 13:30, Hribovny, Bzová). The longest schedule has 124 entries.
- `audit-step4.md`: most interval rows fail Step 4 on purpose (bent minutes); `audit-path.txt`, 7 slots whose real trip takes another road for a few stops.
"""
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write(txt); print('written', len(txt))
