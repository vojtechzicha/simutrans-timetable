"""through-links.tsv: every run-on of the page whose second trip leaves 12:00-20:00 on the service day (registers/ZLK/through.tsv, links to other pages included):
typed (which Simutrans line) or dropped (the side effect that decided it), how often the pair links over the whole workday (either way), and what typing it would take.
The decisions are the table D below.   python3 -X utf8 scripts/07_links.py"""
import csv, collections, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
R = [r for r in csv.DictReader(open(os.path.join(PIPE, 'registers', 'ZLK', 'through.tsv'), encoding='utf-8'), delimiter='\t')]
day = [r for r in R if r['tue_15_dec'] == 'yes']; pair = collections.Counter(frozenset((r['licence1'], r['licence2'])) for r in day)
pm = [r for r in day if 'slovacko' in (r['page1'], r['page2']) and r['second_leaves_12_20'] == 'yes']
pmc = collections.Counter(frozenset((r['licence1'], r['licence2'])) for r in pm)
Y, N = 'typed', 'dropped'
IV = 'a new every-480 line beside the interval lines of both numbers, and one more bus'
D = {  # licence1/trip1 -> licence2/trip2: (status, Simutrans line or the side effect, what typing it would take)
 '802385/18 802185/35': (Y, '385 + 185 (every 120; 12:52 exact)', ''), '802385/22 802185/37': (Y, '385 + 185 (every 120; typed 16:52)', ''), '802185/34 802385/13': (Y, '385 + 185 (every 120; typed 13:56)', ''),
 '802185/52 802385/51': (Y, '382 + 185', ''), '802185/24 802385/15': (Y, '382 + 185', ''),
 '802382/54 802185/51': (Y, '382 + 185', ''), '802382/6 802185/21': (Y, '382 + 185', ''),
 '802353/20 802351/63': (Y, '353 + 351', ''), '802353/30 802351/67': (Y, '353 + 351 (the turn at Vlčnov, křižovatka, as at 14:36)', ''), '802351/62 802353/25': (Y, '353 + 351 (typed 14:47)', ''),
 '802353/18 802353/21': (Y, '353 + 351 (one number, a round)', ''),
 '802360/8 802361/38': (Y, '360 + 361', ''), '802361/31 802360/7': (Y, '360 + 361', ''),
 '802382/4 802381/26': (Y, '382 + 381 (clean: 382 has no interval line)', ''),
 '802346/3 802353/23': (Y, '346 + 353 (346 has no other line)', ''),
 '802381/19 802385/7': (N, 'one link in the afternoon; the interval line of 385 runs on as 185, with which it links five times', '4 rows (381, 385, 385 back, 381 back), 1 bus more'),
 '802180/44 802185/28': (N, 'an every-480 line beside 180 every 30 for one link in the afternoon', '3 rows (180 out, 180 back, 185), 1 bus; 180 could then run every 40 with 3'),
 '802365/21 802365/30': (Y, '365 (one number: the bus turns at Ořechov)', ''), '802365/23 802365/36': (Y, '365 (one number: the bus turns at Ořechov)', ''),
 '802365/33 802365/44': (Y, '365 (one number: the bus turns at Ořechov)', ''), '802365/47 802365/50': (Y, '365 (one number: the bus turns at Ořechov)', ''),
 '802365/49 802365/52': (Y, '365 (one number: the bus turns at Ořechov)', ''),
 '802380/9 802380/12': (Y, '380 (one number: the bus turns at Zlámanec)', ''), '802356/29 802356/30': (Y, '356 (one number; every bus goes on to Hluk)', ''),
 '802356/21 802356/26': (Y, '356 (one number; the real bus turns at Ostrožská Lhota, here it goes on to Hluk)', ''),
 '802356/28 802371/13': (N, 'an every-480 line beside 356 every 60, and one more bus', '4 rows (356, 371, 371 back at 18:10, 356 back), 1 bus more'),
 '802356/23 802346/62': (N, 'an every-480 line beside 356 every 60, and one more bus', '3 rows (356, 346, 352 back at 16:15), 1 bus more'),
 '802352/10 802356/18': (N, 'an every-480 line beside 352 every 80, and one more bus', '3 rows (352, 356, 352 back), 1 bus more'),
 '802351/25 802355/37': (N, IV, '3 rows (351, 355, 355 back), 1 bus more'),
 '802340/28 802353/22': (N, IV + '; 353 leaves at 14:46', '4 rows, 1 bus more'),
 '802345/16 802321/20': (N, IV, '3 rows (345, 321, 345 out), 1 bus more; the 14:38 of 321 is typed at its minute'),
 '802331/15 802341/14': (N, 'the 13:10 of 341 would be left without its line, and an every-480 line beside 331 every 80', '2 rows more on 341 and a line of its own for the 13:10, 1 bus more'),
 '802390/35 802397/17': (N, IV, '3 rows, 1 bus more'),
 '802397/24 802391/13': (N, IV, '4 rows: Žítková 18:05 - Luhačovice 19:00, back 19:40 - Žítková 20:34 (391 and 397 link there too), 1 bus more'),
 '802350/9 802190/67': (N, 'only once a day; 350 would need the way back from Luhačovice', '2 rows more on 350, together with 990: Brno - Uherské Hradiště - Uherský Brod - Luhačovice'),
 '822990/54 802350/9': (N, 'the 15:00 and 19:05 of 350 would need a line of their own, and an every-480 line beside 990 (page Zlínsko)', '4 rows: Brno 12:30 - Uherský Brod 14:40, back 7:45 (= 15:45) - Brno 9:55, both real links; no bus more if 350 loses its own'),
 '802190/50 802391/8': (N, 'a new every-480 line beside the interval line of 391, and one more bus (190 is on page Zlínsko)', '4 rows: Zlín 15:00 - Bojkovice 16:09, back 8:35 (= 16:35) - Zlín 9:55, both real links; 1 bus more'),
 '802192/10 802353/20': (N, 'a 9-minute trip on another page; the 14:15 is on 353 + 351, which already has four rows', '1 row more on 353 + 351, no bus more'),
 '802192/61 802385/26': (N, 'a new every-480 line beside the interval line of 385, and one more bus (192 is on page Zlínsko)', '3 rows, 1 bus more'),
 '802333/15 802192/21': (N, 'a new every-480 line beside the interval line of 333, and one more bus (192 is on page Zlínsko)', '3 rows, 1 bus more'),
 '804391/75 824520/15': (N, 'a new every-480 line beside the interval line of 391, and one more bus (520 is on page Zlínsko)', '4 rows, 1 bus more'),
 '824532/24 804391/78': (N, 'a new every-480 line beside the interval line of 391, and one more bus (532 is on page Zlínsko)', '4 rows, 1 bus more'),
 '804395/54 824193/18': (N, 'a new every-480 line beside the interval line of 395, and one more bus (193 is on page Zlínsko)', '4 rows: Komňa 15:38 - Slavičín 16:27, back 5:00 (= 13:00) - Komňa 5:48, both real links; 1 bus more'),
 '772165/85 802185/26': (N, 'a new every-480 line beside the interval line of 185, and one more bus (165 is on page Zlínsko)', '3 rows, 1 bus more')}
S = {y['name'] for k, x in json.load(open(os.path.join(ROOT, 'data', 'derived', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_' for y in x['sim']}
out = [['licence1', 'trip1', 'licence2', 'trip2', 'place', 'arrival', 'departure', 'status', 'line or side effect', 'links 12-20 (pair, either way)', 'links whole workday (pair, either way)', 'to type it', 'from', 'to']]
for r in sorted(pm, key=lambda r: (r['licence1'], int(r['trip1']))):
    k = f"{r['licence1']}/{r['trip1']} {r['licence2']}/{r['trip2']}"; st, why, how = D.pop(k); p = frozenset((r['licence1'], r['licence2']))
    if st == Y: assert why.split(' (')[0] in S, why
    out.append([r['licence1'], r['trip1'], r['licence2'], r['trip2'], r['from2'], r['arr1'], r['dep2'], st, why, pmc[p], pair[p], how, f"{r['from1']} {r['dep1']}", f"{r['to2']} {r['arr2']}"])
assert not D, ('decisions without a link', D)
with open(os.path.join(ROOT, 'through-links.tsv'), 'w', encoding='utf-8', newline='') as f: csv.writer(f, delimiter='\t', lineterminator='\n').writerows(out)
c = collections.Counter(x[7] for x in out[1:]); same = sum(x[0] == x[2] for x in out[1:])
print('links 12:00-20:00:', len(out) - 1, dict(c), '; of them the same number going on:', same, '; to other pages:', sum('slovacko' not in (r['page1'],) or 'slovacko' not in (r['page2'],) for r in pm))
