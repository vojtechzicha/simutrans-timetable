"""The real check of "Ostrava: buses" (check.py skips adapter cards):   python3 kraj/ostrava_bus_check.py      (works before and after OWN_REGISTER)
- a card with nothing to type has the typed content of the published card (rows, values, real minutes, buses, types, counts; `typed`) and carries that
  card's id and hash; its text is in plain words (adapter `plain`), and no card has a word of the old working notes (JARGON); a card with something to type is amber: other hash, a box, and one entry chg-<card> with the same text;
- the save of 22 Dec 2026 (../local-rail/data/raw/save/2026-12-22/msk_*.tsv): every "old" value of the change list is what the save has; with the
  list typed in, every timed entry, every stop order, every bus count and bus number of the 64 DPO game lines equals its card, but for the
  differences the state names under `keep`, each with its reason and named on the page under To check;
- the page's "no trip calls there" stops are in the save at those entries, and no trip of that direction calls there (state script);
- each row of a card whose minutes are exact by its fit is a real trip of 15 Dec in that fit's span (own reading of the JDF export);
- buses shown = buses needed, no bus on two cards nor on the Ostrava trolleybus sheet, every bus in DPO's register;
- stop lists: one per card, fewer than 256 entries, from a trip that leaves at one of the row's typed minutes;
- ids unique, links land, no pointer to a card that left the page."""
import collections, csv, difflib, json, os, re, sys, unicodedata
import build as b
OB = os.path.join(b.PIPE, 'ostrava-bus'); SV = os.path.join(b.PIPE, 'local-rail', 'data', 'raw', 'save', '2026-12-22')
ST = json.load(open(os.path.join(OB, 'states', '2026-12-15.json'), encoding='utf-8')); S = ST['cards']; KEEP = ST['keep']
STOPS = json.load(open(os.path.join(b.HERE, 'data', 'ostrava-bus_stops.json'), encoding='utf-8'))
TR = json.load(open(os.path.join(OB, 'data', 'derived', '2026-12-15', 'trips.json'), encoding='utf-8'))
FL = json.load(open(os.path.join(OB, 'data', 'derived', 'fleet.json'), encoding='utf-8'))
sp = json.load(open(os.path.join(b.HERE, 'sheets', 'ostrava-bus.json'), encoding='utf-8'))
raw = open(os.path.join(b.ROOT, sp['output']), encoding='utf-8').read(); page = b.as_source(raw); SLUG = 'ostrava-bus-vypravenost'; src = b.src(SLUG)
bad = []; note = []
def fail(*a): bad.append(a); print('  FAIL', *a)
T = b.text_of
C = {re.search(r'\bid="([^"]+)"', m.group(0)).group(1): b.element(page, m.start(), 'article') for m in re.finditer(r'<article class="card[^"]*" [^>]*>', page)}

# ---------------------------------------------------------------- 1. the cards
want = [i for i in re.findall(r'<article class="card" id="(l\d+)">', src.html) if int(i[1:]) < 300]
if [c for c in C if c != 'l273'] != want: fail('cards', set(want) ^ set(C))
def typed(h):
    """what the owner types from a card: name, bus count, line headings, every row (entry, every, offset, also at, the real minutes) and every bus with its type and
    object, used or not needed. Not the Fit column, the notes or why a bus is there: those are text"""
    n = lambda x: re.sub(r'\s*,(?= →|$)', '', T(re.sub(r"<span class='lp[\s\S]*?</span>", '', x)))
    st = re.search(r'<table class="st2">([\s\S]*?)</table>', h).group(1); rows = []
    for at, tr in re.findall(r'<tr([^>]*)>([\s\S]*?)</tr>', st)[1:]:
        c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
        if 'brh' in at: rows.append(('line', T(c[0]).replace('Other variants', 'Other trips')))
        elif len(c) >= 6: rows.append((n(c[0]), *re.findall(r"<span class='lp[^>]*>((?:not )?via [\s\S]*?)</span>", c[0]), *map(T, c[1:5])))
    li = [('spare' in k, *re.findall(r'data-v="([^"]+)"', x), *map(T, re.findall(r'<span class="dp[^>]*>([\s\S]*?)</span>|<div class="pak">([\s\S]*?)</div>', x)[0]), *[T(y) for y in re.findall(r'<div class="vt">([\s\S]*?)</div>', x)[:1]], *map(T, re.findall(r'<div class="pak">([\s\S]*?)</div>', x)))
          for k, x in re.findall(r'<li class="(v[^"]*)">([\s\S]*?)</li>', h)]
    return T(re.search(r'<h3>([\s\S]*?)</h3>', h).group(1)), T(re.search(r'<div class="cnt"><b>(.*?)</b>', h).group(1)), rows, li
JARGON = r"owner|modelled|method|core points|interleav|far end|folded|variant|shortest-wait|not recorded|designed|suggested|assigned|line roster|fewest moves|matched to|this end alone|slots? |\bdep\.|seen live|history|by hand"
REGS = (b.REG.get(SLUG) or {}).get('lines') or {}
for cid in want:
    h = C[cid]; tag = re.match(r'<article\b[^>]*>', h).group(0); old = src.article(cid)
    if f'data-src="{SLUG}#{cid}"' not in tag: fail(cid, 'not in its register place')
    hs = re.search(r'data-hash="([^"]*)"', tag).group(1); o = T(re.sub(r'<details><summary>Stops</summary>[\s\S]*?</details>', '', old))
    if (w := sorted({x.lower() for x in re.findall(JARGON, T(re.sub(r'<!--chg-->[\s\S]*?<!--/chg-->', '', h)), re.I)})): fail(cid, 'working words in the text', w)
    text = S.get(cid, {}).get('kind') == 'text'
    if cid not in S or text:
        a, c = typed(old), typed(h)
        if text: r_ = lambda t: (t[0], t[1], [tuple(re.sub(r'real \d+:\d+|leaves \d+:\d+', '', y) for y in x) for x in t[2]], t[3]); a, c = r_(a), r_(c)      # 83 says "leaves 13:02" where it said "real 13:02"
        if a != c: fail(cid, 'typed content differs from the published card', [x for x in zip(a[2] + a[3], c[2] + c[3]) if x[0] != x[1]][:2] or (a[:2], c[:2]))
        if hs != b.thash(old): fail(cid, 'does not carry the published card\'s hash')
        if REGS and REGS.get(cid, {}).get('hash') != hs: fail(cid, 'is not the card the owner ticked')
        if ('id="chg-' + cid + '"' in page or 'class="chgbox"' in h) and (S.get(cid, {}).get('chg') or [['']])[0][0] != 'Nothing to type': fail(cid, 'unchanged, but on the change list')
    else:
        if hs == b.thash(old): fail(cid, 'has something to type but shows as built')
        e = re.search(rf'<li id="chg-{cid}">', page)
        if not e: fail(cid, 'no entry on the change list'); continue
        li = b.element(page, e.start(), 'li'); box = re.search(r'<!--chg-->([\s\S]*?)<!--/chg-->', h)
        if T(li).split(' ', 1)[1] != T(box.group(1)).replace('To type in the game: ', '', 1): fail(cid, 'box and entry differ')
ent = re.findall(r'id="chg-([^"]+)"', page)
if sorted(ent) != sorted(c for c in S if S[c].get('chg')): fail('change list', set(ent) ^ {c for c in S if S[c].get('chg')})

# ---------------------------------------------------------------- 2. the save
AL = {'namesti snp': 'namesti slovenskeho narodniho povstani', 'beta': 'cementova', 'alpine ips': 'pod bazantnici', 'romo': 'dratovny', 'eldorada': 'eldorado', 'obchodni centurm': 'obchodni centrum',
      'kovaricova': 'kovarovicova', 'podesdliste': 'podsedliste', 'nadrazi vikovice': 'nadrazi vitkovice', 'urad mestskeho obvodu jih': 'umob jih', 'hrabova tesco': 'tesco', 'hrabova statek': 'statek',
      'nova ves vodarna': 'vodarna', 'nova bela krizovatka': 'krizovatka', 'mosty': 'nadrazi', 'zel.zastavka': 'zeleznicni zastavka', 'vs podnikani': 'vysoka skola podnikani',
      'petrvald posta': 'stred', 'posta': 'stred'}
DROP = set('ostrava,poruba,hrabova,hrabuvka,zabreh,vitkovice,privoz,moravska ostrava,svinov,kuncice,petrkovice,slezska ostrava,marianske hory,vyskovice,bartovice,radvanice,plesna,martinov,trebovice,'
           'nova ves,michalkovice,proskovice,stara bela,nova bela,polanka,kuncicky,koblov,antosovice,lhotka,krasne pole,hrusov,muglinov,petrvald,dubina,hermanice,pustkovec,hostalkovice'.split(','))
def key(s):
    if 'dočasné stanoviště Svinov' in s or 'Ostrava-Svinov' in s: return 'nadrazi'
    if 'Klimkovice' in s and 'V Důlkách' in s: return 'v dulkach'
    s = s.split(' / ')[-1] if any(q in s for q in ('Airport', 'Holvekova', 'Za Mostem', 'žel.zastávka', 'Víkovice', 'Vratimov [')) else 'Petřvald pošta' if 'Petřvald' in s and '/' in s else s.split(' / ')[0]
    s = re.sub(r'\[.*?\]|<.*?>|\(.*?\)', '', s).replace('prům.zóna', 'průmyslová zóna').replace('PZ', 'průmyslová zóna').replace('DP Ostrava', 'Dopravního podniku Ostrava')
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    p = [x.strip() for x in re.split(r'[,–-]', s) if x.strip()]; k = ' '.join([x for x in p if x not in DROP] or p[-1:])
    return AL.get(k, k)
csv.field_size_limit(10 ** 9)
rd = lambda f: list(csv.DictReader(open(os.path.join(SV, f), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
G = {r['name'].split(' ')[0]: r for r in rd('msk_lines.tsv') if re.match(r'800\d{3}', r['name'])}; EN = collections.defaultdict(list)
for r in rd('msk_line_entries.tsv'): EN[r['line_id']].append(r)
# game line -> (card, Simutrans line of the card, [(row of the card, its timed entries in the game)])
M = {'800021': ('l21', '-', [(0, [0, 2]), (1, [23, 24])]), '800022': ('l22', '-', [(0, [0, 1]), (1, [])]), '800023': ('l23', '23A', [(0, [24, 26]), (1, [0, 1])]),
     '800023Z': ('l23', '23B', [(0, [0, 1]), (1, [28, 29])]), '800024': ('l24', '-', [(0, [13, 14]), (1, [0, 1])]), '800026': ('l26', '-', [(0, [12, 13]), (1, [0, 1])]),
     '800027K': ('l27', '27A', [(0, [0, 1]), (1, [11, 12])]), '800027P': ('l27', '27B', [(0, [16, 17]), (1, [0, 1])]), '800027': ('l27', '27C', [(0, [26, 27]), (1, [0, 1])]),
     '800028': ('l28', '28', [(0, [0, 1]), (1, []), (2, [33, 34]), (3, [])]), '800029': ('l29', '-', [(0, [0, 1]), (1, [12, 14])]), '800030': ('l30', '-', [(0, [14, 15]), (1, [0, 1])]),
     '800031': ('l31', '-', [(0, [0, 1]), (1, [17, 18])]), '800032': ('l32', '32A', [(0, [8, 9]), (1, [0, 1])]), '800032P': ('l32', '32B', [(0, [8, 9]), (1, [0, 1])]),
     '800033': ('l33', '-', [(0, [0]), (1, [11, 12])]), '800034B': ('l34', '34A', [(0, [15]), (1, [0])]), '800034': ('l34', '34B', [(0, [0]), (1, [20])]),
     '800035': ('l35', '-', [(0, [0, 1]), (1, [34, 35])]), '800037': ('l37', '-', [(0, [29, 30]), (1, [0, 1])]), '800038': ('l38', '-', [(0, [0, 1]), (1, [14, 15])]),
     '800039H': ('l39', '39A', [(0, [0, 1]), (1, [36])]), '800039': ('l39', '39B', [(0, [44]), (1, [0, 1])]), '800040A': ('l40', '40A', [(0, [14]), (1, [0])]),
     '800040': ('l40', '40B', [(0, [0, 1]), (1, [17, 18])]), '800040G': ('l40', '40C', [(0, [17, 18]), (1, [0, 1])]),
     '800041': ('l41', '41', [(0, [0, 1]), (1, [10, 11]), (2, [30, 31]), (3, [43, 44])]), '800044': ('l44', '44A', [(0, [18, 19]), (1, [0, 1])]),
     '800044P': ('l44', '44B', [(0, [18]), (1, [0, 1])]), '800044D': ('l44', '44C', [(0, [0, 1]), (1, [19, 20])]), '800045': ('l45', '-', [(0, [0, 1]), (1, [23])]),
     '800046': ('l46', '46A', [(0, [42, 43]), (1, [0, 1])]), '800046S': ('l46', '46B', [(0, [0, 1]), (1, [22, 23])]), '800047': ('l47', '-', [(0, [17, 18]), (1, [0, 1])]),
     '800048': ('l48', '-', [(0, [0, 1]), (1, [31, 32])]), '800049S': ('l49', '49A', [(0, [17, 18]), (1, [0, 1])]),
     '800049': ('l49', '49B', [(0, [0, 1]), (1, [35, 36]), (2, [69, 70]), (3, [101, 102]), (4, [135, 136]), (5, [168, 169])]), '800050': ('l50', '-', [(0, [28, 29]), (1, [0])]),
     '800052': ('l52', '-', [(0, [22, 23]), (1, [0])]), '800054': ('l54', '-', [(0, [0, 1]), (1, [23, 24])]), '800055': ('l55', '-', [(0, [23]), (1, [0, 1])]),
     '800056K': ('l56', '56A', [(0, [12]), (1, [0])]), '800056': ('l56', '56B', [(0, [17]), (1, [0])]), '800056S': ('l56', '56C', [(0, [0]), (1, [18])]), '800056D': ('l56', '56D', [(0, [0]), (1, [22])]),
     '800057': ('l57', '57 garáže', [(0, [0]), (1, None)]), '800057M': ('l57', '57', [(0, [18, 19]), (1, [0, 1])]), '800058': ('l58', '58', [(0, [0, 1]), (1, [24, 25]), (2, [48, 49]), (3, [65])]),
     '800059K': ('l59', '59A', [(0, [33]), (1, [0, 1])]), '800059': ('l59', '59B', [(0, [0, 1]), (1, [49])]), '800061': ('l61', '-', [(0, [21, 22]), (1, [0])]),
     '800064': ('l64', '-', [(0, [0]), (1, [23, 24])]), '800067': ('l67', '-', [(0, [0]), (1, [21])]), '800068': ('l68', '68A', [(0, [19]), (1, [0])]), '800068P': ('l68', '68B', [(0, [0]), (1, [20])]),
     '800076': ('l76', '-', [(0, [28]), (1, [0])]), '800078': ('l78', '-', [(0, [25]), (1, [0])]), '800079': ('l79', '-', [(0, [0]), (1, [9])]), '800081': ('l81', '-', [(0, [24, 25]), (1, [0, 2])]),
     '800083': ('l83', '-', [(0, [5]), (1, [0])]), '800096': ('l96', '-', [(0, [0]), (1, [14])]), '800097': ('l97', '-', [(0, [0]), (1, [])]), '800098': ('l98', '-', [(0, [0, 1]), (1, [5])]),
     '800099': ('l99', '-', [(0, [0]), (1, [])])}
city = {k for k in G if 21 <= int(k[3:6]) <= 99 and k != '800075'}
if city != set(M): fail('game lines with no card', city - set(M), 'cards with no game line', set(M) - city)
CHK = [x for s in S.values() for x in s.get('chk', [])]; E2 = {k: [dict(e) for e in EN[G[k]['line_id']]] for k in M}; conv = {k: int(G[k]['convoy_count'] or 0) for k in M}
F = dict(type='stop_type_code', offset='offset_min', also='also_at_min', every='every_min')
for x in CHK:                                                                 # every old value is the save's; then type the new one
    k = x['line']; words = T(re.search(rf'<li id="chg-{next(c for c, s in S.items() if x in s.get("chk", []))}">[\s\S]*', page).group(0))[:2600]
    if x['field'] == 'missing':
        if k in G: fail(k, 'said to be missing, but the save has it')
        continue
    if x['field'] == 'convoys':
        if conv[k] != x['old']: fail(k, 'buses in the save', conv[k], 'the list says', x['old'])
        conv[k] = x['new']; continue
    if x['field'] == 'stops': continue
    e = E2[k][x['entry']]
    if x['field'] == 'name':                                                  # a renamed stop: every entry of the line at it
        if x['old'] not in e['stop']: fail(k, 'entry', x['entry'], 'is', e['stop'], 'list', x['old'])
        for y in E2[k]: y['stop'] = y['stop'].replace(x['old'], x['new'])
        continue
    if e[F[x['field']]] != x['old']: fail(k, 'entry', x['entry'], x['field'], 'save', e[F[x['field']]], 'list', x['old'])
    e[F[x['field']]] = x['new']
    if x['field'] in ('offset', 'also') and f"{x['old']} → {x['new']}".replace(',', ', ') not in words: fail(k, 'values not on the list', x)
def card_sims(cid):
    h = C[cid]; out = collections.OrderedDict(); cur = '-'
    for at, tr in re.findall(r'<tr([^>]*)>([\s\S]*?)</tr>', re.search(r'<table class="st2">([\s\S]*?)</table>', h).group(1))[1:]:
        c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
        if 'brh' in at: cur = re.match(r'(?:Simutrans line )?([^:,]*)', T(c[0])).group(1); continue
        if len(c) < 6: continue
        v = lambda x: [int(y) for y in re.findall(r'\d+', T(re.sub(r'<small[\s\S]*?</small>', '', x)))]
        out.setdefault(cur, []).append(dict(every=int(T(c[1]) or 0), typed=v(c[2]) + v(c[3]), minute='timetable minute' in c[0], fit=T(c[5]), name=T(re.sub(r"<span class='lp[\s\S]*?</span>", '', c[0])), via=T(c[0])))
    return out
kv = {x['line']: x for x in KEEP['values']}; used = set(); nv = 0
SIM = {c: card_sims(c) for c in C if c != 'l273'}
for k, (cid, sim, rows) in M.items():
    R = SIM[cid].get(sim)
    if R is None: fail(k, cid, 'no Simutrans line', sim, list(SIM[cid])); continue
    diff = []
    for ri, ix in rows:
        r = R[ri]
        if ix is None: continue
        if not ix: diff.append(f'{r["name"]}: no timetable in the game'); continue
        for n_, i in enumerate(ix):
            e = E2[k][i]; got = sorted([int(e['offset_min'])] + [int(x) for x in e['also_at_min'].split(',') if x]); ty = e['stop_type_code']
            exp = sorted((x + (0 if ty == '2' else 1) - (1 if r['minute'] else 0)) % r['every'] for x in r['typed']); nv += 1
            if int(e['every_min']) != r['every'] or got != exp: diff.append(f'{r["name"]}: card /{r["every"]} {exp}, game /{e["every_min"]} {got}')
            if n_ == len(ix) - 1 and ty == '2':                                # after an All off entry the bus must stop again to let people on
                nxt = next((y for y in E2[k][i + 1:] if 'waypoint' not in y['stop']), None); here = e['stop']
                if nxt is None or nxt['stop_type_code'] != '0' or (key(nxt['stop']) != key(here) and not any(q in here for q in ('Plynárny', 'Ludgeřovice, Nádražní'))): diff.append(f'{r["name"]}: nobody can get on (All off)')
    nx = [i for i, e in enumerate(E2[k]) if e['every_min'] not in ('', '0') and not any(ix and i in ix for _, ix in rows)]
    if nx: diff.append(f'timed entries no row of the card has: {nx}')
    if diff and k not in kv: fail(k, cid, diff)
    if diff: used.add(k); note.append(f'{k} ({cid}) kept: {"; ".join(diff)} -- {kv.get(k, {}).get("why")}')
for k in set(kv) - used: fail(k, 'is under keep, but does not differ')
tc = T(page[page.index('id="tocheck"'):page.index('id="net"')])
for k in used:                                                                # every difference that stays is named on the page
    lab = {'800026': '26 :', '800035': '35 :', '800044D': '44C'}.get(k, k)
    if lab not in tc: fail(k, 'differs from its card, but To check does not say so')

CV = collections.defaultdict(list)                                           # bus numbers: the convoy names of the save
for r in rd('msk_convoys.tsv'): CV[r['line_name'].split(' ')[0]].append((re.findall(r'\b\d{4}\b', r['convoy_name'].split(']')[0]) or [''])[0])
kb = {x['line']: x for x in KEEP['buses']}; small = T(page[page.index('id="tocheck"'):page.index('id="net"')])
def numbers(k, card):
    c, g = collections.Counter(card), collections.Counter(CV[k]); new = {v for s in S.values() for v in s.get('designed', {})} | ({'7878'} if k == '800048' else set())
    x = kb.get(k); a = sorted((c - g).keys() - new); d = sorted((g - c).keys())
    if x:
        if a != ([x['card']] if x['card'] else []) or d != [x['game']]: fail(k, 'bus numbers: card', a, 'game', d, 'keep', x)
        if k not in small or (x['game'] or 'no number') not in small: fail(k, 'bus difference not under To check')
    elif a or d: fail(k, 'bus numbers: card only', a, 'game only', d)
if '7878 (' not in page: fail('800048: the missing bus is not named')
# buses per Simutrans line: what the card needs is what the game has once the list is typed in (26: named under keep)
nb = 0
for k, (cid, sim, _) in M.items():
    gs = re.findall(r'<p class="brsub">([\s\S]*?)</p><ul class="vs">([\s\S]*?)</ul>', C[cid])
    g = next((x for x in gs if re.match(rf'Simutrans line {re.escape(sim)}:', T(x[0]))), gs[0] if sim in ('-', '28', '41', '58') else None)
    if not g: fail(k, cid, 'no bus list'); continue
    n = len(re.findall(r'<li class="v(?! spare)[^"]*">', g[1])); need = int(re.search(r' (\d+) bus(?:es)? needed', T(g[0])).group(1)); nb += n
    if n != need: fail(k, cid, f'{n} buses shown, {need} needed')
    numbers(k, re.findall(r'<li class="v(?! spare)[^"]*">(?:(?!</li>)[\s\S])*?data-v="([^"]+)"', g[1]))
    if conv[k] != n and k != '800026': fail(k, cid, f'game {conv[k]} buses, card {n}')
for cid in want:
    n = len(re.findall(r'<li class="v(?! spare)[^"]*">', C[cid]))
    if str(n) != T(re.search(r'<div class="cnt"><b>(.*?)</b>', C[cid]).group(1)): fail(cid, 'count in the header', n)
nums = collections.Counter(v for cid in want for li in re.findall(r'<li class="v(?! spare)[^"]*">[\s\S]*?</li>', C[cid]) for v in re.findall(r'data-v="([^"]+)"', li))
for v, n in nums.items():
    if n > 1: fail('bus on two cards', v)
    if v not in FL: fail('bus not in DPO\'s register', v)
tp = open(os.path.join(b.ROOT, 'Ostrava trams and trolleybuses.html'), encoding='utf-8').read()                    # buses standing in on trolleybus lines
two = set(nums) & {v for li in re.findall(r'<li class="v(?! spare)[^"]*">[\s\S]*?</li>', tp) for v in re.findall(r'data-v="([^"]+)"', li)}
if two: fail('bus also on the trolleybus page', two)
old = set(re.findall(r'data-v="([^"]+)"', ''.join(re.findall(r'<li class="v(?! spare)[^"]*">[\s\S]*?</li>', ''.join(src.article(c) for c in want)))))
if old - set(nums): fail('buses lost', old - set(nums))
add = {v for s in S.values() for v in s.get('designed', {})}
if set(nums) - old != add: fail('buses added', set(nums) - old, add)

# ---------------------------------------------------------------- 3. the stops, game against card
def seq(xs):
    out = []
    for x in xs:
        if not out or key(out[-1]) != key(x): out.append(x)
    return out[:-1] if len(out) > 1 and key(out[0]) == key(out[-1]) else out
ks = {x['line']: x for x in KEEP['stops']}; ns_ = 0
TURN = ('800032', '800032P', '800033', '800034', '800034B', '800052', '800056', '800056D', '800056K', '800056S', '800067', '800068', '800068P')     # they turn at Plynárny
for k, (cid, sim, _) in M.items():
    x = next((x for x in STOPS[cid] if x['sim'] == '-' or re.match(rf'Simutrans line {re.escape(sim)}[:,]', x['sim'])), None)
    if not x: fail(k, cid, 'no stop list'); continue
    a = seq([e['stop'] for e in E2[k] if 'waypoint' not in e['stop'] and not (k in TURN and 'Plynárny' in e['stop'])]); c = seq([z for g in x['legs'] for z in g['stops']]); ns_ += len(c)
    A = [key(z) for z in a]; B = [key(z) for z in c]
    r = max(range(len(A)), key=lambda r: difflib.SequenceMatcher(None, A[r:] + A[:r], B, autojunk=False).ratio()); A = A[r:] + A[:r]
    miss, extra = collections.Counter(), collections.Counter()
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op != 'equal': extra.update(A[i1:i2]); miss.update(B[j1:j2])
    inn = collections.Counter(key(z) for y in CHK if y['line'] == k and y['field'] == 'stops' for z in y['new']); out = collections.Counter(key(z) for y in CHK if y['line'] == k and y['field'] == 'stops' for z in y['old'])
    if miss != inn: fail(k, cid, 'stops the game lacks', dict(miss), 'on the list', dict(inn))
    rest = extra - out
    if out - extra: fail(k, cid, 'stops to take out that the game does not have', dict(out - extra))
    allow = {key(z) for z in ks.get(k, {}).get('extra', [])}
    if set(rest) - allow: fail(k, cid, 'stops only in the game', dict(rest))
    elif rest: note.append(f'{k} ({cid}) kept: also calls at {", ".join(rest)} -- {ks[k]["why"]}')
    n = sum(len(g['stops']) for g in x['legs'])
    if n >= 256: fail(cid, 'entries', n)

for x in KEEP['notrip']:                                                      # stops no trip of that direction makes: in the save at those entries, on the page, taken out on the list where the line is opened anyway
    for i in x['entries']:
        if key(E2[x['line']][i]['stop']) != key(x['stop']) and x['stop'].split(', ')[-1] not in E2[x['line']][i]['stop']: fail(x['line'], 'entry', i, 'is', E2[x['line']][i]['stop'], 'not', x['stop'])
    if not re.search(rf"{x['line']} [^|]*?{re.escape(x['stop'].split(', ')[-1])}", tc): fail(x['line'], x['stop'], 'not in the table under To check')
    cid = M[x['line']][0]; on = any(y['line'] == x['line'] and y['field'] == 'stops' and any(key(z) == key(x['stop']) for z in y['old']) for y in CHK)
    if (cid in {c for c in S if S[c].get('chg')} and cid != 'l32' or x['line'] == '800032P') and not on: fail(x['line'], x['stop'], 'the line is on the change list, but its stop is not')

# ---------------------------------------------------------------- 4. the timetable: own reading of the export; exact rows are real trips; the list follows the row's minutes
mins = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1]); hm = lambda m: '%d:%02d' % (m // 60, m % 60)
for cid in C:
    if '<div class="stops">' not in C[cid]: fail(cid, 'no stop list')
    if cid == 'l273': continue
    for x, (sim, R) in zip(STOPS[cid], SIM[cid].items()):
        legs = [g for g in x['legs'] if not g.get('empty')]
        for g, r in zip(legs, [r for r in R if r['every']]):
            real = {(v + (0 if r['minute'] else 1)) % r['every'] for v in r['typed']}
            near = min(min((mins(t) - 60 - q) % r['every'], (q - mins(t) + 60) % r['every']) for t in g['times'] for q in real) if g['times'] else None
            if near is None or near > 3: note.append(f'{cid} {r["name"]}: the listed variant leaves {near} min off the typed minutes ({", ".join(g["times"][:4])})')
            m = re.match(r'(?:stop \d of the circuit; )?(exact|within 1 min) (\d+:\d+)–(\d+:\d+)', r['fit'])
            if m and not re.search(r'every \d+ min', r['fit']):
                tol = 0 if m.group(1) == 'exact' and cid in S else 1; deps = {t['dep'] for t in TR[g['line']]}
                ghost = [hm(t) for t in range(mins(m.group(2)), mins(m.group(3)) + 1) if (t - 60) % r['every'] in real and not any(abs(d - t) <= tol for d in deps)]
                if ghost: fail(cid, r['name'], 'said exact, no trip at', ghost) if cid in S else note.append(f'{cid} {r["name"]}: said exact in September, no trip now at {", ".join(ghost)}')

# the label of a timetable row read again from the 15 Dec trips says what the minutes beside it say
_nm = __import__('importlib').import_module('adapters.ostrava-bus').ST_nm; PK = json.load(open(os.path.join(OB, 'data', 'derived', 'peaks.json'), encoding='utf-8')); nt_ = 0
_TA = json.load(open(os.path.join(OB, 'config.json'), encoding='utf-8'))['terminus_alias']; _al = lambda x: _TA.get(x, x)
for cid in want:                                                              # the rows under Other trips are trips of 15 Dec
    for a, x in re.findall(r"<tr class='all'><td>([\s\S]*?)</td><td colspan='5'>([\s\S]*?)</td>", C[cid]):
        f, _, t = T(a).partition(' → '); dep = {hm(y['dep']) for y in TR[cid[1:]] if _al(_nm(y['fr'])) == _al(f) and _al(_nm(y['to'])) == _al(t)}
        for q in re.findall(r'\d+:\d\d', T(x)):
            if q not in dep: fail(cid, 'Other trips', f, t, q, 'is no trip of 15 Dec; there are', sorted(dep)[:6])
for cid in [c for c in S if c != 'l273' and (S[c].get('tt') or S[c].get('tt_pairs')) and (S[c]['kind'] != 'text' or S[c].get('tt') == 'all')]:
    t = re.search(r'<table class="tt">([\s\S]*?)</table>', C[cid]).group(1); t0 = PK[cid[1:]]['anchor']
    for tr in re.findall(r'<tr>([\s\S]*?)</tr>', t)[1:]:
        c = [T(x) for x in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)]; lab, mm = c[3], c[4].split(); nt_ += 1
        dep = sorted(x['dep'] for x in TR[cid[1:]] if _nm(x['fr']) == c[0] and _nm(x['to']) == c[2])
        if re.match(r'\d+ trips$|single trip$', lab):
            n = 1 if lab[0] == 's' else int(lab.split()[0]); al_ = [x for x in dep if 780 <= x < 1140] or [x for x in dep if 720 <= x < 1200]
            if [mins(x) for x in mm] != al_ or n != len(al_): fail(cid, c[0], c[2], lab, mm, 'the afternoon has', [hm(x) for x in al_])
            continue
        w = [x for x in dep if t0 - 60 <= x < t0 + 120]; g = [y - x for x, y in zip(w, w[1:])]
        if [int(x[1:]) for x in mm] != [x % 60 for x in w if x // 60 == t0 // 60]: fail(cid, c[0], c[2], 'minutes', mm)
        if (m := re.match(r'(\d+) to (\d+) min apart$', lab)):
            if (int(m.group(1)), int(m.group(2))) != (min(g), max(g)): fail(cid, c[0], c[2], lab, g)
        else:
            k = int(re.match(r'every (\d+) min', lab).group(1)); named = {mins(x) for x in re.findall(r'\d+:\d\d', re.sub(r' (?:from|to) \d+:\d\d,', ',', lab))}; r_ = [x for x in w if x not in named]
            if not named <= set(w) or any(abs(y - x - k) > 2 for x, y in zip(r_, r_[1:])): fail(cid, c[0], c[2], lab, 'gaps without the named trips', [y - x for x, y in zip(r_, r_[1:])])
for cid in [c for c in want if c not in ('l41', 'l83') and not (c in S and (S[c].get('tt') or S[c].get('tt_pairs')) and (S[c]['kind'] != 'text' or S[c].get('tt') == 'all'))]:       # the published tables: the minutes are trips of the hour named (15 Dec, within 2 min)
    t = re.search(r'<table class="tt">([\s\S]*?)</table>', C[cid]).group(1); hd = re.search(r'Leaves (\d+:\d\d|\d+:xx)', t).group(1); lo = mins(hd.replace('xx', '00'))
    for tr in re.findall(r'<tr>([\s\S]*?)</tr>', t)[1:]:
        c = [T(x) for x in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)]; dep = [x['dep'] for x in TR[cid[1:]] if _al(_nm(x['fr'])) == _al(c[0].strip(' ,')) and _al(_nm(x['to'])) == _al(c[2].strip(' ,'))]
        for q in re.findall(r':(\d\d)', c[4]):
            m_ = next(x for x in range(lo, lo + 60) if x % 60 == int(q)); nt_ += 1
            if not any(abs(d - m_) <= 2 for d in dep): fail(cid, c[0], c[2], 'no trip at', hm(m_))
# every bus named on the change list has the garage and type of DPO's register
for v, ty, dp in re.findall(r'(\d{4}) \(([^,()]+), (Garáže [^)]+)\)', T(page[page.index('id="chg"'):page.index('id="tocheck"')])):
    if (FL[v]['full'], FL[v]['depot']) != (ty, dp): fail('bus', v, ty, dp, 'the register has', FL[v]['full'], FL[v]['depot'])

ids = re.findall(r'\sid="([^"]+)"', page); body = re.sub(r'<script[\s\S]*?</script>', '', page); dup = {x for x in ids if ids.count(x) > 1}
links = {x for x in re.findall(r'href="#([^"]+)"', body)} - set(ids)
if dup: fail('double ids', sorted(dup))
if links: fail('links to nothing', sorted(links))
if re.search(r'claude\.ai/artifact', body): fail('artifact link')
for x in note: print('  note', x)
print(len(C), 'cards;', len(M), 'game lines;', nv, 'timed entries and', ns_, 'stops compared with the save;', nb, 'buses;', len(ent), 'entries on the change list')
print('FAILED' if bad else 'all good', len(bad))
