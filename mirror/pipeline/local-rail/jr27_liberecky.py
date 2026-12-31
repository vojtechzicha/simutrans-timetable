"""Shared part of the train cards of the Liberecký kraj pages (28 Dec 2026): jr27_liberecko.py, jr27_jablonecko.py, jr27_ceskolipsko.py and jr27_semilsko.py (the city page
liberec has no train cards). JR2027, Mon–Fri 11–15 Jan 2027; the game as it was on 28 Dec 2026 (data/raw/save/2026-12-28/full_export.json, read directly; the lines of this
kraj are the same as on 22 Dec).

Copied from jr27_vysocina.py (nothing is imported from it: importing it would turn on its altered legs).
- load(): the shared loader, the trains of the kraj that run on Tuesday 12 January but not on all five days (tuesday()), and the made-up or altered legs of the pages (MAKE).
- with_stops(): a real train that also calls at stations where the other trains of its line do (untimed, at the minute it passes). part(), joined(): pieces of real trains as legs.
- build_line(): the shared builder's line plus real_nums, stay (an entry's own words), slots, entry_every.
- of a card's line: tracks, type, terminal, couples ({(stop, offset) or (stop, offset, next stop): (line, max wait)}), slots, stations, typed_legs as in jr27_vysocina.py; works: one sentence on a closure in 2027.
- game: {'line': save line id, 'keep': ..., 'waypoints_out': [numbers in the game]} or {'new': words, 'type_it': True, 'after': words}.
- check_kraj(): every workday train that stops in the kraj or has one of our line codes (OWN) is on exactly one page: on one of these, on a page of a neighbour (the train
  numbers are read from the pages' own 'Real workday trains' lists), or left out with a reason.
- changes(): the save's line against the card, entry by entry along the round; the minimum load goes from every entry that has one.
- main(): checks, summary, change lists, and kraj/data/<page>_rail.json with 'sections' (unmodelled, to_check, works, references, delete), 'changes' and 'gone'.

python3 jr27_<page>.py                 checks and the summary          --write     also writes the part
python3 jr27_<page>.py --changes       the change lists                python3 jr27_liberecky.py --inventory    every train of the kraj with its decision
"""
import collections
import datetime as dt
import json
import os
import re
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_012_014_235 as base  # noqa: E402
import build_trains as bt  # noqa: E402

PAGES = ['liberecko', 'jablonecko', 'ceskolipsko', 'semilsko']
NAME = {'liberecko': 'Liberecko · Frýdlantsko', 'jablonecko': 'Jablonecko', 'ceskolipsko': 'Českolipsko', 'semilsko': 'Semilsko'}
MODULE = {p: 'jr27_' + p for p in PAGES}
DATA = os.path.join(HERE, '..', 'kraj', 'data')

base.FULL.update({
    'Frýdlant v Č.': 'Frýdlant v Čechách', 'Nové Město p.Sm.': 'Nové Město pod Smrkem', 'Bílý Potok p.Sm.': 'Bílý Potok pod Smrkem', 'Rychnov u Jabl.n.N.': 'Rychnov u Jablonce nad Nisou',
    'Jablonec n.N. dol.n.': 'Jablonec nad Nisou dolní nádraží', 'Szkl. Poręba Huta': 'Szklarska Poręba Huta', 'Szkl. Poręba Górna': 'Szklarska Poręba Górna',
    'Grossschönau/S.': 'Großschönau', 'Mittelherwigsdorf/S.': 'Mittelherwigsdorf', 'Varnsdorf - pivovar Kocour': 'Varnsdorf-pivovar Kocour', 'Benešov n.Pl.': 'Benešov nad Ploučnicí',
    'Ústí n. L. hl. n.': 'Ústí nad Labem hl. n.', 'Hradec Král. hl. n.': 'Hradec Králové hl. n.', 'Pardubice-Rosice n.L.': 'Pardubice-Rosice nad Labem', 'Litoměřice hor.n.': 'Litoměřice horní nádraží',
    'Mikulášovice dol. n.': 'Mikulášovice dolní nádraží',
})
base.CATS.update({'50': 'EC', '63': 'IC', '69': 'Ex', '94': 'SC', '209': 'rj', '9003': 'LE', '9004': 'RJ', '70': 'EN'})
LEAVE = 'Leave up to: 30 min on every timed entry.'
AUTO = 'Leave up to: automatic.'
ASIS = 'Leave up to: as in your game.'  # a built line that runs on time: nothing to type for it (kb/rules/in-game.md: fewest moves)
MORE = 'Leave up to: 30 min on the new entries; those you have stay as they are.'  # the full line of a card with a built part
V840 = 'Vehicles: one ČD 840 RegioSpider in the colours of the Liberecký kraj (libereckykraj).'
V8413 = 'Vehicles: one ČD 841.3 RegioSpider in the colours of the Liberecký kraj (VZ-CeskeDrahy-841_3-libereckykraj).'          # L6, L62, L61: in service there since December 2026; the object since 28 Dec 2026
V642 = 'Vehicles: one trilex 642 Desiro: 642A + 642B.'

# --- the save of 28 Dec 2026 ----------------------------------------------------------------------------------------
STOP_TYPE = {0: 'regular', 1: 'terminal', 2: 'all_off', 3: 'only_load', 4: 'only_unload', 5: 'hold'}  # compared with the Olomoucký extract of the same export


def read_save():
    """rail lines, their entries and every station's rail tracks, in the shape of the Olomoucký .tsv files"""
    d = json.load(open(os.path.join(HERE, 'data', 'raw', 'save', '2026-12-28', 'full_export.json'), encoding='utf-8'))
    stops, names = {s['id']: s for s in d['stops']}, {l['id']: l['name'] for l in d['lines']}
    lines, ent, plat = {}, {}, {}
    for l in d['lines']:
        if l['type'] != 'rail':
            continue
        i = str(l['id'])
        lines[i] = {'line_id': i, 'name': l['name'], 'convoy_count': str(len(l['convoy_ids']))}
        for n, q in enumerate(l['schedule']['entries']):
            xy, h, on = q['pos'], stops.get(q['halt_id']), q['departure_interval']
            ent.setdefault(i, []).append({
                'line_id': i, 'entry': str(n), 'stop': h['name'] if h else f"[waypoint {xy['x']},{xy['y']}]", 'x': str(xy['x']), 'y': str(xy['y']), 'platform': q['platform'] or '',
                'stop_type': STOP_TYPE[q['stop_type']], 'every_min': str(on) if on else '', 'offset_min': str(q['departure_offset']) if on else '',
                'also_at_min': ','.join(str(a) for a in q['departure_offsets'] if a != q['departure_offset']) if on else '',
                'departure_window_min': '' if q['departure_window'] is None else str(q['departure_window']), 'min_loading_pct': str(q['minimum_loading']),
                'couple_line_id': '' if q['couple_line_id'] is None else str(q['couple_line_id']), 'couple_line_name': names.get(q['couple_line_id'], ''),
                'couple_max_wait_min': str(q['couple_max_wait'])})
        ent.setdefault(i, [])
    for s in d['stops']:
        if 'rail' in s['station_types']:
            for p in s['platforms']:
                if p['kind'] == 'track':
                    plat.setdefault(s['name'], []).append((p['number'], sorted((t['x'], t['y']) for t in p['tiles'])))
    return lines, ent, plat


SAVE_LINES, SAVE_ENT, SAVE_PLAT = read_save()
bt.SAVE_LINES, bt.SAVE_ENT = SAVE_LINES, SAVE_ENT
_norm, _norms = bt.norm, bt.norms


def _fix(n):  # 'Moravský Písek [S9, R13, S61> <330,342>': a bracket the save never closes
    return re.sub(r'\[[^\]\[]*?>', ' ', n)


bt.norm = lambda n: _norm(_fix(n))
bt.norms = lambda n: _norms(_fix(n))
SAME = {}  # the timetable's name -> the save's


def key(n):
    return bt.norm(SAME.get(n, n))


def in_save(n):
    return bool(platforms(n))


# --- the data and the altered legs ----------------------------------------------------------------------------------
_load = base.load
_CACHE = []
MAKE = []  # functions of the pages that add their made-up legs: f(by, wd)


def _st(name, arr, dep, **kw):
    return dict({'name': name, 'arr': arr, 'dep': dep, 'req': False}, **kw)


def shifted(rec, m, num=None):
    """a train m minutes later"""
    return dict(rec, num=num or rec['num'], raw=[], stops=[dict(s, arr=None if s['arr'] is None else s['arr'] + m, dep=None if s['dep'] is None else s['dep'] + m) for s in rec['stops']])


def depot(by, key_, a, b, t_a=None, t_b=None, minutes=15):
    """an empty run a -> b as on the R9 / R19 cards: give t_a (departure at a) or t_b (arrival at b)"""
    t_a = t_b - minutes if t_a is None else t_a
    by[key_] = {'num': key_, 'svc': None, 'all5': True, 'depot': True, 'raw': [], 'stops': [_st(a, None, t_a), _st(b, t_a + minutes, None)]}


def at(by, num, name, kind='dep'):
    """a stop's time on a train"""
    q = next(q for q in by[num]['stops'] if q['name'] == name)
    return q[kind] if q[kind] is not None else q['arr' if kind == 'dep' else 'dep']


def with_stops(rec, *names, num=None):
    """the train rec, also calling at these stations at the minute it passes them (0 min, a request stop): its line's other trains stop there"""
    st = [dict(s) for s in rec['stops']]
    for n in names:
        assert n not in {s['name'] for s in st}, (rec['num'], n, 'is a stop already')
        l = next(l for l in rec['raw'] if base.full(l['name']) == n)
        t = l.get('dep') if l.get('dep') is not None else l['arr']
        k = next(i for i, s in enumerate(st) if (s['arr'] if s['arr'] is not None else s['dep']) > t)
        st.insert(k, _st(n, t, t, req=True))
    return dict(rec, num=num or rec['num'] + '+', stops=st)


def there_and_back(*ways):
    """the Stations sentence of a round that goes out and back several ways: ((legs of the first way out), (legs back), ...) by number; every way back has to be the way out turned round"""
    def words(legs):
        def stops(ks):
            st = []
            for k_ in ks:
                st += [(z['name'], z['req']) for z in legs[k_]['stops']][1 if st else 0:]
            return st
        out = []
        for there, back in ways:
            a, b = stops(there), stops(back)
            assert [n for n, _ in a] == [n for n, _ in b][::-1], (a, b)
            out.append(' – '.join(n + (' (x)' if r else '') for n, r in a) + ', and back')
        return '; then '.join(out) + '; and again.'
    return words


def later(rec, start, end, m, num):
    """the train rec leaving start m minutes later and reaching end m minutes later; its longer stay at end takes it up"""
    def move(rows, name):
        out, on = [], False
        for z in rows:
            z, n = dict(z), name(z)
            if on and z.get('arr') is not None:
                z['arr'] += m
            if n == end:
                on = False
            if n == start:
                on = True
            if on and z.get('dep') is not None:
                z['dep'] += m
            out.append(z)
        return out
    st = move(rec['stops'], lambda z: z['name'])
    assert all(b['arr'] > a['dep'] >= (a['arr'] if a['arr'] is not None else 0) for a, b in zip(st, st[1:])), (rec['num'], num)
    return dict(rec, num=num, raw=move(rec['raw'], lambda z: base.full(z['name'])), stops=st)


def _shift(rows, m):
    return [dict(l, arr=None if l.get('arr') is None else l['arr'] + m, dep=None if l.get('dep') is None else l['dep'] + m) for l in rows]


def part(rec, a, b, m=0, num=None):
    """the train rec from a to b, m minutes later"""
    def cut(rows, name):
        n = [name(z) for z in rows]
        return [dict(z) for z in rows[n.index(a):n.index(b) + 1]]
    r = dict(rec, num=num or rec['num'], stops=_shift(cut(rec['stops'], lambda z: z['name']), m), raw=_shift(cut(rec['raw'], lambda z: base.full(z['name'])), m))
    r['stops'][0]['arr'] = r['stops'][-1]['dep'] = None
    return r


def joined(num, *recs):
    """pieces one after the other as one leg: the station where they meet once, with the arrival of the first and the departure of the second"""
    st, raw = [dict(s) for s in recs[0]['stops']], [dict(z) for z in recs[0]['raw']]
    for r in recs[1:]:
        assert st[-1]['name'] == r['stops'][0]['name'] and r['stops'][0]['dep'] >= st[-1]['arr'], (num, st[-1], r['stops'][0])
        st[-1]['dep'] = raw[-1]['dep'] = r['stops'][0]['dep']
        st += [dict(s) for s in r['stops'][1:]]
        raw += [dict(z) for z in r['raw'][1:]]
    return dict(recs[0], num=num, raw=raw, stops=st)


DAY = dt.date(2027, 1, 12)


def tuesday(by, wd):
    """the trains of the kraj that run on the design day but not on all five days (the 23:35 trains, Monday to Thursday): the shared loader leaves them out without a word"""
    have = {r['num'] for r in wd}
    for t in json.load(open(base.TRAINS, encoding='utf-8')):
        st = [l for l in t['locs'] if base.PA & set(l['act'])]
        if len(st) < 2 or st[0]['num'] in have or not base.runs(t, DAY) or not (KRAJ & {base.full(l['name']) for l in st} or st[0]['svc'] in OWN):
            continue
        rec = base.record(t, False)
        by[rec['num']] = rec
        wd.append(rec)
        have.add(rec['num'])


def load():
    if _CACHE:
        return _CACHE[0]
    by, wd = _load()
    wd = [r for r in wd if r['stops']]
    tuesday(by, wd)
    for f in MAKE:
        f(by, wd)
    _CACHE.append((by, wd))
    return by, wd


base.load = load

# --- the builder ------------------------------------------------------------------------------------------------------
_build_line = base.build_line


def _hours(t):
    """'terminus, 324 min' -> 'terminus, 5 h 24 min'"""
    return re.sub(r'(?<![\d:–] )(?<![\d:])\b(\d{2,4}) min', lambda m: m.group(0) if int(m.group(1)) < 60 else f'{int(m.group(1)) // 60} h' + (f' {int(m.group(1)) % 60:02d} min' if int(m.group(1)) % 60 else ''), t)


def build_line(L, by, wd):
    x = _build_line(L, by, wd)
    if L.get('real_nums'):
        x['real'] = [(o, d, sorted((by[n] for n in nums.split()), key=lambda r: r['stops'][0]['dep'])) for o, d, nums in L['real_nums']]
    keep = []
    seen = collections.Counter()
    for e in x['entries']:
        k = (e['stop'], e['dir'])
        seen[k] += 1
        if k in L.get('slots', {}):  # several departures of one entry that are not a round interval apart
            if seen[k] > 1:
                continue
            sl, e['real'] = L['slots'][k]
            e['off'], e['also'] = sl[0], sl[1:]
        if k in L.get('entry_every', {}):  # an entry with an interval of its own (M2 at Olomouc: :31 and :34 in turn)
            e['every'], e['off'], e['also'], e['real'] = L['entry_every'][k]
        lab = L.get('stay', {}).get(k + (seen[k],)) or L.get('stay', {}).get(k)
        if lab == '-':  # an entry the design leaves without a timetable
            continue
        if lab:
            e['stay'] = lab.replace('{}', e['stay'])
        keep.append(e)
    for e in keep:
        e['stay'] = _hours(e['stay'])
    x['entries'] = keep
    x['timed'] = {e['stop'] for e in keep}
    x['vehicles'] *= L.get('loops', 1)  # units that each keep to a round of their own, with the other slots of the same entries (V22)
    return x


base.build_line = build_line
_page = base.page


def page(lines, **kw):
    # a line whose entries have several departures (slots) gets the Also at column
    h = _page([dict(x, L=dict(x['L'], also=[0] * max(len(e['also']) for e in x['entries']))) if x['L'].get('slots') and not x['L'].get('also') else x for x in lines], **kw)
    h = h.replace('so 1 vehicles)', 'so 1 vehicle)').replace('hl. n..</p>', 'hl. n.</p>')
    h = re.sub(r'\n?<p class="small muted">Real workday trains\. </p>', '', h)  # built parts: their trains are on the full card
    for x in lines:
        for e in x['entries']:
            if e.get('every'):  # its own interval in the row
                a = f'<tr><td>{base.e(e["stop"])}</td><td>{base.e(e["dir"])}</td>'
                old = f'{a}<td class="n">{x["L"]["every"]}</td><td class="n">{e["off"]}</td>'
                i = h.index(old, h.index(f'<h3 id="{x["L"]["id"]}">'))
                also = f', also at {", ".join(str(z) for z in e["also"])}' if e['also'] else ''
                h = h[:i] + f'{a}<td class="n">{e["every"]}</td><td class="n">{e["off"]}{also}</td>' + h[i + len(old):]
    for x in lines:  # a real train that comes from beyond: its minute at the line's own first station, not where it started
        for o, de, rs in x['real']:
            for r in rs:
                q = next((q for q in r['stops'][1:] if q['name'] == o and q['dep'] is not None), None)
                if q and not x['L'].get('cut_at'):
                    i = h.index(f'<h3 id="{x["L"]["id"]}">')
                    old = f'{base.hm(r["stops"][0]["dep"])} ({base.cat_of(r, x["L"])} {r["num"]}, from'
                    i = h.index(old, i)
                    h = h[:i] + f'{base.hm(q["dep"])} ({base.cat_of(r, x["L"])} {r["num"]}, from' + h[i + len(old):]
    for x in lines:  # a real train that differs from the line at both ends: the shared builder names only where it starts
        for o, de, rs in x['real']:
            for r in rs:
                ro, rd = r['stops'][0]['name'], r['stops'][-1]['name']
                if ro != o and rd != de and not x['L'].get('cut_at'):
                    i = h.index(f'<h3 id="{x["L"]["id"]}">')
                    old = f' {r["num"]}, from {base.e(ro)})'
                    i = h.index(old, i)
                    h = h[:i] + f'{old[:-1]} to {base.e(rd)})' + h[i + len(old):]
    for x in lines:  # a line whose round has the same way several times: its own words for the stations
        t = x['L'].get('stations')
        if callable(t):  # made from the legs (there_and_back)
            t = t(x['legs'])
        if t:
            i = h.index(f'<h3 id="{x["L"]["id"]}">')
            a = h.index('<p class="stations">', i)
            h = h[:a] + f'<p class="stations"><b>Stations:</b> {base.e(t)}' + h[h.index('</p>', a):]
    return h


base.page = page


class _All(set):
    """the stretch inventory of the shared builder is replaced by check_kraj(), train by train"""
    def __contains__(self, x):
        return True


# --- the kraj's stations ----------------------------------------------------------------------------------------------
OKRES = {  # the kraj's stations with a workday train, by page
    'liberecko': set('''Liberec|Machnín|Machnín hrad|Chrastava-Andělská Hora|Chrastava|Bílý Kostel nad Nisou|Chotyně|Hrádek nad Nisou|Stráž nad Nisou|Krásná Studánka|Mníšek u Liberce|Oldřichov v Hájích|Raspenava|Frýdlant v Čechách|Minkovice|Višňová|Filipovka|Černousy|Frýdlant v Čechách předměstí|Krásný Les bažantnice|Krásný Les|Řasnice|Řasnice zastávka|Hajniště|Nové Město pod Smrkem|Luh pod Smrkem|Lužec pod Smrkem|Hejnice|Bílý Potok pod Smrkem|Liberec-Rochlice|Vesec u Liberce|Vratislavice nad Nisou|Proseč nad Nisou|Liberec-Horní Růžodol|Ostašov|Karlov pod Ještědem|Kryštofovo Údolí|Novina|Křižany|Zdislava|Rynoltice|Lvová|Jablonné v Podještědí|Pilínkov|Jeřmanice|Hodkovice nad Mohelkou|Sedlejovice|Sychrov|Příšovice'''.split('|')),
    'jablonecko': set('''Jablonec nad Nisou dolní nádraží|Jablonec nad Nisou|Jablonec nad Nisou centrum|Jablonec nad Nisou zastávka|Nová Ves nad Nisou|Jablonecké Paseky|Lučany nad Nisou|Smržovka|Smržovka-Luční|Smržovka střed|Smržovka dolní nádraží|Tanvald zastávka|Tanvald|Desná|Desná-Riedlova vila|Dolní Polubný|Desná-Pustinská|Kořenov zastávka|Kořenov|Harrachov|Jiřetín pod Bukovou|Tanvaldský Špičák|Antonínov|Josefův Důl|Velké Hamry město|Velké Hamry|Plavy|Návarov|Jesenný|Rádlo|Rychnov u Jablonce nad Nisou|Malá Skála|Líšný|Železný Brod'''.split('|')),
    'ceskolipsko': set('''Velký Valtinov|Brniště|Velký Grunov|Pertoltice pod Ralskem|Mimoň|Zákupy-Božíkov|Vlčí Důl-Dobranov|Česká Lípa hl. n.|Česká Lípa střelnice|Česká Lípa-Holý vrch|Stružnice|Horní Police|Žandov|Skalice u České Lípy|Nový Bor|Svor|Nová Huť v Lužických horách|Srní u České Lípy|Jestřebí|Staré Splavy|Doksy|Okna|Bezděz|Zahrádky u České Lípy|Stvolínky|Kravaře v Čechách|Blíževedly'''.split('|')),
    'semilsko': set('''Turnov|Turnov město|Doubí u Turnova|Dolánky|Spálov|Semily|Nedvězí|Košťálov|Libštát|Levínská Olešnice|Horka u Staré Paky|Hrubá Skála|Karlovice-Sedmihorky|Ktová|Borek pod Troskami|Rovensko pod Troskami|Tample|Roztoky u Jilemnice|Martinice v Krkonoších|Jilemnice|Hrabačov|Víchová nad Jizerou|Horní Sytová|Poniklá|Poniklá zastávka|Jablonec nad Jizerou-Hradsko|Jablonec nad Jizerou|Lomnice nad Popelkou|Nová Ves nad Popelkou'''.split('|')),
}
KRAJ = set().union(*OKRES.values())
OWN = {'5007', '5902', '5006', '5061', '5062', '5001', '5012', '5018', '5031', '21', '5002', '94', '5004', '22', '5003', '5009'}  # the line codes of our cards: every train of them is decided here
# --- the other pages: which trains they have --------------------------------------------------------------------------
PAGES_OF_OTHERS = {'hradecko-jicinsko': 'Hradecko · Jičínsko', 'trutnovsko': 'Trutnovsko', 'r14': 'Trutnovsko', 'mladoboleslavsko': 'Mladoboleslavsko', 'litomericko': 'Litoměřicko'}


def _numbers(html_):
    """{card id: {train numbers}} from the 'Real workday trains' lists of a page's cards"""
    out = {}
    heads = list(re.finditer(r'<h3 id="([^"]+)">(.*?)</h3>', html_, re.S))
    for i, m in enumerate(heads):
        sec = html_[m.start():heads[i + 1].start() if i + 1 < len(heads) else len(html_)]
        k = re.search(r'Real workday trains\.(.*?)</p>', sec, re.S)
        out[m.group(1)] = set(re.findall(r'\((?:[A-Za-z]+) (\d+)', k.group(1))) if k else set()
    return out


def other_pages():
    """{train: [(page, card)]} on the pages of other sheets"""
    out = collections.defaultdict(list)
    for p, n in PAGES_OF_OTHERS.items():
        f = os.path.join(DATA, f'{p}_rail.json')
        if os.path.exists(f):
            for card, nums in _numbers(json.load(open(f, encoding='utf-8'))['areas_html']).items():
                if not card.endswith('-built'):
                    for z in nums:
                        out[z].append((n, card))
    return out


ELSEWHERE = {  # trains on no card, named under Left out on the page they belong to: (page, why): trains
    ('Mladoboleslavsko', 'S35: trains at other minutes, to and from Mladá Boleslav město and Nymburk'): '1558 1559 9563 9565 9579 9583',
    ('Hradecko · Jičínsko', 'V41: Sp Trutnov 6:15 – Chlumec nad Cidlinou; V50: Hořice 4:41 – Turnov'): '1802 5550',
    ('Trutnovsko', 'V42 + V43: early and late trains Trutnov / Vrchlabí – Jilemnice / Stará Paka'): '5729 5730 5733 5768',
}


def modules():
    import importlib
    return {p: importlib.import_module(MODULE[p]) for p in PAGES}


def check_kraj(quiet=True):
    """{train: decision} for every workday train that stops in the kraj; stops on an undecided train and on one that is on two pages"""
    mods = modules()
    by, wd = load()
    have = {s['name'] for r in wd for s in r['stops']}
    assert KRAJ <= have, ('station names not in the data', sorted(KRAJ - have))
    others = other_pages()
    where, twice = {}, []

    def put(n, t):
        if n in where and where[n] != t:
            twice.append((n, where[n][1:], t[1:]))
        where.setdefault(n, t)
    for p, m in mods.items():
        for L in m.LINES:
            if L['id'].endswith('-built'):
                continue
            x = base.build_line(L, by, wd)
            for _, _, rs in x['real']:
                for r in rs:
                    if r['num'] in where and r['num'] in L.get('shared_trains', '').split():
                        continue  # a train on two cards on purpose (one that parts)
                    put(r['num'], ('card', p, L['id'], L['name']))
        for why, nums in m.LEFT_OUT.items():
            for n in nums.split():
                put(n, ('left out', p, None, why))
    out, gaps = [], []
    for r in sorted((r for r in wd if r['stops'][0]['dep'] is not None), key=lambda r: (str(r['svc']), r['stops'][0]['name'], r['stops'][0]['dep'])):
        if not (KRAJ & {s['name'] for s in r['stops']} or r['svc'] in OWN) or not r['num'].isdigit():
            continue
        t, o = where.get(r['num']), others.get(r['num'], [])
        pages = {z[0] for z in o}
        if t and o and not (t[0] == 'card' and pages <= SAME_TRAIN.get(r['num'], set())):
            twice.append((r['num'], t[1:], o))
        if len(pages) > 1 and not (r['num'] in TWO_OTHERS):
            twice.append((r['num'], 'two other pages', o))
        if t is None and o:
            t = ('other page', o[0][0], ' '.join(z[1] for z in o), o[0][0])
        if t is None and r['num'] in _ELSE():
            t = ('left out', *_ELSE()[r['num']])
        out.append((r, t))
        if t is None:
            gaps.append(f"{r['num']} [{r['svc']}] {r['stops'][0]['name']} {base.hm(r['stops'][0]['dep'])} – {r['stops'][-1]['name']}")
    nums = {r['num'] for r, _ in out}
    stray = sorted(n for n in set(where) | set(_ELSE()) if n not in nums and n not in BORDER)
    bad = []
    if twice:
        bad.append('On two pages or decided twice: ' + '; '.join(map(str, twice[:40])))
    if stray:
        bad.append('Named, but no workday train of the kraj: ' + ', '.join(stray))
    if gaps:
        bad.append(f'Undecided trains ({len(gaps)}): ' + '; '.join(gaps))
    if bad:
        sys.exit('\n'.join(bad))
    c = collections.Counter((t[0], t[1] or '', t[2] or '') for _, t in out)
    print(f'Kraj: {len(out)} workday trains; on cards {sum(v for k, v in c.items() if k[0] == "card")}, on other pages {sum(v for k, v in c.items() if k[0] == "other page")}, '
          f'left out {sum(v for k, v in c.items() if k[0] == "left out")}')
    if not quiet:
        for r, t in out:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t[0]}: {t[2] or ''} {t[3]} ({t[1] or ''}) |")
    return out


def _ELSE():
    return {n: (page, None, why) for (page, why), nums in ELSEWHERE.items() for n in nums.split()}


BORDER = set()  # trains named here that never stop in the kraj
SAME_TRAIN = {}  # train -> other pages that name it on purpose
TWO_OTHERS = set()  # trains two other pages name (not ours to settle)

# --- the change list ----------------------------------------------------------------------------------------------------
TYPE = {'terminal': 'Terminal', 'regular': 'Regular', 'all_off': 'All off', 'only_load': 'Only load', 'only_unload': 'Only unload', 'hold': 'Hold'}


def _round(x):
    """one round of a line as the schedule is typed: [{stop, dir, next, e (timed entry or None), type, track}]"""
    L = x['L']
    ents = list(x['entries'])
    seq = []
    legs = x['legs'][:L.get('typed_legs')]  # a round typed once with several departures per entry (M62)
    term, mid, plan = set(L.get('terminal', [])), L.get('mid', {}), L.get('tracks', {})
    for k, t in enumerate(legs):
        d = 'towards ' + t['stops'][-1]['name']
        o = t['stops'][0]['name']
        if o in L.get('arrive', {}):  # everyone gets off at an entry of its own first (S33 Vítkov at Suchdol: that is where the pair parts)
            seq.append({'stop': o, 'dir': 'arrival', 'next': o, 'e': None, 'type': 'all_off', 'track': L['arrive'][o]})
        for j, s_ in enumerate(t['stops']):
            if j == len(t['stops']) - 1:
                continue  # the next leg's first stop (or the start again)
            e = None
            if ents and ents[0]['stop'] == s_['name'] and (ents[0]['dir'] == d or mid):
                o_ = base.offset(s_['dep'] + x['shifts'][k], ents[0].get('every') or L['every'])
                if o_ in [ents[0]['off']] + ents[0]['also']:  # a station can come twice in a leg (waiting tracks)
                    e = ents.pop(0)
            nx = t['stops'][j + 1]['name']
            seq.append({'stop': s_['name'], 'dir': d, 'next': nx, 'e': e,
                        'type': (s_.get('type') or L.get('types', {}).get((s_['name'], nx)) or ('terminal' if j == 0 and s_['name'] in term else 'regular')).replace(' ', '_'),
                        'track': s_.get('track') or plan.get((s_['name'], nx, k)) or plan.get((s_['name'], nx)),
                        'couple': e and (L.get('couples', {}).get((s_['name'], e['off'], nx)) or L.get('couples', {}).get((s_['name'], e['off'])))})
    assert not ents, (L['id'], 'entries not placed', [(e['stop'], e['dir']) for e in ents])
    if L.get('arrive') and seq[0]['dir'] == 'arrival':  # the round starts with the departure
        seq.append(seq.pop(0))
    return seq


def _short(n):
    return re.split(r' [\[(<]', n)[0].split(' / ')[0].replace('hlavní nádraží', 'hl. n.')


def _val(every, off, also):
    return f'every {every}, offset {off}' + (f', also at {", ".join(str(a) for a in also)}' if also else '')


_TRACKS, _PLAT = {}, {}


def platforms(stop):
    """{track number: [tiles of each rail track with that number]} of a station"""
    if not _PLAT:
        for name, tr in SAVE_PLAT.items():
            for num, xy in tr:
                for n in bt.norms(name):
                    _PLAT.setdefault(n, {}).setdefault(num, []).append(xy)
    return _PLAT.get(key(stop), {})


def _which(stop, num, xy):
    """number of the platform (in the station's list of that track number) with tile xy"""
    return next((i for i, t in enumerate(platforms(stop).get(num, [])) if xy in t), None)


def spot(stop, num, xy=None):
    """the track as it is written: its number, and 'at x,y' (its first tile) where two rail tracks of the station have that number"""
    if not num or ' at ' in num:
        return num
    c = platforms(stop).get(num, [])
    if len(c) < 2:
        return num
    i = _which(stop, num, xy) if xy else None
    if i is None:  # the one the save's lines use
        used = {_which(stop, num, (int(r['x']), int(r['y']))) for rs in SAVE_ENT.values() for r in rs
                if r['platform'] == num and key(stop) in bt.norms(r['stop'])}
        assert len(used - {None}) == 1, (stop, num, 'which of', [t[0] for t in c])
        i = (used - {None}).pop()
    return f'{num} at {c[i][0][0]},{c[i][0][1]}'


def _spot_of(r):
    return spot(_short_key(r['stop']), r['platform'], (int(r['x']), int(r['y'])))


def _short_key(n):
    return re.split(r' [\[(<]| / ', n)[0]


def usual_track(stop, nxt, like=()):
    """the track the save's trains use at this stop towards that next stop: the lines in like first, then the lines with most trains"""
    for lid in like:
        rr = [r for r in SAVE_ENT[str(lid)] if not r['stop'].startswith('[')]
        for r, z in zip(rr, rr[1:] + rr[:1]):
            if key(stop) in bt.norms(r['stop']) and key(nxt) in bt.norms(z['stop']):
                return spot(stop, r['platform'], (int(r['x']), int(r['y'])))
    if not _TRACKS:
        c = collections.defaultdict(collections.Counter)
        for lid, rs in SAVE_ENT.items():
            rr = [r for r in rs if not r['stop'].startswith('[')]
            w = 10 if int(SAVE_LINES[lid]['convoy_count'] or 0) else 1
            for r, z in zip(rr, rr[1:] + rr[:1]):
                for u in bt.norms(r['stop']):
                    for v in bt.norms(z['stop']):
                        c[(u, v)][(r['platform'], int(r['x']), int(r['y']))] += w
        _TRACKS.update({q: v.most_common(1)[0][0] for q, v in c.items()})
    t = _TRACKS.get((key(stop), key(nxt)))
    return t and spot(stop, t[0], t[1:])


def align(x, lid):
    """the card's round against one save line's: (round, the save's entries rotated, matched pairs)"""
    seq = _round(x)
    keep = (x['L'].get('game') or {}).get('keep', [])  # the owner's own entries that stay: a stop's name, or an entry's number in the export (from 0)
    own = tuple(i for i in keep if isinstance(i, str))
    sv = [r for r in SAVE_ENT[str(lid)] if not r['stop'].startswith('[') and not (own and r['stop'].startswith(own)) and int(r['entry']) not in keep]
    mine = [key(q['stop']) for q in seq]
    nxt = [key(q['next']) for q in seq]
    best = None
    for rot in range(len(sv)):
        s2 = sv[rot:] + sv[:rot]
        th = [bt.norms(r['stop']) for r in s2]
        tn = th[1:] + th[:1]
        n, m = len(mine), len(th)
        tim = [bool(r['every_min'] and int(r['every_min'])) for r in s2]

        def w(i, j):  # a timed entry goes with a timed entry, an entry with the one that goes on to the same stop
            return 1000 + (10 if tim[j] and seq[i]['e'] else 0) + (20 if nxt[i] in tn[j] else 0) if mine[i] in th[j] else 0
        # T[c][i][j]: c = 1 when the pair before is matched too (a small bonus: what is added stays in as few blocks as possible)
        T = [[[0] * (m + 1) for _ in range(n + 1)] for _ in range(2)]
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                sk = max(T[0][i + 1][j], T[0][i][j + 1])
                for c in (0, 1):
                    T[c][i][j] = max(T[1][i + 1][j + 1] + w(i, j) + 3 * c if w(i, j) else 0, sk)
        if best is None or T[0][0][0] > best[0]:
            pr, i, j, c = {}, 0, 0, 0
            while i < n and j < m:
                if w(i, j) and T[c][i][j] == T[1][i + 1][j + 1] + w(i, j) + 3 * c:
                    pr[i] = j
                    i, j, c = i + 1, j + 1, 1
                elif T[0][i + 1][j] >= T[0][i][j + 1]:
                    i, c = i + 1, 0
                else:
                    j, c = j + 1, 0
            best = (T[0][0][0], s2, pr)
    return seq, best[1], best[2]


def track_of(x, lid, i=None):
    """[track of every entry of the round]: the card's own, else the save line's, else the usual one"""
    if lid:
        seq, sv, pr = align(x, lid)
    else:
        seq, sv, pr = _round(x), [], {}
    if x['L'].get('bus'):
        return [None] * len(seq)
    like = x['L'].get('like', ())
    keep = not x['L'].get('game', {}).get('round')
    return [spot(q['stop'], q['track']) or (_spot_of(sv[pr[i]]) if i in pr and keep else None) or usual_track(q['stop'], q['next'], like) for i, q in enumerate(seq)]


def leave_of(iv):
    return '30' if iv >= 120 else ''


def _words(q, iv, tr):
    """an entry that is typed new, in words: stop (track, type, times)"""
    b = [f'track {tr}' if tr else '']  # a stop without a track number has one track only
    if q['type'] != 'regular':
        b.append(TYPE[q['type']])
    if q['e']:
        iv = q['e'].get('every') or iv
        b.append(_val(iv, q['e']['off'], sorted(q['e']['also'])) + (', Leave up to 30' if leave_of(iv) else ''))
        if q.get('couple'):
            b.append(f"Couple with {q['couple'][0]}, wait up to {q['couple'][1]} min")
    b = [z for z in b if z]
    return q['stop'] + (f" ({', '.join(b)})" if b else '')


def full_round(x, lid=None):
    """the whole round, entry by entry, for a line that is typed (almost) new"""
    seq = _round(x)
    tr = track_of(x, lid)
    return ' – '.join(_words(q, x['L']['every'], t) for q, t in zip(seq, tr))


def changes(x, lid):
    """what to type into save line lid so that it becomes the card: [text]. Stops in and out, times, stop types, tracks, Leave up to."""
    seq, sv, pr = align(x, lid)
    iv = x['L']['every']
    tr = track_of(x, lid)
    num = lambda r: str(int(r['entry']) + 1)  # as the game numbers them
    items, step = [], []  # step: (entry number, 0 its values / 1 what comes after it / removed, text)
    way = (x['L'].get('game') or {}).get('waypoints_out', [])  # waypoints that lead to a place the line no longer goes to: numbers in the game
    gone = sorted([(int(num(sv[j])), _short(sv[j]['stop'])) for j in range(len(sv)) if j not in pr.values()] + [(w, 'waypoint') for w in way])
    runs = []
    for g in gone:
        if runs and runs[-1][-1][0] == g[0] - 1:
            runs[-1].append(g)
        else:
            runs.append([g])
    for r in runs:  # first what goes
        step.append((r[-1][0], 0, 'remove ' + (f'entries {r[0][0]}–{r[-1][0]}' if len(r) > 1 else f'entry {r[0][0]}') + ' (' + ', '.join(n for _, n in r) + ')'))
    first = min(pr)
    k = 0
    while k < len(seq):  # then what comes in, each block after the entry it follows
        i = (first + k) % len(seq)
        if i in pr:
            last = sv[pr[i]]
            k += 1
            continue
        blk = []
        while k < len(seq) and (first + k) % len(seq) not in pr:
            blk.append((first + k) % len(seq))
            k += 1
        at_, name, ents = int(num(last)), _short(last['stop']), SAVE_ENT[str(lid)]
        j = at_  # waypoints on the way to a stop that goes keep their place before the new stops (from jr27_plk.py: Ex36 out of Praha to Rokycany)
        while j < len(ents) and ents[j]['stop'].startswith('['):
            j += 1
        if at_ < j < len(ents) and j + 1 in {g[0] for g in gone}:
            at_, name = j, 'waypoint'
        step.append((at_, 1, f"after entry {at_} ({name}) add: " + ' – '.join(_words(seq[z], iv, tr[z]) for z in blk)))
    leave, auto = [], []
    for i, q in enumerate(seq):
        if i not in pr:
            continue
        r, e = sv[pr[i]], q['e']
        old = None
        if r['every_min'] and int(r['every_min']):
            old = (int(r['every_min']), int(r['offset_min']), sorted(int(a) for a in r['also_at_min'].split(',')) if r['also_at_min'] else [])
        ie = (e and e.get('every')) or iv
        new = (ie, e['off'], sorted(e['also'])) if e else None
        c = []
        if old != new:
            c.append(f'remove the timetable ({_val(*old)})' if new is None else f'set {_val(*new)}' if old is None else
                     f'offset {old[1]} → {new[1]}' if old[0] == new[0] and old[2] == new[2] else f'{_val(*old)} → {_val(*new)}')
        if r['stop_type'] != q['type']:
            c.append(f"stop type {TYPE[r['stop_type']]} → {TYPE[q['type']]}")
        if q['track'] and _spot_of(r) != tr[i]:
            c.append(f"track {r['platform']} → {tr[i]}")
        had = (re.sub(r' .*', '', r['couple_line_name']), int(r['couple_max_wait_min'] or 0)) if r['couple_line_id'] else None
        want = q.get('couple') or None
        if had and want and had[1] != want[1]:
            c.append(f'Couple with {want[0]}: wait up to {had[1]} → {want[1]} min')
        elif want and not had:
            c.append(f'set Couple with {want[0]}, wait up to {want[1]} min')
        elif had and not want:
            c.append(f'remove Couple with {had[0]}')
        if int(r['min_loading_pct'] or 0):
            c.append(f"minimum load {r['min_loading_pct']} → 0")
        if c:
            step.append((int(num(r)), 0, f"entry {num(r)}, {q['stop']} ({q['dir']}): " + ', '.join(c)))
        if new and leave_of(ie) and (r['departure_window_min'] or '') != leave_of(ie):
            leave.append((q['stop'], r['departure_window_min'] if old and r['departure_window_min'] else 'automatic'))
        if new and not leave_of(ie) and old and old[0] > ie and r['departure_window_min'] and int(r['departure_window_min']) != ie // 2:  # automatic = half the gap
            auto.append((q['stop'], r['departure_window_min']))
    if ASIS in x['L']['notes']:
        leave, auto = [], []
    if any(re.match(r'(remove|after) entr', t) for _, _, t in step):  # from the last entry to the first: every number is still the game's when its turn comes
        step.sort(key=lambda z: (-z[0], z[1]))
    items += [t for _, _, t in step]
    if auto:
        items.append('Leave up to: automatic at ' + ', '.join(n for n, _ in auto) + f' (now {", ".join(dict.fromkeys(o for _, o in auto))})')
    if leave:
        nt = sum(1 for i, q in enumerate(seq) if q['e'] and i in pr)
        by = collections.OrderedDict()
        for n, o in leave:
            by.setdefault(o, []).append(n)
        if any(q['e'] and q['e'].get('every') for q in seq):  # only the entries every 120 of a line every 60
            items.append('Leave up to 30 min at ' + ', '.join(f"{q['stop']} ({q['dir']})" for q in seq if q['e'] and q['e'].get('every')) + ', now automatic')
        elif len(leave) == nt and len(by) == 1:
            items.append(f'Leave up to {leave_of(iv)} min on every timed entry (now {next(iter(by))})')
        else:
            items.append(f'Leave up to {leave_of(iv)} min on every timed entry (now ' + '; '.join(f"{o} at {', '.join(n)}" for o, n in ((o, list(dict.fromkeys(n))) for o, n in by.items())) + ')')
    return items


# --- run and write --------------------------------------------------------------------------------------------------------
def chg_text(L, x):
    """the card's change list (text) from game: {'line': save line id, 'keep', 'trains': words, 'extra': [...], 'auto': bool} or {'new': words, 'type_it': bool}"""
    g = L.get('game')
    if not g:
        return None
    if g.get('new'):
        txt = 'Not in your save: ' + g['new']
        if g.get('type_it'):
            txt += ' To type, in order: ' + full_round(x) + '; and again.' + (' ' + g['after'] if g.get('after') else '')
        return txt
    s = SAVE_LINES[str(g['line'])]
    n = int(s['convoy_count'] or 0)
    items = changes(x, g['line']) if g.get('auto', True) else []
    if g.get('round'):
        items.append('the round, in order: ' + full_round(x, g['line']) + '; and again')
    items += g.get('extra', [])
    need = x['vehicles']
    if g.get('trains'):
        items.append(g['trains'])
    elif n != need:
        items.append(f'trains {n} → {need}')
    head = f"In your save: {s['name'].replace('!! ', '').replace('! ', '')} ({n} train{'s' if n != 1 else ''}). "
    n_ = ' (in this order, from the last entry to the first, so that the numbers stay right)' if any(re.match(r'(remove|after) entr', i) for i in items) else ''
    if g.get('first'):
        head += g['first'] + ' '
    return head + (f'To type{n_}: ' + '; '.join(items) + '.' if items else 'Nothing to type.') + (' ' + g['after'] if g.get('after') else '')


def main(mod, page_id):
    modules()  # every page adds its made-up legs before the data is loaded
    by, wd = load()
    for L in mod.LINES:
        if L.get('works'):
            L['notes'] = L['notes'][:-2] + [L['works']] + L['notes'][-2:]  # before the vehicles and Leave up to
    lines = [build_line(L, by, wd) for L in mod.LINES]
    chg = {}
    for L, x in zip(mod.LINES, lines):
        t = chg_text(L, x)
        if t:
            L['notes'] = L['notes'] + [t]
            chg[L['id']] = {'line': L['name'], 'text': t}
    if '--changes' in sys.argv:
        for k, v in chg.items():
            print(f'- **{v["line"]}** ({k}): {v["text"]}')
        return
    if '--nocheck' not in sys.argv:
        check_kraj()
    for x in lines:
        n = len(_round(x))
        assert n < 256, (x['L']['id'], n)
    path = os.path.abspath(os.environ.get('RAIL_PART') or os.path.join(DATA, f'{page_id}_rail.json'))
    write = '--write' in sys.argv or 'RAIL_PART' in os.environ
    left = '<li>' + '</li><li>'.join(mod.NOT_MODELLED) + '</li>'
    if write:
        os.environ['RAIL_PART'] = path
    base.run(mod.LINES, None, _All(), along=True, inv_svcs=mod.INV, shared=mod.SHARED, not_modelled=mod.NOT_MODELLED)
    if write:
        d = json.load(open(path, encoding='utf-8'))
        d['sections'] = {'unmodelled': left, 'references': getattr(mod, 'REFERENCES', []), 'delete': getattr(mod, 'DELETE', {}),
                         'to_check': getattr(mod, 'TO_CHECK', []), 'works': getattr(mod, 'WORKS', '')}
        for l, x in zip(d['lines'], lines):
            for a, b in zip(l['entries'], x['entries']):
                if b.get('every'):
                    a['every'] = b['every']
        d['changes'] = [dict(id='chg-' + k, **v) for k, v in chg.items()]
        d['gone'] = getattr(mod, 'GONE', {})
        json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        print('wrote', path, [l['id'] for l in d['lines']])


if __name__ == '__main__':
    # run as the module the pages import, so there is one cache and one set of patches
    import jr27_liberecky as me
    me.check_kraj(quiet='--inventory' not in sys.argv)
