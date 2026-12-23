"""Train cards of Zlínsko (S11) and the shared part of the four Zlínský kraj pages (22 Dec 2026): jr27_zlinsko.py, jr27_kromerizsko.py,
jr27_slovacko.py, jr27_valassko.py. JR2027, Mon–Fri 11–15 Jan 2027, save export of 22 Dec 2026. Notes: jr27_notes/zlinsko.md.

Built on jr27_msk.py (its change list, track names and page()); its altered Moravskoslezský legs are not used.
- the save: every rail line of data/raw/save/2026-12-22/full_export.json, in the layout of rail_line_entries.tsv (that file has another kraj's lines only).
- load(): the shared loader plus the legs that are not one plain real train (S5 Bojkovice's empty run, S43's siding), each explained where it is made.
- build_line(): the shared line plus 'fold' (S6 Uherské Hradiště: the round runs the same stops twice, typed once with Also at).
- arrive {stop: [tracks]}: entries of their own before a departure, everyone off, no timetable (S4 at Rožnov and Kojetín, as in the save).
- the change list stops the build when an entry that stays has no track under it, or an added stop with several tracks names none.
- the real trains of a card show the minute at the station in the heading, the origin in brackets; trains that don't stop there get a list of their own.
- check_kraj(): every workday train that stops in the kraj is on a card of the four pages, on another page's card (read from that page's part) or left
  out with a reason (LEFT_OUT); the build stops on an undecided train and on one decided twice.
- write(): kraj/data/<page>_rail.json with 'sections' and 'changes', as the Moravskoslezský parts.

python3 jr27_<page>.py                 checks and the summary
python3 jr27_<page>.py --write         also writes the part
python3 jr27_<page>.py --changes       the change list only
python3 jr27_zlinsko.py --inventory    every train of the kraj with its decision
"""
import collections
import json
import os
import re
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
if __name__ == '__main__':  # run as the module the other parts import: one cache, one set of patches
    import jr27_zlinsko as me
    me.main(me, 'zlinsko')
    sys.exit()
import jr27_msk as k  # noqa: E402
from jr27_msk import base, bt  # noqa: E402

PAGES = ['zlinsko', 'kromerizsko', 'slovacko', 'valassko']
NAME = {'zlinsko': 'Zlínsko', 'kromerizsko': 'Kroměřížsko', 'slovacko': 'Uherskohradišťsko', 'valassko': 'Vsetínsko · Valašsko'}
DATA = os.path.join(HERE, '..', 'kraj', 'data')
base.FULL.update({'Rožnov p.R.': 'Rožnov pod Radhoštěm', 'Karolinka zast.': 'Karolinka zastávka'})

# --- the save of 22 Dec 2026 ----------------------------------------------------------------------------------------
_STOP = {0: 'regular', 1: 'terminal', 2: 'all_off', 3: 'only_load', 4: 'only_unload', 5: 'hold'}


TRACK = set()  # every tile with a track of any kind


def _read_save():
    """every rail line of the full export into k.SAVE_LINES / k.SAVE_ENT, and its rail platforms into k._PLAT"""
    d = json.load(open(os.path.join(bt.SAVE_DIR, 'full_export.json'), encoding='utf-8'))
    rail = {i for i, w in enumerate(d['tracks']['ways']) if w['waytype'] == 'rail'}
    tiles = {(t[0], t[1]) for t in d['tracks']['tiles'] if t[4] in rail}
    TRACK.update((t[0], t[1]) for t in d['tracks']['tiles'])  # tram track too: trains use it (two level crossings of these lines)
    halt = {s['id']: s for s in d['stops']}
    plat = {}
    for st in d['stops']:
        for q in st['platforms']:
            xy = sorted((z['x'], z['y']) for z in q['tiles'])
            if q['kind'] == 'track' and tiles & set(xy):
                plat.setdefault(st['id'], []).append((q['number'], xy))
                for n in bt.norms(st['name']):
                    k._PLAT.setdefault(n, {}).setdefault(q['number'], []).append(xy)
    n = collections.Counter(c['line_id'] for c in d['convoys'])
    units = collections.defaultdict(list)
    for c in d['convoys']:
        units[c['line_id']].append(' + '.join(v['name'] for v in c['vehicles']))
    for l in d['lines']:
        if l['type'] != 'rail':
            continue
        lid = str(l['id'])
        k.SAVE_LINES[lid] = dict(k.SAVE_LINES.get(lid) or {}, line_id=lid, name=l['name'], convoy_count=str(n[l['id']]), units=units[l['id']])
        rows = []
        for i, e in enumerate(l['schedule']['entries']):
            x, y = e['pos']['x'], e['pos']['y']
            h = halt.get(e['halt_id'])
            iv = e['departure_interval']
            rows.append({'line_id': lid, 'line_name': l['name'], 'entry': str(i), 'stop': h['name'] if h else f'[waypoint {x},{y}]', 'x': str(x), 'y': str(y),
                         'platform': next((p for p, xy in plat.get(e['halt_id'], []) if (x, y) in xy), '') or '', 'stop_type': _STOP[e['stop_type']],
                         'every_min': str(iv) if iv else '', 'offset_min': str(e['departure_offset']) if iv else '',
                         'also_at_min': ','.join(str(o) for o in e['departure_offsets'] if o != e['departure_offset']) if iv else '',
                         'departure_window_min': '' if e['departure_window'] is None else str(e['departure_window']),
                         'min_loading_pct': str(e['minimum_loading']), 'couple_line_id': str(e['couple_line_id'] or '')})
        k.SAVE_ENT[lid] = rows
        for r in rows:
            if not r['stop'].startswith('['):
                k.RAIL_STOPS.update(bt.norms(r['stop']))


k.SAME.update({'Postoupky': 'Postupky', 'Valašské Klobouky': 'Valašské Klobouky branch station'})  # the timetable's name -> the save's
_read_save()
SAVE_LINES, SAVE_ENT = k.SAVE_LINES, k.SAVE_ENT

# --- the data and the altered legs ----------------------------------------------------------------------------------
_CACHE = []
_st = k._st
KM, SID, BYP = 'Kroměříž', 'Kroměříž - odstavné stání', 'Bystřice pod Hostýnem'
BO, BM = 'Bojkovice', 'Bojkovice město'
OBJ = {  # pak objects, as the save has them
    '844': 'VZ-CeskeDrahy-844-najbrt2-844 + VZ-CeskeDrahy-844-najbrt2-844b', '814': 'VZ-CeskeDrahy-814_0-zlutozelena-914 + VZ-CeskeDrahy-814_0-zlutozelena-814_0',
    '848': 'VZ-Arriva-848-arrivamodra-848A + VZ-Arriva-848-arrivamodra-848M + VZ-Arriva-848-arrivamodra-848B', '846': 'VZ-Arriva-846-arrivamodra-846-A + VZ-Arriva-846-arrivamodra-846-B', '832': 'VZ-Arriva-832-arrivamodra-832'}


def _siding(by, new, num, before=None, after=False, wait=None):
    """a train Kroměříž – … – Kroměříž part with the siding run of the save: from Kroměříž - odstavné stání `before` min ahead of the departure (2 min to
    the platform), and back to it after everyone got off (2 min); wait: the minutes on the siding, for the card"""
    t = by[num]
    st = [dict(s) for s in t['stops']]
    if before:
        assert st[0]['name'] == KM, (num, 'does not start at Kroměříž')
        d = st[0]['dep']
        st = [_st(SID, None, d - before, type='all off', note=f'waits here {wait} min'), dict(st[0], arr=d - before + 2)] + st[1:]
    if after:
        assert st[-1]['name'] == KM, (num, 'does not end at Kroměříž')
        a = st[-1]['arr']
        st = st[:-1] + [_st(KM, a, a + 1, type='all off'), _st(SID, a + 3, None)]
    by[new] = dict(t, num=num, stops=st)


def load():
    if _CACHE:
        return _CACHE[0]
    by, wd = k._load()
    wd = [r for r in wd if r['stops']]

    # S5 Bojkovice: the trains from Staré Město end at Bojkovice, the trains back start at Bojkovice město, the halt 2 min further on. As the save's
    # Os341/2: everyone off at Bojkovice (a station, off the main track), the train waits there, runs empty to the halt and only picks up. It leaves
    # Bojkovice 5 min before the train leaves the halt; the run takes the real 2 min (Os 4311: 15:18 – 15:20).
    b = by['4344']
    d = b['stops'][0]['dep']
    assert [s['name'] for s in b['stops'][:2]] == [BM, BO], 'S5 Bojkovice changed: redo the empty run'
    by['S5B empty'] = {'num': f'empty {BO} – {BM}', 'svc': None, 'all5': True, 'depot': True,
                       'stops': [_st(BO, None, d - 5, type='all off'), _st(BM, d - 3, None)]}
    by['S5B back'] = dict(b, stops=[dict(b['stops'][0], type='only load')] + b['stops'][1:])

    # S43: the waits at Kroměříž are on the siding, as in the save (out 8 min before the departure)
    _siding(by, 'S43 out', '3953', before=8, wait=22)
    _siding(by, 'S43 back', '3954', after=True)
    _siding(by, 'S43Z out', '13913', before=8, wait=80)
    _siding(by, 'S43Z back', '3952', after=True)
    t = base.cut_leg({'cut': ('13914', KM, BYP)}, by)
    by['S43Z cut'] = dict(t, num='13914 from Kroměříž')
    _siding(by, 'S43Z cut', 'S43Z cut', before=8, wait=22)
    by['S43Z cut']['num'] = '13914 from Kroměříž'
    _CACHE.append((by, wd))
    return by, wd


base.load = load
base.DEPOTS.add(SID)

# --- the builder ----------------------------------------------------------------------------------------------------
_build_line = base.build_line


def _to(t):
    return 'towards ' + t['stops'][-1]['name'].replace(SID, KM)


def _join(a, b):
    """two stay labels of one folded entry: 'terminus, 5 min' + 'terminus, 12 min' -> 'terminus, 5 and 12 min'"""
    m, n = re.fullmatch(r'(.*, )(\d+) min', a), re.fullmatch(r'(.*, )(\d+) min', b)
    return a if a == b else f'{m[1]}{m[2]} and {n[2]} min' if m and n and m[1] == n[1] else f'{a}; {b}'


def build_line(L, by, wd):
    x = _build_line(L, by, wd)
    x['A'] = L.get('A', x['A'])  # the line's name on the page (S43 starts on the siding)
    for e in x['entries']:
        e['dir'] = e['dir'].replace(SID, KM)
    real = []
    for o, d, rs in x['real']:
        here, other = [], {}
        for r in rs:
            s0 = r['stops'][0]
            m = next((s['dep'] for s in r['stops'] if s['name'] == o and s['dep'] is not None), None)
            if s0['name'] == o:
                here.append((m, r))
            elif m is not None:
                here.append((m, dict(r, stops=[dict(s0, name=f"{s0['name']} {base.hm(s0['dep'])}")] + r['stops'][1:])))
            else:  # it does not stop there: a list of its own
                other.setdefault(s0['name'], []).append(r)
        real += [(o, d, [r for _, r in sorted(here, key=lambda q: q[0])])] + [(q, d, v) for q, v in other.items()]
    x['real'] = real
    x['L'] = dict(L, cut_at=['-'])  # the shared page then prints the minute at the heading's station
    if L.get('fold'):  # the round runs the same stops twice; typed once, the second departure of each entry in Also at
        n = len(x['legs']) // 2
        ent, keep = {}, []
        for e in x['entries']:
            q = (e['stop'], e['dir'])
            if q not in ent:
                ent[q] = e
                keep.append(e)
                continue
            f = ent[q]
            sl = sorted({f['off'], e['off']} | set(f['also']) | set(e['also']))
            f['real'] = ' and '.join(sorted({f['real'], e['real']}))
            f['stay'] = _join(f['stay'], e['stay'])
            f['off'], f['also'] = sl[0], sl[1:]
        x['entries'] = keep
        x['fold'] = n
        x['L'] = dict(x['L'], also=keep[0]['also'])
    return x


base.build_line = build_line
_page = base.page


def page(lines, **kw):
    h = _page(lines, **kw)
    h = h.replace('departures every 120 min, so 1 vehicles', 'departures every 120 min, so 1 vehicle')
    h = h.replace('<p class="small muted">Real workday trains. </p>', '')  # the works states of S2 name their trains in a note
    return re.sub(r'(<b>Stations:</b> )(.+?), and back; then \2, and back; and so on\.', r'\1\2, then the same back.', h)


base.page = page


def _round(x):
    """jr27_msk's round of a line as the schedule is typed, with arrival entries as a list and folded rounds typed once"""
    L = x['L']
    ents = list(x['entries'])
    seq, term, plan, arrive = [], set(L.get('terminal', [])), L.get('tracks', {}), L.get('arrive', {})
    legs = x['legs'][:x['fold']] if x.get('fold') else x['legs']
    for i, t in enumerate(legs):
        d = _to(t)
        o = t['stops'][0]['name']
        for tr in arrive.get(o, []):
            seq.append({'stop': o, 'dir': 'arrival', 'next': o, 'e': None, 'type': 'all_off', 'track': tr, 'couple': None})
        for j, s in enumerate(t['stops'][:-1]):
            e = None
            if ents and ents[0]['stop'] == s['name'] and ents[0]['dir'] == d and base.offset(s['dep'] + x['shifts'][i], L['every']) in [ents[0]['off']] + ents[0]['also']:
                e = ents.pop(0)
            nx = t['stops'][j + 1]['name']
            seq.append({'stop': s['name'], 'dir': d, 'next': nx, 'e': e, 'type': (s.get('type') or ('terminal' if j == 0 and s['name'] in term else 'regular')).replace(' ', '_'),
                        'track': s.get('track') or plan.get((s['name'], nx, i)) or plan.get((s['name'], nx)), 'couple': None})
    assert not ents, (L['id'], 'entries not placed', [(e['stop'], e['dir']) for e in ents])
    while seq[0]['dir'] == 'arrival':  # the round starts with the departure
        seq.append(seq.pop(0))
    a, b = x.get('part', (0, len(seq)))
    return seq[a:b]


k._round = _round
_spot_of = k._spot_of
k._spot_of = lambda r: r['platform'] if r['x'] == '0' else _spot_of(r)


class _All(set):
    """the stretch inventory of the shared builder is replaced by check_kraj(), train by train"""
    def __contains__(self, x):
        return True


# --- the kraj's stations ----------------------------------------------------------------------------------------------
AREA = {
    'zlinsko': {  # okres Zlín
        'Otrokovice', 'Otrokovice-Trávníky', 'Tlumačov', 'Napajedla', 'Spytihněv', 'Zlín-Malenovice zastávka', 'Zlín-U mlýna', 'Zlín-Malenovice', 'Zlín-Louky',
        'Zlín-Prštné', 'Zlín střed', 'Zlín-Dlouhá', 'Zlín-Podvesná', 'Zlín-Příluky', 'Želechovice nad Dřevnicí', 'Lípa nad Dřevnicí', 'Zádveřice', 'Vizovice',
        'Luhačovice', 'Polichno', 'Biskupice u Luhačovic', 'Bylnice', 'Popov', 'Bohuslavice nad Vláří', 'Divnice', 'Slavičín', 'Brumov', 'Brumov střed',
        'Návojná', 'Valašské Klobouky', 'Poteč', 'Valašské Příkazy'},
    'kromerizsko': {  # okres Kroměříž
        'Bezměrov', 'Postoupky', KM, 'Kroměříž-Oskol', 'Kotojedy', 'Jarohněvice', 'Šelešovice', 'Zdounky', 'Zborovice zastávka', 'Zborovice', 'Hulín',
        'Záhlinice', 'Břest', 'Třebětice', 'Holešov', 'Dobrotice', 'Jankovice', 'Hlinsko pod Hostýnem', BYP, 'Loukov', 'Osíčko', 'Podhradní Lhota', 'Chropyně'},
    'slovacko': {  # okres Uherské Hradiště
        'Hostětín', 'Pitín zastávka', BM, BO, 'Záhorovice', 'Nezdenice', 'Šumice', 'Újezdec u Luhačovic', 'Uherský Brod', 'Havřice', 'Hradčovice',
        'Popovice u Uherského Hradiště', 'Vésky', 'Kunovice', 'Uherské Hradiště', 'Staré Město u Uherského Hradiště', 'Kunovice zastávka',
        'Ostrožská Nová Ves lázně', 'Ostrožská Nová Ves', 'Uherský Ostroh', 'Huštěnovice', 'Kostelany nad Moravou', 'Nedakonice'},
    'valassko': {  # okres Vsetín
        'Kunovice-Loučka', 'Police u Valašského Meziříčí', 'Branky na Moravě', 'Valašské Meziříčí', 'Krhová', 'Hrachovec', 'Zašová', 'Zubří',
        'Rožnov pod Radhoštěm', 'Brňov', 'Bystřička', 'Jablůnka', 'Vsetín', 'Leskovec', 'Valašská Polanka', 'Lužná u Vsetína', 'Lidečko ves', 'Horní Lideč',
        'Střelná', 'Lhotka nad Bečvou', 'Velké Karlovice', 'Velké Karlovice zastávka', 'Karolinka', 'Karolinka zastávka', 'Nový Hrozenkov',
        'Nový Hrozenkov zastávka', 'Halenkov', 'Halenkov zastávka', 'Huslenky zastávka', 'Huslenky', 'Hovězí', 'Janová', 'Ústí u Vsetína zastávka'},
}
KRAJ = set().union(*AREA.values())

# --- cards of other pages ---------------------------------------------------------------------------------------------
PARTS = {  # part in kraj/data -> page
    'breclavsko-hodoninsko': 'Břeclavsko · Hodonínsko', 'vyskovsko': 'Vyškovsko', 'frydecko-tesinsko': 'Frýdecko · Těšínsko', 'novojicinsko': 'Novojičínsko',
    'prerovsko': 'Přerovsko', 'olomoucko': 'Olomoucko', 'prostejovsko': 'Prostějovsko'}
LONG = {  # cards on Trains: long distance -> the kraj page that shows them
    'r18': 'Uherskohradišťsko', 'r18l': 'Uherskohradišťsko', 'ld-ex2': 'Vsetínsko · Valašsko', 'ld-ex2w': 'Vsetínsko · Valašsko',
    'ld-ex4-krakow': 'Břeclavsko · Hodonínsko', 'ld-ex4-warszawa': 'Břeclavsko · Hodonínsko', 'le-bratislava': 'Brno-venkov'}
LISTED_ELSEWHERE = {  # CIS line -> the page whose Not modelled list has the line's other trains
    '6009': 'S9, Břeclavsko · Hodonínsko', '6006': 'S6 and S6 Sp, Vyškovsko', '8006': 'S6, Frýdecko · Těšínsko', '7107': 'M7, Přerovsko',
    '7102': 'M2 Vyškov, Přerovsko', '6071': 'M2 Vyškov, Přerovsko', '7120': 'M20 Sp, Olomoucko', '13': 'R13, Olomoucko'}


def part_trains(html):
    """{train: card id} from the 'Real workday trains' lists of a part or sheet"""
    out = {}
    heads = list(re.finditer(r'<h3 id="([^"]+)">', html))
    for i, m in enumerate(heads):
        sec = html[m.start():heads[i + 1].start() if i + 1 < len(heads) else len(html)]
        for t in re.findall(r'Real workday trains\.(.*?)</p>', sec, re.S):
            for n in re.findall(r'\((?:[A-Za-z]+) (\d+)', t):
                out.setdefault(n, m.group(1))
    return out


def modules():
    import importlib
    return {p: importlib.import_module('jr27_' + p) for p in PAGES}


def check_kraj(quiet=True):
    by, wd = load()
    have = {s['name'] for r in wd for s in r['stops']}
    assert KRAJ <= have, ('station names not in the data', sorted(KRAJ - have))
    where, twice = {}, []

    def put(n, t):
        if n in where and where[n][:3] != t[:3]:
            twice.append((n, where[n], t))
        where.setdefault(n, t)
    for p, m in modules().items():
        for L in m.LINES:
            if L['id'].endswith('-built'):
                continue
            for _, _, rs in base.build_line(L, by, wd)['real']:
                for r in rs:
                    put(r['num'], ('card', p, L['id'], L['name']))
        for why, nums in m.LEFT_OUT.items():
            for n in nums.split():
                put(n, ('left out', p, None, why))
    other = {}
    for q, nm in PARTS.items():
        for n, c in part_trains(json.load(open(os.path.join(DATA, q + '_rail.json'), encoding='utf-8'))['areas_html']).items():
            other.setdefault(n, ('other page', nm, c, ''))
    ld = part_trains(open(os.path.join(HERE, '..', '..', 'Trains long distance.html'), encoding='utf-8').read())
    out, gaps = [], []
    for r in sorted((r for r in wd if r['stops'][0]['dep'] is not None), key=lambda r: (str(r['svc']), r['stops'][0]['name'], r['stops'][0]['dep'])):
        if not KRAJ & {s['name'] for s in r['stops']}:
            continue
        n = r['num']
        t = where.get(n)
        if t is None and ld.get(n) in LONG:
            t = ('other page', LONG[ld[n]], ld[n], 'Trains: long distance')
        t = t or other.get(n)
        if t is None and str(r['svc']) in LISTED_ELSEWHERE:
            t = ('listed', LISTED_ELSEWHERE[str(r['svc'])], '', '')
        out.append((r, t))
        if t is None:
            gaps.append(f"{n} [{r['svc']}] {r['stops'][0]['name']} {base.hm(r['stops'][0]['dep'])} – {r['stops'][-1]['name']} {base.hm(r['stops'][-1]['arr'])}")
    stray = sorted(n for n in where if n not in {r['num'] for r, _ in out})
    if twice:
        sys.exit('Decided twice: ' + '; '.join(map(str, twice[:20])))
    if stray:
        sys.exit('Named, but no workday train of the kraj: ' + ', '.join(stray))
    if gaps:
        sys.exit(f'Undecided trains ({len(gaps)}): ' + '; '.join(gaps))
    c = collections.Counter(t[0] for _, t in out)
    print(f"Kraj: {len(out)} workday trains; on cards here {c['card']}, on cards of other pages {c['other page']}, left out here {c['left out']}, on other pages' lists {c['listed']}")
    if not quiet:
        for r, t in out:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {r['svc']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t[0]}: {t[2] or ''} {t[3]} ({t[1] or ''}) |")
    return out


# --- the change list ----------------------------------------------------------------------------------------------------
_changes = k.changes


def L_first(x):
    return x['L'].get('game', {}).get('first', [])


def changes(x, lid):
    """jr27_msk's change list, plus: waypoints a new stop replaces (game 'waypoints_out'), the full-load rule of the save's placeholders (a train with a
    timetable must not wait for 100 %), and the order: what goes, what comes in, then the entries by number"""
    rows = SAVE_ENT[str(lid)]
    n1 = x['L'].get('game', {}).get('first_legs')
    if n1:  # the save's line becomes the first legs of the round, the other legs come after its last entry (S2)
        cut = sum(len(t['stops']) - 1 for t in x['legs'][:n1])
        rest = dict(x, part=(cut, None))
        items = _changes(dict(x, part=(0, cut)), lid) + [f"after entry {len(rows)} ({k._short(rows[-1]['stop'])}) add: " + ' – '.join(
            k._words(q, x['L']['every'], t) for q, t in zip(_round(rest), k.track_of(rest, None)))]
    else:
        items = _changes(x, lid)
    out = [int(n) for n in x['L'].get('game', {}).get('waypoints_out', [])]
    for n in out:
        assert rows[n - 1]['stop'].startswith('[waypoint'), (lid, n, rows[n - 1]['stop'])
        items.append(f"remove entry {n} ({rows[n - 1]['stop'].strip('[]')})")
    for i in L_first(x):
        items.append(i)
    gone = {n for i in items for a in re.findall(r'^remove entr(?:y|ies) ([\d–]+)', i) for n in range(int(a.split('–')[0]), int(a.split('–')[-1]) + 1)}
    for r in rows:  # an entry that stays has to have track under it (S6 Uherské Hradiště at Veselí nad Moravou had not)
        assert int(r['entry']) + 1 in gone or r['x'] == '0' or (int(r['x']), int(r['y'])) in TRACK, (lid, int(r['entry']) + 1, 'no track under it')
    full = [r for r in rows if r['min_loading_pct'] not in ('0', '') and int(r['entry']) + 1 not in gone]

    def rank(i):
        if i in L_first(x):
            return (-1, 0)
        for g, pat in enumerate((r'remove entr\w+ (\d+)', r'after entry (\d+)', r'entry (\d+),')):
            m = re.match(pat, i)
            if m:
                return (g, int(m.group(1)))
        return (3, 0)
    items.sort(key=rank)
    if full:
        items.append('Loading tab: minimum load 100 % → 0 at ' + ('entry ' if len(full) == 1 else 'entries ') + ', '.join(str(int(r['entry']) + 1) for r in full))
    return items


_words = k._words


def words(q, iv, tr):
    assert tr or len({n for n, t in k.platforms(q['stop']).items() for _ in t}) < 2, (q['stop'], q['dir'], 'has several tracks, none named')
    return _words(q, iv, tr)


k._words = words


def typed(x, lid, new, name):
    """the save's line lid once card x is typed into it, as a save line of its own (new), so that a second change list can start from it"""
    seq, tr = _round(x), k.track_of(x, lid)
    first = k.key(re.split(r' [\[(<]| / ', SAVE_ENT[str(lid)][0]['stop'])[0])
    i0 = next(i for i, q in enumerate(seq) if k.key(q['stop']) == first)
    iv, rows = x['L']['every'], []
    for n, i in enumerate(list(range(i0, len(seq))) + list(range(i0))):
        q, e = seq[i], seq[i]['e']
        rows.append({'line_id': new, 'line_name': name, 'entry': str(n), 'stop': k.SAME.get(q['stop'], q['stop']), 'x': '0', 'y': '0', 'platform': tr[i] or '', 'stop_type': q['type'],
                     'every_min': str(iv) if e else '', 'offset_min': str(e['off']) if e else '', 'also_at_min': ','.join(map(str, e['also'])) if e else '',
                     'departure_window_min': k.leave_of(iv) if e else '', 'min_loading_pct': '0', 'couple_line_id': ''})
    SAVE_ENT[new] = rows
    SAVE_LINES[new] = {'line_id': new, 'name': name, 'convoy_count': str(x['vehicles'])}


k.changes = changes


def main(mod, page_id):
    by, wd = load()
    lines = [base.build_line(L, by, wd) for L in mod.LINES]
    if hasattr(mod, 'prepare'):
        mod.prepare({x['L']['id']: x for x in lines})
    chg = {}
    for L, x in zip(mod.LINES, lines):
        t = k.chg_text(L, x)
        if t:
            t = L['game'].get('when', '') + t  # a card for a later date says so first (S2 during the closure)
            x['L']['notes'] = L['notes'] = L['notes'] + [t]
            chg[L['id']] = {'line': L['name'], 'text': t}
    chg.update(getattr(mod, 'MOVED_CHANGES', {}))
    if '--changes' in sys.argv:
        for i, v in chg.items():
            print(f'- **{v["line"]}** ({i}): {v["text"]}')
        return
    check_kraj(quiet='--inventory' not in sys.argv)
    if '--inventory' in sys.argv:
        return
    for x in lines:
        n = len(_round(x))
        print(f"{x['L']['id']}: {n} schedule entries")
        assert n < 256, (x['L']['id'], n)
    path = os.path.abspath(os.path.join(DATA, f'{page_id}_rail.json'))
    if '--write' in sys.argv:
        os.environ['RAIL_PART'] = path
    base.run(mod.LINES, None, _All(), along=True, inv_svcs=mod.INV, shared=mod.SHARED, not_modelled=mod.NOT_MODELLED)
    if '--write' in sys.argv:
        d = json.load(open(path, encoding='utf-8'))
        d['sections'] = {'unmodelled': '<li>' + '</li><li>'.join(mod.NOT_MODELLED) + '</li>', 'references': []}
        d['changes'] = [dict(id='chg-' + i, **v) for i, v in chg.items()]
        d['gone'] = getattr(mod, 'GONE', {})
        json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        print('wrote', path, [l['id'] for l in d['lines']])


# --- Zlínsko ------------------------------------------------------------------------------------------------------------
OT, ZS, LI, VI = 'Otrokovice', 'Zlín střed', 'Lípa nad Dřevnicí', 'Vizovice'
A_S11 = 'Otrokovice – Zlín – Vizovice'
LINES = [
    {
        'id': 'z-s11', 'name': 'S11', 'area': A_S11, 'svc': ['7211', '7201'], 'every': 30,
        'rep_out': '14241', 'rep_in': '14242', 'turns': [5, 10], 'terminal': [OT, VI],
        # Lípa is timed too: the game's trains need 14 min for Vizovice – Zlín, not 25, and without it they would find the Zlín slot before their own still open
        'wait_points': {('out', ZS): 'crossing with the train to Otrokovice', ('out', LI): 'crossing with the train to Otrokovice',
                        ('in', LI): 'crossing with the train to Vizovice', ('in', ZS): 'crossing with the train to Vizovice'},
        'tracks': {(ZS, 'Zlín-Prštné'): '1', ('Zlín-Malenovice', 'Zlín-U mlýna'): '2'},  # your platform signs: N3 and N2 Otrokovice
        'notes': [
            'Every 30 min from Otrokovice at :19 and :49 and from Vizovice at :19 and :49. A few real trains leave Otrokovice 1 or 2 min off (13:50, 14:17, 15:50, 17:50).',
            'Single track. The trains cross at Zlín střed, where they wait 10 min towards Vizovice and 6 min towards Otrokovice, at Lípa nad Dřevnicí (:58 – :02, :28 – :32) and at Zlín-Malenovice (:27 – :29, :57 – :59). All three have two platform tracks in your save.',
            'Your trains are faster than the real ones between Zlín and Vizovice. The timetable at Lípa nad Dřevnicí keeps them in the right slot.',
            'Turns: 9 min at Vizovice, 11 min at Otrokovice.',
            'Tracks: Zlín střed 2 and Zlín-Malenovice 1 towards Vizovice, Zlín střed 1 and Zlín-Malenovice 2 towards Otrokovice, as on your platform signs.',
            f"Vehicles: ČD 844 RegioShark, one unit (2026 formation), as in the save ({OBJ['844']}).", 'Leave up to: automatic.'],
        'game': {'line': 1557, 'after': 'S1 (Os303/2) stays without trains: no S1 runs in the afternoon.'},
    },
]
LEFT_OUT = {
    'S11: early and late trains to and from Zlín střed only': '14264 14265 14272 14273 14274 14275',
    'S11: trains that run on to, or come from, Hulín, Přerov or Staré Město': '14206 14213 14216 14227 14246 14254',
    'S1: Kroměříž – Otrokovice – Zlín – Vizovice, morning and evening': '14207 14214 14255 14261 14266',
    'S4: Kojetín 6:03 – Hulín – Zlín – Vizovice, once a day': '14211',
    'Sp Přerov – Zlín and Zlín – Otrokovice, at night': '1650 1651',
    'R18 to and from Zlín střed, once a day each way': '894 897',
    'EC Warszawa – Budapest, once a day each way': '130 131',
}
NOT_MODELLED = [
    '<b>S11 to and from Zlín střed only:</b> Vizovice 4:49 and 21:31, Zlín střed 5:19, 12:50 and 22:38, Otrokovice 19:46.',
    '<b>S11 beyond Otrokovice:</b> Vizovice 5:50, 8:19, 17:49 and 20:49 run on to Staré Město, Hulín or Přerov; Staré Město 7:01 and 12:26 run through to Vizovice. In the game they end and start at Otrokovice.',
    '<b>S1 Kroměříž – Hulín – Otrokovice – Zlín – Vizovice:</b> five trains, none between 12:00 and 20:00 (Přerov 5:15, Vizovice 7:49, Kroměříž 10:49 and 20:53, Zlín střed 20:33). Your Os303/2 [S1] has no trains: leave it empty or delete it.',
    '<b>S4 Kojetín 6:03 – Vizovice:</b> once a day.',
    '<b>Sp Přerov 0:15 – Zlín střed</b> and <b>Zlín střed 3:06 – Otrokovice:</b> at night.',
    '<b>R18 Praha – Zlín:</b> Zlín střed 5:29 and Praha-Vršovice 18:48, once a day each way (the R18 card is on Uherskohradišťsko).',
    '<b>EC Warszawa – Budapest:</b> once a day each way through Otrokovice (your Ex4/3).',
    '<b>Other trains at Otrokovice, Tlumačov, Napajedla and Spytihněv:</b> S9 and Ex4 on Břeclavsko · Hodonínsko, LE Bratislava on Brno-venkov, R18 on Uherskohradišťsko, R13 Brno – Olomouc on Olomoucko.',
    '<b>Trains at Luhačovice, Slavičín and Bylnice:</b> S5, Sp5, S53 and R18 on Uherskohradišťsko; <b>at Bylnice, Brumov and Valašské Klobouky:</b> S2 on Vsetínsko · Valašsko.',
]
SHARED = {A_S11: ['Otrokovice is on the Přerov – Břeclav line. S11 has the line to Zlín and Vizovice to itself all afternoon.']}
INV = {'7211', '7201', '7210'}
