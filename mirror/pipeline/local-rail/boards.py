"""Line numbers of the train cards, station by station: what the owner types on the Board tab of the schedule window.

A line number set at a stop is valid from that stop until the next stop that sets one (the owner's model: Os121 [S65,S54] has S65 at
Praha-Smichov, S54 at Hostivice, S65 at Hostivice on the way back). Not the change point feature.

block(section, card id)  -> the "Line number" block of one card ('' if the section has no stations). Called by kraj/build.py (rail_card)
                            and build_trains.py; the jr27_*.py parts know nothing about it.
Numbers: the line code JR2027 stores at every station, for the real trains the card itself lists. LABEL turns a code into the number the
printed line timetables use for the same trains (checked 22 Dec 2026 against the "Linka" row of all 233 tables: one label per code).
OVERLAP: two numbers at once, or a number of one direction only, that the national data does not hold.
Save: the Board texts of the owner's game (data/boards_save.json); where they differ the block says what to type, by stop and direction.

python3 boards.py --data            data/boards_2027.json from JR2027 (after a new year or a new parse)
python3 boards.py --save <export>   data/boards_save.json from a full JSON export of the game
python3 boards.py --audit           every card of every part and of the two merged sheets: numbers, disagreements, what to type
"""
import ast
import collections
import glob
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data', 'boards_2027.json')
SAVE = os.path.join(HERE, 'data', 'boards_save.json')
E = lambda s: html.escape(str(s), quote=False)

_P = {'1': 'S', '11': 'R', '2': 'T', '31': 'S', '32': 'P', '40': 'U', '41': 'T', '50': 'L', '52': 'V', '60': 'S', '71': 'M', '72': 'S', '80': 'S'}
LABEL = {**{str(n): f'Ex{n}' for n in (1, 2, 3, 4, 5, 6, 7, 32, 36, 41)}, **{str(n): f'R{n}' for n in list(range(8, 28)) + [31, 33]}, '94': 'R14',
         '3200': 'P1Z', '3201': 'P1J', '4109': 'T9', '4920': 'RE20', '5902': 'RE2', '5266': 'D66', '6013': 'R13', '6054': 'R54', '7112': 'R12',
         '7210': 'Sp1', '7250': 'Sp5', '8061': 'R61', '8066': 'R66'}


def label(code):
    if code is None:
        return None
    if code in LABEL:
        return LABEL[code]
    for pre in (code[:2], code[:1]):
        if len(code) == 4 and pre in _P:
            return _P[pre] + str(int(code[2:]))
    raise KeyError(f'line code {code}: add it to boards.LABEL')


# (numbers in the data, from, to, number to show): two numbers at once, as the owner has them on the Board tab; the direction counts
OVERLAP = [
    (('Ex1',), 'Ostrava-Svinov', 'Návsí', 'Ex1/R62'), (('Ex1',), 'Návsí', 'Ostrava-Svinov', 'Ex1/R62'),   # ODIS calls the Ex1 R62 there (cd.cz, ODIS)
    (('S70', 'P2'), 'Hořovice', 'Kařízek', 'S70/P2'), (('S70', 'P2'), 'Kařez', 'Praskolesy', 'S70/P2'), (('S70', 'P2'), 'Kařez', 'Hořovice', 'S70/P2'),    # PID to Kařez, IDPK from Hořovice: both numbers on departures at both stations
]
# trains without a number in the data, as the owner has them: {card id: number of the whole way}
WHOLE = {'le-bratislava': 'LE', 'le-krakow': 'LE', 'le-bohumin': 'LE', 'le-cadca': 'LE', 'rj-budapest': None, 'rj-bratislava': None, 'rj-opava': None, 'rj-havirov': None,
         'rj-cadca': None, 'ld-sc': None}
# {card id: {(from, to): number}}
CARD = {'rj-cadca': {('Třinec centrum', 'Ostrava hl. n.'): 'R60'},        # ODIS tickets count on RegioJet only towards Ostrava
        'l064n': {('Mladá Boleslav město', 'Mladá Boleslav hl. n.'): 'S31'},      # both numbers run there; towards Nymburk the train is S31 from město
        'u2-cheb': {('Perštejn', 'Boč'): None},      # most trains to Karlovy Vary have no number from Perštejn on; only 7060 keeps U2 there
        's32': {('Štětí', 'Ústí nad Labem západ'): 'U32'}}                # the data has S32 on some trains past Štětí; PID and the printed table end it there

_D = {}
_RZ = {}


def data():
    if not _D:
        d = json.load(open(DATA, encoding='utf-8'))
        N, C = d['stops'], d['codes']
        _D['t'] = {n: ([N[i] for i in s], [C[c] for c in cs]) for n, (s, cs) in d['trains'].items()}
        _D['names'] = set(N)
        _D['save'] = json.load(open(SAVE, encoding='utf-8')) if os.path.exists(SAVE) else {}
        _D['map'] = save_map()
    return _D


# --- reading a card ---------------------------------------------------------------------------------------------------
def _clean(x):
    x = html.unescape(re.sub(r'<[^>]+>', ' ', x))
    return re.sub(r'\s+', ' ', x).strip()


def _name(x):
    """a stop name as the data writes it: the full stop of a sentence goes, that of 'hl. n.' stays"""
    x = re.sub(r'\s+', ' ', re.sub(r'\((?:x|Os|Sp|R|Ex|EC|IC|rj|RJ|LE|EN|SC|NJ|TLX)\)', '', x)).strip(' ;,')
    N = data()['names']
    while x.endswith('.') and x not in N and (x[:-1] in N or not re.search(r'\b(n|zast|st|předm)\.$', x)):
        x = x[:-1]
    return x


def legs_of(sec):
    """the card's legs, each a list of stops, from its Stations paragraph"""
    m = re.search(r'<p class="stations">([\s\S]*?)</p>', sec)
    if not m:
        return []
    back = re.split(r'<b>Back:</b>', m.group(1))
    t = re.sub(r'^Stations(, in order)?:\s*', '', _clean(back[0])).strip()
    t = re.sub(r';?\s*and (again|so on)\.?\s*$', '', t)
    out = []

    def stops(x):
        s = [y for y in (_name(y) for y in x.split(' – ')) if y]
        return [y for i, y in enumerate(s) if i == 0 or y != s[i - 1]]

    B = r',?\s*(?:then the same|and) back\b.*$'
    for part in re.split(r';\s*then\s+', t):
        s = stops(re.sub(B, '', part))
        if len(s) > 1:
            out.append(s)
            if re.search(B, part):
                out.append(s[::-1])
    if len(back) > 1:
        s = stops(_clean(back[1]))
        if len(s) > 1:
            out.append(s)
    return out


def trains_of(sec):
    return list(dict.fromkeys(n for p in re.findall(r'<p class="small muted">\s*Real[\s\S]*?</p>', sec) for n in re.findall(r'\([A-Za-z]+ (\d+)', p)))


def _along(leg, n):
    """[code of every section of the leg] of train n (None = it does not run there), and whether it runs the whole leg"""
    st, cs = data()['t'][n]
    pos = {s: i for i, s in reversed(list(enumerate(st)))}
    hit = [(k, pos[s]) for k, s in enumerate(leg) if s in pos]
    hit = [h for i, h in enumerate(hit) if i == 0 or h[1] > hit[i - 1][1]]
    if len(hit) < 2 or any(q[1] <= p[1] for p, q in zip(hit, hit[1:])):
        return None, False
    row = [()] * (len(leg) - 1)
    for (k, p), (k2, _) in zip(hit, hit[1:]):
        for i in range(k, k2):
            row[i] = (label(cs[p]),)
    known = [k for k, s in enumerate(leg) if s in data()['names']]      # a leg can end at a place only the game has (a branch station, a depot)
    return row, hit[0][0] == known[0] and hit[-1][0] == known[-1]


def numbers(sec, cid, full=None):
    """[(stops, [number leaving each stop but the last])] per leg, and what did not agree"""
    T = data()['t']
    legs = legs_of(sec)
    nums = trains_of(sec) or (trains_of(full) if full else [])
    bad = [f'train {n} not in the data' for n in nums if n not in T]
    nums = [n for n in nums if n in T]
    head = _clean(re.search(r'<h3[^>]*>([\s\S]*?)</h3>', sec).group(1)) if '<h3' in sec else ''
    tok = re.match(r'(?:Ex|Sp|RE|[RSMVUPLT])\d+[JZ]?\b', head)
    out = []
    for leg in legs:
        w = 0
        if cid in WHOLE:
            row = [WHOLE[cid]] * (len(leg) - 1)
        else:
            row = None
            kn = [x for x in leg if x in data()['names']] or leg
            pools = [nums, [n for n in T if kn[0] in T[n][0] and kn[-1] in T[n][0]]]
            for w, pool in enumerate(pools):
                al = [(n, *_along(leg, n)) for n in pool]
                al = [x for x in al if x[1]]
                if w and tok:
                    al = [x for x in al if (tok.group(0),) in x[1]]
                best = [x for x in al if x[2]] or al
                if any(len({x[1][i][0] for x in best if x[1][i]}) > 1 for i in range(len(leg) - 1)):      # two lines share a stretch: the trains that begin and end where the leg does decide
                    own = lambda x: (T[x[0]][0][0] == leg[0]) + (T[x[0]][0][-1] == leg[-1])
                    top = max(map(own, best))
                    best = [x for x in best if own(x) == top]
                if not best:
                    continue
                votes = [collections.Counter(x[1][i][0] for x in best if x[1][i]) for i in range(len(leg) - 1)]
                row = [v.most_common(1)[0][0] if v else '?' for v in votes]
                mixed = {tuple((a, k) for a, k in v.most_common()) for v in votes if len(v) > 1}
                bad += [f'{leg[0]} – {leg[-1]}: ' + ', '.join(f'{k or "none"} {c}×' for k, c in v) for v in mixed]
                if w:
                    bad.append(f'{leg[0]} – {leg[-1]}: none of the card\'s own trains, taken from {len(best)} others')
                break
            if row is None or all(r == '?' for r in row):
                bad.append(f'no number found: {leg[0]} – {leg[-1]}')
                return None, bad
            for rng in (range(1, len(row)), range(len(row) - 2, -1, -1)):   # a section no train of the leg serves goes on with its neighbour's number
                for i in rng:
                    j = i - 1 if rng.step == 1 else i + 1
                    if row[i] == '?' and row[j] != '?':
                        row[i] = row[j]
        if tok and cid not in WHOLE and tok.group(0) not in row and w == 0:
            bad.append(f'the card is called {tok.group(0)}, its trains are {", ".join(dict.fromkeys(r or "none" for r in row))}')
        for (fr, to), lab in CARD.get(cid, {}).items():
            if fr in leg and to in leg and leg.index(fr) < leg.index(to):
                row[leg.index(fr):leg.index(to)] = [lab] * (leg.index(to) - leg.index(fr))
        for labs, f, t, show in OVERLAP:
            if f in leg and t in leg and leg.index(f) < leg.index(t):
                for i in range(leg.index(f), leg.index(t)):
                    if row[i] in labs:
                        row[i] = show
        out.append((leg, row))
    return out, list(dict.fromkeys(bad))


def chain(leg, row):
    """[(number, from, to)]"""
    out = []
    for a, b, n in zip(leg, leg[1:], row):
        if out and out[-1][0] == n:
            out[-1] = (n, out[-1][1], b)
        else:
            out.append((n, a, b))
    return out


# --- the save ---------------------------------------------------------------------------------------------------------
def save_map():
    """card id -> save line ids, by the part that draws the card: {(part or sheet, card id): [ids]}"""
    out = {}
    for f in glob.glob(os.path.join(HERE, 'jr27_parts', 'pid-*.json')) + glob.glob(os.path.join(HERE, 'jr27_parts', 'long-*.json')):
        for cid, ids in json.load(open(f, encoding='utf-8')).get('save', {}).items():
            out[cid] = list(ids)
    for f in glob.glob(os.path.join(HERE, 'jr27_*.py')):
        if '_odis_' in f:      # the retired sheet Trains: ODIS
            continue
        cid = None
        for m in re.finditer(r"'id':\s*'([^']+)'|'game':\s*\{[^}]*?'line':\s*(\d+)", open(f, encoding='utf-8').read()):
            if m.group(1):
                cid = m.group(1)
            elif cid:
                if int(m.group(2)) not in out.setdefault(cid, []):
                    out[cid].append(int(m.group(2)))
    return out


def _n(s):
    s = re.split(r' [\[(<]| / ', s)[0].lower()
    for a, b in (('hlavní nádraží', 'hl. n.'), ('masarykovo n.', 'masarykovo nádraží'), ('masarykovo nádr.', 'masarykovo nádraží'), ('zastávka', 'zast.'), ('nad ', 'n. '), ('pod ', 'p. '),
                 ('u uherského hradiště', 'u uh. hradiště')):
        s = s.replace(a, b)
    return re.sub(r'[^0-9a-zá-ž]+', '', s)


def to_type(cid, legs):
    """the Board tab of the save's line(s) of this card against the numbers: [(line name, [what to type])], [] when they agree"""
    out = []
    for lid in data()['map'].get(cid, []):
        L = data()['save'].get(str(lid))
        if not L:
            continue
        if not L['trains']:        # a copy without trains beside the line that runs (Os010/1)
            pre = L['name'].split(' ')[0]
            L = next((x for i, x in data()['save'].items() if i != '_when' and x['trains'] and x['name'].split(' ')[0] == pre), L)
        ent = [dict(x) for x in L['entries'] if x['stop']]
        k = len(ent)
        want = [None] * k          # ('S4',) or (None,) = no number; None = the card says nothing about this entry
        nm = [_n(x['stop']) for x in ent]
        LL = [([_n(s) for s in leg], row, leg[-1]) for leg, row in legs]
        on = {s_ for nn, _, _ in LL for s_ in nn}
        for i, x in enumerate(ent):
            best = (0,)
            for nn, row, end in LL:
                if nm[i] not in nn[:-1]:
                    continue
                at = nn.index(nm[i])
                # how far the save's entries run along this leg, before and after this one: two legs can share the section (S8 and S88 into Praha)
                run = {}
                for d in (1, -1):
                    p, q, c = at, i, 0
                    for _ in range(k):
                        q = (q + d) % k
                        if nm[q] not in on:      # a stop of the save the card does not have
                            continue
                        t = [z for z, s_ in enumerate(nn) if s_ == nm[q] and (z - p) * d > 0]
                        if not t:
                            break
                        p = t[0] if d == 1 else t[-1]
                        c += 1
                    run[d] = c
                if run[1] and sum(run.values()) > best[0]:
                    best = (sum(run.values()), row[at], end)
            if best[0]:
                want[i] = (best[1],)
                x['to'] = best[2]
        shown = [(x['number'] or None,) for x in ent]
        if all(w is None or w == s for w, s in zip(want, shown)):
            continue
        W = list(want)             # entries the card does not know go on with the number before them
        first = next((w for w in W if w), None)
        if first is None:
            continue
        prev = next((w for w in reversed(W) if w), first)
        for i in range(k):
            W[i] = W[i] or prev
            prev = W[i]
        head = L['header']
        name = L['name']
        todo = []
        if len(set(W)) == 1:
            if W[0][0] == head:
                for x in ent:
                    if x['mode'] != 'inherit':
                        todo.append(f'{short(x["stop"])} {_to(x)}: line number {_now(x)} → empty, it goes on as {W[0][0] or "none"}')
            else:
                todo.append(f'the number comes from the line\'s name: [{head}] → [{W[0][0]}]' if W[0][0] and head else f'{short(ent[0]["stop"])}: line number {W[0][0] or "none"}')
                todo += [f'{short(x["stop"])} {_to(x)}: line number {_now(x)} → empty, it goes on as {W[0][0] or "none"}' for x in ent if x['mode'] != 'inherit']
        else:
            for i, x in enumerate(ent):
                need = W[i] != W[i - 1]
                has = x['mode'] != 'inherit'
                v = W[i][0] or 'none'
                now = _now(x)
                val = {'text': (x['text'],), 'none': (None,), 'auto': (head,)}.get(x['mode'])
                if need and not has:
                    todo.append(f'{short(x["stop"])} {_to(x)}: line number {v}')
                elif need and val != W[i]:
                    todo.append(f'{short(x["stop"])} {_to(x)}: line number {now} → {v}')
                elif has and val != W[i]:
                    todo.append(f'{short(x["stop"])} {_to(x)}: line number {now} → empty, it goes on as {v}')
        if todo:
            out.append((name, todo))
    return out


def _now(x):
    return {'text': x['text'], 'none': 'none', 'auto': 'automatic'}.get(x['mode'])


def _to(x):
    return f'(towards {x["to"].replace("hlavní nádraží", "hl. n.")})' if x.get('to') else ''


def short(s):
    return re.split(r' [\[(<]| / ', s)[0].replace('hlavní nádraží', 'hl. n.')


# --- the block --------------------------------------------------------------------------------------------------------
CSS = ('<style>.lno{margin:.5em 0 .7em;padding:.5em .7em;border:1px solid #1f4e8c55;border-left:4px solid #1f4e8c;border-radius:6px;font-size:.93em;line-height:1.75}'
       '.lno>b:first-child{display:block;font-size:.86em}.lno .lnr{display:block}.lno .ln{display:inline-block;background:#1f4e8c;color:#fff;border-radius:4px;padding:0 .5em;margin:0 .15em;font-weight:700;line-height:1.5}'
       '.lno .ln.no{background:none;color:inherit;border:1px dashed currentColor;font-weight:400}.lno ul{margin:.2em 0 0;padding-left:1.2em;line-height:1.45}.lno p{margin:.35em 0 0;line-height:1.45}.card .lno{margin:12px 16px 10px}</style>')


def _b(n):
    return f'<span class="ln">{E(n)}</span>' if n else '<span class="ln no">none</span>'


def rows(legs):
    """[[chains with the same numbers and places, ends joined], both ways?]"""
    ch = []
    for leg, row in legs:
        c = chain(leg, row)
        if c not in ch:
            ch.append(c)
    # the same start and changes, another end: one row with the ends joined
    out = []
    for c in ch:
        k = [(n, a) for n, a, _ in c]
        hit = next((o for o in out if [(n, a) for n, a, _ in o['c']] == k), None)
        if hit:
            hit['ends'].append(c[-1][2])
        else:
            out.append({'c': c, 'ends': [c[-1][2]], 'starts': [c[0][1]], 'both': False})
    # the way back mirrors the way out: say so once
    res = []
    for o in out:
        rev = [n for n, _, _ in o['c']][::-1], [a for _, a, _ in o['c'][1:]][::-1]
        m = next((r for r in res if ([n for n, _, _ in r['c']], [a for _, a, _ in r['c'][1:]]) == rev and o['starts'][0] in r['ends'] and r['starts'][0] in o['ends']), None)
        if m:
            m['both'] = True
            continue
        res.append(o)
    return res


def insert(areas):
    """the block under the heading of every card of a rail page (build_trains.py)"""
    S = {i: s for i, _, s in sections(areas)}
    for cid, sec in S.items():
        base = cid.removesuffix('-built')
        a = re.search(rf'<h3 id="{re.escape(cid)}">[\s\S]*?</h3>', areas).end()
        areas = areas[:a] + block(sec, base, S.get(base)) + areas[a:]
    return areas


def typed(sec, cid):
    """what a card gives to type on the Board tab, one string per save line (the change list of build_trains.py)"""
    legs, _ = numbers(sec, cid)
    return [f'Board tab ({WHEN()}): ' + '; '.join(items) for _, items in to_type(cid, legs)] if legs else []


def WHEN():
    return data()['save'].get('_when', 'your save')


def formations(cid, sec=''):
    """the řazení changes of this card's trains in the save (razeni.py, data/razeni/changes.json), '' when there are none"""
    if not _RZ:
        f = os.path.join(HERE, 'data', 'razeni', 'changes.json')
        _RZ.update(json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {'lines': {}, 'cards': {}})
    R = _RZ; own, at = R['cards'].get(cid, (None, '')); M = data()['map']; ids = dict.fromkeys(str(i) for i in ((own if not sec or at in _clean(sec) else []) if own else []) + M.get(cid, []) + M.get(cid + '-built', []))
    out = ''.join(f'<p class="lnt">{E(R["lines"][i]["name"])}</p><ul class="lnt">' + ''.join(f'<li>{E(x)}</li>' for x in R['lines'][i]['items']) + '</ul>' for i in ids if i in R['lines'])
    return f'<!--razeni--><div class="lno rz"><b>Řazení changes, against your save of {E(R["_when"])}</b>{out}</div><!--/razeni-->' if out else ''


def block(sec, cid, full=None, info=None):
    """what stands under the heading of a train card: its line numbers and the řazení changes"""
    return line_numbers(sec, cid, full, info) + formations(cid, sec)


def line_numbers(sec, cid, full=None, info=None):
    legs, bad = numbers(sec, cid, full)
    if info is not None:
        info.extend(bad)
    if not legs or 'NAD' in _clean((re.search(r'<h3[^>]*>([\s\S]*?)</h3>', sec) or [0, ''])[1]):     # replacement buses
        return ''
    seen = {n for _, r in legs for n in r}
    todo = to_type(cid, legs)
    if len(seen) == 1:
        n = next(iter(seen))
        body = f'<span class="lnr">{_b(n)} the whole way</span>' if n else f'<span class="lnr">{_b(None)}: this train has no line number</span>'
    else:
        body = ''
        for o in rows(legs):
            s = E(' / '.join(dict.fromkeys(o['starts'])))
            for i, (n, a, b) in enumerate(o['c']):
                s += f' {_b(n)} ' + E(' / '.join(dict.fromkeys(o['ends'])) if i == len(o['c']) - 1 else b)
            body += f'<span class="lnr">{s}{", and the same back" if o["both"] else ""}</span>'
    t = ''
    for name, items in todo:
        t += f'<p class="lnt">In {E(WHEN())}, {E(name)}. To type on the Board tab:</p><ul class="lnt">' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul>'
    return f'<!--lineno--><div class="lno"><b>Line number</b>{body}{t}</div><!--/lineno-->'


HOW = ('<b>Line number</b> on a train card: one number the whole way comes from the line\'s name. Where it changes, type it on the Board tab at the stop where it starts, '
       'in each direction; it stays until the next stop that sets one. "none" is the button None.')


# --- data -------------------------------------------------------------------------------------------------------------
def make_data():
    os.environ['RAIL_YEAR'] = '2027'
    sys.path.insert(0, HERE)
    import build_012_014_235 as b
    full = {}      # the abbreviations every part writes out on its own
    for f in sorted(glob.glob(os.path.join(HERE, 'jr27_*.py'))):
        tree = ast.parse(open(f, encoding='utf-8').read())
        own = next((n.value for n in tree.body if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'FULL' for t in n.targets)), None)
        for n in ast.walk(tree):
            if isinstance(n, ast.Call) and ast.unparse(n.func).endswith('FULL.update'):
                try:
                    lit = ast.literal_eval(n.args[0])
                except ValueError:      # update({... for ... in FULL.items()}): the file's own FULL has the names (jr27_litomericko.py)
                    lit = ast.literal_eval(own)
                for k, v in lit.items():
                    if full.setdefault(k, v) != v:
                        print('two spellings:', k, full[k], v, os.path.basename(f))
    b.FULL.update(full)
    by, _ = b.load()
    stops, codes, trains = {}, {}, {}
    for num, r in by.items():
        ix = [i for i, l in enumerate(r['raw']) if b.PA & set(l['act'])]
        if len(ix) < 2:
            continue
        cs = []
        for a, z in zip(ix, ix[1:]):
            c = list(dict.fromkeys(l.get('svc') for l in r['raw'][a:z]))
            if len(c) > 1:      # the code changes at a border between two stops: a train keeps its number over the state border, a kraj's number ends at its last stop
                state = any('státní hranice' in l['name'] or l.get('cc') != 'CZ' for l in r['raw'][a:z + 1])
                c = [next(x for x in c if x)] if state else [c[-1] if c[0] else None]
            cs.append(c[0])
        S = [b.full(r['raw'][i]['name']) for i in ix]
        # abroad: the national number goes on
        for rng in (range(1, len(cs)), range(len(cs) - 2, -1, -1)):
            for i in rng:
                j = i - 1 if rng.step == 1 else i + 1
                if cs[i] is None and cs[j] and len(cs[j]) < 3 and all(r['raw'][ix[q]].get('cc') != 'CZ' for q in (i, i + 1)):
                    cs[i] = cs[j]
        trains[num] = ([stops.setdefault(s, len(stops)) for s in S], [codes.setdefault(c, len(codes)) for c in cs])
    json.dump({'_doc': 'boards.py --data: line code leaving every passenger stop, JR2027', 'stops': list(stops), 'codes': list(codes), 'trains': trains}, open(DATA, 'w', encoding='utf-8'), ensure_ascii=False)
    print('trains', len(trains), 'stops', len(stops), 'codes', len(codes), os.path.getsize(DATA) // 1024, 'KB')


def make_save(path):
    d = json.load(open(path, encoding='utf-8'))
    S = {s['id']: s['name'] for s in d['stops']}
    y, m, day = d['meta']['exported_at'][:10].split('-')
    out = {'_when': f'your save of {int(day)} ' + 'January February March April May June July August September October November December'.split()[int(m) - 1] + f' {y}'}
    for L in d['lines']:
        if L['type'] != 'rail':
            continue
        m = re.match(r'^\S+\s*(?:!+\s*)?(?:\{[^}]*\}\s*)?\[([^\]]*)\]', L['name'])
        c = re.match(r'^(Ex|R)0*(\d+)', L['name'])
        ent = []
        for e in L['schedule']['entries']:
            b = e.get('board') or {}
            ent.append({'stop': S.get(e.get('halt_id')), 'mode': b.get('line_mode') or 'inherit', 'text': b.get('line'), 'number': b.get('number') or '', 'to': b.get('to')})
        out[L['id']] = {'name': L['name'], 'header': m.group(1) if m else (c.group(1) + c.group(2) if c else ''), 'trains': len(L['convoy_ids']), 'entries': ent}
    json.dump(out, open(SAVE, 'w', encoding='utf-8'), ensure_ascii=False)
    print('rail lines', len(out) - 1, 'of', d['meta']['exported_at'])


def sections(h):
    for m in re.finditer(r'<h3 id="([^"]+)">([\s\S]*?)</h3>', h):
        e = re.search(r'<h[23]\b', h[m.end():])
        yield m.group(1), _clean(m.group(2)), h[m.start():m.end() + (e.start() if e else len(h))]


def audit():
    src = {os.path.basename(f)[:-10]: json.load(open(f, encoding='utf-8'))['areas_html'] for f in sorted(glob.glob(os.path.join(HERE, '..', 'kraj', 'data', '*_rail.json')))}
    for f in ('Trains PID', 'Trains long distance'):
        src[f] = open(os.path.join(HERE, '..', '..', f + '.html'), encoding='utf-8').read()
    n = ch = 0
    for page, h in src.items():
        S = {i: s for i, _, s in sections(h)}
        for cid, head, sec in sections(h):
            info = []
            b = block(sec, cid.removesuffix('-built'), S.get(cid.removesuffix('-built')), info)
            n += 1
            ch += b.count('class="ln') > 1 and 'whole way' not in b
            t = _clean(b.replace('</li>', ' ;; ').replace('</span><span class="lnr">', ' || '))
            print(f'{page} | {cid} | {head[:70]} | {t}' + ''.join(f'\n      ?? {x}' for x in info))
    print(n, 'cards,', ch, 'with more than one number')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--data']:
        make_data()
    elif a[:1] == ['--save']:
        make_save(a[1])
    elif a[:1] == ['--audit']:
        audit()
    else:
        print(__doc__)
