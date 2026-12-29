"""The bus cards of a region that has no sheet yet:  cards(<pipeline folder>) -> {card id: (group, html)}, plus the pak table.
Reads <folder>/data/derived/{schedule,line_class,roster,trips}.json and config.json (05_schedule of odis-regional-hko with --base)."""
import collections, glob, html, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
PAK = os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-custom-czech-pak128/build')
E = lambda s: html.escape(str(s), quote=True)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
BUILT = {os.path.basename(p)[:-4] for p in glob.glob(os.path.join(PAK, 'VZ-*', '*.dat'))}
TYPES = {'Isuzu NOVO Citi Life Class II.': 'NovoCiti_Life', 'ROŠERO - P First FCLLI': 'Rosero_First', 'ROŠERO - P First FCLEI': 'Rosero_First', 'SOR CN 12,3': 'SOR_CN_12_3', 'SOR CN 12': 'SOR_CN_12', 'SOR CN 10,5': 'SOR_CN_10_5', 'SOR ICN 10,5': 'SOR_ICN_10_5', 'Isuzu NOVO Citi Life': 'NovoCiti_Life',
         'Iveco Crossway LE LINE 12M': 'Crossway_LE_Line_12M', 'Iveco Crossway LE LINE 10,8M': 'Crossway_LE_Line_10_8M', 'Iveco Crossway LE LINE 13M': 'Crossway_LE_Line_13M',
         'Irisbus Crossway 12,8M Récréo': 'Crossway_Recreo_12_8M', 'Rošero-P First FCLEI': 'Rosero_First', 'SOR C 10,5': 'SOR_C_10_5', 'Iveco Daily 50C15': 'Iveco_Daily_50C15', 'Irisbus Crossway LE 12M': 'Irisbus_Crossway_LE_12M', 'MAN Lion’s Intercity LE 12': 'Lions_Intercity_LE_12'}
PAINT = {'white': 'bilapk', 'ZDAR white-blue': 'zdarbilomodra', 'BORS yellow-blue': 'bors', 'green': 'buslinezelena', 'Arriva turquoise-cream': 'arrivatyrkysova',
         'Wrocław red-yellow': 'wroclawcervenozluta', 'brown metallic': 'hneda', 'ICOM white-blue': 'icombilomodra', 'PID red-white-blue': 'pidcervenomodrobila'}
SYSTEM = {'PAK': 'IREDO', 'HKK': 'IREDO', 'OLK': 'IDSOK', 'ZLK': 'IDZK', 'VYS': 'VDV', 'LBK': 'IDOL', 'ULK': 'DUK', 'JHC': 'JIKORD', 'PLK': 'IDPK',
          'KVK': 'IDOK', 'JMK': 'IDSJMK', 'MSK': 'ODIS', 'STC': 'PID', 'PHA': 'PID'}   # the integrated system's name in pak object names
CITY_PAK = {'hradec': 'DPHradecKralove', 'zlin': 'DSZO', 'jihlava': 'DPJihlava', 'pardubice': 'DPPardubice', 'olomouc': 'DPOlomouc', 'liberec': 'DPMLJ',
            'usti': 'DPUL', 'ceske-budejovice': 'DPmCB', 'karlovy-vary': 'DPKV', 'chomutov-jirkov': 'DPChJ', 'tabor': 'COMETTabor', 'mlada-boleslav': 'DPMladaBoleslav'}
def ascii_(x):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFKD', x) if not unicodedata.combining(c))
KP = {}; NEAR = {}; LIKE = set()   # data/pak_<KRAJ>.json (22 Dec 2026): {"type|paint": object, or [object still to draw, the nearest one until then], or ["", the nearest one] for a paint the pakset leaves out on purpose}; read first
GAME = os.path.expanduser('~/Library/CloudStorage/OneDrive-Personal/Games/Simutrans/pak128.cs'); _GP = {}; DRAWN = set()
def installed(o):
    """is the object in the pak files the game loads (drawn in the build folder is not yet in the game; pakset session, 22 Dec 2026)"""
    f = os.path.join(GAME, '-'.join(o.split('-')[:2]))
    if not os.path.isdir(GAME): return True
    if f not in _GP: _GP[f] = b''.join(open(f + k, 'rb').read() for k in ('-bus.pak', '-trolleybus.pak') if os.path.exists(f + k))          # trolleybuses have a pak of their own (Jihlava, 28 Dec 2026)
    return o.encode() + b'-' in _GP[f]
def pak(v, kraj='PAK', town=None, city=None):
    """the pak128 object of a bus: VZ-<system or town or city company>-<type>-<paint>"""
    if kraj not in KP:
        f = os.path.join(HERE, 'data', f'pak_{kraj}.json'); KP[kraj] = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    m = KP[kraj].get(f"{v['type']}|{v['paint']}")
    if m:
        if not isinstance(m, str) and not m[0]: LIKE.add((v['type'], v['paint'])); return m[1], m[1] in BUILT
        o = m if isinstance(m, str) else m[0]
        if o not in BUILT and not isinstance(m, str): NEAR[o] = m[1]
        if o in BUILT and not installed(o): DRAWN.add(o); return o, False
        return o, o in BUILT
    t = TYPES.get(v['type']) or re.sub(r'_+', '_', re.sub(r'[^A-Za-z0-9]+', '_', ascii_(v['type']).replace('ROSERO - P ', 'Rosero_'))).strip('_')
    paint = PAINT.get(v['paint'], re.sub(r'[^a-z]+', '', ascii_(v['paint']).lower()))
    if paint == 'bilapk' and kraj != 'PAK': paint = 'bila'
    if v['paint'] == 'PID grey-red': o = f'VZ-PID-{t}-pidsedocervena'
    elif v['operator'] == 'Zlatovánek' and t == 'Iveco_Daily_50C15': o = 'VZ-MHDPolicka-Iveco_Daily_50C15-sedametaliza'
    elif v['paint'] == 'MHD Litomyšl red': o = f'VZ-MHDLitomysl-{t}-litomysl'
    elif t in ('Irisbus_Crossway_LE_12M', 'Lions_Intercity_LE_12') and v['paint'] == 'white' and kraj == 'PAK': o = f'VZ-IREDO-{t}-bila'
    elif v['operator'] == 'RETROBUS': o = f'VZ-CR-{t}-bila'
    elif city: o = f'VZ-{city}-{t}-{paint}'
    elif town:
        cand = 'MHD' + re.sub(r'[^A-Za-z]', '', ascii_(town).title()); have = {x.split('-')[1].lower(): x.split('-')[1] for x in BUILT}
        o = f"VZ-{have.get(cand.lower(), cand)}-{t}-{paint}"
        reg = f"VZ-{SYSTEM.get(kraj, 'CR')}-{t}-{paint}"   # a regional bus on a town line keeps its regional object (Litomyšl 921's Arriva SOR, Ústí's white Rošero; 22 Dec 2026)
        if o not in BUILT and reg in BUILT: o = reg
    else: o = f"VZ-{SYSTEM.get(kraj, 'CR')}-{t}-{paint}"
    return o, o in BUILT
def clock(P, r):
    if 60 % P == 0: return ' '.join(':%02d' % x for x in range(r % 60, 60, P))
    ts = sorted(t % 1440 for t in range(r, r + 1440, P))
    if P >= 240: return ' · '.join(hm(t) for t in ts)
    return ' · '.join(hm(t) for t in ts if 720 <= t < 1200) + ' …'

FULL = [('n.Svit.', 'nad Svitavou'), ('n.Orl.', 'nad Orlicí'), ('n.Loučnou', 'nad Loučnou'), ('Sk.', 'Skutče'), ('Mor.', 'Moravská '), ('aut.st.', 'autobusová stanice'), ('Smetanovo nám.', 'Smetanovo náměstí')]
WHOLE = ('Bělkovice-Lašťany', 'Lipová-lázně', 'Hradec-Nová Ves', 'Sušilova-škola', 'Kudowa-Zdrój')   # one place with a hyphen in its name, not two stops (Olomoucký kraj, 22 Dec 2026)
def full(x):
    for w in WHOLE: x = x.replace(w, w.replace('-', '\u2011'))
    for a, b in FULL: x = x.replace(a, b)
    x = re.sub(r',\s*,', ',', x); x = re.sub(r'\s*-\s*', ' – ', x); x = re.sub(r',(?=\S)', ', ', x); return re.sub(r'\s+', ' ', x).replace('\u2011', '-')

def OPER(o):
    """the operator as the timetable names it, without the legal form"""
    return re.sub(r',?\s*(spol\.\s*)?(s\.?\s*r\.\s*o\.|a\.\s*s\.?|Sp\. z o\.o\.)\s*$', '', o).strip()
def coded(z, K):
    """'Veliš, škola' -> 'Veliš [JC], škola' (K = {place or full stop name: code})"""
    t, c, r = z.partition(', '); k = K.get(z) or K.get(t)
    return f'{t} [{k}]{c}{r}' if k else z
def coded_text(txt, names, K):
    """the same in a sentence: only full stop names with a comma, and not as the end of a longer name ('Červený Kostelec, odbočka …')"""
    for z in sorted((z for z in names if ', ' in z and coded(z, K) != z), key=len, reverse=True):
        def f(m, z=z): w = re.findall(r'(\w+) $', txt_[0][:m.start()]); return m[0] if w and w[0][0].isupper() else coded(z, K)
        txt_ = [txt]; txt = re.sub(re.escape(z), f, txt)
    return txt
class Region:
    clear = False; kraj = ""      # a subclass with its own __init__ (Mladá Boleslav) has no switches
    def __init__(s, folder):
        D = os.path.join(PIPE, folder, 'data', 'derived'); ld = lambda n: json.load(open(os.path.join(D, n), encoding='utf-8'))
        s.S = ld('schedule.json'); s.cov = s.S.pop('_coverage'); s.C = ld('line_class.json'); s.R = ld('roster.json')
        K = json.load(open(os.path.join(HERE, 'data', 'stop_codes.json'), encoding='utf-8')).get(folder)          # okres codes behind a place of a name that exists twice
        if K:
            cd = lambda z: coded(z, K)
            NM = {re.sub(r' \d\.\d$', '', z) for x in s.S.values() for y in x.get('sim', []) for g in y['legs'] for z in g.get('stops') or []}; tx = lambda t: coded_text(t, NM, K) if t else t
            for x in s.S.values():
                if x.get('note'): x['note'] = tx(x['note'])
                for y in x.get('sim', []):
                    if y.get('why'): y['why'] = tx(y['why'])
                    y['waits'] = {cd(k): v for k, v in y.get('waits', {}).items()}
                    for g in y['legs']: g.update({k: cd(g[k]) for k in ('fr', 'to') if g.get(k)}, stops=[cd(z) for z in g.get('stops') or []])
        s.CF = json.load(open(os.path.join(PIPE, folder, 'config.json'), encoding='utf-8')); s.lab = s.CF.get('line_labels', {}); s.pk = collections.Counter(); s.units = []
        ST_ = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets'].get(folder, {})
        s.kraj = ST_.get('kraj', 'PAK'); s.clear = s.kraj in ('HKK', 'VYS', 'PLK', 'KVK', 'JHC', 'LBK')      # clearer words of the last reader (22 Dec 2026): a row no real bus starts, a closing sentence under every stop list, buses that start on the way. The other kraje take them when they are redesigned: every card's text is in the hash of its built mark
        s.city = CITY_PAK.get(folder) if folder in CITY_PAK else None
        s.mode = {k: l.get('mode', 'A') for l in ST_.get('lines', []) for k in l['lic']}
        s.off = {v: k for k, v in s.CF.get('terminus_alias', {}).items()}; s.SC = {l: x for x in json.load(open(os.path.join(PIPE, folder, 'scope.json'), encoding='utf-8'))['lines'] for l in x['lic']}
    def L(s, l): return s.lab.get(l, l)
    def end(s, g): return s.off[g['to']] if g['to'] in s.off and not g['lines'][0].startswith('685') else g['to']
    def rows(s, x):
        P = x['every']; loop = 1 if s.CF['all_termini_are_loops'] else 0; out = ''; multi = len({l for g in x['legs'] for l in g['lines']}) > 1 and x['name'] not in s.CF.get('one_number', [])          # one_number: a row that two numbers serve, the bus itself keeps one
        nd = (lambda z: re.sub(r' \d\.\d$', '', z)) if s.kraj in ('PLK', 'KVK', 'JHC') else (lambda z: z)          # Plzeňský, 28 Dec 2026: a row's ends without the distance, as in its stop list
        for i, g in enumerate(x['legs']):
            ent = f'{E(nd(g["fr"]))} <span class="arr">→ {E(nd(s.end(g)))}</span>' + (f'<br><small>as {E(s.L(s.numbers(x, i)[0]))}</small>' if multi else '')
            if g['untimed']: out += f'<tr><td>{ent}</td><td class="n sv">0</td><td class="n">–</td><td>–</td><td class="fit">no timetable, leaves on arrival{(": " + E(g["note"])) if g.get("note") else ""}; {g["rt"]} min</td></tr>'; continue
            sets = sorted(g['set']); Q = P; ss = {v % P for v in sets}
            for p in range(1, P):
                if P % p == 0 and len(ss) >= 2 and {(v + p) % P for v in ss} == ss: Q = p; sets = sorted({v % p for v in sets}); break
            lp = 0 if g.get('timing_point') else loop   # a timing point mid-trip has no loop minute (blanensko 05c_timing.py, 18 Dec 2026)
            cell = lambda v: f'<span class="sv">{v}</span><small class="real">{clock(Q, (v + 60 + lp) % Q)}</small>'
            st = g['stat']; emp = g['window']['empty']; none = {'PLK': 'no real bus within 3 min of', 'KVK': 'no real bus on this road within 3 min of', 'LBK': 'no real bus on this road within 3 min of'}.get(s.kraj, 'no real bus at')
            if s.CF.get('fit_whole_afternoon'):   # config.json: the note looks at 12:00-20:00, not at the two hours the line is timed for (Olomoucký kraj, 22 Dec 2026)
                emp = [t for t in range(720, 1200) if t % P in g['real'] and not any(abs(t - q['d']) <= 3 for q in g['trips'])]; none = 'no real bus all the way at'
            w = s.CF.get('row_words', {}).get(x['name'], {}).get(str(i))      # config.json row_words {Simutrans line: {row: text}}: a row no real bus runs from end to end, said in words (Vysočina, 28 Dec 2026)
            if w: fit = f'{E(w)}; {g["rt"]} min'
            elif s.clear and not st['n']: fit = f'no real bus starts here; {g["rt"]} min'
            else: fit = f'{st["exact"]} of {st["n"]} real departures on the minute, {st["w3"]} within 3 min; {g["rt"]} min' + (f'<small>{none} {", ".join(hm(t) for t in emp)}</small>' if emp else '')
            out += f'<tr><td>{ent}</td><td class="n sv">{Q}</td><td class="n">{cell(sets[0])}</td><td>{" ".join(cell(v) for v in sets[1:]) or "–"}</td><td class="fit">{fit}</td></tr>'
        return out
    def numbers(s, x, i):
        """(line number a row starts with, {stop: number from there}): config.json number_changes {Simutrans line: {row: [first number, [[stop, number], ...]]}} where the number changes on the way (Vysočina, 28 Dec 2026)"""
        c = s.CF.get('number_changes', {}).get(x['name'], {}).get(str(i)); return (c[0], dict(c[1])) if c else (x['legs'][i]['lines'][0], {})
    def stops(s, x):
        li = ''; L = x['legs']; multi = (len({l for g in L for l in g['lines']}) > 1 or bool(s.CF.get('number_changes', {}).get(x['name']))) and x['name'] not in s.CF.get('one_number', []); n = 0
        for i, g in enumerate(L):
            nx = L[(i + 1) % len(L)]; full_ = g['stops'][:-1] + [s.end(g)]; joins = nx['stops'][0] == full_[-1]
            seq = g['stops'][:-1] if joins else full_
            for j, z in enumerate(seq):
                n += 1; tag = ''
                a, ch = s.numbers(x, i); pa, pc = s.numbers(x, i - 1 if i else len(L) - 1); last = list(pc.values())[-1] if pc else pa
                if j == 0 and multi and (i == 0 or last != a): tag = f' <small>(numbered {E(s.L(a))} from here)</small>'
                if j and z in ch: tag = f' <small>(numbered {E(s.L(ch[z]))} from here)</small>'
                if j == len(seq) - 1 and not joins: tag = ' <small>(everyone gets off)</small>'
                z = z if s.kraj == 'LBK' else re.sub(r' \d\.\d$', '', z); li += f'<li>{"<b>" + E(z) + "</b>" if j == 0 and not g["untimed"] else E(z)}{tag}</li>'
        s.maxstops = max(getattr(s, 'maxstops', 0), n); assert n < 256, (x['name'], n, 'stops')
        return f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol>' + (f'<p>Then empty to {E(L[0]["stops"][0])}, stop 1.</p>' if s.clear and not joins else f'<p>Then {E(L[0]["stops"][0])} again, stop 1.</p>' if joins or s.end(L[-1]) != L[-1]['stops'][-1] else '') + '</div>'
    def day(s, g):
        return ' '.join((f'<b>{hm(t["d"])}</b>' if t['dev'] == 0 else hm(t['d']) if t['dev'] <= 3 else f'<span class="warn">{hm(t["d"])}</span>') for t in sorted(g.get('trips', []), key=lambda t: t['d']) if 300 <= t['d'] < 1380)
    def town_of(s, L):
        k = s.C[L]['lics'][0]; x = s.SC.get(k, {})
        if s.city or x.get('kind') != 'mhd': return None
        m = re.match(r'MHD\s+(.+?)(?:\s+\d.*)?$', s.lab.get(L, '')) or re.match(r'\s*MHD\s+([^:,-]+?)\s*[:,-]', s.C[L]['name'])
        return m.group(1) if m else None
    def bus(s, v, name, L=None):
        o, ok = pak(v, s.kraj, s.town_of(L) if L else None, s.city); s.pk[(v['type'], v['paint'], o, ok)] += 1; s.units.append((v['operator'], v['garage'], v, name))
        core = ('≈ ' if (v['type'], v['paint']) in LIKE else '') + '-'.join(o.split('-')[2:])
        return (f'<li class="v {"seen" if v["src"] == "seen" else "added"}"><span class="num veh" data-v="{E(v["num"])}"><b>{E(v["num"])}</b> · {E(v["operator"])}{" · " + E(v["garage"]) if v["garage"] else ""}</span>'
                f'<span class="vt">{E(v["type"])} · {E(v["paint"])}</span><span class="pak{"" if ok else " subst"}">{"" if ok else "drawn, not installed yet: " if o in DRAWN else "requested: "}{E(core)}{" (until then ≈ " + E(NEAR[o]) + ")" if not ok and o in NEAR else ""}</span>'
                f'<span class="addn"{" style=" + chr(34) + "color:var(--ok)" + chr(34) if v["src"] == "seen" else ""}>{E(v["why"])}</span></li>')
    def card(s, l, title=None):
        x = s.S[l]; c = s.C[l]; need = sum(y['need'] for y in x['sim']); ops = c.get('ops') or sorted({OPER(s.SC[k]['operator']) for k in c['lics'] if k in s.SC})      # 'ops' in line_class.json: licences of one number with different operators
        b = f'<p class="lnote"><b>{len(x["sim"])} Simutrans line{"s" if len(x["sim"]) > 1 else ""}:</b> ' + '; '.join(f'{E(y["name"])} every {y["every"]}, {y["need"]} bus{"es" if y["need"] > 1 else ""}' for y in x['sim']) + '.</p>' if x['sim'] else ''  # a card with only a note (Vysočina 121, 132)
        if x.get('note'): b += f'<p class="lnote">{E(x["note"])}</p>'
        for y in x['sim']:
            waits = '; '.join(f'{E(k.split(", ")[0] + (", " + k.split(", ")[1] if ", " in k else ""))} {", ".join(map(str, v))} min' for k, v in y['waits'].items())
            b += (f'<div class="sched"><h4>Simutrans line {E(y["name"])} · every {y["every"]} min · {y["need"]} bus{"es" if y["need"] > 1 else ""}</h4>' + (f'<p class="lnote">{E(y["why"])}</p>' if y.get('why') else '')
                  + f'<div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{s.rows(y)}</tbody></table></div>'
                  + f'<p class="need">Waits at the ends: {waits}.</p>' + s.stops(y)
                  + '<details><summary>Real departures, whole day</summary>' + ''.join(f'<p><b>{E(re.sub(chr(32) + r"[0-9][.][0-9]$", "", g["fr"]) if s.kraj in ("PLK", "KVK") else g["fr"])} →</b> {s.day(g)}</p>' for g in y['legs'] if not g['untimed'] and (g.get('trips') or not s.clear)) + ''.join(f'<p><b>{E(a)} →</b> {E(b)}</p>' for a, b in s.CF.get('real_rows', {}).get(y['name'], [])) + '<p class="win">' + ('Only the real departures on the road of the row. ' if s.kraj in ('PLK', 'KVK', 'LBK') else '') + 'Bold = on the minute, orange = more than 3 min off.' + (' A bus that starts on the way is listed with the time it would leave the first stop.' if s.clear else '') + '</p></details></div>')
            b += f'<p class="brsub">Buses on {E(y["name"])}</p><ul class="vs">{"".join(s.bus(v, y["name"], l) for v in s.R["lines"][y["name"]])}</ul>'
        if s.kraj == 'JHC': b = re.sub(r'(rozcestí) \d\.\d(?!\d)', r'\1', b)          # Jihočeský, 28 Dec 2026: no distance anywhere on a card; two turn-offs of one village have it in brackets
        return title or s.L(l), E(full(re.sub(r'^MHD [^:]*: ?', '', c['name']))), f'{E(", ".join(ops))} · licence {", ".join(sorted(set(c["lics"]) | {k for y in x["sim"] for g in y["legs"] for q in g["lines"] for k in s.C[q]["lics"]}))} · {c["trips"]} trips on the day, {c["first"]}–{c["last"]}', need, b
    def pak_html(s):
        r = ''.join(f'<tr><td>{E(t)}<br><span class="pak">{E(p)}</span></td><td class="mono">{("≈ " + E(o) + ("<br>stand-in; the type is not known" if t.startswith("type not known") else "<br>nearest; the paint is not known" if p == "paint not known" else "<br>nearest; this paint has no object")) if (t, p) in LIKE else E(o) if ok else ("drawn, not installed yet: " if o in DRAWN else "to draw: ") + E(o) + ("<br>until then ≈ " + E(NEAR[o]) if o in NEAR else "")}</td><td class="n">{n}</td></tr>' for (t, p, o, ok), n in sorted(s.pk.items(), key=lambda x: (x[0][3], -x[1])))
        return f'<h2 id="pak">Pak128 objects</h2>{'<p class="sub">≈ = the nearest object in the game; the bus has no object of its own.</p>' if s.kraj == "JHC" and "to draw: " not in r and "drawn, not installed" not in r else '<p class="sub">"To draw" objects do not exist yet; use the nearest one until they do.</p>'}<div class="types"><table class="tlist"><thead><tr><th>Type and paint</th><th>Object</th><th class="n">Buses</th></tr></thead><tbody>{r}</tbody></table></div>'
    def ops_html(s):
        g = collections.defaultdict(list)
        for op, ga, v, n in s.units: g[(op, 'extra' if v['num'].startswith('extra ') else ga)].append((v, n))
        nx = sum(1 for _, _, v, _ in s.units if v['num'].startswith('extra '))
        h = ''
        for (op, ga), us in sorted(g.items(), key=lambda x: -len(x[1])):
            h += f'<div class="depot"><header><h3>{E(op)}<small>{("stand-in: no bus of it is known for this line" if s.kraj == "JHC" else "extra buses: no free bus of the operator was left, so these are buses it does not have") if ga == 'extra' else E("garage " + ga) if ga else ("garage not known" if s.kraj == "JHC" else "garage not known yet") if s.clear and not s.city else "" if s.clear else "garage not in the register"}</small></h3><b class="core">{len(us)}</b></header><ul class="vs">' + ''.join(f'<li class="v {"seen" if v["src"] == "seen" else "added"}"><span class="num veh" data-v="{E(v["num"])}"><b>{E(v["num"])}</b> · line {E(n)}</span><span class="vt">{E(v["type"])}</span></li>' for v, n in sorted(us, key=lambda u: u[0]['num'])) + '</ul></div>'
        return f'<h2 id="depots">Operators</h2>' + ('' if s.kraj == 'JHC' and nx else f'<p class="sub">{nx} {"bus is" if nx == 1 else "buses are"} extra: the game runs every line all day, which takes more buses than the operator has. {"It" if nx == 1 else "Each"} is its commonest type.</p>' if nx else '') + f'<div class="depots">{h}</div>'
