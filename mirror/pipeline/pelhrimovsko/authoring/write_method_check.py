"""method-check-2026-12-22.md: per public line the real trips of 12:00-20:00 each way, what is typed, the real trips with their distance to a typed departure, the typed departures without a real bus, buses and the hand decisions.
Numbers from data/derived (compare.py), decisions from HAND below.   python3 -X utf8 authoring/write_method_check.py"""
import collections, json, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
M = runpy.run_path(os.path.join(HERE, 'compare.py'), run_name='compare'); S, compare, unreal, hm, T, lib = (M[k] for k in ('S', 'compare', 'unreal', 'hm', 'T', 'lib'))
C = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8')); LAB = C['line_labels']
HAND = {
'410': 'The typed values are those of the published card. The stops are those of January (Humpolec, bus station before Poliklinika both ways, Loket, u dálnice). Change list for the game: INGAME in authoring/texts.py, compared with the save of 22 Dec.',
'250': 'Main road every 60 at the minutes most trips keep (:43, :12). The short trips Pelhřimov - Humpolec (5 out, 2 back) are an interval of their own, every 120, on the village road of the real 15:13 and 4:38: Kojčice, Vadčice, Dehtáře and Velký Rybník, obec are served by it only. 13:52 Havlíčkův Brod - Humpolec is the only fast trip (5 stops of 16): named. 353250 (two evening trips by Herálec) is read with 357250: version 3339.zip.',
'254': 'Four rows every 480 with the seven real trips to and from Dolní Město and one back without a real bus. Every 90 (the first design) held the round to Kaliště but moved four of the seven by 30 minutes; both need 1 bus. Podivice, rozcestí lies on the road of the 14:58 (and of the 18:28 here).',
'256': 'One round trip of the two real buses (Kejžlice - Syrov) is kept exact, it holds the only stops Malý Budíkov, Chaloupky and Syrov. The rest every 120. Budíkov :54 and Senožaty :32 against :41 and :20 (the minutes of three real rounds of four), decided by the brief: at :41 the line leaves Budíkov 2 minutes after 256 Kejžlice (14:39) and runs behind it to Senožaty, the real 15:14 has no bus for 33 minutes (double_check lists exactly this), and the mean wait at Budíkov and on Humpolec - Jiřice is 3 minutes longer, at Senožaty 2 shorter. At :54 no real trip is more than 20 minutes from a departure there.',
'259': 'Trips 9, 12 and 13 are on jihlavsko (259 + 263). Of the other six: four rows every 240 with 1 bus, the road of each row as its real trips go (12:30 and 17:32 by Bystrá); exact needs 2 buses.',
'270': 'Every 80 (6 each way) for 6 / 6 trips on the Pacov side and 5 / 5 on the Světlá side, as two lines every 240 so that only every third bus goes by Lesná (trips 7, 14, 18). 2 + 1 buses.',
'280': 'Every 120 exact plus the two real short rounds that meet 285 and 305 at Nová Cerekev at 13:47 - 14:05 and 15:47 - 16:05.',
'281': 'Two run-ons with 287 in the afternoon, two back in the morning: one Simutrans line every 120. At the real minutes 2 buses; 4 minutes later at Pelhřimov and earlier at Mnich 1 bus. Mnich :57 also needs 1 bus but then follows 924 by 2 minutes at Včelnička all afternoon. 281 Libkova Voda: the three afternoon rounds, without it Ústrašín and Ondřejov would have 8 of 10 buses.',
'285': 'Every 120: four of five trips exact, the 18:21 to Těmice is covered by 281 + 287 at 18:18. By the straight road; Střítež keeps 281 + 287.',
'286': 'Exact, three rows of departures. The run-on to 924 is dropped (through-links.tsv).',
'301': 'Two lines every 240 so that the road by Rovná is run only by every second bus, as in reality; 1 + 1 bus.',
'304': 'Every 120 keeps all five real minutes with the same bus.', '305': 'Every 120 keeps four of five; the 17:33 to Litohošť is typed at 17:18.', '923': 'Every 120 keeps all five real minutes with the same bus.',
'310': 'Every 60 with 2 buses: 45 + 27 + 46 + 2 minutes; the slowest real trip from the railway station (14:47, 46 minutes) fits. Exact from Horní Cerekev, 10 minutes early from Kamenice.',
'905': 'One line every 120 with four rows of one departure each: from Pelhřimov :34 by the villages and :49 by the bypass, from Jindřichův Hradec :09 in turn; every real trip within 5 minutes, 3 buses. 905 Nová Včelnice every 60 with 1 bus holds the real minutes; every 80 (6 trips) needs 1 bus as well.',
'924': 'Every 120 exact. The fifth real bus from Tábor (14:18) needs a line of its own; its way out (12:50) has no real bus and lies halfway between two others.',
'925': 'The timetable is a pattern of 120 minutes: even hours to Počátky with a connection to 929, odd hours to Stojčín or Popelín. 925 + 929 holds all of 929 and the even hours of 925; 925 is the round of the real buses in four rows of one departure each.',
'928': 'One real bus in eight movements. In one line of two rows Kamenný Malíkov would lose its bus to Nová Včelnice and Štítné its bus to Žirovnice, so two lines.',
'300': 'Through line Jihlava - Pacov every 60 (real ends of 6 of 10 trips). The :10 buses call at 8 of 19 stops: a fast bus, typed every 120 (3 out, 1 back). By Dobrá Voda u Pacova and Vysoká Lhota both ways (trips 3 and 32), their only bus: 5 minutes, and the line stays one value a row; 4 buses with or without it.',
'320': 'By Čejkov on every bus out: half the real buses go there.',
'321': 'The 16:55 to Jankov is the second departure of the round; the bus of 321 comes back at 16:25 instead, so that no two buses leave Nový Rychnov together. Stays exact for that reason (every 120 would put the 16:55 beside the round).',
'323': 'Two real trips each way, 12:52 and 15:27 at Nový Rychnov are followed by other lines in reality; one more departure each way lets one bus make all of them.',
'325': 'Four out, three back, all within three hours: the real minutes, in two lines by the road of the trips: 14:38 and 16:38 straight, 13:38 and 15:38 by Vokov; back straight, as all three real ones. 2 buses.',
'804': 'Trips 1 and 2 do not run from 31 December to 31 January; both leave before 12:00, so nothing changes in the afternoon.',
}
out = ['# Pelhřimovsko: method check, 22 Dec 2026', '', 'Timetable of Tue 12 Jan 2027. Real trips that leave 12:00-20:00, the typed row nearest to each, minutes from the typed departure (typed - real). "(built)" = copied from the published sheet.', '']
tot = collections.Counter()
for L, x in S.items():
    lab = LAB.get(L, L); sims = x['sim']; R = compare(L); d = collections.Counter(); od = [r for r, _ in R if r['sp'] % 2]; ev = [r for r, _ in R if not r['sp'] % 2]
    ty = []
    for y in sims:
        g = [sum(1 for m in range(720, 1200) if m % y['every'] in q['real']) for q in y['legs'] if not q['untimed']]
        ty.append(f"{y['name']}: every {y['every']}, {len([q for q in y['legs'] if not q['untimed']])} rows, {y['need']} bus(es), departures 12-20 per row {' / '.join(map(str, g))}")
    tot['buses'] += sum(y['need'] for y in sims); tot['sims'] += len(sims)
    out += [f"## {lab}{' (built)' if L[:3] == '355' or L == '410' else ''} · {x['name'].strip()}", f'Real trips 12-20: {len(od)} out, {len(ev)} back. Typed: ' + '; '.join(ty) + '.']
    if L in HAND: out.append('Decisions: ' + HAND[L])
    far = [(r, b) for r, b in R if not b or abs(b[3]) > 10 or (b[5] and len(b[5]) > 2)]
    ok = [(r, b) for r, b in R if (r, b) not in far]
    if ok: out.append('Within 10 minutes: ' + ', '.join(f"{hm(r['tm'][0])} {r['st'][0].split(', ')[0] if r['st'][0].split(', ')[0] != r['st'][-1].split(', ')[0] else r['st'][0].split(', ')[-1]}" + (f" ({b[3]:+.0f})" if abs(b[3]) >= 1 else '') for r, b in ok) + '.')
    for r, b in far: out.append(f"- {hm(r['tm'][0])} {r['st'][0]} → {r['st'][-1]} {hm(r['tm'][-1])}: " + (f"{b[4]['n']} {b[3]:+.0f} min" + (f"; stops not on that row: {', '.join(b[5])}" if b[5] else '') if b else 'on no row'))
    u = unreal(L)
    if u: out.append('Typed, no real bus within 10 minutes: ' + ', '.join(f"{n} {a.split(', ')[0]} {m}" for n, a, m, _ in u) + '.')
    out.append('')
out[2:2] = [f"{len(S)} public lines on this page, {tot['sims']} Simutrans lines, {tot['buses']} buses (town lines 1-4 and 350410 included: 6 Simutrans lines, 6 buses). 401, 406, 865, 866 and 867 are on the Benešovsko page.", '']
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(out)); print('written', len(out), 'lines;', dict(tot))
