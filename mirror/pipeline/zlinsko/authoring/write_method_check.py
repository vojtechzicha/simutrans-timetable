"""Writes method-check-2026-12-12.md: the hand-written reading and choice of each line, with the Step 4 figures taken from
data/derived/schedule.json and the audit counts from the audit files. Rerun after scripts/run.py --audits."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived')
S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); C = json.load(open(os.path.join(D, 'line_class.json'), encoding='utf-8'))
B = {b['sim']: b for b in json.load(open(os.path.join(D, 'busy.json'), encoding='utf-8'))}; CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))
hm = lambda t: '%d:%02d' % (t // 60, t % 60)
os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]; sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'odis-regional-hko', 'scripts')); import lib
TR = lib.load('trips.json')
def default_window_fails():
    """every timed leg read in its line's own model hour (lib.line_anchor, no hand anchor or window): the legs that fail Step 4 there"""
    out = []
    for L, x in S.items():
        if L[0] == '_': continue
        a = lib.line_anchor(TR[L], dict(peak_minute=960))['anchor']; W = (a - 30, a + 90)
        for s_ in x['sim']:
            for g in s_['legs']:
                if g['untimed']: continue
                ws = [t for t in range(W[0], W[1]) if t % s_['every'] in g['real']]; wd = sorted(t['d'] for t in g['trips'] if W[0] <= t['d'] < W[1])
                em = [t for t in ws if not any(abs(t - d) <= 3 for d in wd)]
                if ws and len(ws) - len(em) < 0.8 * len(ws) or len(ws) > len(wd) + 1 or len(ws) < len(wd) - 1:
                    out.append((L, s_['name'], g['fr'], W, ws, em, wd))
    return out
DW = default_window_fails()
A = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
R = {
'160': 'Zlín → Kroměříž 12:50 (by Bělov), 13:15 (only to Otrokovice), 14:25, 15:25, 16:10, 17:25 (by Bělov), 18:25, 20:40; Kroměříž → Zlín 12:30, 14:15, 14:45, 15:40, 16:40, then 22:15. '
       'Hourly at Zlín :25 / Kroměříž :40 fails Step 4 in every two-hour window (Zlín 16:10 is 15 min early, Kroměříž 14:15 / 14:45 straddle :40). The passing pattern with the most exact trips is every 120 with Zlín :25 odd / :10 even and Kroměříž :40 hourly, window 15:00 – 17:00; 3 buses. '
       'Passing check EACH WAY at Zlín: Kroměříž 12:30, 14:15, 14:45 and Zlín 13:15, 14:25, 18:25 are off the pattern (named on the card). Afternoon slots with no real bus: Zlín 14:10, 18:10, Kroměříž 13:40, 17:40, 18:40; the Zlín 17:25 slot is the real 17:25 by Bělov (named on the card).',
'165': 'Kroměříž → Uherské Hradiště 12:00, 13:00, 13:35 (by teplárna and pneumatikárna); Uherské Hradiště → Kroměříž 12:00, 13:40 (by pneumatikárna), 14:45 (by Tlumačov), 15:50; short trips Kroměříž – Otrokovice – Napajedla and Otrokovice – Napajedla, hospodářská škola. '
       'Three buses go out and come back; the pneumatikárna round (13:35 out, 13:40 back) is run by two different buses and every stop of it is on 160 and lines of three neighbouring sheets, so it is off the pattern (Step 8). '
       'Every 480 with Kroměříž 12:00, 13:00 and Uherské Hradiště 14:45, 15:50, exact, 2 buses, window 12:30 – 16:30. Passing check EACH WAY at Baťov: the short trips and the pneumatikárna round. path_check: the 15:50 slot goes by Bělov and Otrokovice, pošta (named on the card).',
'170': 'Uherské Hradiště → Zlín :15 hourly 12:15 – 16:15 (12:45, 13:15; 14:05 a fast bus), 17:20, 18:18; Zlín → Uherské Hradiště 12:00, 14:20 (by Staré Město, Tovární), 14:45, 15:25, 16:20, 17:20, 18:10, 19:10. '
       'Hourly at Zlín fails in every window (15:25 against 16:20). Every 120 with Uherské Hradiště :15 hourly and Zlín :25 odd / :20 even passes in 15:00 – 17:00 (search: the most exact of the passing patterns), 3 buses. '
       'Passing check ONE WAY at Zlín: Uherské Hradiště 12:45, 14:05 and Zlín 14:45, 17:20, 18:10 off the pattern. Afternoon slots without a real bus within 3 min: Zlín 13:25, 17:25 (17:20 is 5 min off), 18:20 (18:10), Uherské Hradiště 17:15 (17:20).',
'190': 'Switching at Luhačovice, autobusová stanice: in the afternoon 190 only arrives there from Uherský Brod (15:05, 16:00, 16:39, 18:35, 19:35) and 520 only leaves for Zlín 0 to 10 min later (15:05, 16:05, 16:45, 18:45, 20:20); '
       '190 runs from Zlín to Uherský Brod five times and back to Zlín once. Following the chains (Zlín 14:30 → UB 15:14 → 15:40 → Luhačovice 16:00 → 520 16:05 → Zlín 16:50 → 17:00 → UB 18:00 → 18:15 → 18:35 → 18:45; '
       'UB 14:45 → 15:05 → 520 15:05 → Zlín 15:55 → 17:35 → UB 18:40 → 19:10 → 19:35 → 520 20:20 → Zlín 21:00 → 21:30 → UB 22:28) gives two one-bus circuits every 480, every slot a real trip. '
       'Off the pattern (stops on the circuits): UB 13:00 → Zlín, Zlín 13:45 and 15:20 → UB, Zlín 15:00 → Luhačovice, UB 15:05 and 16:20 → Luhačovice, Luhačovice 14:40 and 19:40 → UB, Slovácké strojírny 14:00. '
       'The evening circuit\'s Zlín 21:30 repeats at 13:30, 15 min before the real 13:45. Passing check EACH WAY at Újezdec: these trips. Interline also listed 190 → 535 once (UB 15:05, Luhačovice 15:30 → 535 15:35): once, not modelled.',
'520': 'On the card of 190 (190 + 520). Its own afternoon trips besides the circuit legs: Luhačovice 14:15 to Zlín, Zlín 17:15 to Zahradní čtvrť, short trips to Dolní Lhota (16:45, back 14:12, 17:10). Passing check ONE WAY at Pozlovice, Nad přehradou: these.',
'192': 'Zlín → Uherský Brod 13:25, 14:05 (fast), 14:25 (round Kelníky), 15:20, 16:20, 17:20, 18:30; Uherský Brod → Zlín 14:10, 14:55, 15:40, 17:20, 18:45; three road variants. Hourly fails at Uherský Brod in every window. '
       'In its model hour 14:00 – 16:00 every 240 with three slots each way is exact (Zlín 14:05, 14:25, 15:20; UB 14:10, 14:55, 15:40), the most exact passing pattern; 4 buses. The Zlín leg takes the road of the 14:25 round Kelníky (Kelníky has no other line here), the UB leg the 14:10. '
       'Passing check EACH WAY at Částkov: Zlín 13:25, 16:20, 17:20 and UB 16:20 (to Velký Ořechov), 17:20, 18:45 off the pattern. Afternoon slots without a real bus: Zlín 18:05, 18:25, UB 18:10, 18:55 (the 240 repeats).',
'152': 'Zlín :15 / :45 every 30 from 14:15 to 17:45 (no 13:45; hourly after), Holešov :05 / :35 to 16:35, then 17:35, 18:35. Every 30 exact in 15:00 – 17:00, 3 buses. Afternoon slots without a real bus: Zlín 13:45, 18:15, Holešov 13:05, 17:05, 18:05 (the half-hourly peak pattern repeats; outside the peak the line is hourly). '
       'Interline candidates at Zlín (425 → 152 6 of 6, 0 to 16 min) are chance at the hub: no M row, waits vary.',
'153': 'Holešov → Zlín :45 hourly (12:45 – 15:45, 17:45, 18:45; extra 15:15, 16:15, no 16:45); Zlín → Holešov :35 hourly (extra 15:05); short trip to Žeranovice 14:05 / 14:29. Hourly exact in 13:30 – 15:30, 2 buses. '
       'The Zlín leg takes the road of the 13:35 round Čepkov and Mladcová, hřiště (the 14:35, 15:05 and 17:35 skip it). Passing check ONE WAY: the extras and the Žeranovice short. Afternoon slot without a real bus: Holešov 16:45.',
'154': 'Many variants. Zlín → Lechotice 14:25 (straight), 15:20 and 15:45, 16:45, 18:40 (by Míškovice, the last three also by Hostišová); Lechotice → Zlín 12:30, 13:30, 14:50, 16:33 (by Míškovice), 17:30, 19:25; shorts to Míškovice and Mysločovice; Holešov – Lechotice 12:55, 15:45, back 15:00. '
       'Hourly at Zlín :45 / Lechotice :30 fails Step 4 in every window (no 17:45, no 15:30 / 18:30). Every 480 with the three late-afternoon rounds, exact, 2 buses (the 15:45 bus turns at Lechotice in 1 min as the real one). '
       'The Holešov branch (2 out, 1 back) is off the pattern; its stops are on 155 (Kroměřížsko). Passing check EACH WAY at Mysločovice: the shorts, the Holešov branch and the early trips. path_check: the 16:33 goes by Míškovice and Hostišová (named).',
'193': 'Slavičín → Bojkovice 13:40 and 15:10 (round Kochavec), 14:30 (by Zeveta), 16:10 from Radnice and 17:10 (round Divnice), 19:10; Bojkovice → Slavičín 14:15, 15:15, 15:50, 17:20, 18:10. '
       'At Slavičín every 120 (:10 / :12) passes, at Bojkovice no interval also passing there except every 160; the 480 row with the four afternoon trips each way is exact (8 exact against 6 for every 120), 3 buses. '
       'The Slavičín leg follows the 15:10 through Kochavec (its only other service is the morning); the others go by Zeveta and Divnice (path_check; Divnice is on 523 Divnice, Zeveta on the Bojkovice leg). '
       'Hostětín, obecní úřad has only the 13:45 / 13:58 round: 193 Hostětín, every 480, 1 bus. Passing check ONE WAY at Bojkovice, u lékárny. M row 5 → 6 at Rokytnice is inside 193 (a morning trip cut in two).',
'522': 'Luhačovice – Podhradí: towards Podhradí past the bus station 13:45, 14:47, 15:40, 16:40, 17:40, 18:25; back from Podhradí 13:30, 14:05, 16:00 (from Řetechov), 18:00, 19:00; Řetechov and Valaška trips 14:03 – 15:00. '
       'Hourly fails (no 17:00 from Podhradí). Every 480: past the bus station 15:40, 16:40, 17:40 and Podhradí 16:00, 18:00, 19:00, exact, 2 buses. Řetechov / Pozlovice, PV ZD and Valaška have no other afternoon bus: 522 Řetechov and 522 Valaška, one real round each, 1 bus each. '
       'branch_check "beyond" on the knot leg: the 14:35 from Valaška, which 522 Valaška types.',
'122': 'Vizovice → Luhačovice 12:15, 13:25, 14:25, 16:05 (to Zahradní čtvrť); Luhačovice → Vizovice 12:15, 13:20, 15:17 (from Zahradní čtvrť). No interval passes. Every 480 with the three trips each way, exact, 2 buses (Luhačovice 13:20 → 13:49 → 14:25 → 14:53 → 15:17 → 15:50 → 16:05 is one bus). '
       'M row 823971 trip 2 → 824122 at Vizovice is a connection ("navazuje"), not a through bus.',
'130': 'Through Zlín 12:00, 13:20, 14:20, 15:30, 17:25, 18:05, 19:55 and Vsetín 12:15, 13:00, 13:55, 14:45, 16:10, 19:00; shorts to Všemina, Liptál and Slušovice – Všemina. Every 60 fails at Vsetín (13:55 / 14:45). '
       'Every 480 with the four afternoon rounds each way (Zlín 13:20 – 17:25, Vsetín 13:00 – 16:10), exact, 3 buses. The shorts serve only stops of the through road; they are off the pattern (Step 8). Passing check EACH WAY at Slušovice, Dlouhá: those shorts. '
       'path_check: 13:20 by Želechovice, střed and 15:30 / 16:10 by Lípa (two roads, named on the card). M row 827130 → 947640 at Vsetín and 947620 → 827130 (once) are connections or a single morning trip.',
'421': 'Shuttle Vizovice :10 – Ublo :30 (one bus, 12:10 – 16:30; 14:05 earlier), plus Zlín 12:03, 13:20, 15:45 and Ublo 14:30 to Zlín. Every 60 exact in 15:00 – 17:00, 1 bus. The Zlín trips are off the pattern; between Zlín and Vizovice their stops are on 500 / 510. '
       'Afternoon slots without a real bus: Vizovice 13:10, 17:10, 18:10, Ublo 13:30, 17:30, 18:30 (the shuttle does not run every hour).',
'425': 'Switching at Hrobice and Ostrata: 425 arrives Hrobice 12:48, 14:14, 15:03 and 432 leaves 12:55, 14:15, 15:06 (3 of 3); 432 arrives Ostrata 13:34, 14:00, 16:54 and 425 leaves 13:50, 14:45, 17:10. '
       'Two rings, each one Simutrans line every 480, every slot a real trip: 425 + 432 (Zlín 12:20, 13:45, 14:30 by Hvozdná, back by Slušovice), 432 + 425 (Zlín 12:45, 13:30, 16:15 by Slušovice, back by Hvozdná), 2 buses each. '
       'Off the pattern on the same roads: 425 Zlín – Ostrata 16:40, 18:30, 20:15 and back 19:00, 20:45, Hrobice 15:10, Zlín 15:50 to Slušovice, Slušovice 12:30 (passing check ONE WAY at Želechovice, křižovatka). '
       'Window of 432 + 425 13:30 – 17:30: the Ostrata leg also counts the 15:15 from Hrobice, off the pattern.',
'432': 'On the card of 425. Off the pattern: Ostrata 13:35 to Zlín and Zlín 14:30 to Hrobice. path_check on 425 + 432: the 14:15 from Hrobice skips Březová (named).',
'430': 'Outstation: buses sleep at Podkopná Lhota (first trips 4:25 – 6:45 start there). Read at Podkopná Lhota 13:00 – 19:00: out from Zlín 14:10, 14:30, 14:55, 16:10, 16:50, 18:50 (6), back 14:55, 16:00, 17:45 to Zlín plus 15:15 and 19:45 to Slušovice (5). '
       'At the inbound rate: Zlín 14:10, 14:55, 16:50 whose buses turn at once, and back 14:55, 16:00, 17:45; 3 buses (one running time for both roads). Zlín 14:30, 16:10, 18:50 end there for the night (no plates to confirm). Step 4 FEWER on the Zlín leg is this. '
       'path_check: 14:55 and 16:00 by Klečůvka (two roads, named).',
'431': 'One bus 13:10 – 15:19 (Raková, Slušovice, Zádveřice railway stop) and one on the Lázeňská točna shuttle; Vizovice 16:10 and 16:47 to the railway stop come back without passengers and are off the pattern. Every 480 with the bus as it runs, 1 bus each. '
       'Step 4 FEWER on the Raková and Jednota legs: the window counts the bus\'s own next legs (13:55 and 14:45 also pass Raková and Zádveřice), each typed on its own leg. M rows with trains at Zádveřice are connections.',
'410': 'Two roads: by Provodov (Zlín 13:00, 15:40, 18:20; Luhačovice 12:30, 13:50, 14:45, 19:35) and by Ludkovice, hájenka (Zlín 14:35; Luhačovice 15:40, 18:20). Zlín 13:00 / 15:40 / 18:20 and Luhačovice 15:40 / 18:20 are 160 min apart. '
       'Each road is one bus every 160, exact at 13:00, 15:40, 18:20, 14:45 (Provodov) and 14:35, 15:40, 18:20 (hájenka); ghosts: Luhačovice 17:25 and Zlín 17:15. Every 160 passes Step 4 with more exact trips than any divisor of 60. '
       'Passing check EACH WAY at Zlín: the shorts to Ludkovice and Provodov and Luhačovice 12:30, 13:50.',
'411': 'Zlín 13:45 and 18:45 to Provodov, back 15:00 and 19:20 (one bus); Provodov 12:35, Luhačovice 13:10 to Zlín, Zlín 14:45 and 16:35 to Ludkovice / Luhačovice. Every 480 exact, 1 bus. The Želechovice and Provodov stops of 411 have no other line. path_check: the 13:45 by Želechovice, střed (named).',
'532': 'Zlín 13:10, 14:30 (on to Řetechov), 16:25, 19:00; Podhradí 17:00, 20:00; Ludkovice 14:50 through Řetechov to Zlín; shorts Luhačovice – Ludkovice. One bus: Zlín 14:30 → Podhradí, 17:00 back, 19:00 out, 20:00 back. Every 480 exact. Passing check EACH WAY at Luhačovice: the other trips.',
'440': 'One bus: Držková 12:46 → Zlín 13:26, 14:10 → Držková 14:48, 15:15 → Zlín, 18:50 → Držková; Lukov 16:09 / Zlín 16:25 / Lukov 19:09 shorts. Every 480 exact, 1 bus. '
       '440 ⇄ 443 at Držková twice in the evening (19:28 → 19:30, 20:54 → 20:55): not regular in the afternoon, a sentence on the card.',
'442': 'Diversion version (valid to 28 Feb 2027) modelled: the shuttle Lukov – Fryšták, Dolní Ves every 30 min 12:13 – 14:43 by one bus, which then runs to Zlín and back (14:43, 15:15, 16:43, 18:15). '
       'The shuttle as every 480 with the five real rounds (not every 30: that would repeat all day and type a second bus on the 14:43 to Zlín). 1 bus each line. Every second shuttle goes round Vítová (named; Vítová is on 442 Zlín). '
       'Passing check ONE WAY at Vítová: the shuttles round Vítová, Zlín 14:35 and Lukov 15:43.',
'445': 'One bus: Ostrata 13:25 → Štípa, škola 13:35 → 13:40 → Ostrata 13:49 → 14:05 → 14:15 → 14:18 → 14:28. Every 40 leaves a slot at 14:45 empty; every 480 with the real round, exact, 1 bus. Zlín 12:30 and 15:20 to Ostrata off the pattern.',
'456': 'In the afternoon only Lechotice 13:15 → Otrokovice, Baťov and Štěrkoviště 14:25 → Lechotice, one bus. Every 480, typed at Baťov (the 14:25 passes it at 14:27). Terezov has no other line.',
'460': 'Loop Zlín – Malenovice – Karlovice – Lhota – Salaš – Zlín 12:25, 13:17, 14:35, 15:50, 16:55, 18:25, 20:30; from 14:35 one bus. No interval fits (75, 65, 90). Every 480 with the four loops 14:35 – 18:25, exact, 60 min round (the 14:35 takes 71), 1 bus.',
'471': 'Outstation at Halenkovice (morning trips start there). 13:00 – 19:00 out from Zlín 14:25, 15:40, 16:40, 18:40, back to Zlín 15:40, 17:30 (13:15 and 19:30 only to Otrokovice). '
       'At the inbound rate, the bus that turns at once: Zlín 14:25 / Halenkovice 15:40 and Zlín 16:40 / Halenkovice 17:30, every 480, 1 bus. Zlín 15:40 and 18:40 end at Halenkovice (no plates to confirm).',
'472': 'Otrokovice 12:05, 14:25, 15:37, Zlín 13:40, 16:20, Napajedla 19:10 to Žlutava; Žlutava 12:44, 14:26 (to Napajedla), 15:04, 17:05 (to Zlín), 20:58. Štěrkoviště 14:25 → Žlutava 15:03 → 15:04 → Štěrkoviště 15:30 is one bus; every 480 with that round, exact, 1 bus. '
       'Every 72 would repeat it (14:25, 15:37) but type 16:49 and 16:16 with no bus. Passing check ONE WAY at Žlutava, Žlaby: the Zlín and Napajedla trips, on the same road beyond Napajedla.',
'473': 'Zlín 12:25, 13:25, 13:55, 15:00 to Napajedla, hospodářská škola, back 14:08 (Slávia), 14:35, 15:35; Komárov 12:10, 13:05 and Zlín 14:15, 18:10 to Oldřichovice / Komárov. Every 480 with the three each way, exact, 2 buses; the Komárov and Oldřichovice trips are on 474\'s roads.',
'474': 'Otrokovice 13:20 (by Oldřichovice) and 14:30 (by Prusinky) to Komárov, Komárov 14:15 (Prusinky) and 15:15 (Pohořelice) back; two buses (13:20 → 14:13 → 14:15 and 14:30 → 15:07 → 15:15). Each bus\'s round is its own Simutrans line, exact, 1 bus each. '
       'Passing check ONE WAY at Pohořelice: the Napajedla – Oldřichovice – Komárov shorts.',
'480': 'Shuttle Zlín – Březnice by one bus: Zlín 13:30, 14:15, 15:00, 15:40, 17:10, 18:25; Březnice 13:50, 14:35, 15:20, 15:55, 17:25, 18:40. In the model hour 14:00 – 16:00 every 120 with three slots each way is exact and is the bus as it runs (0 to 5 min at Březnice), 1 bus. '
       'Passing check EACH WAY at Zlín: 13:30, 17:10, 18:25 and their returns are off the pattern; the 120 repeats (13:00, 13:40, 16:15, 17:00, 17:40, 18:15 and Březnice 13:20 …) have no real bus.',
'500': 'Zlín 12:45, 14:15, 15:05, 17:10, 18:00, 19:25; Valašské Klobouky 12:00, 13:30, 14:20, 17:15 (90 and 50 min apart at both ends). No interval passes. Every 480 with four rounds (Zlín to 17:10, VK from 12:00), exact, 3 buses; 18:00 and 19:25 from Zlín go home to Valašské Klobouky. '
       'M rows 824500 trip 19 → 947120 and 947110 → 824500 at Vizovice are connections ("navazuje"), not through buses.',
'501': 'Diversion version (valid to 12 Jun 2027) modelled. One bus: VK 15:15 → Valašská Senice 15:53 → 17:05 → (round Študlov) VK 17:50. Every 480 exact, 1 bus. Off: Valašská Senice 13:00, VK 13:30 → Študlov, 14:05 back.',
'503': 'VK 13:30, 14:20, 14:40, 15:53, 18:40 and Nedašova Lhota 13:23, 14:02, 16:17, 18:02, 19:20; Brumov – Nedašova Lhota shorts. No interval passes in the model hour. Every 480 with four each way, exact, 3 buses; the VK leg follows the 14:40 round Nedašov, točna (its only bus). Passing check ONE WAY at Nedašova Lhota: the shorts.',
'504': 'VK 12:05, 13:00, 13:45, 14:45, 18:10 and Sidonie 12:55 (to the railway station), 13:45, 14:55; Sidonie – Brumov shorts. Every 480 with three each way, exact, 2 buses; the 12:55 also covers Valašské Klobouky, závod Igla and the railway station is on 506.',
'505': 'Switching at Slavičín both ways: 505 arrives Radnice 14:30, 14:52, 15:57, 18:08 and 535 leaves 14:35, 15:00, 16:00, 18:10; 535 arrives 15:00 (Lukšín), 16:56, 19:00 and 505 leaves 15:01, 17:02, 19:00. '
       'Three buses run whole rounds: VK 13:55 / 15:25 → Slavičín → Zlín → Slavičín → VK 17:02 / 19:00 (505 + 535, 2 buses) and Zlín 14:00 → Slavičín → VK, VK 17:35 → Slavičín → Zlín (535 + 505, 1 bus). '
       'Štítná, Popov and Březová have only the 13:35 round Popov and the 17:05: 505 Štítná with Štítná 13:35 / VK 14:45, 1 bus. Step 4 FEWER on the VK and Radnice legs of 505 + 535: the window holds VK 14:05 (from the railway station) and 16:25, Slavičín 14:10 and the 15:01 typed by 535 + 505; all off the pattern or on the other line. '
       'path_check: the 16:00 / 15:50 by Nevšová and the 19:00 round Popov (named). Passing check EACH WAY at Štítná, Brálova: the Štítná / Brumov shorts.',
'535': 'On the card of 505. Passing check EACH WAY at Nevšová: Luhačovice – Slavičín shorts (12:45, 14:15, 15:00, 15:35) and Slavičín, Hrádek 13:53, off the pattern; every stop is on 505 + 535 or 190 + 520.',
'506': 'VK 12:05, 12:45, 13:20, 14:10 (from ZŠ), 14:55, 15:25, 16:30, 18:10; Slavičín 12:38, 13:11, 13:50, 14:35, 15:10, 16:25, 17:10 (Radnice), 19:02. No interval passes both ways. Every 480 with three each way, 14:35 – 16:30, exact, 3 buses; '
       'the Slavičín leg follows the 15:10 on to the VK railway station (covers závod Igla and the station). Slavičín, ZŠ Vlára has only the 13:45 / 14:00 Bohuslavice short: 506 Bohuslavice, 1 bus. Passing check EACH WAY at Vlachovice, sídliště: the other trips.',
'510': 'Outstation at VK (morning buses start there). 13:00 – 19:00 out from Zlín 13:10, 14:10, 14:30, 15:10, 15:40, 16:40, 18:30 (7), back 14:15, 16:25, 17:05 (3). At the inbound rate: Zlín 12:00 (to ZŠ), 15:10, 15:40 and VK 14:15, 16:25, 17:05, 2 buses. '
       'The other four from Zlín end at VK (no plates). Step 4 FEWER on the Zlín leg and passing check ONE WAY at Želechovice, škola are these. The leg runs on to VK, ZŠ as the 12:00 does (ZŠ has no other line).',
'511': 'Tichov shuttle VK 14:40, 17:35, 19:15 / Tichov 14:54, 17:50, 19:29 (one bus) and VK 13:10 → Újezd, Újezd, škola 14:00 → VK (one bus); every 480 exact. Smolina and Tichov have no other line; Drnovice, průmyslový areál is on the Újezd round. Passing check ONE WAY at Tichov, Obecní úřad: the 15:45 / 16:15 Vysoké Pole trips.',
'516': 'One bus all afternoon: Radnice 13:55 → Újezd → 14:22 → Lukšín, Radnice 14:58 → Újezd, Loučka 15:55 → Radnice (it reaches Loučka without passengers). Every 480 as it runs, 1 bus; covers Lipová and Haluzice for 515 too.',
'521': 'Through VK → Luhačovice 13:40 (ZŠ), 14:35, 18:20; Luhačovice → Újezd 14:00, 14:45, 17:28; nothing back from Luhačovice to VK in the afternoon. One-way through running: the line goes VK → Luhačovice → Újezd and back to VK without passengers (fork-schedule: directions need not join up). Every 480, 3 buses.',
'523': 'Rudimov: Slavičín 13:40 (Radnice) and 14:48 → Rudimov, back 13:50 and 15:00 (one bus, every 480). Divnice and Hrádek, Divnická have no other afternoon bus: 523 Divnice with Slavičín 14:00 / 14:50 and Divnice 14:20 / 15:20, 1 bus. Rudimov 12:15, 19:25 and Slavičín 19:10 off.',
'000435': 'FlixBus Zlín – München, cut to Czechia (Zlín – Český Krumlov). Once each way: Zlín 7:30, Český Krumlov 12:35. Every 480 keeps both exact; the two directions cross, so three coaches run the pattern (an approximation could save one, but exact beats approximate). The 15:30 repeat at Zlín has no coach.',
'001735': 'Coach Zlín – Trenčín, cut to its last Czech stop (Starý Hrozenkov, celnice; the Slovak stops are dropped by the local reader, which now also cuts trips with a stop outside CZ even without a customs stop). '
          'Zlín 8:20, 12:20, 16:20 exact every 240; the border 12:10, 16:10 exact, 10:10 two hours off; 2 coaches. UB 6:50 and 19:10 off. M rows 824990 → 001735 at Uherský Brod are connections.',
'822990': 'Coaches sleep at Uherský Brod / Luhačovice: Brno 12:30, 13:30, 14:30, 16:30, 19:45 out, Luhačovice 12:40, 16:35 back. At the inbound rate: Brno 13:30 and back past UB 17:00, 1 coach. Step 4 FEWER on the Brno leg is this. Not merged with 824990 (another licence of the same carrier): `scope.json` keeps them apart.',
'824990': 'Luhačovice 15:05 → Brno 17:15 → 18:40 → VK 21:25 is one coach; Brno 11:20 and 15:30 go home to VK. Every 480 with that round and VK → Luhačovice without passengers, 1 coach.',
'823955': 'Zlín :05 and Brno :15 hourly most of the day; 822955 (Zlín 9:05) and 824955 (Brno 16:15) of ČSAD BUS UH fill gaps of the same hourly coach, so their trips are read into its legs. Every 60 exact in 15:00 – 17:00, 4 coaches. '
          'Interline candidates at Brno, ÚAN Zvonařka (729074, 727602, 728106, 726109, 738044, 725108, 729108; 3 to 20 min) are chance at the biggest terminal: no M row, other carriers. The Zlín 14:05 slot has no coach.',
'822955': 'On the card of 823955.',
'824955': 'On the card of 823955.',
'820823': 'FlixBus Zlín – Brno, Benešova třída: Zlín 5:50, Brno 14:50. Every 360 keeps both exact with one coach (480 needs two); the 11:50 and 17:50 Zlín repeats have no coach. Window 14:30 – 16:30 (holds the Brno slot).',
'823995': 'Zlín 13:30 → Brno, Brno 17:30 → Zlín, one coach, every 480 exact. Koryčany and Stupava stops have no other line here.',
'823971': 'Arriva: Zlín 4:25, 5:30, 11:00, Ostrava 9:40, 15:55. Zlín 11:00 / Ostrava 15:55 is one coach, every 480 exact. M row trip 2 → 824122 at Vizovice is a connection.',
'827971': 'Transdev: Zlín 6:45, 9:00 (to Nový Jičín), 14:05; Ostrava 12:00, 18:15 (to Vsetín); Nový Jičín – Valašské Meziříčí shorts. Zlín 14:05 → Ostrava 16:58 → 18:15 → Vsetín 20:15 is one coach; it returns to Zlín without passengers. Every 480, 1 coach.',
'820811': 'Not drawn here. Navaznosti "M ... (bez přestupu)": 820811 trip 4 (Brno 14:40) → 721380 trip 3 (Hulín 15:42 → Vsetín), trip 5 (Zlín 14:10) → 721380 trip 8 (Hulín 14:38 → Brno), trip 6 (Brno 17:00) → 721380 trip 5 (Hulín 17:57 → Vsetín), '
          'and the "m" waits trips 1, 3 for 721380 2, 4 (Vsetín 5:50, 7:35 → Hulín → Brno). 721380 has more stops (Vsetín, Vizovice, Zlín, Otrokovice, Holešov, Kroměříž, Brno) than 820811, so the joint line belongs on the sheet of 721380 (plan: brno-bus). Only Brno 12:00 → Zlín runs as 820811 alone.',
}
L_ = [k for k in S if k[0] != '_']
assert set(R) == set(L_), (set(R) ^ set(L_))
cls = lambda g: (lambda sl, dp, em: 'EMPTY' if sl and len(sl) - len(em) < 0.8 * len(sl) else 'MORE' if len(sl) > len(dp) + 1 else 'FEWER' if len(sl) < len(dp) - 1 else 'ok')(g['window']['slots'], g['window']['deps'], g['window']['empty'])
tot = sum(b['buses'] for b in B.values()); legs = [(L, s, g) for L, x in S.items() if L[0] != '_' for s in x['sim'] for g in s['legs'] if not g['untimed']]
fail = [x for x in legs if cls(x[2]) != 'ok']
flag = lambda f, pat: re.findall(pat, A(f), re.M)
pas = flag('audit-passing.txt', r'^\[(EACH WAY|ONE WAY)\] (\S+)'); pth = flag('audit-path.txt', r'^  (\S+(?: \+ \S+)?):'); brn = flag('audit-branch.txt', r'^\[(?!ok)(\w+)\] (\w+)')
cards = [k for k in L_ if S[k]['sim']]
cov = S['_coverage']
o = ['# Method check, Zlínsko, 12 Dec 2026 (bus schedule method v4)', '',
 'Timetable: CIS JŘ bus export of 9 Dec 2026 (`cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip`), Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json` '
 '(several licences of one line together). Written by `authoring/write_method_check.py` from `data/derived/schedule.json` and the audit files.', '',
 'A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg\'s real trips 5:00-23:00.', '',
 '## Summary', '',
 f"- {len(L_) + len(CF['unmodelled'])} lines in `scope.json`: {len(cards)} with Simutrans lines; 520, 432, 535, 822955 and 824955 on the cards of 190, 425, 505 and 823955; 820811 drawn on the sheet of 721380; "
 f"unmodelled {', '.join(sorted(CF['unmodelled']))}. {len(B)} Simutrans lines, {tot} buses.",
 f"- {len(legs)} timed legs: {len(legs) - len(fail)} pass Step 4 in their window, {len(fail)} do not" + (': ' + ', '.join(f'{L} {s["name"]} {g["fr"]} ({cls(g)})' for L, s, g in fail) if fail else '') + '; each is explained under its line (outstation rate, or the window also holding the bus\'s own other legs).',
 f"- Coverage: {cov['served']} stops served 13:00-19:00, {cov['here']} on a line here, uncovered {len(cov['uncovered'])}, each with a reason in `coverage_exceptions` "
 "(24 are on lines of the neighbouring sheets: Zlín · Otrokovice, Kroměřížsko, Uherskohradišťsko, Vsetínsko · Valašsko, or on the joint 820811 + 721380; two are single-trip town stops: Slavičín, železniční stanice and Zlín, Zimní lázně).",
 f"- branch_check: {len(brn)} flag ({', '.join(f'{k} {l}' for k, l in brn)}; explained under 522). path_check: {len(pth)} slots on another road than the stop list, all named on their cards and below. "
 f"passing_check: EACH WAY on {', '.join(l for k, l in pas if k == 'EACH WAY')}; ONE WAY on {', '.join(l for k, l in pas if k == 'ONE WAY')}. Each is explained under its line.",
 f"- The longest stop list has {max(sum(len(g['stops']) - 1 for g in s_['legs']) for k, x in S.items() if k[0] != '_' for s_ in x['sim'])} entries (190 + 520 evening; the limit is 255).",
 "- No two Simutrans lines type the same real trip (checked: every slot of the day against the trips within 3 min). Every typed value is a real departure; afternoon repeats without a real bus are listed under their lines.",
 "- No owner checks: every choice below is settled by a rule. No line of this sheet is in the save (`data/built.json` has no Zlínsko sheet; the plan counts 0 cards).",
 f"- Read in each line's own model hour (no hand window), {len(DW)} legs fail Step 4. They are kept at the real rate, as Orlickoústecko keeps 904 and 970: 152 (every 30 in the peak; Holešov is hourly from 16:35), 153 (peak extras 15:15 and 16:15), 421 (the shuttle's last round is 16:10), "
 "430, 431, 505, 511 (the window also holds the bus's own other legs or outstation trips, as explained under each line), 000435 (a coach once a day; the repeat has no coach):"]
o += [f"  - {L} {n}, from {fr}: window {hm(W[0])}-{hm(W[1])}, slots {' '.join(hm(t) + ('(-)' if t in em else '') for t in ws) or 'none'}, real {' '.join(hm(t) for t in wd) or 'none'}" for L, n, fr, W, ws, em, wd in DW]
o += ['', '## Buses and how busy each line is', '', 'Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.', '',
 '| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |', '|---|---|---|---|---|---|']
o += [f"| {b['sim']} | {b['every']} | {b['buses']} | {b['model']:g} | {b['peak']:g} (from {b['peak_from']}) | {b['minutes']} |" for b in B.values()]
o += ['', '## Buses that change line', '',
 'Read: Navaznosti.txt of every licence (an "M" row is a through bus only with "bez přestupu"; plain "navazuje" rows are connections), arrivals of one line followed by departures of another at every terminus of the sheet (0 – 20 min, one to one), '
 'stops where one line only arrives and another only leaves, and `cr-plan/data/derived/interline.json`. Zlín, autobusové nádraží is a hub where some line leaves within 20 min of every arrival; there a pair counts only with an M row.', '',
 '| Lines | Where | Evidence | Modelled |', '|---|---|---|---|',
 '| 190 → 520 | Luhačovice, autobusová stanice | In the afternoon 190 only arrives from Uherský Brod (15:05, 16:00, 16:39, 18:35, 19:35) and 520 only leaves for Zlín 0 – 10 min later; 190 runs 5 times Zlín → UB and once back. | Yes: 190 + 520 and 190 + 520 evening, 1 bus each, every 480. |',
 '| 505 ⇄ 535 | Slavičín, Radnice / Lukšín | 505 arrives 14:30, 14:52, 15:57, 18:08, 535 leaves 14:35, 15:00, 16:00, 18:10; 535 arrives 15:00, 16:56, 19:00, 505 leaves 15:01, 17:02, 19:00. Same carrier; at Slavičín 505 ends and 535 starts. | Yes: 505 + 535 (2 buses), 535 + 505 (1 bus). |',
 '| 425 ⇄ 432 | Hrobice, restaurace; Ostrata, horní zastávka | 425 arrives Hrobice 12:48, 14:14, 15:03, 432 leaves 12:55, 14:15, 15:06 (3 of 3); 432 arrives Ostrata 13:34, 14:00, 16:54, 425 leaves 13:50, 14:45, 17:10. | Yes: two rings, 2 buses each. |',
 '| 820811 ⇄ 721380 | Hulín, náměstí | M rows "bez přestupu": 820811 trips 4, 5, 6 → 721380 trips 3, 8, 5 (afternoon), waits 1 min; morning 721380 2, 4 → 820811 1, 3. | Yes, on the sheet of 721380 (more stops): to the coordinator. |',
 '| 440 ⇄ 443 | Držková, točna | 440 arrives 19:28, 443 leaves 19:30; 443 arrives 20:54, 440 leaves 20:55. Evening only, twice. | No: a sentence on the card of 440. |',
 '| 822955, 824955 → 823955 | Zlín, Brno | Not a through bus: two single trips of another carrier on the same hourly coach. | Read into the 823955 legs. |',
 '| 190 → 535 | Luhačovice | UB 15:05 arrives 15:30, 535 leaves 15:35. Once. | No. |',
 '| 506 → 505, 511 → 521, 506 → 193 | Valašské Klobouky, Slavičín, Lukšín | 3 of 7, 3 of 5, 3 of 9 with waits 3 – 20 min, at hubs where other lines fit as well; no M row. | No. |',
 '| 823153 → 823150, 823955 → 823150, 823150 → 823152, 823152 → 771251 | Zlín, Holešov | interline T-candidates, one way, 5 – 17 min at the Zlín hub and Holešov station; no M row. | No (823150 and 771251 are on Kroměřížsko). |',
 '| 771160 → 771161, 777250 → 827152, 947110 → 824500, 824500 → 947120, 947620 → 827130, 823971 → 824122 | Otrokovice, Holešov, Vizovice, Vsetín | Single M rows, most "navazuje" (connections); 771160 trip 14 → 771161 (morning 13:15 Zlín → Otrokovice, then to Nová Dědina) is one trip. | No. |',
 '| 823955 → Brno lines | Brno, ÚAN Zvonařka | T-candidates 3 – 20 min with 729074, 727602, 728106, 726109, 738044, 725108, 729108. | No: chance at the terminal. |', '',
 '## Line by line', '']
for L, x in S.items():
    if L[0] == '_': continue
    o += [f"### {L} {C[L]['name']}", '', R[L], '']
    for s in x['sim']:
        o.append(f"- **{s['name']}**, every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}, window {hm(s['window'][0])}-{hm(s['window'][1])}")
        for g in s['legs']:
            if g['untimed']: o.append(f"  - {g['fr']} → {g['to']}: not timed ({g.get('note') or 'leaves on arrival'})"); continue
            w = g['window']; sl = ' '.join(hm(t) + ('(-)' if t in w['empty'] else '') for t in w['slots']) or 'no slot'
            o.append(f"  - {g['fr']} → {g['to']}: {cls(g)}; slots {sl}, real {' '.join(hm(t) for t in w['deps']) or 'none'}; exact / within 3 / all {g['stat']['exact']} / {g['stat']['w3']} / {g['stat']['n']}; {g['rt']} min; typed {' '.join(map(str, g['set']))}"
                     + (f". Stands for the real {', '.join(hm(t['d']) for t in g['trips'] if t['dev'] <= 3)}" if not w['slots'] else ''))
    o.append('')
o += ['### Not modelled', ''] + [f"- {L}: {w}" for L, w in sorted(CF['unmodelled'].items())] + ['']
o += ['## Found in the data', '',
 '- 592 (Arriva, licence type V, LinExt "xS2") is the rail replacement for train line S2 Horní Lideč – Valašské Klobouky – Bylnice, valid 13 Dec 2026 – 8 Feb 2027. Works ending within weeks: the regular trains stay (rail rule), so 592 is not modelled. Its stops are all on modelled lines here.',
 '- 442 and 443 are read from diversion versions valid to 28 Feb 2027 and 501 from one valid to 12 Jun 2027; they win by the version rule. Regular versions (5292.zip, 2383.zip, 8635.zip) start the same day.',
 '- 001735 (Zlín – Trenčín) has no customs stop in its trips; the reader now also treats a stop whose country in Zastavky is not CZ as the border (10 trips cut: 2 of 000435, 8 of 001735).',
 '- Stop names: added expansions for this region (rest., zast., hor./dol. zast., záv., rozc.k žel.st., n.Vláří, p.Lop., nám.Velké Moravy, Zel.údolí, hosp.škola, Mor.Ostrava …). No `terminus_alias`: Slavičín, Radnice and Lukšín, '
 'Valašské Klobouky, autobusová stanice / ZŠ / železniční stanice and Luhačovice, autobusová stanice / Zahradní čtvrť stay separate stops; where a bus starts at one and the slot is read at the other, the card says so.',
 '- Coach licences keep their whole number as the line number (822955, 823955, 824955 would clash).', '',
 '## Not checked', '',
 '- Plates: there is no vehicle source yet. Worth checking first: the 190 + 520 and 505 + 535 rounds, the 425 / 432 rings, and where the 430, 471, 510, 822990 buses sleep.',
 '- Whether the export holds every trip: `scope.json` counts come from the same export.',
 '- Guaranteed connections, timed hubs and stands. The page: 04_roster and 06_render were not run.', '']
open(os.path.join(ROOT, 'method-check-2026-12-12.md'), 'w', encoding='utf-8').write('\n'.join(o))
print(len(legs), 'legs,', len(fail), 'fail:', [(L, s['name'], g['fr'], cls(g)) for L, s, g in fail]); print('buses', tot)
