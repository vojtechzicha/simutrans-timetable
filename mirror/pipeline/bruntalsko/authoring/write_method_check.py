"""method-check-2026-12-22.md: the checks on the lines of 22 Dec 2026 (run after scripts/run.py --audits; --before <folder with the draft of 12 Dec>)."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
D = os.path.join(ROOT, 'data', 'derived'); ld = lambda p: json.load(open(p, encoding='utf-8'))
S = ld(os.path.join(D, 'schedule.json')); COV = S.pop('_coverage'); K = ld(os.path.join(D, 'check_trips.json')); sys.path.insert(0, os.path.join(ROOT, 'scripts')); import vehicles as VH; V = VH.load(S); CF = ld(os.path.join(ROOT, 'config.json'))
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read() if os.path.exists(os.path.join(ROOT, f)) else ''
BEF = sys.argv[sys.argv.index('--before') + 1] if '--before' in sys.argv else None; B = {}; SB = {}
if BEF:
    f = os.path.join(D, '_before.json'); subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(ROOT, 'scripts', 'check_trips.py'), '--quiet', '--base', BEF, '--json', f], check=True, stdout=subprocess.DEVNULL)
    B = ld(f); os.remove(f); SB = {k: v for k, v in ld(os.path.join(BEF, 'data', 'derived', 'schedule.json')).items() if k[0] != '_'}
def half(base):
    """runs with no departure when an interval row only takes runs within half its interval"""
    f = os.path.join(D, '_half.json'); subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(ROOT, 'scripts', 'check_trips.py'), '--quiet', '--half', '--base', base, '--json', f], check=True, stdout=subprocess.DEVNULL)
    n = ld(f)['totals']['noslot']; os.remove(f); return n
srt = lambda L: (len(L), L); T, TB = K['totals'], B.get('totals', {})
def form(x): return '; '.join(f"{y['name']} every {y['every']}, {sum(1 for g in y['legs'] if not g['untimed'])} rows" + (f" + {n} empty" if (n := sum(1 for g in y['legs'] if g['untimed'])) else '') + f", {'/'.join(str(len(g['real'])) for g in y['legs'] if not g['untimed'])} slots, {y['need']} bus{'es' if y['need'] > 1 else ''}" for y in x['sim']) or '–'
rows = []
for L in sorted(set(S) | set(SB), key=srt):
    v = K['lines'].get(L, dict(real=[0, 0], typed=[0, 0])); b = sum(y['need'] for y in SB.get(L, {'sim': []})['sim']); n = sum(y['need'] for y in S.get(L, {'sim': []})['sim'])
    rows.append(f"| {L} | {form(SB[L]) if L in SB else '–'} | {form(S[L]) if L in S else 'no line'} | {b} → {n} | {v['real'][0]} / {v['real'][1]} | {v['typed'][0]} / {v['typed'][1]} |")
sims = [f"| {s['sim']} | {s['every']} | {s['rows']}{' + ' + str(s['empty']) + ' empty' if s['empty'] else ''} | {'/'.join(map(str, s['slots']))} | {s['need']} | {' / '.join(map(str, s['typed']))} | {' / '.join(map(str, s['real']))} | {s['exact']} / {s['near']} / {s['n']} | {s['worst'] if s['n'] else '–'} |" for s in K['sims']]
s4 = re.search(r'Timed legs: .*', rd('audit-step4.md')).group(0); bad4 = re.findall(r'^\| (\S+) \| ([^|]+?) \| (\d+) \| ([^|]+?) → [^|]*\| (\w+) \|', rd('audit-step4.md'), re.M)
iv = sorted({r[1] for r in bad4 if r[2] != '480'}, key=srt); e8 = [f"{r[1]} from {r[3]}" for r in bad4 if r[2] == '480']
br = re.findall(r'^\[([^\]]+)\]', rd('audit-branch.txt'), re.M); each = re.findall(r'\[EACH WAY\] (\d+)', rd('audit-passing.txt')); one = re.findall(r'\[ONE WAY\] (\d+)', rd('audit-passing.txt'))
def oneway(slots, dur, empty):
    """buses of a line that carries people one way and comes back empty: slots 12:00-20:00, running time, empty run"""
    a = sorted((t + dur + empty) % 480 for t in slots); d = sorted(t % 480 for t in slots); best = min(sum((d[(i + k) % len(d)] - x) % 480 for i, x in enumerate(a)) for k in range(len(d)))
    return round((len(slots) * (dur + empty) + best) / 480)
nd = {y['name']: y['need'] for x in S.values() for y in x['sim']}
AP = {'814 + 815': ('814 out, 815 back', oneway([900], 36, 30) + oneway([940], 45, 30)), '816 + 815': ('816 out, 815 back', oneway([830], 38, 25) + oneway([870], 21, 25)),
      '851 + 852': ('851 with the 15:50 round and an empty run, 852 with its own', 1 + oneway([912, 1107], 37, 10)), '865 + 866 Dětřichovice': ('865 to Dětřichovice, empty to Andělská Hora and the 16:55 back; the 866 round', 1 + oneway([950], 25, 4))}
apart_txt = '; '.join(f"{k} {nd[k]} / {v[1]} ({v[0]})" for k, v in AP.items())
sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ROOT; _av, sys.argv = sys.argv, sys.argv[:1]
from lib import nm, AL
sys.argv = _av; TT = [(L, [AL(nm(z)) for z in t['stops']], t['times']) for L, tr in ld(os.path.join(D, 'trips.json')).items() for t in tr]
def fastest(p, q):
    r = [(tm[st.index(q, i + 1)] - tm[i], L, hm(tm[i])) for L, st, tm in TT for i, z in enumerate(st) if z == p and q in st[i + 1:]]
    return '{} min ({}, {})'.format(*min(r)) if r else 'none'
empty_txt = '\n'.join(f"| {y['name']} | {g['fr']} – {g['to']} | {g['rt']} | {fastest(g['fr'], g['to'])} | {fastest(g['to'], g['fr'])} |" for x in S.values() for y in x['sim'] for g in y['legs'] if g['untimed'])
CH = ld(os.path.join(D, 'chains.json')); RAN = {}
for v in CH.values():
    for z in v['seen']: RAN.setdefault((z['lic'], str(z['sp'])), set()).add(v['num'])
ON = {b['num']: n for n, bs in V.items() for b in bs}
def ran(y):
    """the buses that ran most of the line's real trips on 20 Oct"""
    c = {}; ids = {(t['lic'], str(t['sp'])) for g in y['legs'] if not g['untimed'] for t in g.get('trips', []) if (y['every'] != 480 or t['dev'] <= 3) and 660 <= t['d'] % 1440 < 1230}
    for k in ids:
        for n in RAN.get(k, ()): c[n] = c.get(n, 0) + 1
    return ', '.join(f"{n} {k} of {len(ids)}" + (f" (now on {ON[n]})" if n in ON else '') for n, k in sorted(c.items(), key=lambda q: (-q[1], q[0]))[:3]) or 'not seen'
SIM = {y['name']: y for x in S.values() for y in x['sim']}; VT = VH.totals(V)
come_txt = '\n'.join(f"| {n} | {b['num']} {b['type']} | {b['src']} | {ran(SIM[n])} |" for n, bs in V.items() for b in bs if b['src'] != 'seen')
short = [f"{y['name']} at {k} {min(v)} min" for x in S.values() for y in x['sim'] for k, v in y['waits'].items() if min(v) < 2]
md = f"""# Method check, Bruntálsko, 22 Dec 2026

The lines of `authoring/set_lines.py` on the timetable of Tue 15 Dec 2026 (152: Thu 17 Dec), against the draft of 12 Dec. None of them is built in the game.
Rules: `kb/rules/bus-sheets.md` "Simplified cards" in its form of the evening of 22 Dec 2026 (interval from 4 trips each way, exact below, short variants count as departures).

## Totals

| | 12 Dec | 22 Dec |
|---|---|---|
| Simutrans lines / buses | {TB.get('lines')} / {TB.get('buses')} | {T['lines']} / {T['buses']} |
| real trips 12:00–20:00 / typed departures | {TB.get('real')} / {TB.get('typed')} | {T['real']} / {T['typed']} |
| real runs with no typed departure of their own | {TB.get('noslot')} | {T['noslot']} |
| typed departures with no real run | {TB.get('spare')} | {T['spare']} |
| runs whose row starts or ends more than 10 min beyond the trip | {TB.get('beyond10')} | {T['beyond10']} |
| runs typed on the minute / within 3 min / more than 15 min off | {TB.get('exact')} / {TB.get('near')} / {TB.get('over15')} | {T['exact']} / {T['near']} / {T['over15']} |
| the draft's own measure: typed departures 12:00–19:30 with no trip of the row within 3 min | {TB.get('old_measure')} | {T['old_measure']} |

Intervals bend minutes by rule, so more runs are over 15 min off than in the draft; far fewer have no departure or are invented. One counter for both states:
`scripts/check_trips.py` (one typed departure per real run, least total deviation; a run is one trip, or the trips one bus runs straight on).
On an interval row a run counts as served within 0.6 of the interval (at most 60 min). The counter first used half the interval; with that this page has {half(ROOT)} runs with no departure and the draft {half(BEF) if BEF else '?'}.

## Per public line

| Line | 12 Dec | 22 Dec | Buses | Real each way | Typed each way |
|---|---|---|---|---|---|
""" + '\n'.join(rows) + """

"Each way" is read along the line's longest trip; a joined row counts for the line it starts as. Fewer typed than real only on: 833 and 851 (read along
one direction: 833 has 9 and 10 in all, 851 with 852 8 and 8), 885 (Ovčárna 12:30 – Hvězda: 891 leaves at the
same minute), 901 (the 12:17 from Holčovice is the slot leaving Zlaté Hory at 11:44).

### Interval or exact, where both were counted
| Line | Exact | Interval | Taken |
|---|---|---|---|
| 801 | 4 lines, 7 buses | 60 + 60 + 240, 3 buses | interval |
| 802 | 3 lines, 3 buses | 80, 1 bus (minutes off in all: 109; every 90: 205) | interval, every 80: the bus's own round is 76–77 min |
| 805 | 2 lines, 2 buses | 90, 1 bus (every 120: 1 bus, 201 min off against 73) | interval |
| 811 (without Sosnová) | 2 buses | 120, 1 bus | interval |
| 819 | 7 slots a row, 4 buses | 60, 2 buses (every 80 is under the real number) | interval |
| 822 | 5 slots a row, 2 buses | 90, 1 bus | interval |
| 832 | 2 lines, 3 buses | 120, 2 buses | interval (4 out, 3 back; all are long trips) |
| 861 | 3 lines, 5 buses | 60, 3 buses, 95 min off; every 80, 2 buses, 230 min off | every 60: the peak runs hourly (14:50, 15:50, 16:50) |
| 862 | 5 slots a row, 2 buses | 90, 1 bus | interval |
| 863 | 3 lines, 6 buses | 90, 2 buses | interval |
| 877 | 2 lines, 5 buses | 60, 3 buses | interval; hourly at :40 from 14:40 to 17:40 |
| 880 | 2 lines, 2 buses | 60, 1 bus, 115 min off; every 80, 1 bus, 235 min off; every 90, 1 bus, 305 min off | every 60 (coordinator, after the review) |
| 901 | 4 slots a row, 3 buses | 120, 2 buses | interval: Zlaté Hory keeps every 2 hours to the minute |
| 909 | 3 lines, 4 buses | 90, 2 buses | interval |
| 910 | 3 lines, 5 buses | 80, 2 buses, 6 each way as in reality (every 90: more minutes off) | interval, every 80 |
| 833 | 4 lines, 4 buses, all real trips on the minute | 120 to Osoblaha, 2 buses, and three short lines more | exact: one or two trips to each end |
| 907 | 3 slots a row, 1 bus (+ Mnichov 1) | 120, 1 bus, up to 25 min off | exact: three trips each way |
| 817 | 3 rounds, 1 bus (+ Úvalno 1) | 90, 6 rounds for 3 | exact |
| 922 | 3 slots a row, 1 bus (+ Horní Město 1) | 120, 1 bus, up to 30 min off | exact: three trips each way |
| 874 | 2 lines, 2 buses, as on 20 Oct | – | exact |

### Lines that need more than twice the draft's buses
833 (1 → 4), 831 (1 → 3), 865 and 866 (1 → 4 together): the draft typed one bus's trips and left the others out (833: 3 of 10 real runs). On 20 Oct 2026 the 833 trips took five buses
(82-1005, 82-1006, 82-1202, 82-2005, 83-1205) and those of 865 / 866 three. 831: the night-shift bus to the industrial zone and the 14:05 to Město Albrechtice have ends of their own.

## Per Simutrans line

| Simutrans line | Every | Rows | Slots a row | Buses | Typed 12–20 | Real runs on them | On the minute / within 3 / runs | Worst, min |
|---|---|---|---|---|---|---|---|---|
""" + '\n'.join(sims) + f"""

Over two rows (every 480), none over four: 851 + 852 (four rows of two: the two town lines as one bus runs them all afternoon), 865 + 866 Dětřichovice (four of one: the pair 865 / 866 at Světlá Hora and Andělská Hora),
865 + 866, 817, 833 + 902, 874 and 874 Životice (three of one: one real bus each, as on 20 Oct). No line has more than four slots a row.

## Joined lines
- **Through** ("bez přestupu" rows of Navaznosti.txt, checked in `scripts/02c_joined.py`), by the ruling of 22 Dec (a: twice or more 12:00–20:00; b: a part with no other line):
  865 → 866 at Světlá Hora, 13:39 and 14:19: (a), and (b) for the 866 to Podlesí. 833 → 831 at Osoblaha 14:12 / 14:17: (b), neither the 12:35 to Osoblaha nor the 14:17 to Dolní Povelice has another line.
  902 → 833 at Jindřichov 15:37 / 15:39: (b), the school trip and the 15:39 to Osoblaha have no other line. 833/18 → 833/11 and 833/36 → 833/35 at Hlinka, 832/11 → 832/19 at Dolní Povelice: one line number.
  832 (Krnov 10:30) → 833 → 831 (Slezské Pavlovice 12:17): once, and all parts are slots here (832 10:20, 833 Hlinka 11:56, 831 12:17): named on the cards of 831 and 832, no line of its own.
- **Switching, one line because it takes fewer buses** (chains of 20 Oct 2026): 814 + 815 and 816 + 815 (joined / apart, counted from the running times: {apart_txt}). 865/14 → 866/11 (15:44 → 15:50) has no "bez přestupu" row.
- Every other real turn between lines (the chains of 20 Oct and the poll of 22 Dec show them all afternoon) is typed apart.

## Buses
Counted row by row (`scripts/05b_joined.py`): each slot of an every-480 line runs as long as its real trip, an interval line as long as its full trip; the next row leaves at least 2 minutes later. Shorter turns only
where the timetable itself turns the line's own bus so (same bus on 20 Oct, or the only bus of the line): """ + ', '.join(short) + f""".
The buses are the kraj-wide handout `registers/MSK/{os.path.basename(os.path.dirname(VH.FILE))}/roster.json`: {VT['seen']} seen or recorded on their line, {VT['designed']} designed, {VT['extra']} extra; to draw: {', '.join(VH.to_draw(V)) or 'nothing'}.

| Simutrans line | Bus not seen on it | | Ran its trips on 20 Oct 2026 |
|---|---|---|---|
{come_txt}

## Shared audits
- `audit-step4.md`: {s4} Read over 12:00–20:00, not two hours, so every slot is tested. The interval lines fail it by the rule (minutes bent): {', '.join(iv)}. The exact ones: {'; '.join(e8)}:
  each is the slot that balances the row (the real trip runs at another hour) or, for 909 Leskovec 15:43 and 873 12:54, the bus coming back; all are on the page under To check or in the row.
- `audit-branch.txt`: {len(br)} rows read at a midpoint, {'all ok' if set(br) == {'ok'} else ', '.join(sorted(set(br)))}.
- `audit-path.txt`: {rd('audit-path.txt').count(' slot ')} slots whose trip takes another road; the card names the stops.
- `audit-passing.txt`: EACH WAY on {', '.join(each) or 'none'}, ONE WAY on {', '.join(one) or 'none'}: interval lines, and exact ones only for a short trip named on the page; it asks for 3 minutes. The trips are on the pattern within the minutes given in the table above.
- `audit-simplify.md` (`../audit/simplify_check.py` against the draft): no line over the limit, no stop lost; its "LOST" list is trips now more than 10 min from a slot (interval lines).
- Coverage: {COV['served']} stops served 13:00–19:00, all on a line here or on 920 (Opavsko: {', '.join(COV['elsewhere'])}). Uncovered: {len(COV['uncovered'])}.
- `../audit/thin_both.py`: only roads named on the page (801 by Kostelec, 822 by Chomýž, 862 by Karlov, 878 by Pod Kopřivnou, 885 Ovčárna – Hvězda beside 891).
- `scripts/check_page.py`: values, buses, stop lists, limits, each-way counts, and every minute under "Real departures, whole day" against the timetable.

## Timetable versions
- 907 (853907) and 824 (852824) have a diversion version valid as long as the regular one (13 Dec 2026 – 11 Dec 2027): read as run (`scripts/02b_other_days.py`). 907 passes rozcestí Ludvíkov and, but for
  the 12:50, Železná, rozcestí without stopping; seen on the live map on 22 Dec at 17:06 (907/26: Rákosí, then Dřevokombinát). 824 keeps its stops on the 12:05 and the 14:18 and runs 4–6 min longer (not seen on the map: the poll starts at 16:47).
- 874 and 852 have two regular versions each, trip for trip the same. 861, 901 and 880 have diversions that end by 20 Dec: regular. No other licence has a long diversion.

## Empty runs
Typed minutes against the fastest real trip with passengers between the same two stops (whole day, any line).

| Simutrans line | From – to | Typed | Real, the same way | Real, the other way |
|---|---|---|---|---|
{empty_txt}

Dolní Povelice – Osoblaha: bus 82-2005 did it in 11 min on 20 Oct (831/16 at Dolní Povelice 14:33, 833/20 from Osoblaha 14:44), so the 14:44 leaves on arrival. 891 pila has no empty run: the first design had 22 min back to
Ovčárna, the real trip takes 43. It now comes back as the real 8:32 (slot 16:32), and the 16:30 to pila is named, not typed.

## Rows on a longer road than some of their trips (`full_rt`)
814 back by Zátor, točna (40 min; the 14:15, 15:55 and 18:50 really take 30) and 818 out by Úvalno, K Pochni (36 min; the 15:10 really takes 29, so it misses the 15:40 from Úblo to Skrochovice): every departure is counted with the
road's own time. The buses stay the same. 877 goes straight; Malá Štáhle, restaurace is on 920 (Opavsko page).

## Not a mistake
- 806 and 151 have no timetable from 13 Dec; 803 runs only before 7:00 and after 21:00. 876 (Ryžoviště 12:44) and 914 (Bruntál 6:35, Olomouc 11:50) have their line.
- 914 leaves before 12:00, but its 11:50 passes nine stops after that. Buses 12:00–20:00, both ways, real / typed without 914: Horní Loděnice, Nové Dvorce 4 / 2 and restaurace 5 / 4; Dětřichov, Krahulčí, rozcestí 5 / 4, škola 6 / 5, pila 7 / 6;
  Lomnice, zastávka u hřiště, farma and Tylov 7 / 6 each; Valšov, u Malovaných 7 / 6. No other bus goes from Horní Loděnice to Dětřichov, Lomnice and Bruntál.
- Left out: the stops without a bus between 13:00 and 19:00 are checked against every licence of the export, bus and town (`scripts/02d_other_buses.py`). Licences 890921, 890922, 950901 and 950904 of Olomoucký kraj stop in the okres and have no card.
- Every trip of Tue 15 Dec runs on every workday 14–18 Dec; 152 runs Mon, Thu, Fri.
"""
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write(md); print('method-check-2026-12-22.md', len(md), 'chars')
