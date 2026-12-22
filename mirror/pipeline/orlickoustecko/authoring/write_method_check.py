"""Writes method-check-2026-12-22.md and through-links.tsv: per line the real trips 12:00-20:00 each way, what is typed, what is left off and why, the buses of the 12 Dec design and now.
The counts come from data/derived/schedule.json, facts.py and the audit files, the reasons are written here. Rerun after scripts/run.py --audits."""
import csv, json, os, re
from facts import *
D_ = os.path.join(ROOT, 'data', 'derived'); OLD = os.path.join(PIPE, '_snapshots', 'pak-2026-12-22', 'orlickoustecko', 'data', 'derived', 'schedule.json')
S1 = json.load(open(os.path.join(D_, 'schedule.json'), encoding='utf-8')); S0 = json.load(open(OLD, encoding='utf-8')); CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8')); LAB = CF['line_labels']
A = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
sims = lambda S: [(L, s) for L, x in S.items() if L[0] != '_' for s in x['sim']]
sh = lambda z: z.replace('Ústí nad Orlicí, ', 'Ústí, ').replace('autobusové nádraží', 'AN').replace('autobusová stanice', 'AS').replace('železniční stanice', 'žst').replace(', Terminál Jana Pernera', '').replace('náměstí', 'nám.').replace(' nad Orlicí', '')
# the stretch each public line is counted on: from, to (both ways; the line's own trips against every row that carries its number)
ST = {'860': (LA, 'Rychnov na Moravě, kostel'), '870': (LA, 'Tatenice, točna'), '871': ('Tatenice, točna', 'Cotkytle, obecní úřad'), '904': (DC, US), '907': (LA, US), '906': (US, 'Dolní Houžovec'), '911': (LA, LE), '912': (LA, JA), '913': (LA, DC), '934': (LA, CT),
      '935': (CT, 'Ostrov, pošta'), '950': (LA, KR), '954': (KR, 'Králíky, Boříkovice, kostel'), '964': (LA, VY), '951': (KR, 'Hanušovice, železniční stanice'), '953': (KR, 'Horní Lipka, konečná'), '980': (ZA, KR), '963': (ZA, JA), '960': (JA, LE), '961': (JA, 'Na brodě'),
      '962': (JA, 'Sobkovice, kostel'), '970': (LE, ZA), '971': (OEZ, 'Nekoř, náměstíčko'), '972': (US, LE), '973': (US, LE), '982': (ZA, 'Česká Rybná, dolní točna'), '243': ('Kunvald, Kampelička', 'Bartošovice v Orlických horách, obecní úřad'), '902': (US, ZA), '900': (CT, US),
      '903': (US, 'Orlické Podhůří, Rviště'), '905': (US, 'Brandýs nad Orlicí, splav'), '920': (VM, US), '930': (CT, LI), '931': (US, 'Vamberk, náměstí'), '932': (CT, 'Řetůvka, křižovatka'), '933': (LI, CT), '991': ('Vamberk, náměstí', 'Hradec Králové, Terminál HD'),
      '705100': (US, 'Hylváty, Dukla'), '940': (VM, CK), '943': (CZ, 'Skořenice, náves'), '922': (VM, 'Bučina, náves'), '923': ('Nové Hrady, náměstí', 'Proseč, náměstí'), '924': (VM, 'Luže, Košumberk'), '925': (VM, 'Řepníky, kulturní dům'), '926': (VM, 'Sruby, střed'),
      '927': (VM, 'Jenišovice, obecní úřad'), '910': ('Rudoltice, hlavní silnice', 'Opatov, dolní konec')}
def typed(L, a, b):
    n = 0
    for x in D.values():
        for s in x['sims']:
            for g in s['legs']:
                if not pax(g) or L not in g.get('lines', [next(k for k, v in D.items() if v is x)]): continue
                i = next((k for k, z in enumerate(g['stops']) if a in z), None)
                if i is None or not any(b in z for z in g['stops'][i + 1:]): continue
                n += sum(1 for q in g['_sl'] for m in range((q + g['_off'][i]) % s['every'], 1440, s['every']) if IN(m))
    return n
WHY = {
 '860': 'Two lines every 120 instead of seven slots every 480 and one more line: one value a row, every real minute but the 15:45 (15:40) and the 18:35 (18:40) kept. Rychnov, horní gets every second bus.',
 '870': '910 → 870 at Lanškroun three times (15:40 → 15:45, 16:40 → 16:45, 18:40 → 18:45): through line every 120, Svitavy in even hours, which hits three of the four real fast 910 (14:05, 16:05, 18:05) and the only 870 out by Koruna (18:45). 870 fills the other hours. 870 → 871 at Tatenice twice, back once: '
        'every 90 at 12:00 and 15:00 from Lanškroun and 13:44 from Herbortice, all three links at their minutes; every 120 with 1 bus would leave Strážná and Cotkytle one bus short. The stretch counted includes the buses of 870 + 871. Třebařov – Lanškroun: eight of nine, the ninth is the 14:21 of 860.',
 '904': '907 → 904 six times, 904 → 907 three times: one through line every 60 at the real minutes, 3 buses. The Rudoltice variant (17:36 and 17:38) is folded in: Rudoltice loses its one evening bus each way to Ústí nad Orlicí; a line of its own would need a bus for it.',
 '906': 'Four out, two back; every 120 with one bus covers both and reaches the real far end, Lanškroun. The exact form needs 2 buses. Out by Hylváty as the 12:50 and the 14:30, back from Dolní Houžovec as the 13:20.',
 '911': 'Kept. OEZ (one trip each way) is on 913, 960 and 971.', '912': 'Three minutes earlier from Jablonné closes the round with 2 buses instead of 3.',
 '913': 'All buses on to OEZ, the end of the real 12:36 and 13:36, at no extra bus. OEZ has 13 real buses in and 11 out, now 22 each way with 960 and 971. The 15:59 to Jablonné and the 17:41 by Horní Třešňovec are single trips: Dolní Čermná, Petrovice, Verměřovice – Jablonné and Horní Třešňovec – Dolní Čermná lose their only bus of the afternoon; every village keeps its buses to Lanškroun and Letohrad.',
 '934': 'One value a row instead of two; every 80 would be one short at Třebovice and Rybník.', '935': 'Every 120 to Lanškroun, the end of the real 18:33; the same bus as to Ostrov only.',
 '950': '950 → 980 three times, 980 → 950 four times: through line every 60 at the real minutes, 4 buses; apart also 4 (950 every 80 with 2, 980 every 60 with 2). The short trips Králíky – Červená Voda and Moravský Karlov are folded in: on the straight road eight real buses each way, eight typed and the shift bus.',
 '954': 'One two-row line instead of six rows of 954 and 950. Links: 954 → 950 at Červená Voda (12:41 on as 13:04) dropped, it would need a line every 480 beside this one; 954 → 954 at Dolní Lipka, horní (13:46 / 14:03) is one round whose stops are all on this line.',
 '964': 'Lanškroun – Jablonné every 120 keeps the through trips (15:46, 18:21, 15:30); Horní Heřmanice exact, three each way; 964 Výprachtice is the own afternoon of one real bus, 12:20 to 15:15, four rows: the two rounds by Bystřec (964 → 964 at Výprachtice, 12:39 → 12:41 and 14:49 → 14:51) at their minutes and the 13:10 and 14:01 by Orličky. With 964 every 120: Orličky five from Jablonné and seven to it for five and six, Výprachtice and Bystřec as really or more.',
 '951': '930227 has one trip on this road in the afternoon (Králíky 13:55 to Hanušovice, none back) and it is typed on no page: real two each way with it. Every 240 would give two each way at the real 951 minutes and leave the bus idle for hours; every 120 is the same bus and puts one at 13:19.',
 '953': 'Every 160 is the spacing of the two real rounds to Dolní Hedeč (13:43, 16:23).', '980': 'Dolní Morava: every 90 hits two of the four rounds, every 120 none. The 18:18 on to Žamberk is one trip.',
 '963': 'No through mark in the export: a switching pair. Joined 2 buses, apart 3 (963 every 60 needs 2: 27 + 30 minutes and the turns are more than an hour). 960 runs on to OEZ as the real 14:10 and 14:30 do: the turn of 2 minutes there is the real one.', '961': 'Kept.', '962': 'Kept.', '970': 'The main line kept; every 40 with one bus would be one short. 970 OEZ: 970/32 and 970/33 run only for the works. The other two trips by OEZ, 13:05 from Žamberk and 14:31 from Letohrad, go on to the other town and are typed as slots of 970; typed here too they would run twice in the same minute and need a second bus (the 13:05 is at OEZ at 13:22, too late for the 13:30).',
 '971': 'Six buses out as far as Nekoř: every 80 to the real far end. Two buses as before (971 and 971 Nekoř).', '972': 'Kept.', '973': 'Three out, two back: exact, the way back 4 minutes later, 1 bus instead of 2 every 60.',
 '982': 'Three rounds of three lengths; the exact way back of the 12:25 and the 18:35 would start at other stops, which one two-row line cannot type. All run to Slatina.', '243': 'Kept, exact: one bus, four real trips.', '902': 'Kept. Out by the road of the 11:41, back by that of the 15:00: both have every stop of the straight road, Česká Rybná and the railway crossing, and the way out takes the same 71 minutes. Česká Rybná: one real bus from Ústí nad Orlicí, eight typed.',
 '900': 'Kept.', '903': '903 → 940 and 940 → 903 at Choceň, once each: clean, the through line takes the odd hours at the real minutes of all five 940 Sloupnice trips, 903 the even hours at its own. 4 buses, as many as apart.', '905': 'Kept.', '920': 'Kept, exact.',
 '930': 'Every 40 on two lines of one bus each; Svinná on every second one, with buses both ways (really one, out). 4 buses → 2.', '931': 'Exact. The bus from Kvasiny has five hours at Ústí nad Orlicí (15:35 to 20:26) and takes the 17:40 from Vamberk, with an empty run there: 58 + 58 + 73 + 35 + 90 + 35 + 131 = 480 minutes. The six afternoon trips of licence 661931 (Transdev) are on Rychnovsko.', '932': 'Every 80 the whole way instead of three lines: 4 buses → 2.', '933': 'Kept.',
 '991': 'Exact, two real trips and an empty run back to Rychnov. Joined with the 17:40 of 931 it saves no bus (2 either way) and has no through mark: apart.', '705100': 'Two rings, each with a Kerhartice end, every 80: ten rows of a day copied out → four rows, the same 2 buses. Measured by hand: a round leaves the railway station every 38 and 42 minutes in one direction and every 34 and 46 in the other.',
 '940': 'The real minutes from Vysoké Mýto would leave Ústí nad Orlicí together with 905 (:16 in even hours).', '943': 'Kept, exact: four rows, one time each.',
 '922': 'Two roads out, one bus, one minute a row. Every 80 matches the five real departures within 12 minutes.', '923': 'Zádolí every 80 (Leština, Libecina and Nové Hrady – Proseč as often as really), Javorník every 160. The three roads of the Javorník trips: out and back by Pustinky and Podhořany, as the 14:45 and the 16:50.',
 '924': 'Three out, two back and one more back to balance.', '925': 'The bus of the timetable as four rows every 120. The round to Popovec goes out by Vraclav, which keeps Vraclav as frequent as really.', '926': 'Five out, four back on two roads each way: every 180, four rows, 1 bus instead of 2.',
 '927': 'One pair of ends; back by Stradouň as the 12:45, so Vraclav, náves and Stradouň keep a bus each way. Vinary, obecní úřad is off the road, zvonička stays.'}
assert set(WHY) == set(D), set(WHY) ^ set(D)
assert all(need(a['every'], a['legs']) == b['need'] for L in D for a, b in zip(D[L]['sims'], S1[L]['sim'])), 'bus counts of design.py and 05_schedule differ'
n0, n1 = sims(S0), sims(S1); rows_ = lambda n: sum(len(s['legs']) for _, s in n); b_ = lambda n: sum(s['need'] for _, s in n); v_ = lambda n: sum(len(g['set']) for _, s in n for g in s['legs'] if not g['untimed']); q_ = lambda n: sum(s['every'] == 480 for _, s in n)
KRAJ = open(os.path.join(ROOT, 'authoring', 'checks.txt'), encoding='utf-8').read().strip().split('\n') if os.path.exists(os.path.join(ROOT, 'authoring', 'checks.txt')) else []
o = ['# Method check, Orlickoústecko, 22 Dec 2026', '',
 'Timetable: CIS JŘ export of 9 Dec 2026 on Tue 15 Dec 2026. Real trips are those of 12:00–20:00. Written by `authoring/write_method_check.py`; the 12 Dec design and its method check are in `_snapshots/pak-2026-12-22/orlickoustecko/`.', '',
 '## Summary', '',
 f'- Simutrans lines {len(n0)} → {len(n1)}, rows {rows_(n0)} → {rows_(n1)}, typed values {v_(n0)} → {v_(n1)}, every-480 lines {q_(n0)} → {q_(n1)}, buses {b_(n0)} → {b_(n1)}. Both designs hold the fast 910 by Rudoltice (910 + 870).',
 f'- Lines with more than two timed rows: ' + ', '.join(f"{s['name']} ({sum(not g['untimed'] for g in s['legs'])}, every {s['every']})" for _, s in n1 if sum(not g['untimed'] for g in s['legs']) > 2) + '. All have one time a row.',
 '- Minutes chosen together: fewest buses first, then the distance of the real trips from the slots and the mean wait on every road two or more lines share, both ways, then set by hand to the minutes most real trips keep. Lines that keep their real minutes were not moved.',
 '- Trips on fewer than four workdays: 915 (Monday, Tuesday, Thursday). 947 (licence 701947) runs only at weekends.', '',
 '## Every line', '', 'Real trips of the number and typed departures of the rows that carry it, on the stretch named, there / back.', '', '| Line | Now | Stretch | Real | Typed | Buses 12 Dec → now |', '|---|---|---|---|---|---|']
nd = lambda S, L: sum(s['need'] for s in S[L]['sim']) if L in S else 0
for L in sorted(ST, key=lambda l: (len(l), l)):
    a, b = ST[L]; H = HOST.get(L, L); now = '; '.join(f"{s['name'].replace('MHD Ústí nad Orlicí, ', '')} e{s['every']} {s['need']}b" for s in S1[H]['sim']) if H == L else f'on {LAB.get(H, H)}'
    o.append(f"| {LAB.get(L, L)} | {now} | {sh(a)} – {sh(b)} | {R(L, a, b)} / {R(L, b, a)} | {typed(L, a, b)} / {typed(L, b, a)} | {nd(S0, L)} → {nd(S1, L)} |")
o += ['', '## Joined lines', '', '| Line | Kind | Joined | Apart, each on its own nearest interval |', '|---|---|---|---|',
 '| 904 + 907 | through, nine links | 3 | 904 every 60 with 2, 907 every 90 with 1: 3 |', '| 950 + 980 | through, seven links | 4 | 950 every 80 with 2, 980 every 60 with 2: 4 |', '| 910 + 870 | through, three links | 2 and 870 alone 1 | 910 by Rudoltice every 120 with 1, 870 every 60 with 2: 3 |',
 '| 870 + 871 | through, three links | 2 | 871 every 90 with 1, the short 870 every 480 with 1: 2 |', '| 903 + 940 | through, two links | 2 and 903 alone 2 | 903 every 80 with 3, 940 Sloupnice every 120 with 1: 4 |',
 '| 963 + 960 | switching | 2 | 963 every 60 with 2, 960 every 60 with 1: 3 |', '', '991 and the 17:40 of 931 stay apart: 2 buses either way.', '',
 '## Run-ons', '', 'Every link of `registers/PAK/through.tsv` whose second trip leaves 12:00–20:00 is in `through-links.tsv`, typed or dropped.', '', '## Line by line', '']
for L in D:
    rows, tr, near, hit, own = look(L); o.append(f'### {LAB.get(L, L)}' + ('' if L in LAB else ' ' + re.sub(r'\s*-\s*', ' – ', S1[L]['name'])) + '\n'); o.append(WHY[L] + '\n')
    for s, g in rows[:own]:
        o.append(f"- **{s['name']}**, every {s['every']}: {sh(g['fr'])} → {sh(g['to'])}, {g['rt']} min{', straight on' if g.get('untimed') else ''}: {' '.join(map(hm, deps(s['every'], g)))}")
    f = [t for l in [L] + [a for a, b in HOST.items() if b == L] for t in far(l)]
    o.append(f"- Real trips {len(tr)}." + (f" More than {FAR} minutes from a slot: " + '; '.join(f"{hm(t['dep'])} {sh(t['S'][0])} → {sh(t['S'][-1])}" for t in f) + '.' if f else f' All within {FAR} minutes of a slot.')); o.append('')
u = S1['_coverage']['uncovered']; st4 = re.search(r'Timed legs: .*', A('audit-step4.md')).group(0).split('. (-)')[0]; pt = re.search(r'total (\d+)', A('audit-path.txt')); br = A('audit-branch.txt').count('BRANCH]')
o += ['## Checks', '',
 f"- Coverage: {S1['_coverage']['served']} stops served 13:00–19:00, {S1['_coverage']['here']} on a line here, {len(S1['_coverage']['elsewhere'])} on the Svitavsko page (910 by Luková, 830), {len(u)} left with a reason: {', '.join(u)}.",
 f'- `audit-step4.md`: {st4}. EMPTY is the interval form: a slot with no real bus within 3 minutes. FEWER: rows whose other real trips belong to a second line.',
 f'- `audit-path.txt`: {pt.group(1) if pt else 0} slots whose real trip leaves the typed road (913 at 16:36 by Jakubovice, 924 by Knířov and to Luže, AS). `audit-branch.txt`: {br} leg with a branch (924, the 17:15 ends at Luže).',
 '- `audit-passing.txt`: real trips more than 3 minutes from a slot, which an interval has by design.'] + KRAJ + [f"- Every row has at most 8 times; the longest line has {max(sum(len(g['stops']) for g in s['legs']) for _, s in n1)} stop entries."]
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
# ------------------------------------------------------------------------------------------------ the ledger of the run-ons
TY = {('910', '870'): 'typed: 910 + 870', ('870', '871'): 'typed: 870 + 871', ('871', '870'): 'typed: 870 + 871', ('904', '907'): 'typed: 904 + 907', ('907', '904'): 'typed: 904 + 907', ('950', '980'): 'typed: 950 + 980', ('980', '950'): 'typed: 950 + 980',
      ('903', '940'): 'typed: 903 + 940', ('940', '903'): 'typed: 903 + 940', ('964', '964'): 'typed: 964 Výprachtice',
      ('954', '954'): 'folded: one round in two pieces, all its stops are on 954; a line of its own would need a bus for it', ('954', '950'): 'dropped: the only link of the pair in the afternoon; it would need a line every 480 beside 954 every 120'}
def away(a, b, dep1, dep2):
    """how far the typed bus is from a typed link, read at the departure where the number changes (a round in one row: at its start)"""
    name = TY[a, b].split(': ')[1]; s = next(s for x in D.values() for s in x['sims'] if s['name'] == name); host = next(L for L, x in D.items() if s in x['sims']); G = s['legs']; P = s['every']
    if a == b: q, dep = [x for g in G if g['fr'] == g['to'] for x in g['_sl']], tmin(dep1)
    else: q, dep = next(h['_sl'] for g, h in zip(G, G[1:] + G[:1]) if g.get('lines', [host]) == [a] and h.get('lines', [host]) == [b]), tmin(dep2)
    m = min((m for x in q for m in range(x, 1920, P)), key=lambda m: abs(m - dep)); d = abs(m - dep)
    near = sorted(m for x in q for m in range(x, 1920, P) if abs(m - dep) == d)
    return ', at its minute' if d == 0 else f', {d} minute{"s" * (d > 1)} off' if d <= 10 else f', NOT at its minute: {d} minutes off, the line leaves at ' + ' and '.join(map(hm, near))
k = 0
with open(os.path.join(ROOT, 'through-links.tsv'), 'w', encoding='utf-8') as f:
    f.write('line\ttrip\tfrom\tdep\tto\tarr\truns on as\ttrip\tdep\tto\tarr\ton Tue 15 Dec\ttyped or dropped\n')
    for x in csv.DictReader(open(os.path.join(PIPE, 'registers', 'PAK', 'through.tsv'), encoding='utf-8'), delimiter='\t'):
        a, b = x['licence1'][-3:], x['licence2'][-3:]
        if 'orlickoustecko' not in (x['page1'], x['page2']) or not x['second_leaves_12_20'].strip(): continue
        k += 1; f.write('\t'.join([a, x['trip1'], x['from1'], x['dep1'], x['to1'], x['arr1'], b, x['trip2'], x['dep2'], x['to2'], x['arr2'], x['tue_15_dec'], TY[a, b] + (away(a, b, x['dep1'], x['dep2']) if TY[a, b].startswith('typed') else '')]) + '\n')
print('method check:', len(o), 'blocks;', len(n0), '→', len(n1), 'lines,', rows_(n0), '→', rows_(n1), 'rows,', v_(n0), '→', v_(n1), 'values,', q_(n0), '→', q_(n1), 'every 480,', b_(n0), '→', b_(n1), 'buses;', k, 'links')
