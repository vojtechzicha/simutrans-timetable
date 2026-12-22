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
TROLLEY = 'Trolleybus; read from the city export. '
R = {
'001': TROLLEY + 'Two parts. 58 trips a day Baťova nemocnice → Sportovní hala each leave in the minute an 8 arrives (29 of 29 in 12:00 – 20:00, 0 min): the 8 trolleybus running on; modelled on 7 + 8. '
 'Own route Univerzitní park – Příluky, nová zastávka / Příluky, točna – Sportovní hala: out 13:57, 14:57, 17:03, 17:33, 17:48, 18:18, 18:58; back 13:02, 14:16, 15:28, 16:33, 17:35, 17:55, 18:15, 18:55 (7 and 8 in 13:00 – 19:00: a branch by the 3-each-way rule; Příluky, točna has no other line). '
 'Hourly until 16:33, every 15 – 30 from 17:00; its busiest two hours in 13:00 – 18:00 are 16:00 – 18:00 (3 out, 3 back; 15:00 – 17:00 has one and two). No even interval passes Step 4 there (every 30 / 20 miss 17:48 / 17:35), so every 120 with the three real minutes each way, exact; 18:15, 18:18 and later are off the pattern. '
 'The 16:33 back is the trolleybus of the 5 from náměstí Práce 16:19. 3 trolleybuses by pattern_need (the two-name loops stop slot_need, so the count follows one trolleybus round over the 120-minute repeat). '
 'Passing check EACH WAY at náměstí Práce: the hourly Příluky trips before 16:00 and 18:55 / 18:58 at other minutes; Podvesná XVII 12:51, 13:08, 13:53 come out of the depot; Baťova nemocnice trips are on the untimed through legs of 7 + 8 and 9 + 8 + 1 (the check reads timed legs only).',
'002': TROLLEY + 'Bartošova Čtvrť – Otrokovice, železniční stanice every 12 from 13:45 to 15:45 (busiest two hours; 15:00 – 17:00 has 8 departures against 10), every 15 before and after, 20 from 17:05. Every 12 exact at Bartošova :09 / :21 / :33 / :45 / :57 and at Otrokovice :02 / :14 / … 9 trolleybuses. '
 'The 14:14 from Otrokovice is the shift trolleybus coming back from průmyslový areál (it left there 14:06). Shift trips to průmyslový areál: 5:57, 13:57, 21:53 from the railway station, back 6:07, 14:06, 22:00 — exactly eight hours apart, and průmyslový areál has no other afternoon trolleybus, so the railway station – průmyslový areál part is its own line every 480 (1 trolleybus); the segment railway station – Bartošova of the 14:06 is typed once, on the main line. '
 'Passing check EACH WAY at poliklinika: 13:08, 16:08, 16:15, 17:05, 18:05 are the 15-minute and 20-minute minutes outside the model hours; Malenovice 16:39 and Otrokovice 17:10 end at Baťova nemocnice (depot).',
'003': TROLLEY + 'Owner check. Louky – Lesní Čtvrť every 30 all afternoon. Through vehicles: 3 arrives Lesní Čtvrť 13:49, 14:19, 14:49 and 15 leaves 13:50, 14:20, 14:50; 15 arrives 13:24 (13:20 trip), 14:04, 14:34 and 3 leaves 13:35 (after the 13:24, 11 min) / 14:05, 14:35 (1 min). From 15:00 both turn on their own (3 at :02 / :32, 15 at :17 / :47). '
 'Regular through running both ways in 13:20 – 15:05, so one Simutrans line 3 + 15 every 30 (vehicles that run on as another number are modelled as one line, before the other rules), window 13:20 – 15:20, where it runs so: all window slots exact. 3 trolleybuses; apart 4 (2 + 2). '
 'By count 15:00 – 17:00 is within one trip of the busiest hours; there the trips take 2 – 3 min longer (24 / 23 min), both lines turn apart and the real minutes are 2 – 3 min earlier than the slots (still within Step 4), so the through model stands for the early afternoon. Off the pattern: Prštné 18:09, the 18:25 / 18:44 evening minutes.',
'004': TROLLEY + 'Two routes. The long loop Podhoří – centre – Vršava – Kostelec – Lešná zoo – Štípa – Vršava – centre – Podhoří (45 stops) every 30: 14:18, 14:47, then :16 / :46 from 15:16 to 16:47, every 20 from 17:11. Window 15:00 – 17:00 (15:00 – 17:00 is within one trip of the busiest hours), every 30 at :16, 4 of 4 within 1 min; 3 trolleybuses. '
 'The short loop: 5 leaves Podhoří :06 / :36, at náměstí Práce the 10 leaves in the same minute (9 of 9, 13:21 – 17:16) and at náměstí Míru the 4 to Podhoří leaves in the same minute (13:26 … 16:53); back at Podhoří the next 5 leaves 0 – 2 min later. One trolleybus round of 30 minutes: 5 + 10 + 4 every 30, Podhoří timed, 1 trolleybus. '
 'Passing check ONE WAY at Podhoří: the náměstí Míru → Podhoří trips are on the untimed leg of 5 + 10 + 4; Vršava 12:46, 13:11 (the midday round the other way, 5 to Vršava 12:08, 12:33), Univerzitní park 12:30, Dlouhá 12:49, náměstí Míru 14:45 and 17:21, Podhoří 18:05 are off the pattern.',
'005': TROLLEY + 'On the card of 4 (5 + 10 + 4). After the peak the 14 from Středová ends at náměstí Práce and leaves as 5 to Sportovní hala in the same minute (17:25, 17:55, 18:34, 19:14, 19:54): one-way through running in the evening, off the model hours; its stops are on 14 and 7 + 8. 13:13 and 15:18 run two stops to Podhoří, škola and on as 92 (school line). Passing check ONE WAY at náměstí Práce: those evening trips and the untimed 10 leg.',
'006': TROLLEY + 'Valachův žleb – Otrokovice, železniční stanice – Kocanda every 12 from 13:44 to 15:45, every 15 before and after, 20 from 16:39. Every 12: Valachův žleb :07 (15:06 … 1 min early), Otrokovice :08; window 14:00 – 16:00, 19 of 20 slots within 3 min; the 15:56 from Otrokovice has no trolleybus (16:00 is 4 min later), named on the card. 8 trolleybuses. '
 'No pair with 2 or 155 at Otrokovice: 0 – 2 min continuations happen a few times (155 → 6 14:07, 6 → 155 15:30) at no regular minute. Passing check EACH WAY at Česká: 13:00 – 13:26 and 16:00 – 18:39 are the 15 / 20-minute minutes.',
'007': TROLLEY + '7 Univerzitní park → Kocanda and 8 Valachův žleb → Baťova nemocnice → (as 1) Sportovní hala are one route both ways: the licence names (Sportovní hala – Baťova nem. – Kocanda, and back), the 0-min run-on 8 → 1 at Baťova nemocnice (29 of 29 afternoon), and the loops: at Kocanda / Valachův žleb 7 arrives 17 and 8 leaves 18 in 14:00 – 18:00, at Sportovní hala / Univerzitní park 8 + 1 arrive 16 and 7 leaves 20 (the other 4 are Příluky and 9 trolleybuses). '
 'Every 12 in 13:56 – 15:48 at Univerzitní park :08 and Valachův žleb :01 (a minute early after 15:00); window 14:00 – 16:00, all 20 slots within 1 min. 7 trolleybuses (36 + 22 + 15 min running, 5 – 6 min at the loops). Line anchor by the formula is 16:20 because of the depot runs after 16:55; the busiest two hours of the route itself are 14:00 – 16:00. '
 'Passing check ONE WAY at Školní on 7 and 8: 13:13, 13:18, 13:28, 13:33 and 16:13 – 18:28 are 15 / 20-minute minutes; Školní / Univerzitní park → Baťova nemocnice, vozovna and the 8s ending at Školní (17:17) are depot runs.',
'008': TROLLEY + 'On the card of 7 (the way back of 7, running on at Baťova nemocnice as 1). The 8s from Slunečná (13:55, 14:31, 15:42) are 9 trolleybuses going round: on 9 + 8 + 1 Slunečná.',
'009': TROLLEY + '9 náměstí Míru – Středová. Its trolleybuses come from poliklinika as 10 (52 trips a day, 0 min at náměstí Míru) and go back as 13 to Antonínova (48 a day, 0 min), or go round from Středová only to Slunečná, on as 8 to Baťova nemocnice and as 1 to náměstí Míru and out again as 9 (0 min at each change; Středová 13:52, 14:28, 15:39, náměstí Míru 14:24, 15:01, 16:13). '
 'So two Simutrans lines: 10 + 9 + 13, typed where the vehicles leave, poliklinika (14:02, 14:30, 14:42, 15:06, 15:16, 15:28, 15:40, 15:52) and Středová (14:05, 14:17, 14:39, 14:51, 15:03, 15:15, 15:27, 15:52), about every 12 but with no even pattern that passes Step 4 at poliklinika, so every 120 with the eight real minutes each way, exact; '
 'and 9 + 8 + 1 Slunečná every 120 with the real 14:28 and 15:39 at Středová (one round of 45 minutes), 1 trolleybus. The rest of the 9s from náměstí Míru turn there at once (14:09 → 14:19). '
 'Main line 5 trolleybuses: the 120-minute repeat pairs the 15:52 into 16:02 – 14:02 with one long wait; the real afternoon runs on 4 to 5. Passing check EACH WAY at Čepkov: the náměstí Míru → Středová part of the main line is a separate 9 trip after the 10 (the check does not join them); 13:07 – 13:39 and 16:22 – 18:43 are other minutes.',
'010': TROLLEY + '10 own route náměstí Míru – Malenovice, Centro: from náměstí Míru 13:08, 13:38, 13:53, 14:06, 14:30, 14:48, from Malenovice 13:13, 13:28, 13:41, 14:05, 14:23, 14:42, 14:59 (13:00 – 15:00, its busiest hours), fewer after. No even pattern passes Step 4; every 120 with the six real minutes each way (exact). Six against seven: the 13:13 from Malenovice is off the pattern (both ends at one rate). '
 'Every trolleybus from Malenovice leaves náměstí Míru again in the minute it arrives (all seven), so that leg has lay 0: 3 trolleybuses. Its other trips are other trolleybuses running on (poliklinika – náměstí Míru: 9; náměstí Práce – náměstí Míru: 5 → 4). Malenovice, Centro: 51 buses arrive 1 – 9 min before some 10 departures (bus and trolleybus, at a hub): chance. '
 'Passing check EACH WAY at Malenovice, Centro: 12:40, 13:13, 13:27, 15:16, 15:26, 15:58 and the untimed 10 legs of 5 + 10 + 4 and 10 + 9 + 13.',
'011': TROLLEY + 'Every trip passes Lužkovice, průmyslová zóna; part go on to Na Gruntech. In 14:00 – 16:00: Na Gruntech out 14:33, 15:09, 15:32, back 14:58, 15:31, 15:56; průmyslová zóna only out 14:09, 14:45, 15:47, back 14:35, 15:11, 16:11. No even pattern passes Step 4 for either; the Na Gruntech end is a branch (6 each way 13:00 – 19:00), the short trips run alongside it in the peak (4 in 15:00 – 18:00, one at 16:11). '
 'Two Simutrans lines on the real minutes: Na Gruntech every 120 (window 14:00 – 16:00), průmyslová zóna every 180 (its three rounds span 14:09 – 16:33), both exact, 2 + 2 trolleybuses. Passing check EACH WAY at Univerzitní park: 12:42, 13:03, 13:27 and 16:47 – 18:28 at other minutes.',
'012': TROLLEY + 'Univerzitní park – Želechovice, křižovatka about hourly at no repeating minute: 13:18, 14:21, 15:20, 16:32 out, 13:41, 14:43 (křižovatka 14:47), 15:47, 16:56 back; the trolleybus turns in 0 – 3 min. Hourly fails Step 4 (16:32 is 12 min off :20); every 240 with the four real minutes, window 13:00 – 17:00, exact; running time 22 min (the 13:18 and 14:21; later trips 24) and lay 0 back, so the real 1-minute turn after the 13:18 holds. '
 'Read at Želechovice, střed so the 14:21, which turns at Želechovice, točna u školy, counts (branch_check SLOT-BRANCH and path_check: the 14:21 ends one stop off the path; named on the card; točna u školy is on 90). 2 trolleybuses.',
'013': TROLLEY + 'Mostly the 9 trolleybus running on (on 10 + 9 + 13). Own trips Lesní Čtvrť ↔ centre: UP / poliklinika → Lesní Čtvrť 13:24, 13:32, 13:53, 14:47, 15:18; Lesní Čtvrť → Antonínova 13:40, 14:10, 15:05, 15:40 (to Slovenská, on as 1), 17:21 (on as 2), 19:10. Short workings of the 3 + 15 corridor: fewer than 3 in 15:00 – 18:00 with none in 16:00 – 17:00, so not peak trips, and every stop is on 3 + 15: listed, no line. Passing check EACH WAY at Slovenská: these trips.',
'014': TROLLEY + 'Středová – Filmové Ateliéry: every 30 until 14:00, about every 24 from 14:00 to 16:00, then 15 – 30. Busiest two hours 15:00 – 17:00 (6 each way: Středová 15:09, 15:33, 15:57, 16:12, 16:27, 16:58; Filmové Ateliéry 15:06, 15:30, 15:54, 16:18, 16:33, 16:48). No even interval passes Step 4 there; every 120 with the six real minutes each way, exact. '
 '4 trolleybuses: the 15:06 from Filmové Ateliéry belongs to the trolleybus that left Středová at 14:45, and the 16:58 comes back at 17:19, outside the window; repeated every 120 minutes that pairing leaves one wait of 108 minutes, so the count is one higher than the real 15:00 – 17:00 needs. '
 'Through running with 16 at Středová before 14:00: 16 arrives 12:57, 13:28, 13:58 and 14 leaves 12:59, 13:29, 13:59; 14 arrives 12:42, 13:12, 13:43 and 16 leaves 12:46, 13:14, 13:44. From 14:00 no 14 or 16 leaves Středová within 5 min of the other\'s arrival. Regular, but only in the 30-minute hours; one line every 30 would drop the busier afternoon (6 an 2 hours on 14). '
 'Rule applied to 3 + 15 and 14 + 16 alike: model the through running where the through line also passes Step 4 in the line\'s busiest hours; 3 + 15 does (within 3 min), 16 + 14 does not; both are on the owner checks with the other option. '
 'Evening: 14 → 5 at náměstí Práce (0 min, 17:14 – 19:43), one way after the peak. Passing check EACH WAY at Čepkov: 12:51 – 14:45 and 17:14 – 18:10 at other minutes.',
'015': TROLLEY + 'On the card of 3 (3 + 15). Passing check ONE WAY at náměstí Míru: 13:56 to náměstí Míru (on as 7), 18:05, 18:45 (every 40 in the evening).',
'016': TROLLEY + 'Prštné – Středová: every 30 until 14:00, about every 24 in 14:00 – 16:10, then 16:42, 17:07. Every 120 with the five real minutes each way, window 14:00 – 16:00, exact (as 14). 2 trolleybuses. Through running with 14 before 14:00: see 14 (owner check). Passing check EACH WAY at Prštné: 12:46 – 13:39 and 16:42, 17:07.',
'031': 'Bus. Jaroslavice :09 / :39 all afternoon; poliklinika :23 / :53 until 14:53, :19 / :49 from 15:19 to 16:49. Window 15:00 – 17:00 (within one trip of the busiest hours): every 30 at poliklinika :19 and Jaroslavice :09, 8 of 8 exact. 2 buses. '
 'Passing check ONE WAY at Školní: Podvesná XVII 13:05, 13:30 (out of the depot, on as 34), poliklinika 13:23, 13:53, 17:23, 17:55.',
'032': 'Bus. U Majáku every 40 both ways (poliklinika 13:48, 14:28, 15:08, 15:47; U Majáku 13:28, 14:08, 14:48, 15:28), exact in 14:00 – 16:00 (15:47 1 min). Kudlov only in between: out 14:08, 14:39, 15:27, back 14:35, 15:15, 15:56: every 120 on the real minutes (peak short workings, alongside U Majáku, 7 in 15:00 – 18:00). Two lines, 3 + 2 buses. '
 'The 14:39 to Kudlov runs the long road by náměstí Míru and Památník Tomáše Bati (path_check); the line takes the short road of the 14:08 and 15:27; named on the card. Památník Tomáše Bati: 13:19, 14:39, 16:36, one way only: coverage exception. Passing check ONE WAY at náměstí Míru: those three trips.',
'033': 'Bus. Zlínské Paseky :11 / :26 / :41 / :56 and zdravotní škola :04 / :19 / :34 / :49 every 15 from 12:56 to 16:56 (zdravotní škola a minute early after 15:00, 16:53 instead of 16:49), then every 20. Every 15, window 15:00 – 17:00, 15 of 16 within 1 min (16:49: 16:53). At Zlínské Paseky the bus turns in 0 – 1 min, so that leg has lay 0 (the fork\'s automatic Leave up to). 4 buses. Passing check EACH WAY at Čepkov: the 20-minute minutes from 16:53.',
'034': 'Bus. The zoo loop poliklinika – Školní – Vršava – Kostelec – Lešná zoo – Štípa – Vršava – náměstí Míru (– Antonínova), 45 – 50 min, every 30: Školní 13:15, 13:40 and poliklinika 14:06, 14:36, 15:06, 15:34, 16:04, 16:40; until 15:06 it ends at Antonínova, from 15:34 at náměstí Míru and the bus runs on to the depot as 35. '
 'Busiest hours by the rule 15:00 – 17:00 (4 trips, as every 2 hours of 13:00 – 17:00): every 30 fails there (16:40 is 4 min off), so every 120 with the four real minutes, read at Školní and timed at poliklinika 4 min earlier, ending at náměstí Míru, exact. A line of its own with a regular afternoon, not a variant; 2 buses. Passing check ONE WAY at Antonínova: the earlier loops\' last stops after náměstí Míru (náměstí Práce, Antonínova are on 31, 32, 35).',
'035': 'Bus. 36 (out) and 35 (back) are one route: same licence name (Antonínova – Velíková), 36 has no afternoon trip back and 35 none out; 36 arrives Velíková 14:22, 14:52, 15:22, 15:51, 16:21 and 35 leaves 14:36, 15:05, 15:35, 16:05, 16:35 (13 – 14 min). Every 30 out at Školní :20 / :50 (poliklinika trips +4), back :06 / :36; window 14:00 – 16:00, all within 1 min. 3 buses. 46 runs Velíková in the hours 36 / 35 do not (card of 46).',
'036': 'Bus. On the card of 35 (the way out).',
'038': 'Bus. Příluky, Za Kapličkou :18 / :48 to Baťova nemocnice, vozovna and Podvesná XVI :10 / :40 round the centre to Příluky, every 30 until 17:18; window 15:00 – 17:00, exact. Vozovna / Podvesná XVI is the loop at the depot. 3 buses.',
'046': 'Bus. Velíková loop every 30 at 8:40 – 13:36 and 17:10 – 22:03, the hours 36 / 35 do not run. In 13:00 – 19:00: 13:06, 13:36, 17:10, 17:40, 18:30; every stop is on 4 (Štípa, Zámecká, U Kapličky) or 36 + 35: listed (Step 8).',
'051': 'Bus. On the card of 52.',
'052': 'Bus. 51, 52, 53 are one pool of two buses, changing number in the same minute: 52 → 51 at Malenovice, točna (8 of 8, 1 min), 51 → 52 at Malenovice, křižovatka (6 of 6, 0 min; also in the national interline list), 51 → 53 at škola (4 of 4, 0 min), 53 → 52 at točna (0 min). '
 'Two rounds of 80 minutes: Centro 14:35 → křižovatka → Chlum 14:57 → točna 15:10 → Centro, and Centro 14:58 → škola → Salaš → točna → Chlum 15:37 → točna 15:50 → Centro; Chlum every 40 between them. Two Simutrans lines every 80, all window slots exact, 1 + 1 bus. '
 'After 16:00 the 51 rounds go by sklady (16:30, 17:10, 17:55) and 52 runs to 18:27: off the pattern. Passing check ONE WAY at křižovatka on 52 and EACH WAY on 51 / 53: the untimed through legs and the post-16:00 sklady rounds.',
'053': 'Bus. On the card of 52.',
'055': 'Bus. Railway station – Štěrkoviště, about every 10 – 15 min at no repeating minute, ending at 16:30. Its trips belong to several vehicles: 70 runs on as 55 (13:14, 14:17, 15:17, 16:17, 17:17, 0 min: on 70 + 55); the Kvítkovice buses come back as 55 (13:34, 14:48 from Kvítkovice, or as 93 to the railway station and on as 55 at 14:32, 15:25, 0 min). '
 'Own trips 13:10 – 15:10: out 13:22, 13:35, 13:53, 13:59, 14:11, 15:09, back 13:15, 13:30, 13:38, 13:52, 14:15, 14:50: every 120 with these six each way, exact; Step 4 FEWER from the railway station because the other vehicles\' trips are in the window (typed on 70 + 55 and 93 + 56 + 55), judged by hand. 3 buses. '
 'Kvítkovice: buses go out from Štěrkoviště as 93 (13:08, 14:26) or 56 (14:00, 14:58) and come back at once (0 – 4 min), as 55 straight or as 93 to the railway station and on as 55: switching, its own Simutrans line 93 + 56 + 55 every 180 (out 13:08, 14:00, 14:26, 14:58; back 13:34, 14:21, 14:48, 15:17), exact, 2 buses; the evening 56s (17:14, 17:54, 18:39, back 17:32, 18:17) run the same round off the pattern. '
 'path_check: the 14:21 and 15:17 go back by Trávníky, škola and Havlíčkova (on the way out of this line and on 55), named on the card. Passing check EACH WAY at the railway station: the trips named here and the afternoon after 15:10.',
'056': 'Bus. Single trips: Štěrkoviště → Kvítkovice 14:00, 14:58 and the evening ones (on 93 + 56 + 55), and railway station → Baťov, Senior → Moravní → Štěrkoviště at 14:39; the same run at 15:39 is published as trolleybus 156. Senior and Moravní have no other service: own line at the interval the trips have, every 60 at :39 (14:39 and 15:39, both real, read on 56 and 156). '
 'The real vehicles go on from Štěrkoviště at once, the 14:39 as 56 to Kvítkovice at 14:58 (typed on 93 + 56 + 55), the 15:39 as 155 at 15:58; so here the vehicle goes back to the railway station without passengers. 1 bus. Passing check ONE WAY at the railway station: the Kvítkovice trips.',
'057': 'Bus. Two trips 22:06 / 22:22 to Bělov; nothing in 13:00 – 19:00. Not modelled.',
'070': 'Bus. Podvesná XVII :47 → railway station, on as 55 in the same minute to Štěrkoviště (7 of 7 afternoon, 0 min), back from Štěrkoviště :34 (2 min) to Baťova nemocnice, vozovna. Every 60, window 15:30 – 17:30, exact; 2 buses. '
 'Step 4 FEWER from Štěrkoviště: the 16:54 and 17:04 are 55 buses (in 16:52, 17:02 as 55) going to the depot after 55 stops: buses going home, off the pattern. Passing check ONE WAY at Školní: those and the other depot runs (13:41 – 18:39 to vozovna) and shift trips (12:48 průmyslový areál, 14:08 by teplárna).',
'090': 'Bus. Univerzitní park – Lužkovice – Želechovice, točna u školy: 12:33, 13:45, 16:02 out, 13:04, 14:15, 16:34 back. No interval up to 240 holds them; every 480 with the three real minutes each way (window 12:00 – 17:00), exact; točna u školy has no other line. 2 buses.',
'091': 'Bus. 13:46 Dřevnická, škola → Příluky, hřiště and depot runs Příluky → vozovna 18:58, 19:48; every stop on 31, 38, 11, 12, 2. Not modelled.',
'092': 'Bus. School line (8 trips, 7:15 – 15:20, school days): 13:15, 14:05, 15:20 Podhoří, škola → Louky; 13:36, 14:36 Louky → křižovatka (on to the depot as 70). Not modelled (school-only lines are left out); Podhoří, škola is a coverage exception. Passing check ONE WAY at Prštné: these trips.',
'093': 'Bus. On the card of 55 (93 + 56 + 55 Kvítkovice): 93 13:08, 14:26 out; 14:21, 15:17 back by Trávníky, škola to the railway station and on as 55.',
'099': 'Trolleybus. 52 trips, none in 13:00 – 19:00 (night and early-morning runs). Not modelled.',
'155': TROLLEY + 'Railway station – Štěrkoviště about every 20 at no repeating minute; it mostly turns on its own (out 13:47 → in 14:02 → out 14:07 …). Window 13:40 – 15:40 (6 each way; 14:00 – 16:00 has 5 out against 7 back, because the 156 trolleybus comes back at 15:58), every 120 with the six real minutes each way, exact. 3 trolleybuses. '
 'Passing check EACH WAY at the railway station: 13:00 – 13:23 and 15:50 – 18:42 at other minutes.',
'156': 'Trolleybus. One trip, railway station 15:39 by Baťov, Senior to Štěrkoviště, going on as 155 at 15:58: the 15:39 of 56 Baťov.',
}
L_ = [k for k in S if k[0] != '_']
assert set(R) == set(L_), (set(R) ^ set(L_))
cls = lambda g: (lambda sl, dp, em: 'EMPTY' if sl and len(sl) - len(em) < 0.8 * len(sl) else 'MORE' if len(sl) > len(dp) + 1 else 'FEWER' if len(sl) < len(dp) - 1 else 'ok')(g['window']['slots'], g['window']['deps'], g['window']['empty'])
tot = sum(b['buses'] for b in B.values()); legs = [(L, s, g) for L, x in S.items() if L[0] != '_' for s in x['sim'] for g in s['legs'] if not g['untimed']]
fail = [x for x in legs if cls(x[2]) != 'ok']
flag = lambda f, pat: re.findall(pat, A(f), re.M)
pas = flag('audit-passing.txt', r'^\[(EACH WAY|ONE WAY)\] (\S+)'); pth = flag('audit-path.txt', r'^  (\S+(?: \S+)?):'); brn = flag('audit-branch.txt', r'^\[(?!ok)([\w-]+)\] (\S+)')
cards = [k for k in L_ if S[k]['sim']]
tro = sorted(L for L in L_ if C[L].get('traction') == 'T')
o = ['# Method check, Zlín · Otrokovice (city), 12 Dec 2026 (bus schedule method v4, city rules)', '',
 'Timetable: CIS JŘ exports of 9 Dec 2026 (trolleybus licences in the city export JDF_mestske.zip, bus licences in JDF_bus.zip), Tue 15 Dec 2026. '
 'Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json` except 825035 (26 against 27), 826055 (75 / 78), 826056 (17 / 16) and 826093 (8 / 6), where the plan counted the other of two versions with the same dates (see "Found in the data"). '
 'Every trip used runs on all five workdays of 14 – 18 Dec (none was dropped). Written by `authoring/write_method_check.py`.', '',
 'Each Simutrans line is set at the busiest two hours of its own trips in 13:00 – 18:00, or 15:00 – 17:00 where that is within one trip (the window), as the city rules ask; Step 4 is tested there. A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. '
 '"Exact / within 3 / all" counts the leg\'s real trips 5:00 – 23:00 (city lines change headway through the day, so the all-day counts are low by nature).', '',
 '## Summary', '',
 f"- {len(L_)} lines: {len(tro)} trolleybus ({', '.join(str(int(x)) for x in tro)}; traction T in the city export, `config.modes` and `line_labels`), {len(L_) - len(tro)} bus. "
 f"{len(cards)} cards hold Simutrans lines; 5, 8, 13, 15, 36, 51, 53, 93, 156 are on the cards of 4, 7, 9, 3, 35, 52, 52, 55, 56; unmodelled {', '.join(sorted(CF['unmodelled']))}. {len(B)} Simutrans lines, {tot} vehicles.",
 f"- {len(legs)} timed legs: {len(legs) - len(fail)} pass Step 4, {len(fail)} FEWER" + (': ' + ', '.join(f'{L} {s["name"]} {g["fr"]}' for L, s, g in fail) if fail else '') + ' — each because another Simutrans line types the extra trips or they are buses going to the depot (under 55 and 70).',
 f"- Coverage: {S['_coverage']['served']} stops served 13:00 – 19:00, {S['_coverage']['here']} on a Simutrans line here; the other {len(S['_coverage']['uncovered'])} are exceptions with reasons: "
 + '; '.join(f"{s} ({v['why']})" for s, v in S['_coverage']['uncovered'].items()) + '.',
 f"- branch_check: {len(brn)} flag ({', '.join(f'{a} {b}' for a, b in brn) or 'none'}): the 12 slot 14:21 turning at točna u školy. path_check: {', '.join(pth) or 'none'} (12 14:21; 32 Kudlov 14:39 by Památník). "
 f"passing_check: EACH WAY on {', '.join(l for k, l in pas if k == 'EACH WAY')}; ONE WAY on {', '.join(l for k, l in pas if k == 'ONE WAY')}. Each is explained under its line. "
 "Most are the city's other headways outside the model hours (every 15 / 20 before 14:00 and after 16:00) and depot runs; the passing check reads timed legs only, so trips on an untimed through leg (1 from Baťova nemocnice, 4 and 10 of 5 + 10 + 4, 13 of 9, 52 from křižovatka, 55 of 70 + 55) show up as off the pattern although the line carries them.",
 f"- The longest stop list has {max(sum(len(g['stops']) - 1 for g in s_['legs']) for k, x in S.items() if k[0] != '_' for s_ in x['sim'])} entries (2; the limit is 255).",
 "- Every real trip is typed at most once. The one trip on two lines is the shift trolleybus průmyslový areál 14:06: its part to the railway station is on 2 průmyslový areál, its part from the railway station (14:14) on 2 — two segments. "
 "Two window slots have no real trip within 3 min, both named on their cards: 6 from Otrokovice 15:56 (16:00) and 33 from zdravotní škola 16:49 (16:53). Legs read at a knot or typed through an untimed leg were checked at the stop where the vehicle leaves.",
 "- Two owner checks: 3 + 15 through Lesní Čtvrť and 16 + 14 through Středová (under 3 and 14).",
 f"- Read in each line's own model hour by the formula (lib.line_anchor over every trip of the licence, window anchor − 30 to + 90 min), {len(DW)} legs do not pass. "
 "The formula counts the depot runs and the pieces of other numbers' runs filed under a licence, and its 16:00 window is 15:30 – 17:30, past the end of most lines' busy headway. "
 "Each line's window here is the busiest two hours of its own trips in 13:00 – 18:00, or 15:00 – 17:00 where that is within one trip of it; the reason for each leg:"]
WHY = {'007': 'the formula sees the depot runs to Baťova nemocnice, vozovna after 16:55; the route itself runs every 12 only in 13:56 – 15:48 (20 against 17 in 15:00 – 17:00).',
 '001': 'the formula reads the 58 trips of the 8 trolleybus filed under licence 1; the Příluky trips are busiest in 16:00 – 18:00.',
 '003': 'through running holds only in 13:20 – 15:05 (owner check); in 15:30 – 17:30 the trips are within 3 min except 17:20 (17:25).',
 '016': 'the formula picks 13:00 – 15:00, counting the trips of the 3 / 15 trolleybuses filed under 16; 16 itself is busiest 14:00 – 16:00 (10 against 7).',
 '012': '15:30 – 17:30 holds one 12 trip; the line is hourly at no repeating minute, typed on its real 13:00 – 17:00.',
 '002': 'every 12 runs 13:45 – 15:45 (19 – 20 against 16 in 15:00 – 17:00), not within one trip.',
 '070': 'Step 4 FEWER: the 16:54 and 17:04 are 55 buses going to the depot.',
 '055': 'the extra trips in 13:30 – 15:30 are on 70 + 55 and 93 + 56 + 55 (typed once there).',
 '031': '13:20 – 15:20 has the :23 / :53 minutes; from 15:19 they are :19 / :49 (the window here, 15:00 – 17:00).',
 '032': 'U Majáku runs every 40 only to 16:00 (8 against 7 in 15:00 – 17:00, and 15:00 – 17:00 has 4 out against 3 back); after 16:00 the minutes change.',
 '033': '15:30 – 17:30 runs into the 20-minute service after 16:56; the window here is 15:00 – 17:00.',
 '034': '15:30 – 17:30 holds the 15:34, 16:04, 16:40 and an empty 17:06; the window here is 15:00 – 17:00.',
 '035': '36 and 35 stop at 16:35; 15:30 – 17:30 has two trips each way.',
 '052': 'after 16:00 the 51 rounds go by sklady and the Salaš round does not run; the two rounds run as modelled in 14:00 – 16:00 (5 against 4).'}
o += [f"  - {L} {n}, from {fr}: window {hm(W[0])}-{hm(W[1])}, slots {' '.join(hm(t) + ('(-)' if t in em else '') for t in ws)}, real {' '.join(hm(t) for t in wd) or 'none'}. " + WHY.get(L, 'NO REASON') for L, n, fr, W, ws, em, wd in DW]
assert all(L in WHY for L, *_ in DW), [L for L, *_ in DW if L not in WHY]
o += ['',
 '## Vehicles and how busy each line is', '', 'Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole licence, both directions, in its busiest two hours of 13:00 – 18:00 (pieces of other numbers\' runs included).', '',
 '| Simutrans line | Every | Vehicles | Model / h | Peak / h | Longest leg, min |', '|---|---|---|---|---|---|']
o += [f"| {b['sim']} | {b['every']} | {b['buses']} | {b['model']:g} | {b['peak']:g} (from {b['peak_from']}) | {b['minutes']} |" for b in B.values()]
o += ['', '## Vehicles that change number', '',
 'No licence has Navaznosti or notes. Read instead: every trip ending at a stop where a trip of another number leaves in the same minute (the export cuts DSZO runs at náměstí Míru, náměstí Práce, Baťova nemocnice, Otrokovice), '
 'arrivals of one line followed by departures of another within 8 min at every terminus, stops where one line only arrives and another only leaves, the licence names, and `cr-plan/data/derived/interline.txt` (zlin: 825051 ⇄ 825052 only). '
 'At hubs (náměstí Míru, Otrokovice, železniční stanice, Univerzitní park) many lines turn; there a pair counts only with 0-minute continuations or the same minutes in every round.', '',
 '| Lines | Where | Evidence | Modelled |', '|---|---|---|---|',
 '| 7 ⇄ 8 → 1 | Kocanda / Valachův žleb; Baťova nemocnice; Sportovní hala / Univerzitní park | Licence names one route both ways; 8 → 1 0 min 29 of 29 in the afternoon (57 a day); loop counts balance only with 7 and 8 together. | Yes: 7 + 8, every 12, 7 trolleybuses. |',
 '| 10 → 9 → 13 | náměstí Míru | 0 min: 10 → 9 52 a day, 9 → 13 48 a day. | Yes: 10 + 9 + 13, every 120 on the real minutes, 5. |',
 '| 9 → 8 → 1 → 9 | Slunečná, Baťova nemocnice, náměstí Míru | 0 min at each change, Středová 13:52, 14:28, 15:39. | Yes: 9 + 8 + 1 Slunečná, every 120 (14:28, 15:39), 1. |',
 '| 5 → 10 → 4 | náměstí Práce, náměstí Míru | 0 min, 9 of 9 at náměstí Práce 13:21 – 17:16; one round of 30 min. | Yes: 5 + 10 + 4, every 30, 1. |',
 '| 3 ⇄ 15 | Lesní Čtvrť | 1 min, every round 13:20 – 15:05 both ways; apart from 15:00 at the same headway. | Yes: 3 + 15, every 30, 3 (apart 4); owner check. |',
 '| 16 ⇄ 14 | Jižní Svahy, Středová | 1 – 4 min, every round 12:30 – 14:00 both ways; none 14:00 – 16:00 (both every 24). | No: apart at the peak; owner check. |',
 '| 14 → 5 | náměstí Práce | 0 min, 17:14 – 19:43, one way, after the peak. | No: off the model hours; named on the cards. |',
 '| 70 → 55 → 70 | Otrokovice, železniční stanice; Štěrkoviště | 70 → 55 0 min 7 of 7 (hourly :47 / :17); 55 → 70 2 min :32 → :34. | Yes: 70 + 55, every 60, 2. |',
 '| 52 → 51 → 52 / 53 → 52 | Malenovice, točna, křižovatka, škola, Salaš | 0 – 1 min, 8 of 8, 6 of 6, 4 of 4; national interline list. | Yes: 51 + 52 and 51 + 53 + 52, every 80, 1 + 1. |',
 '| 93 / 56 → 55 / 93 → 55 | Otrokovice, Kvítkovice, náves; železniční stanice | 93 13:08 → 55 13:34 (4 min), 56 14:00 → 93 14:21 (2) → 55 14:32 (0), 93 14:26 → 55 14:48 (0), 56 14:58 → 93 15:17 (0) → 55 15:25 (0); evening 56 → 55 17:32, 18:17. | Yes: 93 + 56 + 55 Kvítkovice, every 180, 2. |',
 '| 36 → 35 | Velíková, točna | Same licence name; 36 only out, 35 only back in the afternoon; 13 – 14 min, every round 14:22 – 16:35. | Yes: 36 + 35, every 30, 3. |',
 '| 56 → 56, 156 → 155 | Štěrkoviště | 56 14:39 → 56 14:58 to Kvítkovice (0 min); 156 15:39 → 155 15:58 (0 min). | Partly: 56 Baťov (14:39, 15:39) goes back empty; the 14:58 is on 93 + 56 + 55, the 15:58 off the pattern of 155. |',
 '| 2, 6, 155, 55 | Otrokovice, železniční stanice | 0 – 2 min continuations at no regular minute (2 → 155 14:21, 155 → 6 14:07, 6 → 155 15:30, 155 → 55 15:05, 15:50). Each line turns mostly on its own. | No. |',
 '| 1 Příluky with 7 + 8 | Sportovní hala / Univerzitní park | Counts at the loop fit a shared pool, but the two stop names hide which trolleybus leaves; no 0-minute evidence. | No: a pair without evidence stays apart. |',
 '| 10 ⇄ 51 | Malenovice, Centro | 1 – 9 min, trolleybus and bus. | No. |',
 '| 8 → 2, 9 → 7, 34 → 35 → 70 / 38, 11 → 1, 90 → 70 | Školní, náměstí Míru, Pančava, náměstí Práce | 0 min, to Baťova nemocnice, vozovna. | No: depot runs. |',
 '| 31 → 34, 90 → 32, 5 → 92, 13 → 1, 13 → 2 | Školní, náměstí Práce, Podhoří, škola, Slovenská, Dlouhá | 0 min, once or twice: out of the depot, positioning, school. | No. |', '',
 'No line of this sheet continues as a line of another sheet: DSZO runs only these licences, and the national interline list has no zlin pair with another sheet. No `partner` licence.', '',
 '## Line by line', '']
for L, x in S.items():
    if L[0] == '_': continue
    o += [f"### {CF['line_labels'].get(L, L)} — {C[L]['name']}", '', R[L], '']
    for s in x['sim']:
        o.append(f"- **{s['name']}**, every {s['every']}, {s['need']} vehicle{'s' if s['need'] > 1 else ''}, window {hm(s['window'][0])}-{hm(s['window'][1])}, {sum(len(g['stops']) - 1 for g in s['legs'])} entries")
        for g in s['legs']:
            if g['untimed']: o.append(f"  - {g['fr']} → {g['to']}: not timed ({g['rt']} min)" + (f"; {g['note']}" if g.get('note') else '')); continue
            w = g['window']; sl = ' '.join(hm(t) + ('(-)' if t in w['empty'] else '') for t in w['slots']) or 'no slot'
            o.append(f"  - {g['fr']} → {g['to']}: {cls(g)}; slots {sl}, real {' '.join(hm(t) for t in w['deps']) or 'none'}; exact / within 3 / all {g['stat']['exact']} / {g['stat']['w3']} / {g['stat']['n']}; {g['rt']} min; typed {' '.join(map(str, g['set']))}")
    o.append('')
o += ['### Not modelled', ''] + [f"- {L}: {w}" for L, w in sorted(CF['unmodelled'].items())] + ['']
o += ['## Found in the data', '',
 '- Six licences have two versions valid 13 Dec 2026 – 30 Jun 2027, both exported on 9 Dec, both every workday: 825035 (14733 / 6182), 825036 (11771 / 6557), 825046 (2282 / 3453), 826055 (596 / 7262), 826056 (12153 / 12196), 826093 (12221 / 13231). '
 'They are the same service with other trip numbers and a few trips moved between 55, 56 and 93. The first of each pair is read (the shared version rule\'s own pick, made explicit in `config.jdf.prefer_inner`): in the second set 56 also publishes the railway station 15:39 by Baťov, Senior that the single-version trolleybus licence 825156 publishes (a double trip), and 93 runs on as 55 in the same minute twice against five times in the first. '
 'The plan (cr-plan dry run) took the second set by the zip name, so four trip counts differ from `scope.json`. For 825035, 825036 and 825046 nothing tells the two apart (one early trip each; 46 at 17:49 or 17:40). Cards that depend on it: 55, 56, 93, 35, 36, 46. To check against DSZO\'s own timetable.',
 '- The export cuts DSZO runs into pieces with other numbers that leave in the same minute (see the table above); `trips.json` keeps them as published.',
 '- 825047 (Štípa loop) runs on Saturdays only (one trip); it is not in the scope.',
 '- 156 (trolleybus) and 56 (bus) both publish the railway station 15:39 by Baťov, Senior to Štěrkoviště.',
 '- No terminus alias: the loop termini with two stop names keep both stops.',
 '- In the game: `data/built.json` has no Zlín sheet, and the save\'s road-line export of 2 Dec 2026 (`praha-bus/data/raw/game/2026-12-02/lines.json`) has no Zlín or Otrokovice stop, so every line here is new (not built).', '',
 '## Not checked', '', '- Vehicles: there is no vehicle source yet; whether trolleybuses or buses run 92 (it continues 5 at Podhoří, škola) and the 9 Slunečná round is worth a look on the live map.',

 '- Guaranteed connections, timed hubs, stands.', '- The sheet page: 04_roster and 06_render were not run.', '']
open(os.path.join(ROOT, 'method-check-2026-12-12.md'), 'w', encoding='utf-8').write('\n'.join(o))
print(len(legs), 'legs,', len(fail), 'fail:', [(L, s['name'], g['fr'], cls(g)) for L, s, g in fail]); print('vehicles', tot, 'DW', len(DW))
