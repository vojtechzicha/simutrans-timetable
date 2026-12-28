"""through-links.tsv: where one line's vehicle could run on as another. The export marks no run-on for DPmML (no Navaznosti.txt, no "pokračuje na lince" in Caskody.txt) and the city's live map
showed no vehicle, so only the minutes are left: a trip that ends where a trip of another line of the same kind (tram, bus) leaves within a minute, two or more times 12:00-20:00, for at least
two thirds of the arriving line's trips there. Most, nádraží and Litvínov, nádraží have a departure every few minutes: pairs there say nothing and are not listed when the same arrival also fits another line."""
import collections, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived')
T = json.load(open(os.path.join(D, 'trips.json'), encoding='utf-8')); C = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8')); MO, LAB = C['modes'], C['line_labels']
hm = lambda m: f'{m // 60}:{m % 60:02d}'; A, B = collections.defaultdict(list), collections.defaultdict(list)
for L, tr in T.items():
    for t in tr: A[t['to']].append(dict(t, L=L)); B[t['fr']].append(dict(t, L=L))
P = collections.defaultdict(list); N = collections.Counter(); W = collections.Counter(); ANY = collections.defaultdict(set)
for z in A:
    for a in A[z]:
        if 720 <= a['arr'] < 1200: N[z, a['L']] += 1
        for b in B[z]:
            if a['L'] == b['L'] or MO[a['L']] != MO[b['L']] or not 0 <= b['dep'] - a['arr'] <= 1: continue
            W[z, a['L'], b['L']] += 1; ANY[z, a['L'], a['sp']].add(b['L'])
            if 720 <= a['arr'] < 1200: P[z, a['L'], b['L']].append((a, b))
WHY = {('Most,Dopravní podnik', '001', '004'): 'The seven trams of 1 come at the end of the shift in the minute a 4 leaves, but a tram of 4 is there 6 minutes before each. The owner\'s sheet of September gives 1 coupled T3M.3 and 4 the EVO2.',
       ('Most,Velebudická', '001', '002'): 'Two trams of 1 end there in the minute a 2 leaves; the 2 that came a minute earlier leaves then.'}
out = []
for k, v in sorted(P.items()):
    z, x, y = k
    if len(v) < 2 or len(v) * 3 < N[z, x] * 2: continue
    if k not in WHY and z in ('Most,nádraží', 'Litvínov,nádraží'): continue
    assert k in WHY, (k, len(v), N[z, x])
    for a, b in v: out.append([a['lic'], a['sp'], b['lic'], b['sp'], z, hm(a['arr']), hm(b['dep']), 'dropped', f'{LAB[x]} and {LAB[y]} stay apart', 'one line of both, with every trip of 1', len(v), W[k], WHY[k]])
H = 'licence1 trip1 licence2 trip2 place arrival departure typed_or_dropped simutrans_line_or_side_effect typing_it_would_take pair_links_12_20 pair_links_workday what_the_timetable_says'.split()
open(os.path.join(ROOT, 'through-links.tsv'), 'w', encoding='utf-8').write('\n'.join('\t'.join(map(str, r)) for r in [H] + out) + '\n'); print(len(out), 'links, none typed')
