"""through-links.tsv: every run-on of this sheet's licences that the export marks (Caskody type p; Navaznosti "bez přestupu" / "přímý vůz": none here), with the trip it runs on to,
found by place and minute, and whether it is typed. Reads the raw export: run with  python3 -I -X utf8 authoring/through_links.py"""
import csv, io, json, os, re, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
V = json.load(open(os.path.join(ROOT, 'data', 'derived', 'versions.json'), encoding='utf-8'))['chosen']; T = json.load(open(os.path.join(ROOT, 'data', 'derived', 'trips.json'), encoding='utf-8'))
z = zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', '2026-12-11', 'JDF_bus.zip')); hm = lambda m: '%d:%02d' % (m // 60, m % 60)
def rd(y, n):
    for x in y.namelist():
        if x.lower() == n: return [r for r in csv.reader(io.StringIO(y.read(x).decode('cp1250', 'replace').replace(';\r\n', '\r\n').replace(';\n', '\n'))) if r]
    return []
by = {(t['lic'], t['sp']): t for tr in T.values() for t in tr}; to = {'3': '625003', '2': '625002', '6': '625006'}
o = ['line\ttrip\tfrom\tdep\tto\tarr\truns on as\ttrip\tdep\tto\tarr\tsecond leaves 12-20\ttyped or dropped']; bad = 0
for l, v in sorted(V.items()):
    y = zipfile.ZipFile(io.BytesIO(z.read(v['inner'])))
    assert not [q for q in rd(y, 'navaznosti.txt') if re.search(r'bez přestupu|přímý vůz', ' '.join(q))], l
    for q in rd(y, 'caskody.txt'):
        if not (len(q) > 4 and q[3] == 'p') and 'pokračuje' not in ' '.join(q): continue
        t = by.get((l, int(q[1]))); n = to[re.search(r'linka č\.\s*(\d)', ' '.join(q)).group(1)]
        if not t: o.append(f'{l}\t{q[1]}\tnot on 15 Dec'); bad += 1; continue
        c = sorted((u['dep'], u['sp'], u) for u in T[n] if u['stops'][0] == t['stops'][-1] and 0 <= u['dep'] - t['times'][-1] <= 5)
        if not c: o.append(f"{l}\t{q[1]}\t{t['stops'][0]}\t{hm(t['dep'])}\t{t['stops'][-1]}\t{hm(t['times'][-1])}\t{n}\tno trip within 5 minutes"); bad += 1; continue
        u = c[0][2]; aft = 720 <= u['dep'] < 1200
        o.append('\t'.join([l, q[1], t['stops'][0], hm(t['dep']), t['stops'][-1], hm(t['times'][-1]), n, str(u['sp']), hm(u['dep']), u['stops'][-1], hm(u['times'][-1]), 'yes' if aft else '',
                            'typed: MHD Chrudim 3 + 5 + 4 (4 :17, on as 3 at Na Větrníku :32)' if (l, n) == ('625004', '625003') else 'dropped: a single morning trip, named on the card of 5']))
open(os.path.join(ROOT, 'through-links.tsv'), 'w', encoding='utf-8').write('\n'.join(o) + '\n'); print('\n'.join(o)); print(len(o) - 1, 'run-ons,', bad, 'without a second trip')
