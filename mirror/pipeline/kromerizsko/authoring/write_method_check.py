"""Writes method-check-2026-12-12.md: the hand-written reading and choice of each line, with the Step 4 figures taken from
data/derived/schedule.json and the audit counts from the audit files. Rerun after scripts/run.py --audits."""
import itertools, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived')
S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); C = json.load(open(os.path.join(D, 'line_class.json'), encoding='utf-8'))
B = {b['sim']: b for b in json.load(open(os.path.join(D, 'busy.json'), encoding='utf-8'))}; CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]; sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'odis-regional-hko', 'scripts')); import lib
TR = lib.load('trips.json')
L_ = [k for k in S if k[0] != '_']

def default_window_fails():
    """every timed leg read in its line's own model hour (lib.line_anchor, no hand anchor or window): the legs that fail Step 4 there"""
    out = []
    for L in L_:
        a = lib.line_anchor(TR[L], dict(peak_minute=960))['anchor']; W = (a - 30, a + 90)
        for s_ in S[L]['sim']:
            for g in s_['legs']:
                if g['untimed']: continue
                ws = [t for t in range(W[0], W[1]) if t % s_['every'] in g['real']]; wd = sorted(t['d'] for t in g['trips'] if W[0] <= t['d'] < W[1])
                em = [t for t in ws if not any(abs(t - d) <= 3 for d in wd)]
                if ws and len(ws) - len(em) < 0.8 * len(ws) or len(ws) > len(wd) + 1 or len(ws) < len(wd) - 1:
                    out.append((L, s_['name'], g['fr'], W, ws, em, wd))
    return out

def ghosts():
    """13:00-19:00: typed slots with no real trip of their leg within 3 min, per Simutrans line; and real trips typed twice"""
    gh, typed = {}, {}
    for L in L_:
        for s_ in S[L]['sim']:
            for g in s_['legs']:
                if g['untimed']: continue
                for t in range(780, 1140):
                    if t % s_['every'] not in g['real']: continue
                    near = [x for x in g['trips'] if abs(x['d'] - t) <= 3]
                    for x in near: typed.setdefault((x['lic'], x['sp']), []).append(s_['name'])
                    if not near: gh.setdefault(s_['name'], []).append(f"{g['fr'].split(', ')[-1]} {hm(t)}")
    return gh, {k: v for k, v in typed.items() if len(v) > 1}

def shorter():
    """every-240/480 legs where an interval of at most 180 passes Step 4 in the line's own model hour and hits more real departures exactly over the day"""
    AL = [d for d in range(10, 181) if 1440 % d == 0]; out = []
    def ok(P, R, Dd, W):
        ws = [t for t in range(W[0], W[1]) if t % P in R]; wd = [d for d in Dd if W[0] <= d < W[1]]
        if not ws: return False
        em = [t for t in ws if not any(abs(t - d) <= 3 for d in wd)]
        return len(ws) - len(em) >= 0.8 * len(ws) and len(wd) - 1 <= len(ws) <= len(wd) + 1
    ex = lambda P, R, Dd: sum(1 for d in Dd if 300 <= d < 1380 and d % P in R)
    for L in L_:
        a = lib.line_anchor(TR[L], dict(peak_minute=960))['anchor']; W = (a - 30, a + 90)
        for s_ in S[L]['sim']:
            if s_['every'] < 240: continue
            for g in s_['legs']:
                if g['untimed']: continue
                Dd = sorted(t['d'] for t in g['trips']); own = ex(s_['every'], set(g['real']), Dd); best = None
                for P in AL:
                    res = sorted({d % P for d in Dd if W[0] <= d < W[1]})
                    for k in range(1, min(4, len(res)) + 1):
                        for R in itertools.combinations(res, k):
                            if ok(P, set(R), Dd, W):
                                e = ex(P, set(R), Dd)
                                if e > own and (best is None or e > best[0]): best = (e, P, R)
                if best: out.append((L, s_['name'], g['fr'], own, best))
    return out

DW = default_window_fails(); GH, TWICE = ghosts(); SH = shorter()
WHY_SH = {('254', '254 Bořenovice'): 'the two directions pass at different intervals (120 and 90) with two slots each, and the 17:30 / 17:41 they add take a road that needs a second bus',
          ('161', '161 + 265'): 'the extra hits are the second 161 bus (14:03, 15:14), which is its own line 161 Bělov',
          ('265', '250 + 265'): 'the extra hits are 250\'s own Kroměříž buses passing Holešov and Hulín, typed on the line 250',
          ('272', '272'): 'only the 15:39 comes back from Divoky to Kroměříž; the 13:30 and 16:20 end at Zdounky',
          ('280', '280 + 931'): 'the extra hit is the 280 14:50 to Dřínov passing Bojanovice, typed on no line (off the pattern of 280)',
          ('933', '933 + 272'): 'a one-bus circuit of thirteen entries; its other entries have no such interval',
          ('775002', 'MHD Kroměříž 2'): 'every 144 is no interval that reads well, and the 15:48 it adds takes the short road that needs a second bus'}
A = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
R = {
'150': 'Every 30 minutes all afternoon from both ends at :25 / :55 (Zlín 25 of 26 trips within 3 minutes over the day, Kroměříž 20 of 26). Zlín has no 17:25 and Kroměříž no 15:25, so one slot each way stands empty (Step 4 EMPTY from Zlín in the window); '
       'kept every 30 at the real rate, as Svitavsko kept 880 and 881. 6 buses: 63 minutes each way and 27 minutes at each end. The Havlíčkova točna trips (Zlín 12:25, 13:25, 16:55; back 14:47, 18:42) end beyond the bus station and are off the pattern; that stop is on MHD 4, 6 and 7. '
       'Path: the line takes the road of the trips from 15:55; 13 trips also go through the Holešov industrial zone (coverage exception; passing check EACH WAY there is those trips).',
'250': 'Bystřice – Holešov every 30 all afternoon; until 15:35 every bus from Bystřice goes on to Kroměříž, later all turn at Holešov. From Kroměříž :05 to 17:05 and from Havlíčkova točna 14:15, 15:22. 13:00-19:00 five buses go to Kroměříž and eight come back: '
       'the buses sleep in Bystřice (the morning runs from Bystřice). So the Kroměříž line runs at the rate towards Kroměříž (hourly, Bystřice :35, Kroměříž :05; model hour set to 14:00, where that line runs) and the extra buses home are off the pattern '
       '(13:45, 14:15, 15:22, 16:05, 17:05 from Kroměříž; Step 4 FEWER from Kroměříž). The second line, Bystřice :05 – Holešov :05, gives with it every 30 on the shared section; after 15:35 the :35 trips from Bystřice also end at Holešov, '
       'so in 16:00-18:00 they are carried by the :35 slot of the Kroměříž line (Step 4 FEWER on 250 Holešov, both ways). The 13:05 and 14:05 from Bystřice run on to Havlíčkova točna: the 250 Holešov :05 slot stands for them as far as Holešov (passing check ONE WAY at Třebětice). '
       'The Hulín shorts (13:30 / 14:10) are on the line 250 + 265 (card of 265). Path check: the 13:35 goes by Rymice and Količín, the 14:05 back by Hulín, TOS; both named on the card.',
'251': 'Holešov :25 exact at 14:25, 16:25, 17:25, 18:25 (15:30 five minutes late); Bystřice :15 exact 15:15 – 18:15. Before 15:15 school extras at other minutes (12:45, 13:20, 13:55, 14:45 from Bystřice; 12:55, 13:45, 14:55 from Holešov): passing check EACH WAY at Prusinovice is those, '
       'the same road at other minutes. Model hour set to 16:30, where the hourly pattern runs (in its own model hour 13:40-15:40 those extras make it fail). Hourly, 2 buses. Towards Bystřice the buses go by Pacetluky; the 17:15 back does too (path check, named).',
'242': 'Railway station :02, Hostýn :35, all nine round trips exact (8:02 – 16:35). One bus. Model hour 14:30 (it stops at 16:35).',
'240': 'From 15:00 the buses start at Hlinsko pod Hostýnem: Hlinsko :27 every hour (15:27, 16:27 to Ráztoka; 15:57, 17:27, 18:27 to Hořansko), back from Ráztoka 15:50, 16:50 and Hořansko 17:42, 18:42. Before 15:00 they run from the bus station to Ráztoka at other minutes. '
       'Both Rusava ends have no other bus. One line every 120 with Hlinsko twice (Plzeň 4 form): Ráztoka in even hours, Hořansko in odd hours, all four window slots exact (window 16:00-18:00; its own model hour 14:30-16:30 holds the bus-station trips), one bus. Passing check EACH WAY at Rusava, u lomu: the bus-station trips before 15:00 and the 15:57 / 18:42 at other minutes.',
'141': 'Two parts under one number. Zlín – Bystřice: Zlín 12:40, 13:15, 14:30, Bystřice 12:00, 14:00, 16:35: no repeating minute. Exact every 480 with two slots each way (Zlín 12:40, 14:30; Bystřice 14:00, 16:35): two buses, each a real round trip '
       '(the 12:40 bus is back from Bystřice at 14:00); the 13:15 is off the pattern. Every 120 / 180 hit fewer trips exactly. The 14:30 goes round Vlčková (path check; coverage exception for its three stops). '
       'Chvalčov shuttle: Bystřice :05 in odd hours (13:05, 15:05, 17:02 from the railway station, 19:02) and Chvalčov :15, exact every 120; the 14:35 / 14:46 extra off the pattern. Its five Chvalčov stops are also on the long trips, but ≥ 3 each way at a repeating minute make it a line.',
'125': 'Valašské Meziříčí :40 (15:40, 16:40, 17:40 exact; 13:35 and 14:45 five minutes off) and Bystřice :35 (14:35, 16:35, 17:35; 13:40 and 15:40 five minutes late). Model hour 16:30, all window slots exact. Hourly, 2 buses. '
       'The trips alternate between two roads in Valašské Meziříčí (by Křižná and by the railway station): the line takes the station road (coverage exception for Křižná; passing check ONE WAY). The Podhradní Lhota shorts (13:05 / 13:20) are off the pattern; their stops are on the line.',
'941': 'Two parts. The long Vsetín – Bystřice – Přerov trips: Vsetín 5:40, 9:35, 14:40, 17:35 (to Bystřice only), Přerov 9:50, 15:25, 17:35. Every 480 with two slots each way: Vsetín 9:35 and 14:40 (in the game the 9:35 repeats at 17:35, where the real bus runs to Bystřice; '
       'the leg is read at Bystřice so that trip counts), Přerov 15:25 and 17:35. Two buses as in the timetable. The 943941 / 947941 trips are Arriva and Transdev Morava, the local ones Z-Group. '
       'Rychlov: Bystřice 14:10 to Rychlov, točna and back 14:21 (also 5:18 / 5:25, 7:10 / 7:15): Rychlov, točna, Amerika, Lidrukov and TON have no other bus, so an every-480 line; Lipová, samoobsluha (two school trips) is a coverage exception.',
'942': 'Holešov – Kostelec – Němčice: Holešov :30 (12:30, 13:35, 14:30, 15:33, 16:30, 17:30, 18:30), Němčice :00 (13:00, 14:00, 15:15, 16:00, 17:00, 19:00); hourly, one bus; model hour set to 16:00, window exact (in 14:00-16:00 the Přerov trips at 14:03 and 15:00 and the late 15:15 fall between the slots). The Přerov trips: Holešov 14:03, 15:00, 17:30, Přerov 14:00, 17:10, 18:25, '
       'no repeating minute; exact every 480 with 14:03, 15:00 / 14:00, 17:10. The Holešov 17:30 is the hourly :30 slot (it runs on to Přerov; card), so it is typed once; the 18:25 is off the pattern. Path check: the 17:10 goes by Rymice, Přerovská (named). '
       'Přerovsko\'s 920942 (Přerov – Stará Ves – Kostelec) runs on the same road under the Olomoucký kraj licence.',
'254': 'One bus around Holešov: Žopy at :30 (15:30, 16:29, 17:30; 13:05 and 13:50 earlier), back :41 (15:41, 16:41; 13:16), Bořenovice 14:58 and 17:30, back 14:25, 15:18, 17:41, and two Žopy – Bořenovice trips. Žopy hourly (window 15:00-17:00 exact; its own model hour 13:50-15:50 holds the 13:50 and the Bořenovice trips), one bus; '
       'Bořenovice every 480 at the real 14:58 / 15:18, one bus (with the 17:30 / 17:41 it would need two, because the 17:30 takes a 9-minute road and the 14:58 an 18-minute one). Passing check EACH WAY at the railway station: the trips at other minutes. Pooling the two into one bus is the owner\'s option.',
'155': 'Holešov – Lechotice 14:35, 16:20 (19:05), back 15:25, 16:51 (19:35); Otrokovice 13:10 (to the tyre works) and 13:55 (to Baťov), back 14:22 and 14:25. Lechotice every 480, exact, one bus (the 16:20 arrives 16:50 and leaves 16:51). '
       'Otrokovice: the 14:25 from Baťov is the only afternoon bus through Kvítkovice, Zlín-Malenovice, Tečovice, Sazovice and Hostišová, so the line takes it; out at 13:10 by Tlumačov to the tyre works. One bus; the 13:55 and 14:22 off the pattern (their stops on the line). '
       'Path check: the 15:25 from Lechotice takes the short road by Zahnašovice, Kameňák (named).',
'161': 'Nearly every trip its own road. The terminus scan shows two buses: (1) Kvasice 13:10 – Nová Dědina 13:19 / 13:20 – Otrokovice, železniční stanice 13:55 / 14:25 – Velké Těšany 15:09 / 15:20 – Kvasice 15:32, and that bus leaves Kvasice 15:45 as 265 to Hulín and back (16:10): '
       'at Kvasice 161 only arrives and 265 only leaves. One line 161 + 265 every 480, all exact. (2) Otrokovice, Baťov 13:45 – Nová Dědina 14:13 / 14:15 – Baťov 14:42 / 15:02 – Nová Dědina 15:22 / 15:25 – Kvasice: the 14:15 and 15:02 (the only bus to Bělov) as 161 Bělov every 480, one bus. '
       'Step 4 FEWER on Kvasice → Nová Dědina: the 14:03 and 15:14 are the second bus passing Kvasice.',
'265': 'In the afternoon Hulín – Záhlinice and back (13:50 / 14:00) and Kvasice – Hulín and back (15:45 / 16:10). At Hulín the 250 short from Holešov arrives 13:49 and goes back 14:10; 265 leaves 13:50 and is back 14:06: the 250 bus runs it. One line 250 + 265 every 480, one bus, all exact. '
       'Step 4 FEWER on its 250 legs: the other trips there are 250\'s own Kroměříž buses. The Kvasice trips are on the card of 161.',
'253': 'Not modelled: ten trips a day, in the afternoon 14:45 / 15:24 and 16:10; every stop is on 150, 250 and 942.',
'263': 'Kroměříž 13:00, 13:50, 15:10, 16:10, 17:37; Lubná 13:36, 14:25, 15:47, 18:11: about hourly, no repeating minute (every 60 fails in every two-hour window; every 80 hits two trips). Exact every 480, four slots each way, two buses as in the timetable. '
       'The 13:42 Kroměříž – Trávnické zahrádky – Karolín is the 264 bus (card of 264); the Kvasice – Karolín trips 17:05 and 19:04 are the same bus.',
'264': 'Karolín: 263 only arrives (14:23, 17:27, 19:19) and 264 leaves one minute later (14:24, 19:20); at Kvasice 264 arrives 16:45 and 19:00 and 263 leaves 17:05 and 19:04. One bus runs both. One line 263 + 264 every 480: Kroměříž 13:42 (263, through Jiráskova and Trávnické zahrádky, which only it serves), '
       'Karolín 14:24, Kroměříž 14:55, Karolín 15:22 — the bus back in Kroměříž at 15:50. One bus, all exact. The 16:10 and the Kvasice trips are off the pattern.',
'271': 'Kroměříž 13:45, 15:00, 16:00, 17:05, Kostelany 14:20, 16:30, 17:35: 4 out, 3 back. One bus runs 13:45 / 14:20 / 15:00 / 16:30 / 17:05 / 17:35 (it waits at Kostelany 15:30-16:30); the 16:00 is a second bus that stays there. Exact every 480 with three slots each way, one bus.',
'270': 'Kroměříž 13:00, 14:08, 15:05, 15:45, 16:50, 17:50, Koryčany 14:25, 15:08, 16:30, 17:28: six out, four back — buses going home to Koryčany. At the rate towards Kroměříž: four each way, every 480, exact. The two dropped from Kroměříž are the 15:05 and 17:50 (with them out the waits need a fourth bus). '
       'Step 4 FEWER from Kroměříž is those two. Paths: out by Soběsuky, Olšina and Chvalnov, škola as the 15:45 and 16:50 (the 13:00 by Milovice, the 14:08 straight); back straight (the 17:28 by Soběsuky). Three buses.',
'272': 'Kroměříž – Zdounky – Divoky 13:30, 14:55, 16:20; only the 15:39 comes back from Divoky to Kroměříž, the 14:07 and 16:56 end at Zdounky. The 14:55 / 15:39 round trip every 480, one bus. The local trips: Morkovice 13:12 – Medlov – Zborovice – Zdounky and Zdounky 14:25 back to Morkovice '
       '(the only afternoon bus through Medlov) as 272 Morkovice every 480, one bus. The Zdounky 14:25 bus reaches Morkovice 14:47 and runs on at 14:50 as 280 to Pačlavice (M row): once a day, a sentence on the card of 280. Dřínov – Srnov and Dřínov – Počenice are run by the 933 bus (card of 933). '
       'Passing check EACH WAY at Zdounky: the other school trips (13:40, 14:07, 15:30, 16:00, 16:25), no repeating minute.',
'273': 'Kroměříž – Rataje 13:50, 14:30, 17:40, back 14:13, 15:10, 18:00: one bus, exact every 480 (the 14:30 leaves the minute the 14:13 arrives). The long road to Zdounky, Troubky, Litenčice, Nítkovice and Kunkovice: out 14:52, 15:05, 15:55, 16:45, 18:30, back 14:27, 15:37, 17:05 '
       'from three different villages; the Kroměříž 15:55 / Kunkovice 17:05 round covers every stop, every 480. Passing check EACH WAY at Zdounky, Nětčice: the other school trips, ending at Zdounky, Zdislavice, Nítkovice and Zborovice, no repeating minute. Rataje (village) and Litenčice, Strabenice are coverage exceptions.',
'981': 'Two buses, each about every 90 minutes: Kroměříž 12:45, 14:10, 15:45, 16:45, Vyškov 12:55, 14:25, 15:25, 16:55, 17:55. From Kroměříž every 60 at :45 would pass alone, but no hourly minute passes from Vyškov; exact every 480 with four slots each way (6 exact over the day each way), two buses. '
       'The 14:25 and 15:25 from Vyškov also call at Ivanovice, Fischer and Kojetín, Popůvky (path check; coverage exceptions).',
'931': 'Kroměříž – Kojetín 13:35 and 14:55, back 14:05 and 15:22: 80 minutes apart, so every 80 (window exact, one bus). Prostějov 14:40 out, 17:50 back (Prostějovsko\'s 780931 runs the same road): every 480, one bus. '
       'The Bojanovice trips back (13:32, 14:25) are the 280 buses (card of 280). Bezměrov, náves (school trips 14:05 / 14:25) is a coverage exception.',
'290': 'One bus going round every 50 to 60 minutes: Kroměříž 14:50, 15:50, 16:45, 17:35, 18:30; Záříčí 15:20, 16:15, 17:10, 18:00, 19:10. No interval passes Step 4 with an exact minute; hourly at the real rate, Kroměříž :50 and Záříčí :15 (window 15:00-17:00), approximate: '
       'the 16:45 and 17:10 are 5 minutes off (Step 4 EMPTY both ways). Every 480 with the five real round trips would be exact, but uses the longest interval where the trips run hourly. Passing check EACH WAY at Záříčí: the 13:00 / 13:25 and the drifted evening trips. '
       'Plučisko (only 290): the 12:10 / 12:40 and 14:05 / 14:32, exact every 480, one bus.',
'940': 'Kroměříž – Přerov 12:15, 15:15, back 12:45, 15:05, 16:05: exact every 480 with 12:15, 15:15 / 12:45, 16:05, two buses; the 15:05 off. Chropyně school trips 13:40, 14:45, 16:30, back 14:13: the 13:40 / 14:13 pair covers Kyselovice, Chropyňská and Chropyně, hájovna (only 940), every 480, one bus. '
       'The evening Kyselovice shorts (17:30, 18:30, 19:45; back 17:50, 18:55) stop only where the Přerov line does: listed (Step 8). Passing check EACH WAY at Žalkovice: those shorts and the Přerov 13:15 / 14:15. Přerovsko\'s 920940 runs Přerov – Chropyně – Kojetín under the Olomoucký kraj licence.',
'283': 'Morkovice 14:15 to Koryčany, závod, Koryčany 15:35 back to Morkovice (one bus; the 16:50 ends at Střílky). Every 480, exact. Koryčany – Blišice: 12:30 / 12:35 and the 14:20 from Střílky through Koryčany at 14:28 to Blišice, back 14:35: every 120, the interval of the two trips, one bus.',
'280': 'Kroměříž – Morkovice shorts 13:40, 14:10, 14:40, 16:40, back 14:07, 14:28, 15:26, 17:20: exact every 480 with four slots each way (three buses). To Pačlavice, Lhota: out 15:05, 15:40, 16:00, 17:15, 18:20, back 16:00, 16:43, 18:05, 19:10: at the rate back, four each way, exact every 480, three buses; the 15:40 off. '
       'Kroměříž – Zlobice, Bojanovice: 280 only arrives (13:28, 14:20) and 931 only leaves (13:32, 14:25): one bus, the line 280 + 931 every 480. Morkovice – Pačlavice shuttles (12:50, 13:32, 13:55, 14:15, 14:50, 15:12) and the 12:55 / 14:50 Dřínov trips: no repeating minute, stops on the lines '
       '(passing check EACH WAY at Prasklice). Path check: the 16:00 goes round by Zlobice, škola and Bojanovice, the 16:43 back by Osíčany and Prasklice (named). Step 4 FEWER on the Lhota leg: the 15:40.',
'933': 'One bus around Morkovice: 13:25 to Uhřice and back 13:32, 13:44 to Slížany and back 13:50, 14:15 to Dřínov (14:32), where it leaves the same minute as 272 to Dřínov, dvůr Srnov and back (14:43 / 14:52); 15:45 to Dřínov (16:07), on at 16:08 as 272 to Počenice (16:20); 16:37 to Uhřice and back 16:45. '
       'At Dřínov 933 only arrives and 272 leaves at 0 and 1 minutes, twice. One circuit every 480 with all its real trips; the two runs back to Morkovice (Dřínov 14:52 → 15:45 and Počenice 16:20 → 16:37) are empty, as the timetable has nothing for them. '
       'The other reading (the bus waits at Dřínov and leaves at 15:30 as 272 to Zdounky, and the 15:45 is the 280 bus from Pačlavice 15:25) fits the minutes as well; plates would tell.',
'945': 'One bus all day in the Rajnochovice valley. Its 15:12 – 16:55 sequence (Košovy, Rosošná, Všechovice and back) as one circuit every 120, all six entries exact, one bus. Passing check EACH WAY at Rajnochovice, u kapličky: the bus\'s other rounds at other minutes.',
'946': 'Bystřice 12:25 and 15:00 to Kelč, back 13:00 and 15:40 (and 16:00 to Provodovice): one bus; exact every 480, two slots each way. The 12:25 goes round by Býškovice (path check, named).',
'950': 'Read from the detour version (13 Dec 2026 – 30 Apr 2027). Bystřice 14:40 (14:37 from the railway station) and 15:05 to Hranice, back 15:25 and 17:10: two buses (the 15:05 bus does Hranice – Býškovice and back in between). Exact every 480. Přerovsko\'s 920950 runs Hranice – Bystřice under the Olomoucký kraj licence.',
'775004': 'In 12:00-16:00 the loop runs on the hour round by Vážany, Kazimíra Rudého and Lutopecká (41 minutes) and at half past straight (30 minutes); from 15:55 the minutes drift (15:55, 16:20, 16:45, 17:05, 17:46). Each its own line every 60 with one bus (as one line the 0-minute change at 15:00 would need three); window 13:30-16:00, all exact. '
          'Kazimíra Rudého and Lutopecká are only on 4 and 6.',
'775006': 'About every 30 (12:20 – 18:56) at drifting minutes. No every-30 minute passes Step 4 with an exact hit; every 120 with four slots at the real 15:50, 16:15, 16:45, 17:20 is exact in the window (and at 13:50, 14:45); two buses. The 17:00 and the trips round by Vážany are off the pattern (passing check ONE WAY at Vážany).',
'775007': 'Station 12:53, 13:41, 14:21, 14:50, 15:21, 16:00; Výzkumný ústav 13:15, 14:05, 14:44, 15:14, 15:50, 16:23; nothing later. No interval fits; the six real round trips exact every 480, two buses. Every 30 at :20 / :50 fails (16:00).',
'775001': 'Not modelled: four morning trips only; stops on 7, 4 and 6.',
'775002': 'Station 13:19, 14:01, 15:40, Bílany 13:35, 14:25, 15:48. Bílany, točna and Jožky Silného have only this line. The 13:19 / 13:35 and 14:01 / 14:25 exact every 480, one bus; the 15:40 / 15:48 take the short road and would need a second bus. The 14:25 goes back round by Dolní Zahrady (path check, named).',
'775003': 'Station 13:10, 14:10, Vážany 13:35, 14:37: hourly, nothing after 14:37 (also 5:14 – 11:00). Hourly in 13:00-15:00, exact, one bus. Bělidla, Kotojedská and Vážany, domov důchodců and za přejezdem have only this line.',
'775005': 'Horní Zahrady every two hours (station 13:44, 15:42, 17:57; back 13:59, 16:07, 18:10) and short trips to Kaplanova, Plastika and Na Sádkách. Every 120 at the real 15:42 / 16:07, one bus. Passing check EACH WAY at the station: the short trips, whose stops are on the line or on 290.',
'775008': 'To the točna 13:38, 14:28, 16:37, 18:34 (back 13:52, 14:42, 16:56, 18:48) and to Ovocná 12:40, 15:07, 15:41, 16:15, 17:32, 19:30. One bus. The točna trips exact every 480; the Ovocná shorts stop only where the line does (Step 8, listed; passing check EACH WAY at Tržiště).'}
assert set(R) == set(L_), (set(R) ^ set(L_))
cls = lambda g: (lambda sl, dp, em: 'EMPTY' if sl and len(sl) - len(em) < 0.8 * len(sl) else 'MORE' if len(sl) > len(dp) + 1 else 'FEWER' if len(sl) < len(dp) - 1 else 'ok')(g['window']['slots'], g['window']['deps'], g['window']['empty'])
tot = sum(b['buses'] for b in B.values()); legs = [(L, s, g) for L in L_ for s in S[L]['sim'] for g in s['legs'] if not g['untimed']]
fail = [x for x in legs if cls(x[2]) != 'ok']
flag = lambda f, pat: re.findall(pat, A(f), re.M)
pas = flag('audit-passing.txt', r'^\[(EACH WAY|ONE WAY)\] (\S+)'); pth = flag('audit-path.txt', r'^  (.+?):'); brn = flag('audit-branch.txt', r'^\[(?!ok)(\w+(?:-\w+)?)\] (\S+)')
cards = [k for k in L_ if S[k]['sim']]
ent = max(sum(len(g['stops']) - 1 for g in s_['legs']) for k in L_ for s_ in S[k]['sim'])
o = ['# Method check, Kroměřížsko, 12 Dec 2026 (bus schedule method v4)', '',
 'Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json` (summed over the licences of one line). '
 'Every trip that runs on Tuesday 15 Dec also runs on Monday 14 – Friday 18 Dec 2026 (all 1148 checked), and no licence has two versions valid on the same dates. Written by `authoring/write_method_check.py`.', '',
 'A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg\'s real trips 5:00-23:00.', '',
 '## Summary', '',
 f"- {len(L_)} lines of the sheet: {len(cards)} with Simutrans lines (265 is drawn as 250 + 265 on its card and as 161 + 265 on the card of 161), unmodelled {', '.join(sorted(CF['unmodelled']))} (every stop on a modelled line). "
 f"{len(B)} Simutrans lines, {tot} buses (each Simutrans line sized on its own; real buses swap lines, so the operators run fewer).",
 f"- {len(legs)} timed legs: {len(legs) - len(fail)} pass Step 4 in the window on the sheet, {len(fail)} do not: " + '; '.join(f'{L} {s["name"]} from {g["fr"]} ({cls(g)})' for L, s, g in fail) + '. Each is explained under its line.',
 f"- Coverage: {S['_coverage']['served']} stops served 13:00-19:00, {S['_coverage']['here']} on a line here; {len(S['_coverage']['uncovered'])} coverage exceptions, each with its reason in `config.json`, all on one owner check: "
 + ', '.join(S['_coverage']['uncovered']) + '.',
 f"- branch_check: {len(brn)} flags. path_check: {len(pth)} slots ({', '.join(pth)}): each is a typed trip on another road, named on its card. passing_check: EACH WAY on {', '.join(l for k, l in pas if k == 'EACH WAY')}; "
 f"ONE WAY on {', '.join(l for k, l in pas if k == 'ONE WAY')}. Each is explained under its line.",
 f"- No real trip is typed by two slots. Slots 13:00-19:00 with no real trip of their leg within 3 min (the pattern repeating into hours the line does not run, or an approximate row): "
 + '; '.join(f"{k} {len(v)} ({', '.join(v[:6])}{' …' if len(v) > 6 else ''})" for k, v in GH.items()) + '.' if not TWICE else '- TYPED TWICE: ' + str(TWICE),
 f"- {sum(1 for L, s_, g in legs if s_['every'] >= 240)} timed legs are on every-240 / every-480 rows. For each, every interval up to 180 with 1-4 slots was tried in the line's own model hour: "
 + ('none passes Step 4 there with more exact hits over the day than the row as set, except these, kept for the reason given: ' + '; '.join(f"{L} {n} from {fr} (as set {own} exact; every {b[1]} {' '.join(hm(r) for r in b[2])} {b[0]} exact): {WHY_SH.get((L, n), 'see the line')}" for L, n, fr, own, b in SH)
    + '.' if SH else 'none passes Step 4 there with more exact hits over the day than the row as set.'),
 f"- The longest stop list has {ent} entries (the limit is 255).",
 "- One owner check: the stops left as coverage exceptions, with the cheaper options.",
 f"- Read in each line's own model hour (no hand anchor or window), {len(DW)} legs fail Step 4; they are listed here, each explained under its line (most are every-480 rows whose slots lie outside that hour, or lines that stop before it):"]
o += [f"  - {L} {n}, from {fr}: window {hm(W[0])}-{hm(W[1])}, slots {' '.join(hm(t) + ('(-)' if t in em else '') for t in ws) or 'none'}, real {' '.join(hm(t) for t in wd) or 'none'}" for L, n, fr, W, ws, em, wd in DW]
o += ['',
 '## Buses and how busy each line is', '', 'Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.', '',
 '| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |', '|---|---|---|---|---|---|']
o += [f"| {b['sim']} | {b['every']} | {b['buses']} | {b['model']:g} | {b['peak']:g} (from {b['peak_from']}) | {b['minutes']} |" for b in B.values()]
o += ['', '## Buses that change line', '',
 'Every terminus was read: Navaznosti.txt "M" rows of every licence (and rows of other sheets\' licences that name a line here, from `cr-plan/data/derived/interline.json`), arrivals of one line followed by departures of another, '
 'and stops where one line only arrives and another only leaves, 12:00-20:30. Kroměříž, autobusové nádraží, Bystřice, Holešov and the Kroměříž town station are hubs where many lines turn within 15 minutes; there a pair counts only with an M row that the minutes allow, '
 'or if no other line fits as well. In this export an "M" row is not proof of one bus: 771931 has one to a train (vlak 14211).', '',
 '| Lines | Where | Evidence | Modelled |', '|---|---|---|---|',
 '| 263 → 264, 264 → 263 | Karolín, točna; Kvasice, náměstí | Karolín: 263 only arrives (14:23, 17:27, 19:19) and 264 leaves at 14:24 and 19:20; Kvasice: 264 arrives 16:45 and 19:00, 263 leaves 17:05 and 19:04. Same operator. | Yes: 263 + 264 (card of 264), its 13:42 – 15:50 round, every 480, 1 bus; the 13:42 is the only bus through Trávnické zahrádky. |',
 '| 161 → 265 | Kvasice, náměstí | 161 arrives 15:32 (and 15:34), 265 leaves 15:45 and is back 16:28; no other bus reaches Kvasice before 15:45. | Yes: 161 + 265, every 480, 1 bus. |',
 '| 250 ⇄ 265 | Hulín, náměstí | 250 from Holešov arrives 13:49, 265 leaves 13:50 to Záhlinice, is back 14:06, 250 leaves 14:10 to Holešov; no other bus there. | Yes: 250 + 265 (card of 265), every 480, 1 bus. |',
 '| 280 → 931 | Zlobice, Bojanovice | 280 only arrives (13:28, 14:20), 931 only leaves (13:32, 14:25); in the morning the other way (931 6:20, 7:02 out, 280 6:40, 7:23 back). | Yes: 280 + 931 (card of 280), every 480, 1 bus. |',
 '| 933 → 272 | Dřínov | 933 arrives 14:32 and 16:07, 272 leaves 14:32 (to Srnov) and 16:08 (to Počenice). | Yes: 933 + 272, one circuit every 480, 1 bus. |',
 '| 272 → 280 | Morkovice, náměstí | M row 272 14:25 (Zdounky, arrives 14:47) → 280 14:50 to Pačlavice, Lhota; the minutes allow it, same operator. Once a day. | No: one trip; a sentence on the card of 280. |',
 '| 280 → 753 (Vyškovsko) | Pačlavice | M rows 280 6:10, 7:50, 8:50, 10:05, 12:35, 15:40, 17:15, 18:20 → 753 (BDS-BUS, another operator). The minutes do not allow one bus: the 753 trip 28 leaves Morkovice 16:28 while the 280 bus is at Pačlavice 16:27 / Lhota 16:30; '
 'the 753 at 19:09 leaves Pačlavice before the 280 reaches Lhota at 19:10; the way back is written as waits ("vyčká"), i.e. connections. | No: connections; a sentence on the card. |',
 '| 771931, 771940, 771240, 777250, 947125, 948125 M rows | Kroměříž, Brusné, Holešov, Bystřice, Valašské Meziříčí | Morning only (5:42, 6:35, 6:40, 6:50, 5:55, 6:07) or one afternoon trip (931 17:50 → 150 18:55; 947125 14:35 → 947620 at Valašské Meziříčí, Valašsko); 931 2 names a train. | No. |',
 '| 801900 → 270, 771160 → 161 | Koryčany, Otrokovice | One M row each, other sheets (Slovácko, Zlínsko). | No. |',
 '| 823152 → 251 | Holešov, železniční stanice | interline T: 5 of 8 arrivals of the Zlínsko line 823152, 251 leaves 7 min later; nothing back. 250 arrives 3 min before 251 leaves as well. | No: several lines fit. |',
 '| 250 ⇄ 251, 942, 254 | Holešov, železniční stanice | 250 arrives :22, 251 leaves :25, 942 :30, 254 :29 / :30; 251 arrives :58, 250 leaves :05. No M row; three lines fit the same minutes. | No: plates would tell. |',
 '| 823153, 823955, 823150 → 823152; 728156 → 981 | Zlín, Vyškov | interline T candidates at the two big bus stations (5 to 17 min, 4 to 6 of 7 or 9). | No: chance at a hub. |',
 '| MHD Kroměříž 2-8 | Kroměříž, Nádraží | All lines leave from the station; arrivals of one are followed by departures of others at every wait (4 → 6 15 times, 6 → 4 11 times …). Five buses are out at 15:45. No M row. | No: each line is its own Simutrans line; pooling is the owner\'s option. |', '',
 '## Lines shared with Olomoucký kraj', '',
 '931, 940, 941, 942 and 950 are each one public line run under a Zlínský licence (here) and an Olomoucký one: 780931 (Prostějovsko), 920940, 920941, 920942 and 920950 (Přerovsko). Each sheet models its own licence\'s trips, so on the shared road the frequency is the sum of two sheets. '
 'Line 941 here also holds the Vsetín – Bystřice – Přerov trips of 943941 / 947941 (Vsetín district licences), which the plan grouped with 771941 by number.', '',
 '## Line by line', '']
for L in L_:
    x = S[L]
    o += [f"### {CF['line_labels'].get(L, L)} {C[L]['name']}", '', R[L], '']
    for s in x['sim']:
        o.append(f"- **{s['name']}**, every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}, window {hm(s['window'][0])}-{hm(s['window'][1])}")
        for g in s['legs']:
            if g['untimed']: o.append(f"  - {g['fr']} → {g['to']}: not timed ({g.get('note') or 'the bus leaves on arrival'})"); continue
            w = g['window']; sl = ' '.join(hm(t) + ('(-)' if t in w['empty'] else '') for t in w['slots']) or 'no slot'
            o.append(f"  - {g['fr']} → {g['to']}: {cls(g)}; slots {sl}, real {' '.join(hm(t) for t in w['deps']) or 'none'}; exact / within 3 / all {g['stat']['exact']} / {g['stat']['w3']} / {g['stat']['n']}; {g['rt']} min; typed {' '.join(map(str, g['set']))}")
    o.append('')
o += ['### Not modelled', ''] + [f"- {L}: {w}" for L, w in sorted(CF['unmodelled'].items())] + ['- Short trips listed under their lines (Step 8): 940 Kroměříž – Kyselovice (evening), MHD 8 to Ovocná, MHD 5 to Kaplanova and Na Sádkách, 125 to Podhradní Lhota.', '']
o += ['## Found in the data', '',
 '- Several lines are run by two to four operators, each under its own licence with its own trips: 250 (Z-Group, Arriva, Transdev Morava), 251, 942, 141, 150 (Z-Group, Arriva), 125 (Z-Group, Transdev Morava, TQM), 941 (Z-Group, Arriva, Transdev Morava). Each is one line here.',
 '- Three stops are spelled differently in the town and the regional JDFs and are merged as one stop (`stop_name_fixed`): Kroměříž, Havlíčkova točna; Kroměříž, Hulínská Magneton; Kroměříž, Vážany, hotel Hvězda. `terminus_alias` is empty: the town station (Kroměříž, Nádraží) and the bus station (Kroměříž, autobusové nádraží) stay two stops.',
 '- 950 is read from its detour version (to 30 Apr 2027), which wins by the version rule. The Kroměříž town lines\' versions run to 31 Mar 2027.',
 '- 771983 Morkovice – Pačlavice – Vyškov (Z-Group, 4 trips on 15 Dec) is on the Vyškovsko sheet in the plan (32 of its stop calls in okres Vyškov, 16 here).', '',
 '## Not checked', '', '- Whether the export holds every trip: `scope.json` counts come from the same export.',
 '- Plates: there is no vehicle source yet. Worth checking first: which bus runs 933 after Dřínov 14:52, the Morkovice – Pačlavice shuttle, and whether the Holešov 250 / 251 / 942 / 254 buses swap at the railway station.',
 '- Whether any bus line here is already in the save: `data/built.json` has no Kroměřížsko sheet, and the save export of 2 Dec 2026 in the working folder lists rail lines only.',
 '- Guaranteed connections and timed hubs; stands.', '- The sheet page: 04_roster and 06_render were not run.', '']
open(os.path.join(ROOT, 'method-check-2026-12-12.md'), 'w', encoding='utf-8').write('\n'.join(o))
print(len(legs), 'legs,', len(fail), 'fail:', [(L, s['name'], g['fr'], cls(g)) for L, s, g in fail]); print('buses', tot, 'default-window fails', len(DW), 'shorter', len(SH), 'twice', len(TWICE))
