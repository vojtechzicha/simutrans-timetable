"""Checks the adapter cards of the Frýdek-Místek, Třinec and Frýdecko · Těšínsko pages (check.py does not read adapter cards):
each card is its source card word for word plus the stop lists; every Simutrans line of the card has a stop list; fewer than 256 entries;
the typed values on the card are the 15 Dec state's (schedule.json typed offsets).   python3 kraj/tfj_check.py"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build as b, check as _c  # noqa
NEW = json.load(open(os.path.join(os.path.dirname(HERE), 'odis-regional-tfj/states/2026-12-15/data/derived/schedule.json'), encoding='utf-8'))
bad = 0
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
for name in ('frydek-mistek', 'trinec', 'frydecko-tesinsko'):
    sp = json.load(open(os.path.join(HERE, 'sheets', name + '.json'), encoding='utf-8'))
    page = open(os.path.join(b.ROOT, sp['output']), encoding='utf-8').read(); C = _c.cards(page); n = rows = 0
    for g in sp['groups']:
        for c in g['cards']:
            if not c[0].startswith('%'): continue
            cid = c[1]; opt = c[2] if len(c) > 2 else {}; slug = opt.get('from', 'odis-tesinsko-trinecko-frydecko')
            new = C[cid]; old = b.src(slug).article(cid); n += 1
            stops = re.findall(r'<div class="stops">[\s\S]*?</div>', new)
            if not stops: fail(name, cid, 'no stop list')
            bare = re.sub(r'(<p class="need"><b>[^<]*</b></p>)?<div class="stops">[\s\S]*?</div>', '', new)
            if b.thash(bare) != b.thash(old): fail(name, cid, 'card text differs from its source')
            nsim = len(re.findall(r'<h4>Simutrans line', old)) or 1
            if len(stops) != nsim: fail(name, cid, f'{nsim} Simutrans lines, {len(stops)} stop lists')
            for s_ in stops:
                k = int(re.search(r'in order \((\d+)\)', s_).group(1))
                if k >= 256: fail(name, cid, 'stop list of 256 or more entries', k)
            if slug == 'odis-tesinsko-trinecko-frydecko':
                L = cid[2:]
                day = lambda P, v: frozenset((x + i * P) % 1440 for x in v for i in range(1440 // P))
                exp = [day(s['every'], x['set']) for s in NEW[L]['sim'] for x in s['legs'] if not x['untimed']]
                got = []
                for tr in re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', new):
                    td = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
                    if len(td) >= 4 and re.fullmatch(r'\d+', b.text_of(td[1])) and b.text_of(td[1]) != '0':
                        P = int(b.text_of(td[1])); o = int(re.findall(r'<span class="sv">(\d+)</span>', td[2])[0])
                        al = [int(x) for x in re.findall(r'<span class="sv">(\d+)</span>', td[3])]
                        got.append(day(P, [o] + al))
                if got != exp: fail(name, cid, 'typed values differ from the 15 Dec state', len(exp), len(got))
                rows += len(exp)
    print(name, n, 'adapter cards;', rows, 'typed rows checked against the 15 Dec state')
print('FAILED' if bad else 'all good', bad)
