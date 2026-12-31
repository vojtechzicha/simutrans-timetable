"""The line designs of the Zlín · Otrokovice page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Redesigned and reviewed 22 Dec 2026 by today's rules (city rules: each line at its own busiest two hours of the afternoon; plain intervals; runs where the
passengers stay on are one line). Moved to the network of 1 Jan 2027 on 31 Dec 2026 (7 + 8, 9, 10, 14, 16; the other values stay). The reasoning is in
method-check-2026-12-22.md and method-check-2027-01-01.md. Edit and rerun scripts/run.py --audits.

A leg is built from real trips: seg(line, 'H:MM', from, to) is a piece of the trip that leaves its first stop at that time; run(...) joins the
pieces into one leg, with their stops and their running time, so the stop list is always the road of the trips named in the call."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def S(key, pool=None):
    """a full stop name, or the only stop that contains the key"""
    pool = pool or ALL
    if key in pool: return key
    hit = [s for s in pool if key in s]; assert len(hit) == 1, (key, hit); return hit[0]
def seg(L, at, fr=None, to=None):
    """a real trip of line L that leaves its first stop at `at` (cut to fr .. to): (stops, times)"""
    hit = [t for t in T[L] if lib.hm(t['dep']) == at and (fr is None or t['S'][0] == S(fr))]
    assert len(hit) == 1, (L, at, [(t['S'][0], t['S'][-1]) for t in hit]); t = hit[0]; s, m = t['S'], t['times']
    j = len(s) - 1 - s[::-1].index(S(to)) if to else len(s) - 1
    return s[:j + 1], m[:j + 1]
def tail(sg, fr):
    """the piece from stop fr on"""
    i = sg[0].index(S(fr)); return sg[0][i:], sg[1][i:]
def run(lines, at, *segs, **k):
    """one leg over one or more real trips that follow each other without a wait. `lines` = licences whose trips are read on it, the number shown first"""
    st, tm = list(segs[0][0]), list(segs[0][1])
    for s, m in segs[1:]:
        d = tm[-1] - m[0]; assert s[0] == st[-1], (st[-1], s[0]); st += s[1:]; tm += [x + d for x in m[1:]]
    d = dict(fr=st[0], to=st[-1], lines=lines, stops=st, rt=k.pop('rt', tm[-1] - tm[0]))
    if len(segs) > 1: d['core_to'] = segs[0][0][-1]
    if at is not None: d['at'] = at if isinstance(at, list) else [at]
    for x in ('via', 'notvia'):
        if x in k: k[x] = [S(v) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x])
    if at is None and 'knot_at' not in k: d['untimed'] = True
    d.update(k); return d
def sim(name, every, why, *legs, window=('14:00', '16:00')): return dict(name=name, every=every, legs=list(legs), why=why, window=list(window))
def line(L, core, note, *sims, anchor='14:30'): LINES[L] = dict(core=[S(x) for x in core], note=note, sim=list(sims), anchor=anchor)

Z = 'Zlín, '; O = 'Otrokovice, '
UP, SH, KOC, VZ = Z + 'Univerzitní park', Z + 'Sportovní hala', Z + 'Jižní Svahy, Kocanda', Z + 'Valachův žleb'
BN, BNV, MIR, PRA, SKO = Z + 'Baťova nemocnice', Z + 'Baťova nemocnice, vozovna', Z + 'náměstí Míru', Z + 'náměstí Práce', Z + 'Školní'
POL, ANT, STR, POD, SLU = Z + 'poliklinika', Z + 'Antonínova', Z + 'Jižní Svahy, Středová', Z + 'Podhoří, točna', Z + 'Slunečná'
OZ, OS, CEN = O + 'železniční stanice', O + 'Štěrkoviště', Z + 'Malenovice, Centro'
W1, W3 = ('14:00', '16:00'), ('15:00', '17:00')

# ================================================================================================ trolleybuses
line('007', [UP, SKO, MIR, KOC],
 'Trolleybuses 7 and 8 are the two directions of one line: 7 from Sportovní hala by Školní and náměstí Míru to Jižní Svahy, 8 back by Školní, Kúty, Baťova '
 'nemocnice and Slovenská. Every 12 minutes from about 14:00 to 15:57, as here; every 15 before and after, then every 20 (8 from 16:49, 7 from 17:43). '
 'The 8s of 17:01, 17:17 and 19:29 end at Baťova nemocnice. Two 7s start at náměstí Míru: the 13:48 is a 15 from Lesní Čtvrť that runs on, the 19:30 a 9 from Baťova nemocnice.',
 sim('7 + 8', 12, 'Out as 7, back as 8. At both ends the last stop and the first stop are two stops of one loop.',
     run(['007'], '14:09', seg('007', '14:57')), run(['008'], '14:01', seg('008', '14:49'))))

line('009', [STR, SKO, BN, MIR],
 'Trolleybus 9 goes round from Jižní Svahy, Středová by Školní, Slovenská, Baťova nemocnice, Kúty and náměstí Míru back to Středová, always this way round; '
 '8 goes round the other way. One leaves Středová every 12 minutes from 13:37 to 15:23, every 15 before and until 17:22, then every 20. The 17:00, 17:25 '
 'and 18:58 go to the depot. The 19:21 from Středová runs on at Školní as 2 to Bartošova Čtvrť, the 19:21 from Baťova nemocnice at náměstí Míru as 7 to '
 'Kocanda.',
 sim('9', 12, 'One round, 41 minutes, and 7 minutes at Středová.', run(['009'], '14:01', seg('009', '15:11', STR))))

line('010', [CEN, POL, PRA, MIR],
 'Trolleybus 10 Malenovice, Centro – Louky – náměstí Míru and straight back; at náměstí Míru it leaves in the minute it comes. It runs only in the early '
 'morning and from 12:40 to 16:18: from Malenovice 13:28, 14:05, 14:42, 15:16 and 15:58, from náměstí Míru 12:40, 13:53, 14:30 and 15:07. The last one ends '
 'at náměstí Práce. The 13:27 from náměstí Práce to Malenovice is a 16 from Lesní Čtvrť that runs on as 10; the 15:16 from Malenovice runs on at náměstí '
 'Míru as 1 to Sportovní hala.',
 sim('10', 36, 'One round Malenovice – náměstí Míru – Malenovice.', run(['010'], '14:05', seg('010', '14:42', CEN), seg('010', '15:07', MIR))))

line('004', [POD, UP, Z + 'Vršava', Z + 'Lešná, zoo', PRA, MIR],
 'Trolleybus 4 goes from Podhoří through the centre to Vršava, Kostelec, Lešná zoo and Štípa and back, every 30 minutes. Between them there is a short '
 'round every 30 minutes: Podhoří – náměstí Míru as 5 and on as 4 back to Podhoří, the passengers stay on. Here one line runs the long and the short '
 'round in turn. From 17:11 the short round ends and one leaves for Vršava and Lešná every 20 minutes, in turn printed as 5 to Vršava and on as 4 (17:11, '
 '17:53, 18:33) and as 4 all the way; so do the 5s of 12:08 and 12:33. The 5 of 19:13 ends at Sportovní hala. Most of its real trolleybuses have a battery '
 'or a generator, so they can also run without the wire.',
 sim('4 + 5', 30, 'First the long round of 4, then the short one of 5.',
     run(['004'], '15:16', seg('004', '15:16', POD)), run(['005', '004'], '15:06', seg('005', '15:06'), seg('004', '15:23', MIR), notvia=[Z + 'Vršava']),
     window=W3), anchor='16:00')

line('003', [Z + 'Louky, točna', POL, MIR, Z + 'Lesní Čtvrť'],
 'Trolleybus 3 Louky – Prštné – náměstí Míru – Lesní Čtvrť, every 30 minutes, in the middle between the trolleybuses of 15 at Lesní Čtvrť. From Louky '
 'the real ones leave a minute earlier from 15:26 on; here they have 2 minutes to turn there. 13 runs between them once an hour. Two 16s from Lesní '
 'Čtvrť to Prštné (17:45, 19:05) are not modelled.',
 sim('3', 30, '', run(['003'], '15:27', seg('003', '15:26')), run(['003'], '15:32', seg('003', '15:32')), window=W3), anchor='16:00')
line('015', [Z + 'Lesní Čtvrť', MIR, Z + 'Čepkov', Z + 'Mladcová, Bartošův dům'],
 'Trolleybus 15 Lesní Čtvrť – Slovenská – náměstí Míru – Čepkov – Mladcová, every 30 minutes from 13:20 to 16:47, in the middle between the trolleybuses '
 'of 3 at Lesní Čtvrť; every 40 before and after. Most of its real trolleybuses have a battery or a generator, so they can also run without the wire.',
 sim('15', 30, '', run(['015'], '15:47', seg('015', '15:47')), run(['015'], '15:46', seg('015', '15:46')), window=W3), anchor='16:00')

line('013', [POL, SKO, Z + 'Lesní Čtvrť', MIR, ANT],
 'Trolleybus 13 poliklinika – Školní – Lazy – Lesní Čtvrť and back by náměstí Míru to Antonínova, next to poliklinika: a few extra trolleybuses beside 3 '
 'and 15, here one an hour, set between them. The real ones run at uneven minutes: to Lesní Čtvrť 12:44, 13:24 and 13:29 (these three from Univerzitní '
 'park), 13:53, 14:47, 15:18, back 13:37, 14:10 and 15:05. Other trolleybuses leave Lesní Čtvrť and run on under another number: 13:00 (as 2 to '
 'Otrokovice), 13:18 (as 10 to Malenovice), 13:41 (as 7 to Kocanda), 15:40 (as 1 to Sportovní hala), 17:21 (as 2 to Bartošova Čtvrť).',
 sim('13', 60, '', run(['013'], '14:47', seg('013', '14:47')), run(['013'], '14:10', seg('013', '14:10')), window=('13:30', '15:30')))

line('014', [STR, Z + 'Čepkov', SKO, MIR, PRA, Z + 'Filmové Ateliéry, točna'],
 'Trolleybus 14 Jižní Svahy, Středová – Školní – náměstí Míru – náměstí Práce – Lesní hřbitov – Filmové Ateliéry, every 24 minutes from 14:07 to 15:19 and '
 'back from 14:17 to 15:05, about every 30 before and until 17:15, later every 40. 16 runs in the middle between them, so one of the two leaves Středová every 12 minutes, '
 'halfway between the 9s. In the evening more 14s run between Středová and Sportovní hala: 17:30, 18:08, 18:48 and 19:28, back 18:08, 18:48 and 19:28; not '
 'modelled. Most of its real trolleybuses have a battery or a generator, so they can also run without the wire.',
 sim('14', 24, '', run(['014'], '14:07', seg('014', '14:55')), run(['014'], '14:17', seg('014', '15:05'))))
line('016', [Z + 'Prštné, Náves', POL, PRA, STR],
 'Trolleybus 16 Prštné – poliklinika – náměstí Práce – Jižní Svahy, Středová, every 24 minutes from 13:55 to 15:31 and from Prštné from 14:39 to 15:49, in '
 'the middle between the trolleybuses of 14. Every 30 minutes before; the last ones leave Středová at 16:01 and 16:31, Prštné at 16:26 and 17:04. The 14:19 '
 'from Prštné is an extra one.',
 sim('16', 24, '', run(['016'], '14:39', seg('016', '15:03')), run(['016'], '14:43', seg('016', '15:07'))))

line('001', [UP, Z + 'Příluky, nová zastávka', Z + 'Příluky, točna', SH],
 'Trolleybus 1 Sportovní hala – Slovenská – Příluky, hourly here with one trolleybus. 1, 11, 12 and 90 share the road to Příluky: together they leave '
 'Univerzitní park every 12 minutes in the main hours, really and here. The real 1 leaves at 13:57 and 14:57, back at 14:16, 15:28 and 16:33; the 16:19 '
 'starts at náměstí Práce. From 17:03 it runs every 15 to 40 minutes, because 11 and 12 run less then: not modelled. The 1s '
 'from Podvesná XVII (12:51, 13:53, 19:49) come from the depot. Two single 1s to Sportovní hala run on from other lines: 15:43 from náměstí Míru (a 10) and '
 '15:44 from Slovenská (a 13). Most of its real trolleybuses have a battery or a generator, so they can also run without the wire.',
 sim('1', 60, '', run(['001'], '14:57', seg('001', '14:57')), run(['001'], '15:28', seg('001', '15:28', Z + 'Příluky, točna'))))
LPZ, LNG = Z + 'Lužkovice, průmyslová zóna-točna', Z + 'Lužkovice, Na Gruntech'
line('011', [UP, Z + 'Pančava-Gemini', LPZ, LNG, SH],
 'Trolleybus 11 Sportovní hala – Příluky – Lužkovice, three an hour from 14:00 to 16:00, one or two an hour before and after. Two of them go to Na '
 'Gruntech, one turns at průmyslová zóna, three stops before; that is a line of its own. From 13:00 to 17:30 the real ones leave for Na Gruntech at '
 '13:33, 14:33, 15:09, 15:32 and 16:47, for průmyslová zóna at 13:03, 14:09, 14:45, 15:47 and 17:18. The 17:36 from průmyslová zóna runs on at '
 'Pančava-Gemini as 1 to the depot.',
 sim('11 Na Gruntech', 60, 'At Na Gruntech the trolleybus goes round the loop and straight back, as the real one does.',
     run(['011'], ['15:09', '15:33'], seg('011', '15:09')), run(['011'], ['15:32', '15:57'], seg('011', '15:31'), lay=1)),
 sim('11 průmyslová zóna', 60, '', run(['011'], '14:45', seg('011', '14:45'), notvia=[LNG]), run(['011'], '15:11', seg('011', '15:11'), notvia=[LNG])))
ZK, ZT = 'Želechovice nad Dřevnicí, křižovatka', 'Želechovice nad Dřevnicí, točna u školy'
line('012', [UP, Z + 'Pančava-Gemini', 'Želechovice nad Dřevnicí, střed', ZK, SH],
 'Trolleybus 12 Sportovní hala – Příluky – Želechovice, hourly with one trolleybus (13:18, 14:21, 15:20, 16:32, back 13:41, 14:47, 15:47, 16:56). The '
 'real 14:21 goes on to točna u školy and starts back there at 14:43; here every one turns at křižovatka, and 90 goes to točna u školy.',
 sim('12', 60, '', run(['012'], '14:21', seg('012', '15:20'), core_to='Želechovice nad Dřevnicí, střed'), run(['012'], '15:47', seg('012', '15:47')), window=('13:00', '17:00')))

BC, OPA = Z + 'Bartošova Čtvrť', O + 'průmyslový areál'
line('002', [BC, BN, SKO, POL, Z + 'Malenovice, křižovatka', OZ, OPA, KOC],
 'Trolleybuses 2 Bartošova Čtvrť – Baťova nemocnice – centre – Malenovice – Otrokovice and 6 Jižní Svahy – náměstí Práce – Malenovice – Otrokovice, each '
 'every 12 minutes from 13:45 to 15:45, every 15 before and until 16:45, then every 20. Between the centre and Otrokovice they take turns every 6 '
 'minutes. Here one Simutrans line runs both: at Otrokovice everyone gets off, and the trolleybus that came as 2 leaves as 6, and the other way round. '
 'Some of the real ones do this every day. For the shift changes one trolleybus goes from Otrokovice railway station to průmyslový areál and back (5:57, '
 '13:57, 21:53), the only trolleybus there: a line of its own. The real one is a 2 that comes from Bartošova Čtvrť (13:15) and goes back there. Trips '
 'that end at Baťova nemocnice go to the depot. The 13:07 from náměstí Míru to Otrokovice and the 17:26 from Dlouhá to Bartošova Čtvrť are trolleybuses '
 'from Lesní Čtvrť (printed 16 and 13) that run on as 2, the 19:32 from Školní to Bartošova Čtvrť is a 9 that runs on.',
 sim('2 + 6', 12, 'Bartošova Čtvrť – Otrokovice as 2, on to Jižní Svahy as 6, back to Otrokovice as 6 and to Bartošova Čtvrť as 2.',
     run(['002'], '15:09', seg('002', '15:09')), run(['006'], '15:08', seg('006', '15:08')), run(['006'], '14:55', seg('006', '14:55')), run(['002'], '15:14', seg('002', '15:14'))),
 sim('2 průmyslový areál', 480, 'Railway station – průmyslový areál and back at the shift change. At 14:14 the real trolleybus goes on from the railway station as a 2.',
     run(['002'], '13:57', tail(seg('002', '13:15'), OZ)), run(['002'], '14:06', seg('002', '14:06', OPA, OZ), lay=1), window=('13:00', '15:00')))

# ------------------------------------------------------------------------------------------------ Otrokovice: 55 (155), 56 (156), 70, 93
line('155', [OZ, O + 'náměstí', OS],
 'The trolleybuses of the Otrokovice town line 55 (railway station – Baťov – Štěrkoviště): the timetable prints them as 155, the vehicle shows 55. The '
 'real ones leave every 15 to 22 minutes until 15:02 and up to 40 apart later, here every 20. With the buses of 55, 56 and 70 the road has nine '
 'departures an hour each way, really eight in 14:00 – 16:00. Most of its real trolleybuses have a battery or a generator, so they can also run without '
 'the wire.',
 sim('155', 20, '', run(['155'], '14:05', seg('155', '15:02')), run(['155'], '14:42', seg('155', '15:19')), window=('13:40', '15:40')))
line('055', [OZ, O + 'náměstí', OS],
 'The buses of the Otrokovice town line 55 (railway station – Baťov – Štěrkoviště), beside its trolleybuses (155). The real buses leave at uneven '
 'minutes (railway station 14:11, 14:32, 14:55, 15:09, 15:25, 15:47, 15:54; three of them come from Kvítkovice), here every 20, set between 155, 70 and '
 '56. The 55s that leave the railway station hourly at :14 to :17 are buses of 70, on its card; the road to Kvítkovice is on the card of 56. After 17:17 '
 'only the trolleybuses, the Kvítkovice buses and at 19:22 a 70 run. The 13:26 from průmyslový areál is the shift bus of 70.',
 sim('55', 20, '', run(['055'], '14:12', seg('055', '15:09'), skip=['12:17', '13:14', '14:17', '15:17', '16:17', '17:17', '19:22']), run(['055'], '14:50', seg('055', '15:12'))))
line('070', [Z + 'Podvesná XVII', MIR, OZ, OS, BNV],
 'Bus 70 Podvesná XVII – centre – Malenovice – Otrokovice, hourly. At Otrokovice railway station it runs on to Štěrkoviště (printed as 55, the '
 'passengers stay on), and goes back from there to Baťova nemocnice, vozovna. Not modelled: the two shift trips, 12:48 to průmyslový areál and 14:08 '
 'from Štěrkoviště by teplárna and pneumatikárna to Školní. The other afternoon 70s come from the depot or go there; one of them, 13:41 from Louky, runs '
 'on at Školní as 36 to Velíková, and the 19:13 from Otrokovice runs on as 38 to Příluky.',
 sim('70', 60, '', run(['070', '055'], '14:47', seg('070', '14:47'), seg('055', '15:17')), run(['070'], '14:34', seg('070', '14:34')), window=W3), anchor='16:00')
KVN, SEN = O + 'Kvítkovice, náves', O + 'Baťov, Senior'
line('056', [OZ, SEN, OS, KVN],
 'Bus 56 from Otrokovice railway station by Baťov, Senior to Štěrkoviště, straight on to Kvítkovice, náves and back to the railway station, every 30 '
 'minutes with two buses. Between Štěrkoviště and Kvítkovice the real buses are printed as 56, 93 or 55. Four each way run between 13:08 and 15:17, '
 'about every 30 minutes, then none until 17:14: from Štěrkoviště 13:08, 14:00, 14:26, 14:58, 17:14, 17:54, 18:39, from Kvítkovice 13:34, 14:21, 14:48, '
 '15:17, 17:32, 18:17, 18:57. By Senior there are two an afternoon, 14:39 and 15:39 from the railway station; only the 14:39 really goes on to '
 'Kvítkovice, the 15:39 is a trolleybus (printed 156) that ends at Štěrkoviště. The four printed as 93 (13:08, 14:26, back 14:21, 15:17) go by Trávníky, '
 'škola; here all do.',
 sim('56 + 93', 30, 'One round: railway station – Baťov, Senior – Štěrkoviště – railway station – Kvítkovice – railway station.',
     run(['056', '156'], '14:39', seg('056', '14:39'), seg('093', '14:26'), via=[SEN]), run(['093', '055'], '14:21', seg('093', '14:21'), core_to=OZ), window=('13:30', '15:30')))

# ================================================================================================ buses
line('031', [POL, SKO, Z + 'Jaroslavice, točna', ANT],
 'Bus 31 poliklinika – Školní – Jaroslavice, back by náměstí Míru to Antonínova next to poliklinika, every 30 minutes. From Jaroslavice it leaves here a '
 'minute later than really (:09 and :39), so it has 2 minutes to turn. From poliklinika the real minutes are :23 and :53 before 15:00. The 13:05 and '
 '13:30 from Podvesná XVII run on at Školní as 34.',
 sim('31', 30, '', run(['031'], '15:19', seg('031', '15:19')), run(['031'], '15:40', seg('031', '15:39')), window=W3), anchor='16:00')
UM, KU = Z + 'U Majáku, točna', Z + 'Kudlov, točna'
line('032', [POL, SKO, KU, UM, ANT],
 'Bus 32 goes in turn to U Majáku and only to Kudlov, each every 40 minutes, so Kudlov has a bus every 20 minutes. To Kudlov it goes here always by '
 'náměstí Míru and Památník Tomáše Bati, as the real 13:19 and 14:39; the real 14:08 and 15:27 go straight and leave 8 minutes later, but reach Kudlov '
 'at the same time. After 15:47 the order changes. The 13:10 from náměstí Práce is a bus of 90 that runs on as 32.',
 sim('32', 40, 'First to U Majáku and back, then to Kudlov and back.',
     run(['032'], '15:08', seg('032', '15:08'), seg('032', '15:28', UM)), run(['032'], '14:39', seg('032', '14:39'), notvia=[UM]), run(['032'], '15:15', seg('032', '15:15'), notvia=[UM])))
line('033', [Z + 'Zlínské Paseky, točna', SKO, Z + 'Bartošova Čtvrť, zdravotní škola'],
 'Bus 33 Zlínské Paseky – Čepkov – Školní – Podvesná – Bartošova Čtvrť, zdravotní škola, every 15 minutes from 12:56 to 16:56, then every 20. From '
 'zdravotní škola it leaves here a minute or two earlier than really, so it has 2 minutes to turn at Zlínské Paseky.',
 sim('33', 15, '', run(['033'], '15:11', seg('033', '15:11')), run(['033'], '15:47', seg('033', '15:48')), window=W3), anchor='16:00')
line('034', [POL, SKO, Z + 'Lešná, zoo', ANT],
 'Bus 34, the zoo line: one round poliklinika – Vršava – Kostelec – Lešná zoo – Štípa – Vršava – náměstí Míru – Antonínova, every 30 minutes from 13:15 '
 'to 16:40. It takes turns with 36 and with trolleybus 4: one of the three leaves Školní for Vršava every 10 minutes. From 15:34 the real ones end at '
 'náměstí Míru and run on to the depot (printed 35 and 70). The 13:15 and 13:40 start at Školní: they are buses of 31 that run on.',
 sim('34', 30, '', run(['034'], '15:06', seg('034', '15:06'), core_to=MIR), window=W3), anchor='16:00')
line('035', [POL, SKO, Z + 'Velíková, točna', ANT],
 '36 is the way out from poliklinika by Lešná zoo and Štípa to Velíková, 35 the way back by Vršava to Antonínova next to poliklinika, every 30 minutes '
 'from 13:50 to 16:35. At other times 46 goes round Velíková, Štípa and Kostelec instead. The 13:50 and 14:20 start at Školní; the 13:50 is a bus of 70 '
 'from Louky that runs on. The 16:05 from Velíková runs on at Školní to the depot.',
 sim('36 + 35', 30, 'Out as 36, back as 35.', run(['036'], '15:14', seg('036', '15:14')), run(['035'], '15:35', seg('035', '15:35')), window=W3), anchor='16:00')
line('038', [Z + 'Příluky, Za Kapličkou', POL, BNV],
 'Bus 38 from Příluky, Za Kapličkou round the centre to Baťova nemocnice, vozovna; the next bus starts at Podvesná XVI beside it and goes round the '
 'centre to Příluky. Every 30 minutes until 17:18. From Podvesná XVI it leaves here a minute earlier than really, so it has 2 minutes to turn at '
 'Příluky. After that only single trips, most of them to the depot; the 19:29 from poliklinika is a bus of 70 that runs on.',
 sim('38', 30, '', run(['038'], '15:18', seg('038', '15:18')), run(['038'], '15:09', seg('038', '15:10')), window=W3), anchor='16:00')
CHL, MTO, MKR, MSK, SAL = Z + 'Chlum', Z + 'Malenovice, točna', Z + 'Malenovice, křižovatka', Z + 'Malenovice, škola', Z + 'Salaš, točna'
line('052', [CHL, MTO, MKR, CEN, SAL],
 'The Malenovice buses 51, 52 and 53 are two buses that change number on the way: 51 through Malenovice, 52 to Tečovice, Lhotka and Chlum, 53 to Salaš. '
 '51 runs on as 52 or 53, and 53 as 52, in the minute it comes; at Malenovice, točna the same bus goes on from 52 as 51 a minute later. Each bus needs '
 '80 minutes for its round, so Chlum has a bus every 40 minutes, Salaš every 80. From Chlum they leave here a minute later than really. After 16:00 51 '
 'turns at Malenovice, sklady instead of Centro. The 18:27 from Chlum runs on at Malenovice, křižovatka as 70 to the depot.',
 sim('51 + 52', 80, '', run(['051', '052'], '14:35', seg('051', '14:35'), seg('052', '14:46')), run(['052', '051'], '14:58', seg('052', '14:57'), seg('051', '15:10'))),
 sim('51 + 53 + 52', 80, '', run(['051', '053', '052'], '14:58', seg('051', '14:58'), seg('053', '15:08'), seg('053', '15:16'), seg('052', '15:24')),
     run(['052', '051'], '15:38', seg('052', '15:37'), seg('051', '15:50'))))
line('090', [UP, LNG, ZT, SH],
 'Bus 90 Sportovní hala – Lužkovice – Na Gruntech – Želechovice, točna u školy, three trips each way with one bus, exactly the real minutes. The 13:08 '
 'from Univerzitní park runs on at náměstí Práce as 32, the 17:11 goes to the depot.',
 sim('90', 480, '', run(['090'], ['12:33', '13:45', '16:02'], seg('090', '13:45')), run(['090'], ['13:04', '14:15', '16:34'], seg('090', '14:15'), lay=0), window=('12:00', '17:00')))

# lines drawn on another card: no Simutrans line of their own, so no card
for L, on in {'006': '2', '008': '7', '005': '4', '036': '35', '051': '52', '053': '52', '093': '56', '156': '56'}.items():
    LINES[L] = dict(core=[], note=f'On the card of {on}.', sim=[], anchor='14:30')
c['lines'] = LINES
c['unmodelled'] = {
 '046': 'The round Velíková – Štípa – Kostelec – Velíková, every 30 minutes until 13:36 and every 40 from 17:10, when 36 and 35 do not run. Every stop is on 4 or on 36 + 35.',
 '091': 'Single trips by Příluky and Jaroslavice: 13:46 from Dřevnická, škola to Příluky, and 18:58 and 19:48 from Příluky, Za Kapličkou to the depot. Every stop is on 1, 2, 7 + 8, 11, 12, 31 or 38.',
 '092': 'The school bus Podhoří, škola – Prštné – Louky (13:15, 14:05, 15:20); the 13:36 and 14:36 from Louky, točna run on as 70 to Školní and to the depot. Every stop but Podhoří, škola is on 3, 4, 10 or 16.',
 '099': 'Early-morning and late-evening trolleybuses, no trip between 12:00 and 20:00. Every stop is on 2 + 6, 7 + 8, 9 or 155.',
 '057': 'Two late-evening trips Otrokovice – Bělov (22:06, back 22:22).'}
c['coverage_exceptions'] = {Z + 'Podhoří, škola': 'School trips only: trolleybus 5 from Podhoří at 13:13 and 15:18, which meets the school bus 92 there, and 92 at 14:05.',
 **{O + x: 'One afternoon trip, the shift bus 70 from Štěrkoviště at 14:08. The regional lines 155 Otrokovice (on Kroměřížsko) and 385 + 185 (on Uherskohradišťsko) stop there.' for x in ('teplárna', 'pneumatikárna')}}
c['owner_checks'] = [
 ['002', '2 and 6 are one line, 16 trolleybuses, which change from one to the other at Otrokovice. One or two of the real trolleybuses do this each day.',
  'Two lines with the same values, 9 + 8 trolleybuses.'],
 ['004', 'The long and the short round are one line with 4 trolleybuses, 10 to 12 minutes at Podhoří after each round.', 'Two lines with the same values, 3 + 2 trolleybuses.'],
 ['003', '3 and 15 are two lines with 2 trolleybuses each, on the minutes of 15:00 – 17:00. The same real trolleybuses run both; from 13:20 to 15:05 they go from one to the other at Lesní Čtvrť in a minute.',
  'One line 3 + 15 on those earlier minutes, 3 trolleybuses, but with only 1 minute to turn at Lesní Čtvrť and at Louky; with 2 minutes it needs 6.'],
 ['013', 'Every 60 minutes, set in the middle between 3 and 15 at Lesní Čtvrť. The real ones of 13:30 – 15:30 are three each way: poliklinika 13:53, 14:47, 15:18, Lesní Čtvrť 13:37, 14:10, 15:05.',
  'Without it, one trolleybus less; every stop is on 3, 15 or 31.'],
 ['001', 'Every 60 minutes: right for the hours when 1, 11, 12 and 90 together leave every 12 minutes. The real 14:16 from Příluky is 12 minutes earlier than here, the 16:33 5 minutes later; from 17:03 the real 1 runs more often.',
  'The real 17:03, 17:33, 17:48 and back 16:33, 17:35, 17:55 every 120 minutes, 3 trolleybuses.'],
 ['011', 'Two of three go to Na Gruntech and one to průmyslová zóna, every hour the same way. The real ones change the order, so the 14:09 to průmyslová zóna goes to Na Gruntech here.',
  'All three to Na Gruntech, one line with two rows, also 3 trolleybuses.'],
 ['012', 'All turn at křižovatka; the real 14:21 goes on to točna u školy. The 13:18 and the 13:41 back are 3 and 6 minutes off, the 16:32 and 16:56 11 and 9.',
  'All to točna u školy, leaving there at :43 at once, also one trolleybus.'],
 ['155', 'Every 20 minutes; the real trolleybuses of 13:40 – 15:40 are up to 7 minutes off.', 'Their six times each way every 120 minutes, 3 trolleybuses.'],
 ['055', 'Every 20 minutes; the real buses of 14:00 – 16:00 are up to 8 minutes off, and one of them from the railway station more than here.', 'The times of 13:10 – 15:10, six each way, every 120 minutes, 3 buses.'],
 ['056', 'Every 30 minutes, as the Kvítkovice buses run between 13:08 and 15:17: exact at 14:39 from the railway station and 14:21 from Kvítkovice, the others there up to 13 minutes off. By Baťov, Senior there are four between 14:00 and 16:00, really two.',
  'The Kvítkovice buses exactly, every 480 minutes with seven times each way, 2 buses, and one more bus for Baťov, Senior.'],
 ['032', 'To Kudlov always by náměstí Míru and Památník Tomáše Bati, so that stop has a bus.', 'Straight, from poliklinika at :08 every 40 minutes, also 3 buses; then Památník Tomáše Bati has no bus.']]
c['network_state'] = [
 ['in', 'Timetables valid from 1 January 2027', 'Every line runs its regular timetable.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))
