"""Second reading of the coach cards read from the export of 22 Dec 2026 (karvinsko_coaches.py NEW, hkk_coaches.py):  python3 -I kraj/coach_check.py [--wanted]
Reads the export with the shared tram/bus reader (ostrava/scripts/lib.py), not with the reader that made the cards, and proves for every card: on its day every real coach of the licence between
11 and 17 Jan 2027 has its slot at its real minute (at the stop where it starts or, for the end of the road, where it ends), nothing else is typed, Offset = (real - 61) mod 480, the days named are
the days of all four weeks 11 Jan - 7 Feb, the stop lists hold every Czech stop of those runs in their order, the coaches suffice (a minute-by-minute run of three days, waits of 5 min or more) and one
fewer does not, every object is in the pak the game loads. Then the coaches of both kraje that have a workday in those weeks and no card, by the page the plan gives them.
--wanted: registers/MSK/coaches_wanted.md, the last records still to read (data/coach_records.txt has no line) and the places without a recorded coach."""
import collections, datetime as dt, html, json, os, re, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); WANTED = '--wanted' in sys.argv; sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.join(PIPE, 'ostrava', 'scripts')); sys.path.insert(1, HERE); os.chdir(os.path.join(PIPE, 'ostrava', 'scripts'))
import lib
Z = zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', '2026-12-22', 'JDF_bus.zip')); D0 = dt.date(2027, 1, 11); bad = 0
FILES = {'karvinsko': 'Karvinsko · Orlovsko · Havířovsko', 'bruntalsko': 'Bruntálsko', 'hradecko-jicinsko': 'Hradecko · Jičínsko', 'trutnovsko': 'Trutnovsko'}
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60); mn = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
FILE = lambda f: next(q for q in (os.path.join(HERE, 'data', f + x) for x in ('_coaches_draft.json', '_coaches.json')) if os.path.exists(q))      # the new state of a page whose coaches are not all read yet
PAGE = {f: json.load(open(FILE(f), encoding='utf-8')) for f in FILES}
CARDS = [(f, x) for f, p in PAGE.items() for x in p['cards'].values() if x.get('export')]
PLAN = {l: i for i, s in json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets'].items() for y in s['lines'] for l in y['lic']}
ALL = collections.defaultdict(list)
for n in Z.namelist():
    for r in lib.jdf_tables(Z, n, ('Linky',))['Linky']:
        ds = [q for q in r[2:] if re.fullmatch(r'\d{8}', q) and 2000 < int(q[4:]) < 2100 and 0 < int(q[2:4]) < 13 and 0 < int(q[:2]) < 32]
        if len(ds) > 1: ALL[r[0]].append(dict(inner=n, name=r[1], valid_from=dt.datetime.strptime(ds[0], '%d%m%Y').date().isoformat(), valid_to=dt.datetime.strptime(ds[1], '%d%m%Y').date().isoformat()))
CZ_NOCODE = ('Praha,', 'Brno,', 'Olomouc,', 'Ostrava,', 'Plzeň,', 'Cheb,', 'Mariánské Lázně,', 'Tachov,', 'Stříbro,', 'Rokycany,', 'Karlovy Vary,', 'Jihlava,', 'Hradec Králové,', 'Pardubice,', 'Poděbrady,', 'Písek,', 'České Budějovice,', 'Teplice,',
             'Liberec,', 'Mladá Boleslav,', 'Turnov,', 'Jaroměř,', 'Náchod,', 'Trutnov,', 'Bohumín,', 'Karviná,', 'Havířov,', 'Frýdek-Místek,', 'Český Těšín,', 'Třinec,', 'Opava,', 'Nový Jičín,', 'Příbram,', 'Tábor,', 'Benešov,', 'Kralupy', 'Ostrov,', 'Český Krumlov,', 'Klatovy,', 'Domažlice,', 'Kdyně,')
def runs(lic):
    """[(Czech day, trip number, [(stop, arrival, departure)])] of the licence, first Czech stop on 11 Jan - 7 Feb 2027"""
    out = []; T = None; at = None
    for k in range(-4, 28):
        d = D0 + dt.timedelta(k); v = lib.pick_version(ALL[lic], d)
        if not v: continue
        if v['inner'] != at:
            at = v['inner']; T = lib.jdf_tables(Z, at); par = collections.defaultdict(set); T['Caskody'], raw = [c for c in T['Caskody'] if len(c) > 5 and re.fullmatch(r'\d{8}', c[5])], T['Caskody']
            for c in raw:
                if len(c) > 4 and c[4] in ('5', '6'): par[c[1]].add(c[4])
            pk = {r[0]: r[1] for r in T['Pevnykod']}; plus = {s[1] for s in T['Spoje'] if '+' in [pk.get(c, '') for c in s[2:12]]}
            for s in T['Spoje']: s[2:12] = [c if pk.get(c) != '+' else next((q for q, w in pk.items() if w == '7'), '+7') for c in s[2:12]]
            T['Pevnykod'].append(['+7', '7']); code = {','.join(q for q in r[1:4] if q): r[5] if len(r) > 5 else '' for r in T['Zastavky']}; name = {r[0]: ','.join(q for q in r[1:4] if q) for r in T['Zastavky']}; tm = collections.defaultdict(dict)
            for r in T['Zasspoje']:
                ia, ib = (10, 11) if len(r) >= 15 else (9, 10) if len(r) >= 12 else (8, 9)
                a, z = (int(q[:2]) * 60 + int(q[2:4]) if q[:1].isdigit() else None for q in (r[ia], r[ib])); tm[r[1]][int(r[2])] = (name[r[3]], a, z)
        for t in lib.jdf_trips(T, d):
            sp = str(t['sp'])
            if '5' in par[sp] and d.isocalendar()[1] % 2 == 0 or '6' in par[sp] and d.isocalendar()[1] % 2: continue
            v_ = [tm[sp][i] for i in sorted(tm[sp], reverse=int(sp) % 2 == 0) if tm[sp][i][1:] != (None, None)]; base = 0; last = None; cz = []
            up = lambda w: sum(1 for p, q in zip(w, w[1:]) if (q[1] if q[1] is not None else q[2]) < (p[2] if p[2] is not None else p[1]))
            if up(v_[::-1]) < up(v_): v_ = v_[::-1]
            for s, a, z in v_:
                a = z if a is None else a; z = a if z is None else z
                if last is not None and a < last - 180: base += 1440
                last = a; A = a + base
                if z < a - 180: base += 1440
                last = z
                if not re.search(r'\b(CLO|ZOLL)\b|st\.hr\.', s) and (code[s] == 'CZ' or not code[s] and (s.startswith(CZ_NOCODE) or not lic.startswith('000'))): cz.append((s, A, z + base))
            if len(cz) < 2: continue
            o = cz[0][2] // 1440 * 1440; day = d + dt.timedelta(o // 1440)
            if 0 <= (day - D0).days < 28: out.append((day, int(sp), tuple((s, a - o, z - o) for s, a, z in cz)))
    return out
import karvinsko_coaches as K
def coaches_run(x, n):
    """do n coaches keep every slot for three days, each waiting 5 min or more? They start where the slots of a steady day need them"""
    P = x['every']; ev = sorted((t + k * P, e) for e in (0, 1) for t in ((o + 61) % P for o in x['typed'][e]) for k in range(30 * 1440 // P)); best = False
    for first in range(n + 1):
        at = [[-10 ** 6] * first, [-10 ** 6] * (n - first)]; miss = 0
        for t, e in ev:
            ok = sorted(q for q in at[e] if q + 5 <= t)
            if ok: at[e].remove(ok[0]); at[1 - e].append(t + x['rt'][e])
            elif t > 20 * 1440: miss += 1
        best |= miss == 0
    return best
print(len(CARDS), 'cards read from the export of 22 Dec')
for f, x in CARDS:
    lic = x['lic']; R = runs(lic); drop = 'Karlova Studánka' if lic == '185220' else None; A0 = x['stops'][0][0]
    R = [(d, sp, [(K.nice(s), a, z) for s, a, z in c]) for d, sp, c in R if not (drop and any(s.startswith(drop) for s, _, _ in c))]
    side = {}
    for d, sp, c in R:
        if c[0][0] == x['ends'][0] and c[-1][0] == x['ends'][1]: side[sp % 2] = 0
        if c[0][0] == x['ends'][1] and c[-1][0] == x['ends'][0]: side[sp % 2] = 1
    if sorted(side.values()) != [0, 1]: fail(lic, 'no run over the whole road each way', side); continue
    for e in (0, 1):
        day = dt.date.fromisoformat(x['day'][e]); mine = [(d, c) for d, sp, c in R if side[sp % 2] == e]; on = {tuple(c) for d, c in mine if d == day}
        if not 0 <= (day - D0).days < 7: fail(lic, 'day outside 11-17 Jan', day)
        F = max((c for c in on if c[0][0] == x['ends'][e] and c[-1][0] == x['ends'][1 - e]), key=len, default=None)
        if F is None: fail(lic, e, 'no whole run on', day); continue
        slots = {}
        for c in on:
            i = next(k for k, q in enumerate(F) if q[0] == c[0][0]); m = (c[0][2] - (F[i][2] - F[0][2])) % 1440; slots[m] = c
            j = [k for k, q in enumerate(F) if q[0] == c[-1][0]][-1]; r = c[-1][1] + F[-1][1] - F[j][1] - (c[0][2] - (F[i][2] - F[0][2]))
            if r > x['rt'][e]: fail(lic, 'running time', hm(m), r, x['rt'][e])
            q = iter(x['stops'][e]); lost = [s for s, _, _ in c if s not in q]
            if lost: fail(lic, 'stops not in the list, or in another order', lost)
        if sorted(slots) != sorted(map(mn, x['deps'][e])): fail(lic, e, 'slots', sorted(map(hm, slots)), x['deps'][e])
        if sorted((m - 61) % x['every'] for m in slots) != sorted(x['typed'][e]): fail(lic, e, 'typed', x['typed'][e])
        if len(x['typed'][e]) > 8 or len(set(x['typed'][e])) != len(x['typed'][e]): fail(lic, 'number of slots')
        extra = set(x['stops'][e]) - {s for c in on for s, _, _ in c}
        if extra: fail(lic, e, 'stops no run of the day has', extra)
        for w in range(4):
            wk = sorted({(d - D0).days % 7 for d, c in mine if (d - D0).days // 7 == w})
            if wk != x['week'][e]: fail(lic, e, 'days in week', w + 1, wk, 'card', x['week'][e])
        rows = re.findall(r'<tr><td>([\s\S]*?)</tr>', x['body']); v = [int(q) for q in re.findall(r'<span class="sv">(\d+)</span>', rows[e])]
        if v != x['typed'][e]: fail(lic, e, 'values in the card', v)
    if not coaches_run(x, x['need']): fail(lic, x['need'], 'coaches are not enough')
    if coaches_run(x, x['need'] - 1): fail(lic, x['need'] - 1, 'coaches would do')
    if len(x['vehicles']) != x['need']: fail(lic, 'vehicles')
    for q in x['vehicles']:
        import regional
        if q['pak'] not in regional.BUILT or not regional.installed(q['pak']): fail(lic, 'object', q['pak'])
    t = html.unescape(re.sub(r'<[^>]+>', ' ', x['body']))
    if not any(d in t for d in K.WD) and 'every day' not in t: fail(lic, 'no days on the card')
nums = collections.Counter(q['num'] for p in PAGE.values() for x in p['cards'].values() for q in x['vehicles'])
if max(nums.values()) > 1: fail('a coach twice', [k for k, n in nums.items() if n > 1])
for f, p in PAGE.items():
    same = {x['label'] for x in p['cards'].values()} & set(json.load(open(os.path.join(PIPE, f, 'config.json'), encoding='utf-8'))['lines'])
    if same or len({x['label'] for x in p['cards'].values()}) != len(p['cards']): fail(f, 'a coach named like a bus line of its page, or two alike', same)
print('cards', 'FAILED' if bad else 'all good', bad)
# ---- coaches with a stop next to the border in one of the two kraje, a workday in the four weeks and no card
have = {x['lic'] for p in PAGE.values() for x in p['cards'].values()}; gone = {k for p in PAGE.values() for k, *_ in p['left'] + p['point']}
MSK = ('Ostrava,', 'Bohumín,', 'Karviná,', 'Havířov,', 'Český Těšín,', 'Třinec,', 'Frýdek-Místek,', 'Opava,', 'Nový Jičín,'); HKK = ('Hradec Králové,', 'Náchod,', 'Trutnov,', 'Jaroměř,', 'Jičín,', 'Vrchlabí,'); o = collections.defaultdict(list)
for lic in sorted(l for l in ALL if l.startswith('000') and l not in have):
    if not lib.pick_version(ALL[lic], D0 + dt.timedelta(1)): continue
    R = runs(lic)
    if not R: continue
    c = max((c for _, _, c in R), key=len); e = c[0][0], c[-1][0]; k = 'Moravskoslezský' if any(s.startswith(MSK) for s in e) else 'Královéhradecký' if any(s.startswith(HKK) for s in e) else None
    if k: o[k, PLAN.get(lic, 'no page')].append(f"{lic}{' (left out or on another page here)' if lic in gone else ''}{'' if any(d.weekday() < 5 for d, _, _ in R) else ' (weekends only)'}")
for q, v in sorted(o.items()): print(' ', *q, '|', ', '.join(v))
# what kraj/data/karvinsko_coaches.txt (read on 22 Dec, afternoon) says about the coaches already on the page
READ = {'870107': '6 Nov 2026 (7M9 98000)', '000109': '8 Oct 2026 (1AB J177)', '000414': '4 Jul 2024 (AA 2222 AA, since sold), 10 Jun 2024 (4SH 7379)', '000138': '26 Mar 2024 (4AC 6967)', '000316': '5 Jul 2022 (6AY 0039)',
        '000281': 'only three city buses of Bílina, a slip', '000167': 'only 2018–2020, an older line with this licence', '000287': 'only 2018–2020, an older line with this licence', '000112': 'the file names no record of the line',
        **{k: 'no record found' for k in ('000033', '000075', '000191', '000249', '000419', '000447', '000510')}}
if WANTED:
    W = [(f, x) for f, p in PAGE.items() for x in p['cards'].values() if x['lic'] not in K.LAST or any(q['type'] == K.UNREAD for q in x['vehicles'])]; now = [x for f, x in W if not x.get('export')]; new = [(f, x) for f, x in W if x.get('export') and x['lic'] not in K.LAST]
    assert {x['lic'] for x in now} <= set(READ)
    L = ['# Coaches to read in the vehicle register', '',
         '**First the last record of every licence below.** A coach that nobody has recorded since about December 2025 is left out. Write one line per licence into `kraj/data/coach_records.txt`: `000009|4 Dec 2026`, or `000009|none`.',
         'Records of a line: `/vypravenost/cr/vypis?linka=<licence>`; FlixBus `/vypravenost/flixbus/vypis?linka=<number>`. For a coach that stays, note its coaches too (plate, type, length, paint, operator, times since 1 Sep, last date):',
         'rows of `kraj/data/karvinsko_coaches.txt` (for the coaches of every page) replace the chosen ones. No record of the line: coaches in service in the list of an operator that runs it now.', '',
         'Then, from `pipeline/`: `python3 -I kraj/karvinsko_coaches.py`, `python3 -I kraj/hkk_coaches.py`, `python3 -I kraj/coach_check.py`. The first says whether a page still waits for a record; when none does, the usual build commands of Karvinsko and Bruntálsko take the new cards.', '',
         f'## 1. On the Karvinsko page now ({len(now)})', '', '| Licence | Coach | Places | Operator | What the file of 22 Dec, afternoon, says of its last record |', '|---|---|---|---|---|']
    L += [f"| {x['lic']} | {x['label']} {x['title']} | {x['need']} | {x['sub'].split(' · ')[0]} | {READ[x['lic']]} |" for x in now]
    L += ['', f'## 2. New cards ({len(new)}, {sum(x["need"] for _, x in new)} places, every coach chosen until then)', '', '| Licence | Page | Coach | Places | Runs it now | Other operators of the licence | Chosen until then |', '|---|---|---|---|---|---|---|']
    for f, x in new:
        rest = [q for q in x['operators'] if q not in x['running']]; ch = collections.Counter(f"{q['type']}, {q['paint']}" for q in x['vehicles'] if q['src'] == 'chosen')
        L.append(f"| {x['lic']} | {FILES[f]} | {x['label']} {x['title']} | {x['need']} | {', '.join(x['running'])} | {', '.join(rest) or '–'} | {'; '.join(f'{n} × {t}' for t, n in ch.items())} |")
    L += ['', '## 3. 185220 Praha – Bruntál (220, Bruntálsko, 2 places)', '', 'Runs. Still to read: type, length and paint of 1BC 6237 (`/vuz/58305`, last on 4 Dec 2026) and of 5SC 4505 (`/vuz/26837`), and the last date of 5SC 4505. Their two rows in `kraj/data/karvinsko_coaches.txt` have `?` for the type; the object there is a placeholder.', '',
          '## Read already', '', '000296: last on 15 Jul 2025; 000478: no record. Both are left out.', '']
    open(os.path.join(PIPE, 'registers', 'MSK', 'coaches_wanted.md'), 'w', encoding='utf-8').write('\n'.join(L)); print('registers/MSK/coaches_wanted.md:', len(now), 'present and', len(new), 'new coaches to read, and the two of 220')
sys.exit(1 if bad else 0)
