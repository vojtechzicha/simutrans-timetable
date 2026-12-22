"""through-links.tsv: every run-on without a change of this page whose second trip leaves 12:00-20:00 (registers/ZLK/through.tsv), typed or dropped (BRIEF.md point 8).
python3 -I zlinsko/authoring/write_through_links.py"""
import csv, collections, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(R)
ALL = [r for r in csv.DictReader(open(os.path.join(PIPE, 'registers', 'ZLK', 'through.tsv'), encoding='utf-8'), delimiter='\t') if r['tue_15_dec'] == 'yes']
no = lambda l: l[3:]; pair = lambda r: tuple(sorted((no(r['licence1']), no(r['licence2']))))
day = collections.Counter(map(pair, ALL)); pm = collections.Counter(pair(r) for r in ALL if r['second_leaves_12_20'] == 'yes')
TYPED = {('505', '535'): '535 + 505, every 120', ('190', '520'): '190 + 520, every 80', ('190', '521'): '521 + 190, every 120', ('503', '511'): '503 + 511, every 60',
         ('410', '532'): None, ('532', '532'): '532 + 410, every 120', ('506', '523'): '506 + 523, every 480', ('380', '811'): '380 + 811, every 480', ('193', '525'): '525 + 193, every 120'}
OWN = 'a new every-480 line beside the interval lines of both parts, and an extra bus'
DROP = {('165', '185'): OWN + '; 185 is on Uherskohradišťsko', ('190', '391'): OWN + '; 391 is on Uherskohradišťsko', ('192', '353'): OWN + '; 353 is on Uherskohradišťsko',
        ('192', '385'): OWN + '; 385 is on Uherskohradišťsko', ('192', '333'): OWN + '; 333 is on Uherskohradišťsko', ('190', '350'): OWN + '; 350 is on Uherskohradišťsko',
        ('190', '532'): OWN + ' (the 12:20 to Ludkovice would leave beside 532 + 410)', ('391', '520'): OWN + '; 391 is on Uherskohradišťsko', ('193', '395'): OWN + '; 395 is on Uherskohradišťsko',
        ('350', '990'): OWN + '; 350 is on Uherskohradišťsko', ('502', '504'): OWN + '; 502 is on Vsetínsko · Valašsko',
        ('506', '515'): '515 + 525 would have eight rows (the bus has to come back empty from Valašské Klobouky), beside the hourly 506', ('506', '516'): OWN + ': 516 runs every 90, 506 every 60',
        ('516', '525'): 'a new every-480 line and an extra bus for one trip. The 13:15 to Dolní Lhota has no slot (To check); 515 + 525 runs from Slavičín to Dolní Lhota by Loučka', ('516', '521'): OWN + ': 521 runs every 120, 516 every 90',
        ('506', '525'): '515 + 525 would have eight rows (the bus has to come back empty from Valašské Klobouky), beside the hourly 506; the second link of the pair leaves at 20:05', ('505', '525'): OWN + ': 505 runs every 90, 525 every 120',
        ('391', '532'): OWN + '; 391 is on Uherskohradišťsko', ('193', '535'): 'its 535 starts at Luhačovice, on the short line with real minutes: a new every-480 line and an extra bus. 193 on as 535 the other way is on 525 + 193',
        ('523', '535'): 'both parts are lines of their own with three trips; the pair would leave them with two each and need a line more'}
COST = 'a line of its own every 480, 3 to 4 rows with an empty way back, 1 bus more'
out = []
for r in ALL:
    if r['second_leaves_12_20'] != 'yes' or 'zlinsko' not in (r['page1'], r['page2']): continue
    p = pair(r); t = TYPED.get(p, '')
    if p == ('410', '532'): t = ('410 + 532' if no(r['licence1']) == '410' else '532 + 410') + ', every 120'
    out.append([r['licence1'], r['trip1'], r['licence2'], r['trip2'], r['to1'], r['arr1'], r['dep2'], 'typed' if t else 'dropped', t or DROP[p], '' if t else COST, pm[p], day[p]])
with open(os.path.join(R, 'through-links.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['licence1', 'trip1', 'licence2', 'trip2', 'place', 'arrival', 'departure', 'typed_or_dropped', 'simutrans_line_or_side_effect', 'typing_it_would_take', 'pair_links_12_20', 'pair_links_workday']); w.writerows(out)
c = collections.Counter(x[7] for x in out); print(len(out), 'links', dict(c), 'pairs typed', sorted({(pair(r)) for r in ALL if pair(r) in TYPED and r['second_leaves_12_20'] == 'yes'}), 'dropped pairs', len({(x[0][3:], x[2][3:]) for x in out if x[7] == 'dropped'}))
