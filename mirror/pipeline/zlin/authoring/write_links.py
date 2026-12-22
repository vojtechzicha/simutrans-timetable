"""through-links.tsv: every place where a DSZO trip ends and another one leaves the same stop in the same minute, the second trip leaving 12:00-20:00.
The export has no run-on notes for DSZO: it cuts one run into pieces where the printed number changes. Evidence that the passengers stay on: the live map
(registers/ZLK/live) keeps the first number and the first stop of the run over the cut (seen 22 Dec 19:31-20:30 for 8+1, 10+9, 9+13, 9+8, 14+5, 70+55, 70+38, 32+32, 11+11).
mark: typed (which Simutrans line), dropped (named on the card of the first line, with the side effect that decided it), depot run, or turn, not a run-on.
Run after scripts/run.py:  python3 -I -X utf8 authoring/write_links.py"""
import collections, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(os.path.join(ROOT, 'data', 'derived', 'trips.json'), encoding='utf-8')); hm = lambda t: f'{t // 60}:{t % 60:02d}'
s = lambda x: x.replace('Zlín,', '', 1)
inn, out = collections.defaultdict(list), collections.defaultdict(list)
for L, tr in T.items():
    for t in tr:
        inn[(t['to'], t['arr'])].append((L, t))
        if 720 <= t['dep'] < 1200: out[(t['fr'], t['dep'])].append((L, t))
LIVE = 'live map 22 Dec: same number and first stop over the cut'; TT = 'timetable only: same stop, same minute on every trip of the pattern'
# (first line, second line, stop, test(first, second), status, where, what typing it takes, evidence); the first pattern that fits a pair takes it
D = lambda a, b: True
def fr(x): return lambda a, b: s(a['fr']) == x
def to(x): return lambda a, b: s(b['to']) == x
ONCE = 'a line every 480 beside interval lines, the way back empty, one vehicle more'
P = [
 ('009', '008', 'Slunečná', lambda a, b: s(b['to']) == 'Baťova nem.', 'typed', '9 Baťova nemocnice', '', LIVE + ' (19:21)'),
 ('008', '001', 'Baťova nem.', to('náměstí Míru'), 'typed', '9 Baťova nemocnice', '', TT),
 ('001', '009', 'náměstí Míru', fr('Baťova nem.'), 'typed', '9 Baťova nemocnice', '', TT),
 ('008', '001', 'Baťova nem.', to('Sportovní hala'), 'typed', '7 + 8', '', LIVE),
 ('010', '009', 'náměstí Míru', fr('poliklinika'), 'typed', '10 + 9', '', LIVE),
 ('009', '013', 'náměstí Míru', D, 'typed', '10 + 9', '', LIVE),
 ('005', '010', 'náměstí Práce', D, 'typed', '4 + 5', '', TT),
 ('010', '004', 'náměstí Míru', fr('náměstí Práce'), 'typed', '4 + 5', '', TT),
 ('010', '010', 'náměstí Míru', lambda a, b: s(a['fr']) == s(b['to']) == 'Malenovice,Centro', 'typed', '10', '', TT),
 ('070', '055', 'Otrokovice,žel.st.', D, 'typed', '70', '', LIVE),
 ('032', '032', 'U Majáku,točna', D, 'typed', '32', '', LIVE),
 ('011', '011', 'Lužkovice,Na Gruntech', D, 'typed', '11 Na Gruntech', '', LIVE),
 ('051', '052', 'Malenovice,křiž.', D, 'typed', '51 + 52', '', TT),
 ('051', '053', 'Malenovice,škola', D, 'typed', '51 + 53 + 52', '', TT),
 ('053', '053', 'Salaš,točna', D, 'typed', '51 + 53 + 52', '', TT),
 ('053', '052', 'Malenovice,točna', D, 'typed', '51 + 53 + 52', '', TT),
 ('052', '051', 'Malenovice,točna', D, 'typed', '51 + 52 and 51 + 53 + 52', '', 'timetable only: the same bus goes on 1 minute later on every trip; nothing shows that passengers stay on'),
 ('056', '056', 'Otrokovice,Štěrkoviště', D, 'typed', '56 + 93', '', 'same number'),
 ('056', '093', 'Otrokovice,Kvítkovice,náves', D, 'typed', '56 + 93', '', TT), ('093', '055', 'Otrokovice,Kvítkovice,náves', D, 'typed', '56 + 93', '', TT),
 ('093', '055', 'Otrokovice,žel.st.', D, 'typed', '56 + 93 (waits 7 minutes at the railway station, then on to Štěrkoviště by Senior)', '', TT),
 ('156', '155', 'Otrokovice,Štěrkoviště', D, 'dropped', '56', 'the 15:39 is a slot of 56 + 93, which goes on to Kvítkovice; the 15:58 back is a trip of trolleybus 155', TT),
 ('051', '051', 'Malenovice,sklady', D, 'dropped', '52', 'outside the hours the card stands for: only after 16:00, when 51 no longer goes to Centro; a third line for the evening', 'same number'),
 ('014', '005', 'náměstí Práce', D, 'dropped', '14', 'outside the hours the card stands for: only 17:14 to 19:54; a line every 480 beside 14 and 4, one trolleybus more', LIVE),
 ('005', '004', 'Vršava', D, 'dropped', '4', 'outside the hours the card stands for: only until 13:33; a line every 480 beside 4 + 5, one trolleybus more', TT),
 ('009', '008', 'Slunečná', D, 'dropped', '9', 'once, in the evening: ' + ONCE, LIVE),
 ('008', '002', 'Školní', to('Bartošova Čtvrť'), 'turn, not a run-on', '', '', 'live map 22 Dec: a new run from Školní'),
 ('008', '002', 'Školní', D, 'dropped', '7', 'outside the hours the card stands for: only after 17:00, trips that end near the depot; the road from Valachův žleb to Baťova nemocnice is that of 7 + 8', LIVE),
 ('015', '007', 'náměstí Míru', D, 'dropped', '13', 'once: ' + ONCE, TT),
 ('016', '002', 'náměstí Míru', fr('Lesní Čtvrť'), 'dropped', '13', 'once: ' + ONCE, TT),
 ('016', '010', 'náměstí Práce', fr('Lesní Čtvrť'), 'dropped', '13', 'once: ' + ONCE, TT),
 ('013', '001', 'Slovenská', D, 'dropped', '13', 'once: ' + ONCE, TT),
 ('013', '002', 'Dlouhá', D, 'dropped', '13', 'once: ' + ONCE, TT),
 ('010', '001', 'náměstí Míru', D, 'dropped', '10', 'once: ' + ONCE, TT),
 ('031', '034', 'Školní', D, 'dropped', '31', 'outside the hours the card stands for: the 34s of 13:15 and 13:40 come from the depot; a line every 480 beside 34, one bus more', TT),
 ('070', '036', 'Školní', D, 'dropped', '70', 'once: ' + ONCE, TT),
 ('090', '032', 'náměstí Práce', D, 'dropped', '90', 'once: ' + ONCE, TT),
 ('070', '038', 'poliklinika', D, 'dropped', '70', 'once, in the evening: ' + ONCE, LIVE),
 ('012', '012', 'Želechovice n.Dřev.,točna u školy', D, 'dropped', '12', 'the only such round of the afternoon: here all 12s turn at křižovatka, and 90 serves točna u školy', 'same number'),
 ('005', '092', 'Podhoří,škola', D, 'turn, not a run-on', 'Left out (school bus)', '', 'a trolleybus and a bus: they meet there'),
 ('070', '055', 'Otrokovice,prům.areál', D, 'dropped', '55', 'once, a shift trip: ' + ONCE, TT),
 ('052', '070', 'Malenovice,křiž.', D, 'depot run', '52', '', TT),
 ('092', '070', 'Louky,křiž.', D, 'depot run', 'Left out', '', TT), ('009', '007', 'Školní', D, 'depot run', '7', '', TT), ('004', '007', 'Univerzitní park', D, 'depot run', '7', '', TT),
 ('035', '070', 'Školní', D, 'depot run', '35, 34', '', TT), ('034', '035', 'náměstí Míru', D, 'depot run', '34', '', TT), ('035', '038', 'Školní', D, 'depot run', '34', '', TT),
 ('011', '001', 'Pančava-Gemini', D, 'depot run', '11', '', TT), ('090', '070', 'náměstí Práce', D, 'depot run', '90', '', TT),
 ('010', '010', 'náměstí Míru', D, 'dropped', '9', 'once, in the evening, same number: both pieces lie on 10 + 9', LIVE),
 ('090', '090', 'Želechovice n.Dřev.,točna u školy', D, 'typed', '90', '', 'same number'), ('012', '012', 'Želechovice n.Dřev.,křiž.', D, 'typed', '12', '', 'same number'),
]
GAP = {('052', '051', 'Malenovice,točna'): 1}          # the second trip leaves a minute later on every trip
rows = []; usedi, usedo = set(), set()
def take(pats):
    for a, b, place, ok, st, where, takes, ev in pats:
        for (stop, m), oo in sorted(out.items(), key=lambda x: x[0][1]):
            if s(stop) != place: continue
            for M, u in oo:
                if M != b or (M, u['sp']) in usedo: continue
                for L, t in inn.get((stop, m - GAP.get((a, b, place), 0)), []):
                    if L == a and t is not u and (L, t['sp']) not in usedi and ok(t, u):
                        usedi.add((L, t['sp'])); usedo.add((M, u['sp'])); rows.append((t, u, stop, m, st, where, takes, ev)); break
take(P); known = len(rows)
for (stop, m), oo in sorted(out.items(), key=lambda x: x[0][1]):
    for M, u in oo:
        if (M, u['sp']) in usedo: continue
        for L, t in inn.get((stop, m), []):
            if t is not u and (L, t['sp']) not in usedi:
                usedi.add((L, t['sp'])); usedo.add((M, u['sp']))
                rows.append((t, u, stop, m, 'turn, not a run-on', '', '', 'both lines end there, or a chance meeting at a busy stop')); break
allout = collections.defaultdict(list)
for L, tr in T.items():
    for t in tr: allout[(t['fr'], t['dep'])].append(L)
def day(t, u, stop):
    """how often the two licences meet so at this stop over the whole workday"""
    g = u['dep'] - t['arr']; A, B = t['lic'][3:], u['lic'][3:]
    return sum(1 for x in T[A] if x['to'] == stop and B in allout.get((stop, x['arr'] + g), []))
rows.sort(key=lambda r: (r[3], r[0]['lic'], r[0]['sp']))
with open(os.path.join(ROOT, 'through-links.tsv'), 'w', encoding='utf-8') as f:
    f.write('licence1\ttrip1\tlicence2\ttrip2\tplace\tarrival\tdeparture\tmark\tline_or_card\tside_effect\tlinks_per_workday\tevidence\tfrom1\tto2\n')
    for t, u, stop, m, st, where, takes, ev in rows:
        f.write('\t'.join([t['lic'], str(t['sp']), u['lic'], str(u['sp']), stop, hm(t['arr']), hm(u['dep']), st, where, takes, str(day(t, u, stop)), ev, f"{t['fr']} {hm(t['dep'])}", f"{u['to']} {hm(u['arr'])}"]) + '\n')
c = collections.Counter(r[4] for r in rows); print(len(rows), dict(c))
for r in rows:
    if r[4] != 'typed': print(' ', hm(r[3]), r[0]['lic'][3:], '->', r[1]['lic'][3:], s(r[2]), '|', s(r[0]['fr']), '>', s(r[1]['to']), '|', r[4], '|', r[5])
