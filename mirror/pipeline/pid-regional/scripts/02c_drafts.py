"""PID timetable PDFs -> trips in the trips.json schema, for a change the GTFS export does not reach yet
(4 Jan 2027, Brandýs nad Labem; config.drafts). Run after 02_gtfs.py:  python 02c_drafts.py [--check]

Reads data/raw/drafts/<date>/<line>.pdf (CHAPS timetables) by word position with `pdftotext -bbox`: a column is a trip,
its x is the x of the trip number; the day codes under it decide whether it runs on the modelled workday. Stop names are
matched to the GTFS names. Writes data/derived/drafts_<date>.json; patch() puts those lines into each oblast's trips.json,
line_class.json and versions.json (02_gtfs.py keeps every other line). --check only reads and reports.
"""
import html, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); HOME = os.path.dirname(HERE)
CFG = json.load(open(os.path.join(HOME, 'config.json'), encoding='utf-8'))
TIME = re.compile(r'^[A-Z\uf000-\uf8ff]*(\d{1,2}):(\d\d)$')  # 'A14:10': a footnote letter set against the time


def words(pdf):
    out = subprocess.run(['pdftotext', '-bbox', pdf, '-'], capture_output=True, text=True, encoding='utf-8', check=True).stdout
    for page in re.findall(r'<page [^>]*>(.*?)</page>', out, re.S):
        yield [(float(a), float(b), float(c), float(d), html.unescape(w)) for a, b, c, d, w in
               re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', page)]


def rows_of(ws):
    """words grouped into text rows by the middle of their height"""
    rows = []
    for w in sorted(ws, key=lambda w: ((w[1] + w[3]) / 2, w[0])):
        y = (w[1] + w[3]) / 2
        if rows and abs(rows[-1][0] - y) < 2.2:
            rows[-1][1].append(w)
        else:
            rows.append([y, [w]])
    return [(y, sorted(r)) for y, r in rows]


def runs(code):
    """does a trip with these day codes run on the modelled workday (a Tuesday in the school year)?"""
    c = code.replace(' ', '')
    if 'bc' in c:
        return False  # school holidays only
    return 'X' in c or '2' in c


def read(pdf):
    trips = {}
    for pi, ws in enumerate(words(pdf)):
        last = ''
        back = any(w[4] == 'Opačný' for w in ws)
        cols, codes, zx, seen_stop, active = [], {}, None, False, False
        for y, r in rows_of(ws):
            txt = [w[4] for w in r]
            if 'tarifní' in txt:
                zx = r[txt.index('tarifní')][0]
                cols = [((w[0] + w[2]) / 2, int(w[4])) for w in r if w[0] > zx and w[4].isdigit()]
                codes = {n: '' for _, n in cols}
                active, seen_stop = True, False
                continue
            if not active:
                continue
            near = lambda w: min(cols, key=lambda c: abs(c[0] - (w[0] + w[2]) / 2))
            times = [w for w in r if TIME.match(w[4]) and w[0] > zx]
            name = ' '.join(w[4] for w in r if w[2] < zx + 2)
            if not times and not seen_stop:  # the day-code rows under the numbers (pásmo, PID)
                for w in r:
                    if w[0] > zx + 25 and w[4] not in ('pásmo', 'PID', 'tarifní'):
                        codes[near(w)[1]] += ' ' + w[4]
                continue
            if re.match(r'Informace o provozu|Pokračování seznamu', ' '.join(txt)) or 'Stránka' in txt:
                active = False
                continue
            if not times:
                continue
            seen_stop = True
            name = re.sub(r'^x\s+', '', name)
            name = re.sub(r'(\s+[^\w,.\s]|\s+x[\uf000-\uf8ff]*|[\uf000-\uf8ff])+$', '', name).strip()
            name = re.sub(r'\s+x?(příj\.)$', r' \1', name)
            name = re.sub(r'(\s+[^\w,.\s]|\s+x[\uf000-\uf8ff]*|[\uf000-\uf8ff])+(?= příj\.$)', '', name)
            arr = name.endswith(' příj.')
            if name in ('', 'odj.'):  # the departure row of a stop with two rows: the departure counts
                name, dep2 = last, True
            else:
                name, dep2 = name[:-6].strip() if arr else name, False
            last = name
            for w in times:
                c = near(w)
                assert abs(c[0] - (w[0] + w[2]) / 2) < 14, (pdf, pi, name, w, c)
                h, m = TIME.match(w[4]).groups()
                t = trips.setdefault((back, c[1]), {'codes': codes[c[1]].strip(), 'stops': []})
                if dep2 and t['stops'] and t['stops'][-1][0] == name:
                    t['stops'].pop()
                t['stops'].append((name, int(h) * 60 + int(m)))
    out = []
    for (back, n), t in trips.items():
        ts, prev = [], None
        for nm, m in t['stops']:
            while prev is not None and m < prev - 600:
                m += 1440
            assert prev is None or m >= prev, (pdf, n, t)
            prev = m; ts.append((nm, m))
        out.append({'sp': n, 'back': back, 'codes': t['codes'], 'stops': ts})
    return out


_AB = [(r'\bn\.\s?jiz\.', 'nad jizerou'), (r'\bn\.\s?l\.', 'nad labem'), (r'\bst\.\s?bol\.', 'stará boleslav'), (r'\baut\.\s?st\.', 'autobusové stanoviště'),
       (r'\bžel\.\s?st\.', 'železniční stanice'), (r'\bžel\.\s?zast\.', 'železniční zastávka'), (r'\bnádr\.', 'nádraží'), (r'\bnám\.', 'náměstí'),
       (r'\brozc\.', 'rozcestí'), (r'\bkřiž\.', 'křižovatka')]


def key(n):
    n = n.lower()
    for a, b in _AB:
        n = re.sub(a, b, n)
    return re.sub(r'[^\w]', '', n)


def known():
    K = {}
    for o in CFG['oblasti']:
        T = json.load(open(os.path.join(HOME, 'oblasti', o['id'], 'data', 'derived', 'trips.json'), encoding='utf-8'))
        for L in T.values():
            for t in L:
                for s in t['stops']:
                    K.setdefault(key(s), s)
    for s in json.load(open(os.path.join(HOME, 'data', 'derived', 'stop_okres.json'), encoding='utf-8')):
        K.setdefault(key(s), s)
    return K


def build():
    D = CFG['drafts']; K = known(); al = D.get('stop_names', {}); out, bad = {}, {}
    for L in [l for v in D['lines'].values() for l in v] + D.get('other', []):
        res = []
        for t in read(os.path.join(HOME, D['dir'], L + '.pdf')):
            if not runs(t['codes']):
                continue
            st, tm = [], []
            for nm, m in t['stops']:
                g = al.get(nm) or K.get(key(nm))
                if not g:
                    bad.setdefault(nm, set()).add(L); g = nm
                st.append(g); tm.append(m)
            if tm[0] < 180:  # after midnight: the end of the operating day
                tm = [x + 1440 for x in tm]
            if len(st) < 2:
                continue
            res.append(dict(sp=t['sp'], lf=True, dep=tm[0], arr=tm[-1], fr=st[0], to=st[-1], stops=st, times=tm, lic=D['licences'][L],
                            tid=f"{L}_{t['sp']}_d{D['date'].replace('-', '')[2:]}"))
        res.sort(key=lambda t: (t['dep'], t['sp'])); out[L] = res
    return out, bad


def patch(out):
    D = CFG['drafts']
    for oid, ls in D['lines'].items():
        der = os.path.join(HOME, 'oblasti', oid, 'data', 'derived')
        load = lambda n: json.load(open(os.path.join(der, n), encoding='utf-8'))
        T, C, V = load('trips.json'), load('line_class.json'), load('versions.json')
        hm = lambda t: f'{t // 60 % 24}:{t % 60:02d}'
        for L in ls:
            T[L] = out[L]; deps = [t['dep'] for t in out[L]]; n = sum(780 <= x < 1140 for x in deps)
            C[L].update(trips=len(deps), first=hm(deps[0]), last=hm(deps[-1]), afternoon=n, cls='afternoon' if n else 'day',
                        name=D.get('names', {}).get(L, C[L]['name']), why=D.get('why_here', {}).get(L, C[L]['why']))
            for x in [V['chosen'].get(D['licences'][L])] + [v for v in V['all'] if v['lic'] == D['licences'][L]]:
                if x:
                    x.update(valid_from=D['date'].replace('-', ''), valid_to=D['date'].replace('-', ''), trips=len(deps), name=C[L]['name'])
        for n, o in (('trips.json', T), ('line_class.json', C), ('versions.json', V)):
            json.dump(o, open(os.path.join(der, n), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def patch_names():
    """the lines' new names for the index (data/derived/lines.json, written by 02_gtfs.py)"""
    p = os.path.join(HOME, 'data', 'derived', 'lines.json'); E = json.load(open(p, encoding='utf-8')); n = 0
    for v in E['lines'].values():
        if v['mode'] == 'bus' and v.get('oblast') and v.get('key') in CFG['drafts']['names']:
            v['long'] = CFG['drafts']['names'][v['key']]; n += 1
    json.dump(E, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('names:', n)


if __name__ == '__main__':
    out, bad = build()
    for L, ts in out.items():
        print(L, len(ts), 'trips', sum(780 <= t['dep'] < 1140 for t in ts), 'in the afternoon')
    print('stops not matched:', {k: sorted(v) for k, v in sorted(bad.items())})
    if '--check' not in sys.argv:
        if bad:
            sys.exit('name the unmatched stops in config.drafts.stop_names first')
        json.dump(out, open(os.path.join(HOME, 'data', 'derived', f"drafts_{CFG['drafts']['date']}.json"), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        patch(out); patch_names(); print('patched', list(CFG['drafts']['lines']))
