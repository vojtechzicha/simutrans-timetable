"""Runs registers/PLK/settle_check.py (read-only, another session's tool) over this sheet and its neighbours, keeps the settlements of this sheet and groups every short link by the real
trip that has no typed partner; every trip of this sheet needs a reason in WHY. Writes audit-settle.txt.  python3 -X utf8 authoring/settle.py"""
import collections, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
OLK = ['olomoucko', 'prostejovsko', 'prerovsko', 'sumpersko-jesenicko', 'zabrezsko']; NEXT = ['blanensko', 'vyskovsko', 'svitavsko', 'kromerizsko']
EDGE = 'Leaves before 12:00 and passes here just after; the slot that stands for it passes before 12:00, or there is one more after 20:00.'
WHY = {
 '931/10': 'Leaves Zlín at 11:30, named on card 931. Two rounds to Zlín take 492 of the 480 minutes, so it needs a second bus. 150 runs from Zlín to Kroměříž every half hour and 931 leaves Kojetín at 13:02; the 931 of the Kroměřížsko page leaves Kroměříž at 12:30 and reaches Kojetín at 12:55 (since 23 Dec 2026).',
 '440/7': 'The 11:40 from Prostějov; the slot at 11:43 stands for it. Seven real buses pass, six are typed.', '438/9': 'The 11:50 from Prostějov, the only 438 by Nová Dědina, passes there at 12:29; 440 serves it.', '442/6': EDGE, '434/10': EDGE, '405/5': 'Hrubčice counts eight real buses with this one and the 16:05 of 932 to Tovačov, once a day on a road of its own; seven are typed, the 12:05 of 405 Bedihošť for this one.', '408/7': EDGE, '934/30': EDGE + ' It is also the only trip that runs through from Uhřice to Němčice.', '410/9': EDGE,
 '440/21': 'The last bus out (18:50); the typed 18:00 and 19:30 stand on either side of it, the second passes here after 20:00.',
 '440/13': 'Three real buses leave between 13:45 and 15:00; the slots at 13:13 and 14:43 stand for two of them.',
 '932/27': 'The 16:05 to Tovačov, once a day, by a road no other bus takes. 404 and 405 run between Prostějov, Hrubčice, Ivaň and Tovačov, 931 and 932 between Prostějov, Čelčice and Klenovice.',
 '932/18': 'The 13:10 from Němčice, once a day, turns off to Obědkovice; 931 serves it.', '932/38': 'The 14:05 from Vřesovice, once a day; 934 joins Vřesovice and Prostějov.',
 '932/26': 'Comes from Pivín, turns at Skalka, lázně and ends at Čelčice.', '932/28': 'Runs into Skalka, lázně and out again on its way from Němčice to Prostějov.', '932/29': 'The 16:20 from Prostějov. 932 Skalka runs every two hours, four times for the three real buses on this road; the short trips from Skalka itself make nine.',
 '439/19': 'The 13:13 from Konice, once a day by Laškov, Střížov and Lutín to Olomouc. Every place on it has 439, 439 Lutín or 442 to Olomouc.',
 '439/18': 'The 14:05 from Olomouc, once a day by Střížov, Laškov and Přemyslovice to Konice. 439 and 439 Lutín serve both halves.',
 '439/27': 'The 16:02 from Čechy pod Kosířem, once a day by Drahanovice to Olomouc; the other buses to Olomouc run by Lutín (439 Lutín).',
 '442/8': 'The 15:00 from Olomouc, the one bus of 442 by Hačky; Hačky has 441 to Prostějov and 301 to Konice.', '442/10': EDGE,
 '434/9': 'The 12:15, once a day by Plumlov, Ohrozimská and Ptení to Lipová; the other four run by Holubice straight. Lipová and Ptení keep their buses to Prostějov.',
 '405/18': 'Once a day back by Biskupice, named on card 405; Biskupice has 412 to Prostějov.', '405/11': 'The 14:55 by Bedihošť, ZŠ; the 15:05 of 405 Bedihošť stands for it.',
 '405/17': 'Counted with the 16:10 of 403, which is on Přerovsko.',
 '406/12': 'The 16:30 round by Ondratice; the typed 16:30 takes it.', '406/9': 'The 12:55 from Otaslavice; all four 406 go by Kobeřice and four are typed. The fifth real bus from Brodek is the 17:57 of 957 from Vyškov, once a day.',
 '408/20': 'Stands for the 13:10 school round and the 14:07 from Brodek, which are left off (card 408).', '408/24': 'The 14:07 from Brodek, left off (card 408).', '408/36': 'The 13:10 school round, left off (card 408).',
 '933/27': 'The 14:35, once a day by Nezamyslice and Mořice to Dřínov; 934 Němčice and 981 join Nezamyslice and Mořice.', '933/20': 'The 15:12 from Pavlovice, once a day by Nezamyslice to Prostějov; 934 Němčice joins Němčice and Nezamyslice.',
 '934/45': 'The 17:35 from Němčice, once a day on to Tištín and Osíčany (named on the card).',
 '961/46': 'The 17:10 from Boskovice; the 17:00 of 961 Benešov stands for it.',
 '961/23': 'The 13:45 passes Hamry on its way to Vícov and again on its way back; the typed round turns there.', '961/24': 'The same bus on its way back (14:20 from Vícov).',
 '957/20': 'The 17:57 from Vyškov, one of two buses of 957 by Dobrochov and Kobeřice instead of Želeč; 409 serves Kobeřice three times.', '957/21': 'The 19:20 from Prostějov, the other one.',
 '400/38': 'The 14:15 from Lutín, one of two short trips by Držovice, Arkáda; 412 joins Lutín and Prostějov, 402 Držovice and Prostějov.', '400/40': 'The 15:15 from Lutín, the other one.',
 '400/29': 'The 15:05 from Olšany, the one bus by Žerůvky, kaplička; 411 joins Žerůvky and Olomouc.', '400/74': 'The 15:07 from Olšany, a short trip by Držovice; 402 serves Držovice.',
 '412/43': 'The 13:40 by Vrahovice; the typed 13:40 takes the road of the 12:30. MHD 5 runs to Vrahovice every half hour.', '412/22': 'The 12:21 from Olšany, the one bus of 412 by Kralice, hřbitov; 403 serves that stop.', '412/29': 'The 14:35, a short trip to Olšany; MHD 5 runs to Vrahovice every half hour.',
 '438/15': 'The 14:40 runs on from Konice to Březsko, once a day; 447 Březsko carries that stretch (15:23) and 438 the rest.',
 '447/12': 'The 12:15 from Ospělov, the only trip of 447 by Budětsko; 439 and 440 serve Budětsko.', '447/25': 'The 14:03 from Na srdéčku; its slot starts at Konice and passes Hvozd first.',
 '785005/21': 'Leaves Čechůvky at 11:43, before the window. Seventeen buses really, sixteen typed: every 30.',
 '785005/37': 'Seventeen buses really, sixteen typed: every 30. Its next slot is ten minutes away.', '785005/58': 'As above; one of the short trips named on card 5 of the town.', '785005/76': 'The 16:26 from the bus station, one of the short trips named on the card.',
 '444/9': 'Leaves Konice at 11:35; the 16:35 is typed.', '440/15': 'Six real buses leave Prostějov between 12:00 and 20:00 and one at 11:40; six slots pass, the last reaches Konice at 20:04.', '433/10': 'The 19:55 from Baldovec, once a day to Protivanov (named on cards 431 and 433).', '301/6': 'The 14:24 from Litovel, a minute before a 304 on the same road (Olomoucko).'}
sys.path.insert(0, os.path.join(PIPE, 'registers', 'PLK')); import parts as _pt   # village parts and town parts by the timetable's own columns
def groups():
    r = subprocess.run([sys.executable, '-X', 'utf8', 'registers/PLK/settle_check.py', '--min', '1', *OLK, *NEXT], cwd=PIPE, capture_output=True, text=True, check=True).stdout
    T = json.load(open(os.path.join(ROOT, 'data', 'derived', 'trips.json'), encoding='utf-8')); mine = set(); own = {}; PARTS = _pt.parts(PIPE, ['prostejovsko'])
    for L, tr in T.items():
        for t in tr:
            own[f"{L[3:] if L[:3] == '785' and L[3] == '9' else L}/{t['sp']}"] = t
            for raw in t['stops'] if L != '780853' else []:
                mine.add(_pt.settlement(PARTS, raw))
    who = {}
    for s in OLK + NEXT:
        if s == 'prostejovsko': continue
        for L, tr in json.load(open(os.path.join(PIPE, s, 'data', 'derived', 'trips.json'), encoding='utf-8')).items(): who.setdefault(L, {})[s] = {z.split(',')[0] for t in tr for z in t['stops']}
    drop = {'Olomouc', 'Zlín', 'Kroměříž', 'Holešov', 'Hulín', 'Fryšták', 'Vyškov', 'Boskovice', 'Přerov', 'Litovel'}   # hubs of other sheets
    f = lambda s: [(int(a) * 60 + int(b), c) for a, b, c in re.findall(r'(\d+):(\d\d) (.+?)(?= \d+:\d\d |$)', s)]
    G = collections.defaultdict(list); n = 0
    for l in r.split('\n'):
        m = re.match(r'(.+?) (to|from) (.+?): (\d+) -> (\d+) \| real (.*?) \| typed ?(.*)$', l)
        if not m or m[1] not in mine or m[1].split(' - ')[0] in drop: continue
        n += 1; R, K = sorted(f(m[6])), sorted(f(m[7])); miss = []
        for x in [x for x in R if x[1] in own and own[x[1]]['dep'] < 720][:len(R) - len(K)]: R.remove(x); miss.append(x)     # a trip from before 12:00 first
        a, b = len(R), len(K); dp = [[1e9] * (b + 1) for _ in range(a + 1)]; bk = {}
        for i in range(a + 1): dp[i][0] = 0
        for i in range(1, a + 1):
            for j in range(1, b + 1):
                o1, o2 = dp[i - 1][j], dp[i - 1][j - 1] + abs(R[i - 1][0] - K[j - 1][0]); dp[i][j] = min(o1, o2); bk[i, j] = o1 <= o2
        i, j = a, b
        while i > 0:
            if j == 0 or bk[i, j]: miss.append(R[i - 1]); i -= 1
            else: i -= 1; j -= 1
        for _, t in miss: G[t].append((m[1], m[2], m[3]))
    calls = re.findall(r'  (.+): (\d+) -> (\d+)$', r, re.M)
    return n, sorted(G.items(), key=lambda x: -len(x[1])), own, who, [c for c in calls if c[0] in mine and c[0].split(' - ')[0] not in drop]
if __name__ == '__main__':
    n, G, own, who, calls = groups(); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
    ours = [(t, v) for t, v in G if t in own and not (t.split('/')[0] in who and t not in WHY)]; theirs = [(t, v) for t, v in G if (t, v) not in ours]
    miss = [t for t, _ in ours if t not in WHY]
    if miss: sys.exit(f'no reason for {miss}')
    pl = lambda v: ', '.join(sorted({z for z, _, _ in v}))
    o = [f'# Count per part-village and direction, 12:00-20:00, all operators and all neighbour pages together: {n} short links of this sheet, {sum(len(v) for _, v in G)} missing calls', '',
         f'## Trips of this sheet: {len(ours)} behind {sum(len(v) for _, v in ours)} missing calls']
    for t, v in ours: d = own[t]; o.append(f"- {t} {hm(d['dep'])} {d['stops'][0]} -> {d['stops'][-1]}: {len(v)} ({pl(v)}). {WHY[t]}")
    by = collections.defaultdict(list)
    for t, v in theirs: L = t.split('/')[0]; W = who.get(L, {}); by[max(W, key=lambda s: sum(z.split(' - ')[0] in W[s] for z, _, _ in v), default='?'), L] += v
    o += ['', f'## Trips of other pages: {sum(len(v) for _, v in theirs)} missing calls'] + [f'- {L} ({s}): {len(v)} ({pl(v)})' for (s, L), v in sorted(by.items())]
    o += ['', '## Settlements with fewer typed than real calls', '- ' + '; '.join(f'{z} {a} -> {b}' for z, a, b in calls)]
    open(os.path.join(ROOT, 'audit-settle.txt'), 'w', encoding='utf-8').write('\n'.join(o) + '\n'); print('\n'.join(o))
