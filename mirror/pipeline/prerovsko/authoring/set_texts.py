"""The other texts of the page: config.json -> unmodelled, coverage_exceptions, owner_checks, network_state. Run after 05_schedule and scripts/compare.py: the entries under
To check take the real trips more than 10 minutes from a slot, and the slots of an interval line with no real bus within 20 minutes, from data/derived/compare.json."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')); D = json.load(open(os.path.join(ROOT, 'data', 'derived', 'compare.json'), encoding='utf-8'))
S = json.load(open(os.path.join(ROOT, 'data', 'derived', 'schedule.json'), encoding='utf-8')); hm = lambda m: f'{m // 60}:{m % 60:02d}'

c['unmodelled'] = {
 '925111': 'Evening line, three trips between 19:00 and 20:00 (Kozlovice – bus station – Předmostí – Dluhonice). Its stops are on 101, 104, 105, 510 and 511, which here run through the evening; the direct ride from Kozlovice and Kopaniny to Dluhonice needs a change.',
 '926005': 'Three trips from Lhotka to the bus station, probably the bus that comes to Lhotka as line 2. They are on MHD Hranice 2.',
 '926006': 'ARRIVA\'s town line, one trip to the old people\'s home (13:40) and back (14:05) in the afternoon. MHD Hranice 4 runs there every hour.',
 '926007': 'Transdev\'s line 7: bus station – home – Schäfer 14:20, Schäfer – bus station 14:45, Schäfer – home – Albert 16:08, bus station – home 18:45 and two hops of 2 minutes to Schäfer. MHD Hranice 3, 4 and 8 serve every stop, '
           'and 8 runs more often for it; between the bus station and Nová ulice there are 16 or 17 buses an afternoon each way instead of 19.',
 '926013': 'One trip each way of line 3 under another number: 13:28 from Slavíč and 19:14 from Struhlovsko. They are on MHD Hranice 3.',
 '927007': 'ARRIVA\'s line 7: bus station – Schäfer 13:44, a round by CVH 14:02, Schäfer – CVH – bus station 14:07. MHD Hranice 3 and 4 serve every stop.'}
c['coverage_exceptions'] = {
 'Biskupice, hřbitov': 'On this page only the real 403 of 16:10 from Prostějov to Tovačov stops there. 404 Biskupice (Prostějovsko) stops there on its way to Tovačov and Přerov, 14:15 from Prostějov.',
 'Klopotovice': 'On this page only the real 403 of 16:10 from Prostějov to Tovačov stops there. 404, 404 Biskupice and 405 (Prostějovsko) stop there.',
 'Ivaň, rozcestí': 'On this page only the real 403 of 16:10 from Prostějov to Tovačov stops there. 404 (Prostějovsko) stops there, 12:45 from Prostějov, and 404 Biskupice on its way back.',
 'Tovačov, Prostějovská': 'On this page only the real 403 of 16:10 from Prostějov to Tovačov stops there. 404, 404 Biskupice and 405 (Prostějovsko) stop there.',
 'Olomouc, autobusové nádraží': 'The real 512 of 13:58 ends there and the 15:35 starts there, 6 minutes from the main station, where 512 ends here.',
 'Lipník nad Bečvou, Trnávka': 'Three real trips of 520 between Lipník and Dolní Újezd stop there. 345 (Olomoucko) stops there all afternoon.',
 'Lipník nad Bečvou, Loučka, hřbitov': 'One real trip of 520 stops there, at 19:14 (18:45 from Lipník). Loučka, škola is on 519, 520 and 521.',
 'Potštát, škola': 'The real 12:35 from Hranice and one school trip to Boškov (15:50, 4 minutes) call there, 3 minutes from the bus station.',
 'Milotice nad Bečvou, u kaple': 'A stop on one school trip of 535 (15:45 from Špičky). Milotice, E-TECHNIK is on 535 and 536.'}
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable, except 940.'],
 ['in', '940, detour in Kojetín until 30 June 2027', 'The detour timetable is typed: the stops Ingstav, Vyškovská and Popůvky, most are left out.'],
 ['out', 'Detour through the centre of Hranice, December 2026', 'A short detour (třída 1. máje, Slávie and pošta closed). The regular roads of 531 and the town lines are typed.'],
 ['out', 'MHD Hranice, timetable to 31 December 2026', 'the town lines have a timetable only until the end of the year, and no newer one is out yet.'],
 ['out', 'MHD Přerov 14 (925114) and MHD Hranice 12 (926012)', 'They run only at weekends and on holidays.']]

# To check. The other way, with its buses: {n} = the buses the real trips alone need (compare.json), {b} = the buses of the line here
REAL = 'the real minutes, every 480{u}: {n} instead of {b}'
SAME = 'the real minutes, every 480{u}: the same {b}'
UNEVEN = ', some buses back empty'
OWN = {
 '403': 'every 120, the same buses and closer to the real minutes; Biskupice from Prostějov and Luková to Přerov then have four buses for the real five',
 '510': 'every 80, the same bus; Penčice then has six buses each way instead of the real seven (one of them 513)',
 '925112': 'only the real evening trips, every 480 with two times each way, 2 buses instead of 1',
 '515': 'Velký Újezd on the real minutes, every 480 with three times each way, the same 2 buses; Grymov then has five buses each way instead of the real seven and six',
 '942': 'back from Karlovice at 13:05, 15:05, 17:05 and 19:05, the last two real minutes, with the same bus; it then runs ten minutes before the bus from Holešov all afternoon',
 '531': 'every 120, the same bus and four each way as in reality, but 23 minutes from the real ones on average instead of 8',
 '532': 'every 120, the same bus and four each way as in reality, but 22 minutes from the real ones on average instead of 11',
 '539': 'one line every 60 on the direct road, the same 2 buses; Býškovice then has four buses each way on this page instead of five',
 '534': 'every 90, the same bus; Střítež then has five buses from Hranice instead of the real seven (two of them 928)',
 '940': 'the real minutes on the two short lines, every 480: Vlkoš six times each way with the same bus, Stříbrnice four times with one bus more',
 '925101': 'the real minutes, every 480, on three lines: 5 buses instead of 2',
 '925102': 'line 102 every 30 and the line to strojírny every 120, 3 buses instead of 2; strojírny then has the real four buses each way',
 '925106': 'every 30 at :00 and :12, the real minutes until 15:51 and the same bus, but 16 each way for the real six',
 '926004': 'the real minutes, every 480, on a line each from Studentská, Schäfer and the bus station besides the CTP one, 4 buses instead of 2',
 '926008': 'only the real 13:05 and 15:10 and their ways back, every 480, the same bus; the trips of line 7 past Hřbitovní then have none'}
SKIP = {'925104', '925105', '926001', '920930', '512', '520'}     # only slots after the last real bus, or named on the card
EXTRA = {
 '523': 'The school trip Pavlovice 12:30 to Oprostovice and back at 12:45 has no slot of its own; 503 runs there every hour.',
 '929': 'The bus to Polom leaves Odry at 12:22 and 18:50, where the real one starts in Bělotín at 12:45 and 19:10, and the 15:18 and 19:33 from Polom to Odry have no real bus.'}
def place(s):
    p = s.split(', '); n = {'Přerov, autobusové nádraží': 'Přerov', 'Hranice, autobusová stanice': 'Hranice', 'Lipník nad Bečvou, autobusová stanice': 'Lipník', 'Lipník nad Bečvou, železniční stanice': 'Lipník', 'Prostějov, autobusová stanice': 'Prostějov',
        'Kojetín, železniční stanice': 'Kojetín', 'Tršice, Lipňany, náves': 'Lipňany', 'Hranice, Středolesí, kostel': 'Středolesí', 'Kozlov, Slavkov, konečná': 'Slavkov', 'Kostelec u Holešova, Karlovice, restaurace': 'Karlovice',
        'Kostelec u Holešova, náměstí': 'Kostelec', 'Bystřice pod Hostýnem, autobusová stanice': 'Bystřice', 'Hustopeče nad Bečvou, Vysoká, točna': 'Vysoká', 'Hustopeče nad Bečvou, Poruba, točna': 'Poruba', 'Hustopeče nad Bečvou, náměstí': 'Hustopeče',
        'Bělotín, Nejdek, svatý Jan Nepomucký': 'Nejdek', 'Bělotín, střed': 'Bělotín', 'Černotín, Hluzov, točna': 'Hluzov', 'Dolní Újezd, Staměřice, restaurace': 'Staměřice', 'Dolní Újezd, kostel': 'Dolní Újezd', 'Potštát, Boškov, točna': 'Boškov',
        'Potštát, škola': 'Potštát, škola', 'Přerov, Penčice, Penčičky náves': 'Penčičky', 'Přerov, Žeravice, náves': 'Žeravice', 'Teplice nad Bečvou, Zbrašov': 'Zbrašov', 'Hranice, Lhotka, náves': 'Lhotka', 'Milotice nad Bečvou, E-TECHNIK': 'Milotice'}
    if s in n: return n[s]
    if p[0] == 'Lipník nad Bečvou': return 'Lipník, ' + p[1]
    return ', '.join(p[1:]) if p[0] in ('Přerov', 'Hranice') and len(p) > 1 else p[0]
def group(xs):
    o = {}
    for a, m in xs: o.setdefault(a, []).append(m)
    j = lambda v: ', '.join(v[:-1]) + ' and ' + v[-1] if len(v) > 1 else v[0]
    return '; '.join(f'{a} {j([hm(m) for m in sorted(set(v))])}' for a, v in o.items())
bus = lambda n: f'{n} bus' + ('es' if n != 1 else '')
E_ = {k: v['every'] for x in S.values() if isinstance(x, dict) and 'sim' in x for v in x['sim'] for k in [v['name']]}
out = []
for L, x in S.items():
    if L[0] == '_' or not x['sim'] or L in SKIP: continue
    B = sum(s['need'] for s in x['sim']); n = D['exact'][L]; r = [t for t in D['real'][L] if (L, t['sp']) != ('926003', 13)]   # 926003/13 is on MHD Hranice 4 + 3 CTP
    far = [(place(t['fr']), t['dep']) for t in r if t['off'] is not None and abs(t['off']) > 10]; none = [(place(t['fr']), t['dep']) for t in r if t['off'] is None]
    emp = [(place(f), m) for nm, f, e in D['empty'][L] if E_[nm] != 480 for m in e]
    iv = sorted({(s['every']) for s in x['sim'] if s['every'] != 480})
    if not (far or none or emp or EXTRA.get(L)): continue
    if not iv and not EXTRA.get(L): continue
    t = ''
    if iv: t = 'Typed every ' + ' and every '.join(map(str, iv)) + '. '
    if far: t += 'Real trips more than 10 minutes from a slot: ' + group(far) + '. '
    if none: t += 'Real trips with no slot: ' + group(none) + '. ' if L not in EXTRA else ''
    if emp: t += 'Slots with no real bus within 20 minutes: ' + group(emp) + '. '
    t += EXTRA.get(L, '')
    alt = OWN.get(L) or (SAME if n == B else REAL).format(n=bus(n), b=(B if n != B else bus(B) if B > 1 else 'bus'), u=UNEVEN if D['uneven'][L] else '')
    if L in ('523', '929', '519'): alt = {'523': 'a line of its own for that round, one bus more', '929': 'the real trips from and to Bělotín, with empty runs, the same 2 buses', '519': 'every 90, the same bus: with 520 as many buses to Dolní Újezd as in reality, but 16 minutes from the real ones on average instead of 4'}[L]
    out.append([L, t.strip(), alt + '.'])
out += [['926007', 'Line 7 has no card of its own. Between the bus station and Nová ulice there are 16 buses to the bus station and 17 from it, 12:00–20:00, for the real 19 each way: the four trips there of the two lines 7 all run between 14:02 and 15:02.', 'a line of its own for these trips, one bus more.'],
        ['926004', 'From sídliště kapitána Jaroše towards Struhlovsko there are eight buses, all of line 1, for the real ten (14:25 from Schäfer and 15:30 from Studentská are the other two).', 'the hourly bus of line 4 by Struhlovsko towards the home, one bus more.']]
c['owner_checks'] = out
sys.path.insert(0, os.path.join(PIPE, 'audit')); from history import clean_config; clean_config(c)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('to check:', len(out), '; left out:', len(c['unmodelled']), '; stops with a reason:', len(c['coverage_exceptions']))
