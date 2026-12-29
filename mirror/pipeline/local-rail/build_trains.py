"""The three rail sheets on JR2027: Trains PID, Trains ODIS, Trains long distance (owner, 2 Dec 2026: every rail sheet merged
into PID, ODIS and long distance, refreshed to JR2027, built lines tracked with the site's change mechanism).

python pipeline/local-rail/build_trains.py pid|odis|long|all

Each part is a jr27_*.py script built with the shared builder (build_012_014_235.py) in its own process, with
RAIL_YEAR=2027 and RAIL_PART=<json>: each keeps its own load() adjustments. This script puts the parts on one page:
a short intro, how to type the values, the in-game change list against the 2026 sheets, one vehicle table, then each
part's areas, line cards, coverage table and Not modelled list.

Sorting (owner, 2 Dec 2026): PID = lines with a PID number (CIS 10xx / 11xx) plus the neighbouring regional lines that
were on the Prague-region sheets; long distance = lines with a national number (Ex, R, IC, LE, RJ); ODIS = the
Moravian-Silesian regional lines.

Change list: the 2026 cards marked built on 2 Dec 2026 (built_2026-12-02.json) are read from the old sheets in the
working folder. Every new card names its old card(s) in OLD (default: the same id on the part's old sheet); every
built old card must end up on a new card or in GONE, or the build stops. A card whose typed values (timed entries,
stop list, vehicles) did not change is listed as "no change". <sheet>.changes.json says, per new card, which old mark
it carries and whether the values changed (the site keeps the old hash then, so the card shows "changed since").
"""
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boards  # noqa: E402  the Line number block of every card
import works_2027  # noqa: E402  the long closures of 2027

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BUILT = json.load(open(os.path.join(HERE, 'built_2026-12-02.json'), encoding='utf-8'))['sheets']


def e(s):
    return html.escape(str(s), quote=False)


# --- the sheets -------------------------------------------------------------------------------------------------
# part: (script, title, intro sentence or '', old sheet files whose ids it keeps by default)
SHEETS = {
    'pid': {
        'out': 'Trains PID.html', 'title': 'Trains: PID',
        'covers': 'Every PID train line (S and R lines with a PID number) in the game, and the regional lines of the '
                  'neighbouring regions that join them.',
        'parts': [],
    },
    'odis': {
        'out': 'Trains ODIS.html', 'title': 'Trains: ODIS',
        'covers': 'The ODIS train lines of the Moravian-Silesian Region (S and R lines with an ODIS number).',
        'parts': [],
    },
    'long': {
        'out': 'Trains long distance.html', 'title': 'Trains: long distance',
        'covers': 'The long-distance trains in the game: Ex, R, IC, Leo Express and RegioJet lines with a national number.',
        # lines cut at the end of the game's track whose whole route has a card on a kraj page: (name, to, page, slug)
        'full': [('R15', 'Cheb', 'Karlovarsko', 'karlovarsko'), ('R16', 'Klatovy', 'Klatovsko', 'klatovsko'), ('R20', 'Děčín', 'Děčínsko · Ústecko', 'decinsko-ustecko'), ('Ex5', 'Bad Schandau', 'Děčínsko · Ústecko', 'decinsko-ustecko'),
                 ('Ex6', 'Cheb', 'Chebsko', 'chebsko'), ('Ex36', 'Furth im Wald', 'Domažlicko', 'domazlicko'), ('R17', 'České Budějovice and České Velenice', 'Českobudějovicko', 'ceskobudejovicko'),
                 ('Ex7', 'České Budějovice and Linz', 'Českobudějovicko', 'ceskobudejovicko'), ('R26', 'České Budějovice', 'Písecko', 'pisecko')],
        'parts': [],
    },
}
# filled by parts.py-style registration below (kept in one place so the completeness check sees every part)
# jr27_parts/*.json, read in file-name order (one file per group of parts, so parallel work never edits one file):
# {"sheet": key, "parts": [[script, title, intro, [old files]], ...], "old": {...}, "gone": {...}}
SAY = {}  # save_say: {"<new id>": {"<list item>": "<what to say instead>"}}: the owner changed the line on purpose (28 Dec 2026)
STEPS = {}  # save_steps: {"<new id>": {"save": "<name of the line in the save>", "items": [...]}}: hand-written steps instead of the compared list, as long as the save still has the line under that name (210 split into three lines, 28 Dec 2026)
UNITS = {}  # save_units: {"<new id>": ["<object every train of the line must have>", "<what to exchange>"]} (28 Dec 2026)
GONE, OLD, SAVE, KEEP, DELETE = {}, {}, {}, {}, {}  # save_delete: {"<sheet key>": {"<save line id>": why}}  # keep: "<new id>": {"<save stop name start>": "what to type there"} (owner additions kept)  # save: "<new id>": [save line ids] (the lines in the save this card stands for)  # gone: "<old file>#<old id>": [sheet key, what to do in the game]; old: "<new id>": ["<old file>#<old id>", ...]
PDIR = os.path.join(HERE, 'jr27_parts')
for fn in sorted(os.listdir(PDIR)):
    if fn.endswith('.json'):
        frag = json.load(open(os.path.join(PDIR, fn), encoding='utf-8'))
        SHEETS[frag['sheet']]['parts'] += frag.get('parts', [])
        GONE.update(frag.get('gone', {}))
        OLD.update(frag.get('old', {}))
        SAVE.update(frag.get('save', {}))
        KEEP.update(frag.get('save_keep', {}))
        UNITS.update(frag.get('save_units', {}))
        SAY.update(frag.get('save_say', {}))
        STEPS.update(frag.get('save_steps', {}))
        for lid, why in frag.get('save_delete', {}).items():
            DELETE.setdefault(frag['sheet'], {})[lid] = why

DAY = 'Mon–Fri 11–15 January 2027'


# --- the save (read-only export of the owner's save of 28 Dec 2026, 11:21; save_tsv.py makes the two tables) -----------------------------------
SAVE_DIR = os.path.join(HERE, 'data', 'raw', 'save', '2026-12-28')


def norms(n):
    """every ' / ' alternative of a save stop name, reduced (the rail name is not always the first)"""
    n = re.sub(r'([>\])])\s*/', r'\1 / ', n)
    return {norm(x) for x in n.split(' / ')} - {''}


def norm(n):
    """a stop name, reduced so the save's names ('Praha hl.n. (Ex1,…)[S2,…] <001> / Praha, Hlavní nádraží') and the
    timetable's ('Praha hl. n.') compare equal"""
    import unicodedata
    n = re.sub(r'([>\])])\s*/', r'\1 / ', n).split(' / ')[0]  # 'Praha-Holešovice (Ex5)[S4] <090>/ Praha, …' too
    n = re.sub(r'\([^)]*\)|\[[^\]]*\]|<[^>]*>|\{[^}]*\}', ' ', n)
    n = ''.join(c for c in unicodedata.normalize('NFKD', n) if not unicodedata.combining(c)).lower()
    n = n.replace('hlavni nadrazi', 'hl.n.').replace('nad labem', 'n/l').replace('n.l.', 'n/l')
    n = re.sub(r'[^a-z0-9]', '', n)
    # the game's depot names for the timetable's depot ends
    n = re.sub(r'^prahaonjskupina[a-z]$|^prahajih$', 'prahaodstavnenadrazi', n)
    return re.sub(r'^brnoodstavnenadrazi.*$', 'brnoodstavnenadrazi', n)


def load_save():
    import csv
    lines = {r['line_id']: r for r in csv.DictReader(open(os.path.join(SAVE_DIR, 'rail_lines.tsv'), encoding='utf-8'), delimiter='\t')}
    ent = {}
    for r in csv.DictReader(open(os.path.join(SAVE_DIR, 'rail_line_entries.tsv'), encoding='utf-8'), delimiter='\t'):
        ent.setdefault(r['line_id'], []).append(r)
    return lines, ent


SAVE_LINES, SAVE_ENT = load_save() if os.path.isdir(SAVE_DIR) else ({}, {})


for _c, _ids in SAVE.items():  # an old line without trains beside the real one put "remove the timetable" for every stop of 010 on the page (28 Dec 2026)
    _n = [int(SAVE_LINES.get(str(i), {}).get('convoy_count') or 0) for i in _ids]
    assert not (any(_n) and not all(_n)), f'{_c}: a save line without trains beside one with trains: {list(zip(_ids, _n))}'
SAME_STATION = {'Svitavy-Lačnov': 'Opatovec'}  # the save's name -> the timetable's, where the spelling is too far apart to see


def save_check(card, line_ids, keep=None):
    """the save's timed entries of these lines against the card's, stop by stop: what to type into the save.
    keep: entries the owner added in the game that the design keeps (depot sidings): {stop name start: what to type}"""
    have, kept, notes = [], [], []
    for lid in line_ids:
        for r in SAVE_ENT.get(str(lid), []):
            k = next((k for k in (keep or {}) if r['stop'].startswith(k)), None)
            if k and r['every_min']:
                m_ = re.search(r'offset (\d+)', keep[k])
                if m_ and m_.group(1) != r['offset_min']:  # the owner's own entry, kept, at a new minute
                    kept.append(f"{k} (your entry, kept): offset {r['offset_min']} → {m_.group(1)}")
                else:
                    notes.append(f"{k}: your entry stays as it is")
                continue
            if r['every_min']:
                have.append((norms(r['stop']), r['stop'].split(' [')[0].split(' (')[0].split(' <')[0], r['every_min'], r['offset_min'],
                             ', '.join(sorted(r['also_at_min'].split(','), key=int)) if r['also_at_min'] else ''))
    want = [(norm(k[0]), k[0], re.sub(r' #\d+$', '', k[1]), v[0], v[1], v[2]) for k, v in card['entries'].items()]
    items = []
    left = list(have)
    unmatched = []
    for w in want:
        m = next((h for h in left if w[0] in h[0] and h[2:] == w[3:]), None)
        if m:
            left.remove(m)
        else:
            unmatched.append(w)
    # pair what is left at each stop by the nearest offset (two entries at one stop are the two directions)
    def gap(w, h):
        try:
            iv = int(w[3])
            d = abs(int(h[3]) - int(w[4])) % iv
            return min(d, iv - d) + (0 if h[2] == w[3] else 10000)
        except ValueError:
            return 10 ** 6
    pairs = sorted(((gap(w, h), i, j) for i, w in enumerate(unmatched) for j, h in enumerate(left) if w[0] in h[0]))
    used_w, used_h, match = set(), set(), {}
    for _, i, j in pairs:
        if i not in used_w and j not in used_h:
            used_w.add(i)
            used_h.add(j)
            match[i] = left[j]
    left = [h for j, h in enumerate(left) if j not in used_h]
    for i, w in enumerate(unmatched):
        m = match.get(i)
        vals = f'every {w[3]}, offset {w[4]}' + (f', also at {w[5]}' if w[5] else '')
        if m and m[2] == w[3]:  # same interval: only the offset / also at move
            ch_ = [f'offset {m[3]} → {w[4]}'] if m[3] != w[4] else []
            if m[4] != w[5]:
                ch_.append(f'also at {m[4] or "none"} → {w[5] or "none"}')
            items.append(f'{w[1]} ({w[2]}): ' + ', '.join(ch_))
        elif m:
            items.append(f'{w[1]} ({w[2]}): in the save every {m[2]}, offset {m[3]}' + (f', also at {m[4]}' if m[4] else '') + f' → {vals}')
        else:
            items.append(f'{w[1]} ({w[2]}): set {vals}')
    for h in left:
        items.append(f'{h[1]}: remove the timetable (the save has every {h[2]}, offset {h[3]}' + (f', also at {h[4]}' if h[4] else '') + ')')
    # the route: stops of the card that the save's line(s) lack, and passenger stops of the save the card lacks
    save_stops = []
    for lid in line_ids:
        for r in SAVE_ENT.get(str(lid), []):
            st = r['stop']
            if st.startswith('[') or re.search(r'odstav|ONJ|skupina|depo|vlečk|\bdepot\b|^Praha-Malešice', st, re.I):
                continue  # waypoints and depots
            if any(st.startswith(k) for k in (keep or {})):
                continue
            save_stops.append((norms(st), norm(st), st.split(' [')[0].split(' (')[0].split(' <')[0].split('/')[0].strip()))
    card_stops = [n for n in stop_list(card['stations']) if not re.search(r'odstavn|ONJ|Praha Jih|^Praha-Malešice', n)]
    if save_stops and card_stops:
        import difflib
        exact_card = {n for n in card_stops if any(norm(n) in ns for ns, _, _ in save_stops)}
        exact_save = {nm for ns, _, nm in save_stops if any(norm(n) in ns for n in card_stops)}
        named = {}
        for n in card_stops:
            if n in exact_card:
                continue
            for ns, prim, nm in save_stops:
                if nm not in exact_save and len(prim) > 5 and difflib.SequenceMatcher(None, norm(n), prim).ratio() >= 0.85:
                    named[n] = nm
                    break
        for nm, n in SAME_STATION.items():
            if n in card_stops and n not in exact_card and any(x == nm for _, _, x in save_stops):
                named[n] = nm
        add = [n for n in card_stops if n not in exact_card and n not in named]
        rem = list(dict.fromkeys(nm for ns, _, nm in save_stops if nm not in exact_save and nm not in named.values()))
        if named:
            notes.append('station names differ, same station: ' + ', '.join(f'{v} = {k}' for k, v in named.items()))
        if add:
            items.insert(0, 'stops on the card that the save line lacks: ' + ', '.join(add))
        if rem:
            items.insert(0, 'stops in the save line that the card lacks: ' + ', '.join(rem))
    conv = sum(int(SAVE_LINES[str(l)]['convoy_count'] or 0) for l in line_ids if str(l) in SAVE_LINES)
    if card['vehicles'] is not None and conv != card['vehicles']:
        items.append(f'vehicles in the save {conv} → {card["vehicles"]}')
    names = ', '.join(SAVE_LINES[str(l)]['name'] for l in line_ids if str(l) in SAVE_LINES)
    return names, items + list(dict.fromkeys(kept)), notes


def save_route(card, line_ids):
    """stops the card and the save's line have differently, direction by direction, read from the save itself (28 Dec 2026: the
    difference from the old sheet stayed on the list after the owner had typed it). None: more than one line, or an end not found."""
    import difflib
    if len(line_ids) != 1:
        return None
    S = [(norms(r['stop']), norm(r['stop']), r['stop'].split(' [')[0].split(' (')[0].split(' <')[0].split('/')[0].strip())
         for r in SAVE_ENT.get(str(line_ids[0]), []) if not r['stop'].startswith('[')
         and not re.search(r'odstav|ONJ|skupina|depo|vlečk|\bdepot\b|^Praha-Malešice', r['stop'], re.I)]
    legs = [[n for n in leg if not re.search(r'odstavn|ONJ|Praha Jih|^Praha-Malešice', n)] for leg in stop_legs(card['stations'])]
    legs = [leg for leg in legs if len(leg) > 1]
    same = lambda n, s_: norm(n) in s_[0] or SAME_STATION.get(s_[2]) == n or (len(s_[1]) > 5 and difflib.SequenceMatcher(None, norm(n), s_[1]).ratio() >= 0.85)
    out, k = [], len(S)
    for leg in legs:
        best = None
        for i in range(k):
            if not same(leg[0], S[i]):
                continue
            for j in range(1, k + 1):
                if same(leg[-1], S[(i + j) % k]):
                    seg = [S[(i + x) % k] for x in range(j + 1)]
                    add = [n for n in leg if not any(same(n, s_) for s_ in seg)]
                    rem = list(dict.fromkeys(s_[2] for s_ in seg if not any(same(n, s_) for n in leg)))
                    if best is None or len(add) + len(rem) < best[0]:
                        best = (len(add) + len(rem), add, rem)
        if best is None:
            return None
        if best[1]:
            out.append(f'stops to add (towards {leg[-1]}): ' + ', '.join(best[1]))
        if best[2]:
            out.append(f'stops to remove (towards {leg[-1]}): ' + ', '.join(best[2]))
    return out


# --- old cards --------------------------------------------------------------------------------------------------
def old_path(f):
    p = os.path.join(ROOT, f)
    return p if os.path.exists(p) else os.path.join(ROOT, 'archive', f)


def cells(row):
    return [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', c))).strip()
            for c in re.findall(r'<td[^>]*>(.*?)</td>', row, re.S)]


def cards(page):
    """id -> {name, head, vehicles, stations, entries {(stop, dir): (every, offset, also)}} of a rail design page"""
    out = {}
    heads = list(re.finditer(r'<h3 id="([^"]+)">(.*?)</h3>', page, re.S))
    for i, m in enumerate(heads):
        nxt = re.compile(r'<h[23]\b').search(page, m.end())
        end = min(nxt.start() if nxt else len(page), heads[i + 1].start() if i + 1 < len(heads) else len(page))
        sec = page[m.start():end]
        head = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))).strip()
        vm = re.search(r'· (\d+) vehicles?$', head)
        st = re.search(r'<p class="stations">(.*?)</p>', sec, re.S)
        stations = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', st.group(1)))).strip() if st else ''
        ent = {}
        tm = re.search(r'<h4>Timetable entries</h4>.*?<thead>(.*?)</thead><tbody>(.*?)</tbody>', sec, re.S)
        if tm:
            has_also = 'Also at' in tm.group(1)
            for row in re.findall(r'<tr[^>]*>(.*?)</tr>', tm.group(2), re.S):
                c = cells(row)
                also = c[4] if has_also else ''
                k, n = (c[0], c[1]), 2
                while k in ent:  # the same stop and direction twice (a circuit: 014 at Ratboř): number the repeats
                    k, n = (c[0], f'{c[1]} #{n}'), n + 1
                ent[k] = (c[2], c[3], also)
        out[m.group(1)] = {'name': head.split(' · ')[0], 'head': head, 'vehicles': int(vm.group(1)) if vm else None,
                           'stations': stations, 'entries': ent}
    return out


def stop_legs(text):
    """the stops of a card's Stations paragraph, one list per direction or leg, without request-stop marks (the game
    has none); 'then the same back' adds the way back"""
    t = re.sub(r'\s*\(x\)', '', text)
    t = re.sub(r'^Stations(,? in order)?:\s*', '', t.strip())
    same_back = bool(re.search(r'then the same back', t))
    t = re.sub(r'(then the same back)\.\s+[A-ZÁ-Ž].*$', r'\1', t)  # a sentence after the list (260 Sp: "All are normal stops") is no stop
    t = re.sub(r',? then the same back\.?|; and again\.?|; and so on\.?', '', t)
    legs = []
    for chunk in re.split(r'\s*(?:Back:|; then |, and back)\s*', t):
        leg = []
        for n in chunk.split(' – '):
            n = re.sub(r'\s*\((?:Os|Sp|R|Ex|IC|EC)\)$', '', n.strip())
            if n.endswith('.') and not re.search(r'\b(?:hl|n|st|zast|nádr|předm|aut)\.$', n):
                n = n[:-1]  # the sentence's full stop, not an abbreviation's
            n = n.replace('hl. n..', 'hl. n.')
            if n:
                leg.append(n)
        if leg:
            legs.append(leg)
    if same_back and legs:
        legs.append(legs[0][::-1])
    return legs


def stop_list(text):
    out = []
    for leg in stop_legs(text):
        out += [n for n in leg if n not in out]
    return out


def entry_diff(old, new):
    """the in-game changes from one card to another, as short list items"""
    ch = []
    for k in sorted(set(old['entries']) | set(new['entries'])):
        a, b = old['entries'].get(k), new['entries'].get(k)
        if a == b:
            continue
        where = f'{k[0]} ({re.sub(r" #\d+$", "", k[1])})'
        if a is None:
            ch.append(f'add timed entry {where}: every {b[0]}, offset {b[1]}' + (f', also at {b[2]}' if b[2] else ''))
        elif b is None:
            ch.append(f'remove the timetable at {where} (was every {a[0]}, offset {a[1]}' + (f', also at {a[2]}' if a[2] else '') + ')')
        else:
            parts = []
            if a[0] != b[0]:
                parts.append(f'every {a[0]} → {b[0]}')
            if a[1] != b[1]:
                parts.append(f'offset {a[1]} → {b[1]}')
            if a[2] != b[2]:
                parts.append(f'also at {a[2] or "none"} → {b[2] or "none"}')
            ch.append(f'{where}: ' + ', '.join(parts))
    # the same station under two spellings (hlavní nádraží / hl. n.) is no change, and a depot is no stop
    real_ = lambda legs: [[n for n in leg if not re.search(r'odstavn|ONJ|Praha Jih', n)] for leg in legs]
    ln = real_(stop_legs(new['stations']))
    spell = {norm(n): n for leg in ln for n in leg}
    lo = [[spell.get(norm(n), n) for n in leg] for leg in real_(stop_legs(old['stations']))]
    shorthand = any(re.match(r'^the .*stations', n) for leg in lo for n in leg)  # an old card that named its stops by another card's
    if lo != ln and not shorthand:
        if len(lo) == len(ln):  # the same legs: compare each direction
            for k, (a, b) in enumerate(zip(lo, ln)):
                if a == b:
                    continue
                where = f'towards {b[-1]}'
                if set(b) - set(a):
                    ch.append(f'stops added ({where}): ' + ', '.join(n for n in b if n not in a))
                if set(a) - set(b):
                    ch.append(f'stops removed ({where}): ' + ', '.join(n for n in a if n not in b))
                if set(a) == set(b):
                    ch.append(f'stop order changed ({where}): ' + ' – '.join(b))
        else:
            so, sn = [list(dict.fromkeys(n for leg in x for n in leg)) for x in (lo, ln)]
            ch.append('route changed: ' + ' / '.join(' – '.join(leg) for leg in ln))
            if set(sn) - set(so):
                ch.append('stops added: ' + ', '.join(n for n in sn if n not in so))
            if set(so) - set(sn):
                ch.append('stops removed: ' + ', '.join(n for n in so if n not in sn))
    if old['vehicles'] != new['vehicles']:
        d = (new['vehicles'] or 0) - (old['vehicles'] or 0)
        ch.append(f'vehicles {old["vehicles"]} → {new["vehicles"]} ({"+" if d > 0 else ""}{d})')
    return ch


# --- build ------------------------------------------------------------------------------------------------------
def build_part(script):
    fd, path = tempfile.mkstemp(suffix='.json')
    os.close(fd)
    env = dict(os.environ, RAIL_YEAR='2027', RAIL_PART=path, PYTHONIOENCODING='utf-8')
    r = subprocess.run([sys.executable, os.path.join(HERE, script + '.py')], env=env, capture_output=True, text=True, encoding='utf-8')
    log = os.path.join(HERE, 'data', '_logs', script + '.txt')
    os.makedirs(os.path.dirname(log), exist_ok=True)
    open(log, 'w', encoding='utf-8').write(r.stdout + r.stderr)
    if r.returncode:
        sys.exit(f'{script} failed (log {log}):\n' + (r.stderr or r.stdout)[-3000:])
    part = json.load(open(path, encoding='utf-8'))
    os.remove(path)
    return part


def page(key, built_parts, changes):
    S = SHEETS[key]
    css = open(os.path.join(ROOT, 'archive', 'Local Trains 010 062 064 260.html'), encoding='utf-8').read()
    css = css[css.index('<style>'):css.index('</style>') + len('</style>')]
    h = [f'<title>{e(S["title"])}</title>', css, '<main>', f'<h1>{e(S["title"])}</h1>',
         f'<p>{e(S["covers"])} Real times from the national timetable JR2027, valid from 13 December 2026, for trains '
         f'that run every workday ({DAY}).</p>',
         '<p><b>Typing the values.</b> Each timed stop gets Departure every, Offset and, where shown, Also at. Odd hours '
         'come first: offset = (time − 60) mod interval, so with every 120 offset 4 is L:04 and offset 64 is S:04. '
         'Stations keep the real minute (no loop rule on rail). Leave up to: 30 min on lines every 120 or more, '
         'automatic on the others.</p>',
         boards.CSS + f'<!--lineno--><p>{boards.HOW}</p><!--/lineno-->',
         ('<p><b>When you build on beyond your track:</b> the whole line has a card on another page: '
          + ', '.join(f'{n} to {to} on <a href="/sheet/{sl}" target="_top">{e(pg)}</a>' for n, to, pg, sl in S['full']) + '.</p>') if S.get('full') else '',
         '<p class="small muted">L = odd hours, S = even hours. (x) = request stop. '
         '<span class="wait">Highlighted</span> rows are timed stops with a longer stay. Vehicles = round trip ÷ interval.</p>']
    nav = ['<a href="#changes">In the game</a>', '<a href="#vehicles">Vehicles</a>', '<a href="#works">Works in 2027</a>']
    for i, (p, (script, title, intro, olds)) in enumerate(zip(built_parts, S['parts'])):
        nav.append(f'<a href="#part-{i + 1}">{e(title)}</a>')
    h.append('<nav>' + ''.join(nav) + '</nav>')
    # in-game change list
    h.append('<h2 id="changes">In the game: changes from the 2026 sheets</h2>')
    if not changes['lines'] and not changes['gone'] and not DELETE.get(key):
        h.append('<p>Nothing on this sheet is built yet: every line is new.</p>')
    else:
        rows = []
        for c in changes['lines']:
            if c['status'] == 'new' and 'save' not in c:
                continue
            if 'save' in c:  # what to type: the save's values → the card's
                todo = (c['save_items'] or ['matches the save, nothing to type']) + [f'({n})' for n in c.get('save_notes', [])]
                frm = f'in the save as {c["save"]}' + (f'; from {c["from"]}' if c['from'] else '')
            else:
                todo = c['items'] or ['no change']
                frm = c['from']
            if len(todo) == 1:
                rows.append(f'<li><a href="#{c["id"]}"><b>{e(c["name"])}</b></a> ({e(frm)}): {e(todo[0])}</li>')
            else:
                rows.append(f'<li><a href="#{c["id"]}"><b>{e(c["name"])}</b></a> ({e(frm)}):<ul>' + ''.join(f'<li>{e(x)}</li>' for x in todo) + '</ul></li>')
        for g in changes['gone']:
            rows.append(f'<li><b>{e(g["name"])}</b> ({e(g["from"])}): {e(g["todo"])}</li>')
        for lid, why in DELETE.get(key, {}).items():
            nm = SAVE_LINES.get(str(lid), {}).get('name', f'line {lid}')
            rows.append(f'<li><b>{e(nm)}</b> (in the save): delete the line. {e(why)}</li>')
        new = [c for c in changes['lines'] if c['status'] == 'new' and 'save' not in c]
        h.append('<p class="small muted">Lines in the game: what to type, compared with your save of 28 December 2026. Each card below has the full values.</p>')
        h.append('<ul>' + ''.join(rows) + '</ul>')
        if new:
            h.append('<p><b>New lines to build:</b> ' + ', '.join(f'<a href="#{c["id"]}">{e(c["name"])}</a>' for c in new) + '.</p>')
    rz = [(x['id'], x['name']) for p in built_parts for x in p['lines'] if boards.formations(x['id'])]
    if rz:
        h.append('<p><b>Řazení changes</b> (trains in your save whose formation or number is different in the 2027 timetable), listed on the cards: ' + ', '.join(f'<a href="#{i}">{e(n)}</a>' for i, n in rz) + '.</p>')
    # vehicles
    rows, tot = '', 0
    for p, (script, title, intro, olds) in zip(built_parts, S['parts']):
        sub = 0
        for x in p['lines']:
            vc = f'({x["vehicles"]}, {e(x["temporary"])})' if x.get('temporary') else x['vehicles']
            rows += (f'<tr><td><a href="#{x["id"]}">{e(x["name"])}</a></td><td>{e(x["A"])} – {e(x["B"])}</td>'
                     f'<td class="n">{x["every"]}</td><td class="n">{x["cycle"] // 60} h' + (f' {x["cycle"] % 60} min' if x['cycle'] % 60 else '') +
                     f'</td><td class="n">{vc}</td></tr>')
            sub += 0 if x.get('temporary') else x['vehicles']
        rows += f'<tr class="total"><td colspan="4">{e(title)}</td><td class="n">{sub}</td></tr>'
        tot += sub
    h.append('<h2 id="vehicles">Vehicles</h2><div class="scroll"><table><thead><tr><th>Line</th><th>Route</th><th class="n">Every</th>'
             '<th class="n">Round trip</th><th class="n">Vehicles</th></tr></thead>'
             f'<tbody>{rows}<tr class="total"><td colspan="4">All lines</td><td class="n">{tot}</td></tr></tbody></table></div>')
    wk = works_2027.block({x['id']: (x['name'], '#' + x['id']) for p in built_parts for x in p['lines']})
    if wk:
        h.append('<h2 id="works">Works in 2027</h2>' + wk)
    # parts
    for i, (p, (script, title, intro, olds)) in enumerate(zip(built_parts, S['parts'])):
        h.append(f'<h2 id="part-{i + 1}">{e(title)}</h2>' + (f'<p>{e(intro)}</p>' if intro else ''))
        h.append(boards.insert(p['areas_html']))
        h.append(f'<h2 id="coverage-{i + 1}">{e(title)}: every workday train on these lines</h2>'
                 '<div class="scroll"><table><thead><tr><th>Stretch</th><th class="n">Trains</th><th>Real ends</th><th>In the game</th></tr></thead>'
                 f'<tbody>{p["coverage_rows"]}</tbody></table></div>')
        h.append(f'<h2 id="notmodelled-{i + 1}">{e(title)}: not modelled</h2><ul>{p["not_modelled_html"]}</ul>')
    h.append('</main>')
    return '\n'.join(h)


def board_items(part, cid):
    """the Board tab entries of one card (boards.py), for the change list"""
    return boards.typed({i: s for i, _, s in boards.sections(part['areas_html'])}[cid], cid)


def changes_for(key, built_parts, new_cards):
    """change list of one sheet: every new card against the old built card it continues"""
    S = SHEETS[key]
    old_pages = {}

    def old_card(ref):
        f, cid = ref.split('#')
        if f not in old_pages:
            old_pages[f] = cards(open(old_path(f), encoding='utf-8').read())
        return old_pages[f].get(cid)
    lines, used = [], set()
    names = [x['name'] for p in built_parts for x in p['lines']]
    for p, (script, title, intro, olds) in zip(built_parts, S['parts']):
        for x in p['lines']:
            if names.count(x['name']) > 1:  # two cards with one name (R9 and its branch): add the route
                x = dict(x, name=f"{x['name']} {x['A']} – {x['B']}")
            refs = OLD.get(x['id'])
            if refs is None:
                refs = [f'{f}#{x["id"]}' for f in olds if x['id'] in BUILT.get(f, {}).get('built', {})][:1]
            refs = [r for r in refs if r.split('#')[1] in BUILT.get(r.split('#')[0], {}).get('built', {})]
            nc = new_cards[x['id']]
            if not refs:
                rec = {'id': x['id'], 'name': x['name'], 'status': 'new', 'items': [], 'from': ''}
                if x['id'] in SAVE:  # not from a sheet, but a line of that name is in the save (built by hand)
                    rec['save'], rec['save_items'], rec['save_notes'] = save_check(nc, SAVE[x['id']], KEEP.get(x['id']))
                    rec['save_items'] += board_items(p, x['id'])
                lines.append(rec)
                continue
            items = []
            for r in refs:
                oc = old_card(r)
                if oc is None:
                    sys.exit(f'old card {r} not found')
                d = entry_diff(oc, nc)
                if len(refs) > 1:
                    d = [f'from {oc["name"]}: ' + x_ for x_ in d] if d else []
                items += d
                used.add(r)
            src = ', '.join(f'{old_card(r)["name"]} on {r.split("#")[0][:-5]}' for r in refs)
            rec = {'id': x['id'], 'name': x['name'], 'status': 'changed' if items else 'same', 'items': items,
                   'from': src, 'refs': refs}
            if x['id'] in SAVE:
                rec['save'], rec['save_items'], rec['save_notes'] = save_check(nc, SAVE[x['id']], KEEP.get(x['id']))
                # the save check compares stops without direction: a route change in one direction (R49 back via
                # Praha-Malešice instead of Praha hl. n.) only shows in the card diff, so carry it over
                route = [i for i in items if i.startswith(('stops added (', 'stops removed (', 'stop order changed (', 'route changed'))]
                direct = save_route(nc, SAVE[x['id']])
                if direct is not None:  # the save itself says what is missing
                    rec['save_items'] = [i for i in rec['save_items'] if not i.startswith(('stops on the card that the save line lacks', 'stops in the save line that the card lacks'))]
                    route = direct
                rest = [i for i in rec['save_items'] if i not in route]
                if route:  # the per-direction list replaces the direction-blind one
                    rest = [i for i in rest if not i.startswith(('stops on the card that the save line lacks', 'stops in the save line that the card lacks'))]
                rec['save_items'] = route + rest
            rec['save_items'] = rec.get('save_items', []) + board_items(p, x['id']) if x['id'] in SAVE else []
            rec['save_items'] = [SAY.get(x['id'], {}).get(i, i) for i in rec['save_items']]
            if x['id'] in SAVE and x['id'] in UNITS:
                obj, todo_ = UNITS[x['id']]
                have_ = ' | '.join(SAVE_LINES.get(str(l), {}).get('units', '') for l in SAVE[x['id']]).split(' | ')
                rec['save_items'] += [todo_] if any(u and obj not in u for u in have_) else []
            if x['id'] in STEPS and rec.get('save') == STEPS[x['id']]['save']:
                rec['save_items'], rec['save_notes'], rec['status'] = list(STEPS[x['id']]['items']), [], 'changed'
            lines.append(rec)
    gone = []
    for ref, (sk, todo) in GONE.items():
        if sk != key:
            continue
        oc = old_card(ref)
        gone.append({'ref': ref, 'name': oc['name'] if oc else ref, 'from': ref.split('#')[0][:-5], 'todo': todo})
        used.add(ref)
    return {'lines': lines, 'gone': gone, 'used': sorted(used)}


def main():
    if sys.argv[1] == 'part':  # preview one part with its change list: _logs/<script>.html (nothing else is written)
        script = sys.argv[2]
        key = next(k for k, S in SHEETS.items() if any(p[0] == script for p in S['parts']))
        SHEETS[key]['parts'] = [p for p in SHEETS[key]['parts'] if p[0] == script]
        bp = [build_part(script)]
        ch = changes_for(key, bp, cards(page(key, bp, {'lines': [], 'gone': []})))
        ch['gone'] = [g for g in ch['gone'] if any(g['ref'].split('#')[0] in p[3] for p in SHEETS[key]['parts'])]
        open(os.path.join(HERE, 'data', '_logs', script + '.html'), 'w', encoding='utf-8').write(page(key, bp, ch))
        for c in ch['lines']:
            print(f"  {c['status']:7} {c['name']:28} from {c['from']}: {'; '.join(c['items'])}")
            if 'save' in c:
                print(f"          save {c['save']}: {'; '.join(c['save_items']) or 'matches'}")
        for g in ch['gone']:
            print(f"  gone    {g['name']:28} {g['todo']}")
        print('preview', os.path.join(HERE, 'data', '_logs', script + '.html'), '| log', os.path.join(HERE, 'data', '_logs', script + '.txt'))
        return
    keys = ['pid', 'odis', 'long'] if sys.argv[1] == 'all' else [sys.argv[1]]
    used_all, ids_all = set(), {}
    for key in keys:
        S = SHEETS[key]
        built_parts = [build_part(script) for script, *_ in S['parts']]
        ids = [x['id'] for p in built_parts for x in p['lines']]
        dup = {i for i in ids if ids.count(i) > 1}
        assert not dup, f'card ids used twice on {S["out"]}: {dup}'
        for i in ids:
            assert i not in ids_all, f'card id {i} on {S["out"]} and {ids_all[i]}'
            ids_all[i] = S['out']
        # the new cards as the page shows them (the same parser as for the old pages)
        draft = page(key, built_parts, {'lines': [], 'gone': []})
        new_cards = cards(draft)
        ch = changes_for(key, built_parts, new_cards)
        used_all |= set(ch['used'])
        out = os.path.join(ROOT, S['out'])
        text = page(key, built_parts, ch)
        for attempt in range(5):  # OneDrive can time out on a write and leave the sheet empty, and other pages are built from it
            try:
                open(out, 'w', encoding='utf-8').write(text)
                break
            except OSError:
                if attempt == 4:
                    raise
                time.sleep(3)
        # per new card: the old built mark it carries, and whether the owner has something to type (sheet change or
        # save differs). tools/carry-rail-marks.mjs in the repo reads this (from the mirror) to carry the marks.
        carry = {'sheet': S['out'], 'cards': {c['id']: {'name': c['name'], 'from': c['refs'],
                                                     # the save is the state of the game: when a card has save
                                                     # lines, only a difference from them leaves something to type
                                                     'pending': bool(boards.formations(c['id'])) or (bool(c.get('save_items')) if 'save' in c else bool(c['items']))}
                                              for c in ch['lines'] if c.get('refs')},
                 'gone': {g['ref']: g['todo'] for g in ch['gone']}}
        os.makedirs(os.path.join(HERE, 'jr27_changes'), exist_ok=True)
        json.dump(carry, open(os.path.join(HERE, 'jr27_changes', key + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        json.dump(ch, open(os.path.join(HERE, 'data', '_logs', key + '.changes.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        n = sum(x['vehicles'] for p in built_parts for x in p['lines'] if not x.get('temporary'))
        print(f'wrote {out}: {len(ids)} lines, {n} vehicles')
        for c in ch['lines']:
            print(f"  {c['status']:7} {c['name']:28} sheet: {'; '.join(c['items'])[:300]}")
            if 'save' in c:
                print(f"          save {c['save']}: {'; '.join(c['save_items']) or 'matches'}")
        for g in ch['gone']:
            print(f"  gone    {g['name']:28} {g['todo']}")
        # same minute, same stop, same direction across the whole sheet (4-hour cycle)
        seen = {}
        for p in built_parts:
            for x in p['lines']:
                if x.get('temporary'):
                    continue
                for t in x['entries']:
                    for o_ in [t['off']] + t['also']:
                        for k in range(240 // x['every'] if x['every'] <= 240 else 1):
                            seen.setdefault((t['stop'], t['dir'], (o_ + k * x['every']) % 240), set()).add(x.get('group', x['name']))
        clash = {k: v for k, v in seen.items() if len(v) > 1}
        print('  same stop, direction and minute:', clash or 'none')
    if sys.argv[1] == 'all':
        missing = [f'{f}#{i}' for f, v in BUILT.items() if not v.get('whole') for i in v['built'] if f'{f}#{i}' not in used_all]
        if missing:
            sys.exit('built 2026 cards on no new card and not in "gone": ' + ', '.join(missing))
        print('every built 2026 card is on a new card or listed as gone')


if __name__ == '__main__':
    main()
