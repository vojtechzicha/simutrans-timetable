"""Train cards of Litoměřicko, and the shared part of the four Ústecký kraj pages (23 Dec 2026): jr27_litomericko.py, jr27_lounsko-chomutovsko.py,
jr27_teplicko-mostecko.py, jr27_decinsko-ustecko.py. JR2027, Mon–Fri 11–15 Jan 2027; the game as it was on 28 Dec 2026 (data/raw/save/2026-12-28/full_export.json; its
tracks at some stations have new numbers since 22 Dec: 'platform/track', as 1/7 at Ústí nad Labem hl. n.).

The shared part is copied from jr27_plk.py of 22 Dec 2026 (nothing is imported from it: importing it would turn on its altered legs):
- load(): the shared loader, the trains of Tuesday 12 January 2027 that it leaves out (tuesday()), and the made-up or altered legs of the pages (MAKE; each explained where it is made).
- with_stops(), later(), part(), joined(): pieces of real trains as legs.
- build_line(): the shared builder's line plus real_nums, stay (an entry's own words), slots, slot_trains, loops.
- of a card's line: tracks, type, terminal, couples, slots, stations, typed_legs, works (one sentence on a closure in 2027), part_of (a built part: its real trains are those of the
  full card that stop at both its ends, all day; also_real: more numbers). A list of real trains gives the time at the station it names.
- game: {'line': save line id, 'keep': the owner's own entries that stay, 'waypoints_in': {entry number: 'waypoint x,y (why)'}: typed after an entry that stays}. typed(): a save line as a first card leaves it, for a second list on top of it.
- changes(): the save's line against the card, entry by entry along the round.
Of this kraj:
- check_kraj(): every workday train that stops in the kraj is decided once: on a card here, on a published page (Trains: PID, Trains: long distance), left out with a
  reason, a pointer to a kraj nobody designs yet (POINT), or still to be designed (PENDING, empty when the pages are done).

python3 jr27_<page>.py                 checks and the summary          --write     also writes kraj/data/<page>_rail.json (sections, changes, gone included)
python3 jr27_<page>.py --changes       the change lists                python3 jr27_litomericko.py --inventory    every train of the kraj with its decision
python3 jr27_litomericko.py --existing the published cards of the kraj against the save and the real trains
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

PAGES = ['litomericko', 'lounsko-chomutovsko', 'teplicko-mostecko', 'decinsko-ustecko']
NAME = {'litomericko': 'Litoměřicko', 'lounsko-chomutovsko': 'Lounsko · Chomutovsko', 'teplicko-mostecko': 'Teplicko · Mostecko', 'decinsko-ustecko': 'Děčínsko · Ústecko'}
MODULE = {p: 'jr27_' + p for p in PAGES}
DATA = os.path.join(HERE, '..', 'kraj', 'data')

FULL = {'Sebnitz(Sachs)': 'Sebnitz (Sachs)', 'Rathmannsdorf(Pirna)': 'Rathmannsdorf (Pirna)', 'Porschdorf(Pirna)': 'Porschdorf (Pirna)', 'Krippen Hp': 'Krippen', 'Ústí n. L. hl. n.': 'Ústí nad Labem hl. n.', 'Ústí n.L. západ': 'Ústí nad Labem západ', 'Ústí n.L.-Střekov': 'Ústí nad Labem-Střekov', 'Litoměřice hor.n.': 'Litoměřice horní nádraží',
        'Benešov n.Pl.': 'Benešov nad Ploučnicí', 'Mikulášovice dol. n.': 'Mikulášovice dolní nádraží', 'Krupka-Bohosudov z': 'Krupka-Bohosudov zastávka',
        'Kralupy n.V.': 'Kralupy nad Vltavou', 'Praha Masaryk. n.': 'Praha Masarykovo nádraží'}
base.FULL.update({k_: v_ for k_, v_ in FULL.items() if k_ not in base.FULL})
base.CATS.update({'50': 'EC', '63': 'IC', '69': 'Ex', '94': 'SC', '209': 'rj', '9003': 'LE', '9004': 'RJ', '70': 'EN'})
LEAVE = 'Leave up to: 30 min on every timed entry.'
AUTO = 'Leave up to: automatic.'
ASIS = 'Leave up to: as in your game.'  # a built line that runs on time: nothing to type for it (kb/rules/in-game.md: fewest moves)
MORE = 'Leave up to: 30 min on the new entries; those you have stay as they are.'  # the full line of a card with a built part

# --- the save of 28 Dec 2026 ----------------------------------------------------------------------------------------
STOP_TYPE = {0: 'regular', 1: 'terminal', 2: 'all_off', 3: 'only_load', 4: 'only_unload', 5: 'hold'}  # compared with the Olomoucký extract of the same export


TRACK = set()  # every tile with a track


def read_save():
    """rail lines, their entries and every station's rail tracks, in the shape of the Olomoucký .tsv files"""
    d = json.load(open(os.path.join(HERE, 'data', 'raw', 'save', '2026-12-28', 'full_export.json'), encoding='utf-8'))
    TRACK.update((t[0], t[1]) for t in d['tracks']['tiles'])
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
SAME = {'Lišany u Žatce': 'Lešany u Žatce', 'Švihov u Jesenice': 'Švihov'}  # the timetable's name -> the save's


def key(n):
    return bt.norm(SAME.get(n, n))


def link_parts(lines):
    """part_of: the id of the full card -> the card itself"""
    for L in lines:
        if isinstance(L.get('part_of'), str):
            L['part_of'] = next(z for z in lines if z['id'] == L['part_of'])


def in_save(n):
    return bool(platforms(n))


# --- the data and the altered legs ----------------------------------------------------------------------------------
_load = getattr(base.load, 'inner', base.load)  # run as a script this file is read twice (it imports itself as a module): never wrap its own wrapper
_CACHE = []
MAKE = []  # functions of the pages that add their made-up legs: f(by, wd)


def _st(name, arr, dep, **kw):
    return dict({'name': name, 'arr': arr, 'dep': dep, 'req': False}, **kw)


def _later(rows, m):
    return [dict(l, arr=None if l.get('arr') is None else l['arr'] + m, dep=None if l.get('dep') is None else l['dep'] + m) for l in rows]


def shifted(rec, m, num=None):
    """a train m minutes later"""
    return dict(rec, num=num or rec['num'], raw=_later(rec['raw'], m), stops=_later(rec['stops'], m))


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


def part(rec, a, b, m=0, num=None):
    """the train rec from a to b, m minutes later"""
    def cut(rows, name):
        n = [name(z) for z in rows]
        return [dict(z) for z in rows[n.index(a):n.index(b) + 1]]
    r = shifted(dict(rec, stops=cut(rec['stops'], lambda z: z['name']), raw=cut(rec['raw'], lambda z: base.full(z['name']))), m, num)
    r['stops'][0]['arr'] = r['stops'][-1]['dep'] = None
    return r


def joined(num, *recs):
    """pieces one after the other as one leg: the station where they meet once, with the arrival of the first and the departure of the second"""
    st, raw = [dict(s) for s in recs[0]['stops']], [dict(z) for z in recs[0]['raw']]
    for r in recs[1:]:
        assert st[-1]['name'] == r['stops'][0]['name'] and r['stops'][0]['dep'] > st[-1]['arr'], (num, st[-1], r['stops'][0])
        st[-1]['dep'] = raw[-1]['dep'] = r['stops'][0]['dep']
        st += [dict(s) for s in r['stops'][1:]]
        raw += [dict(z) for z in r['raw'][1:]]
    return dict(recs[0], num=num, raw=raw, stops=st)


DAY = dt.date(2027, 1, 12)  # the design day
WEEKDAY = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday')


def _daywords(days):
    """{Monday .. Thursday} -> 'Monday to Thursday', {Tuesday, Thursday} -> 'Tuesday and Thursday'"""
    n = sorted(d.weekday() for d in days)
    if len(n) > 2 and n == list(range(n[0], n[-1] + 1)):
        return f'{WEEKDAY[n[0]]} to {WEEKDAY[n[-1]]}'
    w = [WEEKDAY[i] for i in n]
    return ', '.join(w[:-1]) + ' and ' + w[-1] if len(w) > 1 else w[0] + ' only'


def tuesday(by, wd):
    """the trains of the kraj that run on the design day but whose number does not run on all five days (R 1099 Monday to Thursday; on Fridays the train has another number and another
    end): the shared loader leaves them out without a word. Each has 'days', which its card says"""
    have = {r['num'] for r in wd}
    for t in json.load(open(base.TRAINS, encoding='utf-8')):
        st = [l for l in t['locs'] if base.PA & set(l['act'])]
        if len(st) < 2 or st[0]['num'] in have or not base.runs(t, DAY) or not KRAJ & {base.full(l['name']) for l in st}:
            continue
        rec = dict(base.record(t, False), days=_daywords([d for d in base.WEEK if base.runs(t, d)]))
        assert rec['num'] not in {r['num'] for r in wd}, rec['num']
        by[rec['num']] = rec
        wd.append(rec)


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


load.inner = _load
base.load = load

# --- the builder ------------------------------------------------------------------------------------------------------
_build_line = getattr(base.build_line, 'inner', base.build_line)


def _hours(t):
    """'terminus, 324 min' -> 'terminus, 5 h 24 min'"""
    return re.sub(r'(?<![\d:–] )(?<![\d:])\b(\d{2,4}) min', lambda m: m.group(0) if int(m.group(1)) < 60 else f'{int(m.group(1)) // 60} h' + (f' {int(m.group(1)) % 60:02d} min' if int(m.group(1)) % 60 else ''), t)


def _slots(L, x, by):
    """slot_trains {leg number: 'train numbers'}: the typed departures of every timed entry of that leg are the real minutes of these trains"""
    L.setdefault('slots', {})
    L.setdefault('stay', {})
    for i, nums in L['slot_trains'].items():
        t = x['legs'][i]
        d = 'towards ' + t['stops'][-1]['name']
        for e in x['entries']:
            if e['dir'] != d:
                continue
            at = [(next(s for s in by[n]['stops'] if s['name'] == e['stop'])) for n in nums.split()]
            at.sort(key=lambda s: base.offset(s['dep'], L['every']))
            L['slots'][(e['stop'], d)] = ([base.offset(s['dep'], L['every']) for s in at], ', '.join(base.hm(s['dep']) for s in sorted(at, key=lambda s: s['dep'])))
            st = [int(s['dep']) - int(s['arr']) for s in at if s['arr'] is not None]
            if st and (e['stop'], d) in L['stay']:
                w = f'{min(st)} min' if min(st) == max(st) else f'{min(st)} – {max(st)} min'
                L['stay'][(e['stop'], d)] = L['stay'][(e['stop'], d)].replace('#', w)


def at_station(r, o):
    """a real train's time in a list 'From o': its departure at o, or its own first one where it starts further on"""
    return next((s['dep'] for s in r['stops'] if s['name'] == o and s['dep'] is not None), r['stops'][0]['dep'])


def _runs_part(r, o, d):
    n = [s['name'] for s in r['stops']]
    return o in n and d in n and n.index(o) < n.index(d)


def build_line(L, by, wd):
    x = _build_line(L, by, wd)
    if L.get('slot_trains'):
        _slots(L, x, by)
    if L.get('real_ends'):  # {(from, to) of the card: [(real first stop, real last stop), ...]}: every workday train of the line's codes with these ends
        sv = L['svc'] if isinstance(L['svc'], (list, set, tuple)) else [L['svc']]
        x['real'] = [(o, d, sorted((r for r in wd if str(r['svc']) in sv and (r['stops'][0]['name'], r['stops'][-1]['name']) in ends and r['num'] not in L.get('not_here', '').split()),
                                   key=lambda r: r['stops'][0]['dep'])) for (o, d), ends in L['real_ends'].items()]
    if L.get('real_nums'):
        x['real'] = [(o, d, [by[n] for n in nums.split()]) for o, d, nums in L['real_nums']]
    if L.get('part_of'):
        rs = {r['num']: r for _, _, v in build_line(L['part_of'], by, wd)['real'] for r in v}
        rs.update({n: by[n] for n in L.get('also_real', '').split()})
        x['real'] = [(o, d, [r for r in rs.values() if _runs_part(r, o, d)]) for o, d in dict.fromkeys((t['stops'][0]['name'], t['stops'][-1]['name']) for t in x['legs'])]
    x['real'] = [(o, d, sorted(rs, key=lambda r: at_station(r, o))) for o, d, rs in x['real']]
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


build_line.inner = _build_line
base.build_line = build_line
_page = getattr(base.page, 'inner', base.page)


def page(lines, **kw):
    # a line whose entries have several departures (slots) gets the Also at column
    h = _page([dict(x, L=dict(x['L'], also=[0] * max(len(e['also']) for e in x['entries']))) if x['L'].get('slots') and not x['L'].get('also') else x for x in lines], **kw)
    h = h.replace('so 1 vehicles)', 'so 1 vehicle)').replace('hl. n..</p>', 'hl. n.</p>')
    for x in lines:
        for e in x['entries']:
            if e.get('every'):  # its own interval in the row
                a = f'<tr><td>{base.e(e["stop"])}</td><td>{base.e(e["dir"])}</td>'
                old = f'{a}<td class="n">{x["L"]["every"]}</td><td class="n">{e["off"]}</td>'
                i = h.index(old, h.index(f'<h3 id="{x["L"]["id"]}">'))
                also = f', also at {", ".join(str(z) for z in e["also"])}' if e['also'] else ''
                h = h[:i] + f'{a}<td class="n">{e["every"]}</td><td class="n">{e["off"]}{also}</td>' + h[i + len(old):]
    for x in lines:  # a real train that differs from the line at both ends: the shared builder names only where it starts
        for o, de, rs in x['real']:
            for r in rs:
                ro, rd = r['stops'][0]['name'], r['stops'][-1]['name']
                if ro != o and rd != de and not x['L'].get('cut_at'):
                    i = h.index(f'<h3 id="{x["L"]["id"]}">')
                    old = f' {r["num"]}, from {base.e(ro)})'
                    i = h.index(old, i)
                    h = h[:i] + f'{old[:-1]} to {base.e(rd)})' + h[i + len(old):]
                a = f'({base.cat_of(r, x["L"])} {r["num"]}'
                i = h.index(a, h.index(f'<h3 id="{x["L"]["id"]}">'))
                if r.get('days'):  # not every day of the week
                    j = h.index(')', i)
                    h = h[:j] + f', {r["days"]}' + h[j:]
                if at_station(r, o) != r['stops'][0]['dep'] and not x['L'].get('cut_at'):  # it starts before o: the time at o, not at its first station
                    old = base.hm(r['stops'][0]['dep']) + ' '
                    assert h[i - len(old):i] == old, (x['L']['id'], r['num'])
                    h = h[:i - len(old)] + base.hm(at_station(r, o)) + ' ' + h[i:]
    for x in lines:  # a line whose round has the same way several times: its own words for the stations
        t = x['L'].get('stations')
        if t:
            i = h.index(f'<h3 id="{x["L"]["id"]}">')
            a = h.index('<p class="stations">', i)
            h = h[:a] + f'<p class="stations"><b>Stations:</b> {base.e(t)}' + h[h.index('</p>', a):]
    return h


page.inner = _page
base.page = page


class _All(set):
    """the stretch inventory of the shared builder is replaced by check_kraj(), train by train"""
    def __contains__(self, x):
        return True


# --- the kraj's stations ----------------------------------------------------------------------------------------------
KRAJ = {base.full(n) for n in '''Benešov n.Pl.|Bečov u Mostu|Blatno u Jesenice|Bohušovice nad Ohří|Bořislav|Brozánky|Bystřany v Čechách|Bílina|Bílina kyselka|Bílina-Chudeřice|Bělušice|Březiny u Děčína|Březno u Chomutova|Březno u Postoloprt|Břvany|Bříza obec|Chlumčany u Loun|Chomutov|Chomutov město|Choratice|Chotějovice|Chotěšov pod Hazmburkem|Chřibská|Ctiněves|Deštnice|Dlažkovice|Dobkovice|Dobroměřice|Dobříň|Dolejší Hůrky|Dolní Habartice|Dolní Podluží|Dolní Poustevna|Dolní Zálezly|Dolní Žleb|Dolní Žleb zastávka|Domoušice|Dubany|Dubičná|Duchcov|Děčín hl. n.|Děčín východ|Děčín-Prostřední Žleb|Děčín-Přípeř|Děčín-Čertova Voda|Františkov nad Ploučnicí|Hněvice|Holedeček|Horní Beřkovice|Horní Kamenice|Horní Podluží|Horní Poustevna|Horní Řepčice|Hostomice nad Bílinou|Hořetice|Hoštka|Hradiště v Čechách|Hrdly|Hrobce|Háj u Duchcova|Hřivice|Jedlová|Jeníkov-Oldřichov|Jimlín|Jirkov|Jirkov zastávka|Jiřetín pod Jedlovou|Kadaň|Kadaň předměstí|Kadaň-Bystřice|Kadaň-Prunéřov|Kleneč|Klášterec nad Ohří|Konětopy|Kostomlaty pod Řípem|Kotvina|Koštice nad Ohří|Koštov|Krupka-Bohosudov z|Kryry|Krásná Lípa|Krásná Lípa město|Kytlice|Křesín|Křešice u Litoměřic|Lbín|Lenešice|Libochovany|Libochovice|Libochovice město|Libčeves|Liběšice|Lipová u Šluknova|Litochovice nad Labem|Litoměřice Cihelna|Litoměřice hor.n.|Litoměřice město|Litvínov|Litvínov město|Lišany u Žatce|Lom u Mostu|Lom u Mostu zastávka|Louka u Litvínova|Louny|Louny město|Louny střed|Lovosice|Lovosice město|Lovosice závod|Lukavec|Malá Veleň|Malé Žernoseky|Markvartice|Mikulášovice dol. n.|Mlýny|Mnetěš|Mojžíř|Most|Most-Kopisty|Most-Minerva|Málkov|Měcholupy|Neštědice|Neštěmice|Nové Kopisty|Obrnice|Ohníč|Oleško|Opočno u Loun|Osek|Osek město|Peruc|Perštejn|Petrohrad|Ploskovice|Podbořany|Podsedice|Polepy|Postoloprty|Povrly|Povrly-Roztoky|Počerady|Prackovice nad Labem|Proboštov|Prosetice|Pátek|Radejčín|Roudnice nad Labem|Roudnice nad Labem město|Roudnice nad Labem-Bezděkov|Roudnice nad Labem-Hracholusky|Rtyně nad Bílinou|Rumburk|Rybniště|Sebuzín|Slatina pod Hazmburkem|Slavětín nad Ohří|Solopysky|Stadice|Starý Šachov|Straškov|Sulejovice|Světec|Telce|Teplice v Čechách|Teplice zámecká zahrada|Touchovice u Loun|Trmice|Trnovany|Trnovany u Litoměřic|Tvršice|Třebenice|Třebenice město|Třebušice|Třebívlice|Valdek|Varnsdorf|Varnsdorf - pivovar Kocour|Varnsdorf staré nádraží|Veletice|Velké Žernoseky|Velký Šenov|Velký Šenov zastávka|Veltěže|Velvěty|Veselé pod Rabštejnem|Vilsnice|Vilémov u Šluknova|Volevčice|Vražkov|Vrbno nad Lesy|Vroutek|Výškov v Čechách|Záluží|Úpohlavy|Úpořiny|Ústí n. L. hl. n.|Ústí n.L. západ|Ústí n.L.-Střekov|Ústí nad Labem sever|Úštěk|Česká Kamenice|Čížkovice|Řehlovice|Řetenice|Šluknov|Šluknov zastávka|Štětí|Žalany|Žalany zastávka|Žalhostice|Žatec|Žatec západ|Želenice nad Bílinou|Želeč|Želénky|Židovice|Žim|Žiželice'''.replace('\n', '').split('|')}
# --- the other pages: which trains they have --------------------------------------------------------------------------
PID, LONG = 'Trains: PID', 'Trains: long distance'
CARDS = {  # the published cards that run in the kraj: the save's line, the module that has the card
    'p126': ('548', 'jr27_s5'), 'p124': ('2517', 'jr27_s5'), 'p123': ('2502', 'jr27_s5'), 's40l': ('454', 'jr27_s5'), 'p095': ('2633', 'jr27_s5'), 'p096': ('1992', 'jr27_s5'), 'p161': ('2188', 'jr27_s5'),
    's4u': ('72', 'jr27_s4'), 's4k': ('2648', 'jr27_s4'), 's32': ('435', 'jr27_s4'), 'u32': ('2335', 'jr27_s4'), 'u1': ('2075', 'jr27_ustecky'),
    'r20': ('112', 'jr27_ld_north'), 'ex5': ('47', 'jr27_ld_north'), 'r15': ('109', 'jr27_ld_north'), 'r23': ('436', 'jr27_ld_north')}
SHEETS = {PID: ('Trains PID.html', ('p126', 'p124', 'p123', 's40l', 'p095', 'p096', 'p161', 's4u', 's4k', 's32', 'u32', 'u1')), LONG: ('Trains long distance.html', ('r20', 'ex5', 'r15', 'r23'))}
POINT = {  # line code: (page, why): trains of a kraj nobody designs yet (registers/ULK/borders.tsv)
    '5002': ('decinsko-ustecko', 'L2, comes with the Liberecký kraj'), '5004': ('decinsko-ustecko', 'L4, comes with the Liberecký kraj'), '5007': ('decinsko-ustecko', 'L7, comes with the Liberecký kraj'),
    '22': ('decinsko-ustecko', 'R22, comes with the Liberecký kraj'), '94': ('decinsko-ustecko', 'R14 Liberec – Ústí nad Labem, comes with the Liberecký kraj'), '3204': ('lounsko-chomutovsko', 'P4, Plzeň-sever · Rokycansko')}
KV = ('lounsko-chomutovsko', 'U2 and the trains to Karlovy Vary and Cheb, come with the Karlovarský kraj')
PENDING = {}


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
    for name, (f, cards) in SHEETS.items():
        for card, nums in _numbers(open(os.path.join(HERE, '..', '..', f), encoding='utf-8').read()).items():
            if card in cards:
                for z in nums:
                    out[z].append((name, card))
    return out


ELSEWHERE = {  # trains on no card, named under Left out on the page they belong to: (page, why): trains
}


def modules():
    import importlib
    return {p: importlib.import_module(MODULE[p]) for p in PAGES if os.path.exists(os.path.join(HERE, MODULE[p] + '.py'))}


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
        if not KRAJ & {s['name'] for s in r['stops']} or not r['num'].isdigit():
            continue
        t, o = where.get(r['num']), others.get(r['num'], [])
        pages = {z[0] for z in o}
        if t and o and t[0] != 'card' and not pages <= {PID, LONG}:  # a full line repeats the trains of its built part
            twice.append((r['num'], t[1:], o))
        if len(pages) > 1:
            twice.append((r['num'], 'two other pages', o))
        if t is None and o:
            t = ('other page', o[0][0], ' '.join(z[1] for z in o), o[0][0])
        if t is None and r['num'] in _ELSE():
            t = ('left out', *_ELSE()[r['num']])
        ends = {r['stops'][0]['name'], r['stops'][-1]['name']}
        if t is None and str(r['svc']) in POINT:
            t = ('pointer', POINT[str(r['svc'])][0], None, POINT[str(r['svc'])][1])
        if t is None and ends & {'Karlovy Vary', 'Cheb'}:
            t = ('pointer', KV[0], None, KV[1])
        if t is None and str(r['svc']) in PENDING:
            t = ('pending', '', None, PENDING[str(r['svc'])])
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
          f'left out {sum(v for k, v in c.items() if k[0] == "left out")}, pointers {sum(v for k, v in c.items() if k[0] == "pointer")}, '
          f'to be designed {sum(v for k, v in c.items() if k[0] == "pending")}')
    if not quiet:
        for r, t in out:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t[0]}: {t[2] or ''} {t[3]} ({t[1] or ''}) |")
    return out


def _ELSE():
    return {n: (page, None, why) for (page, why), nums in ELSEWHERE.items() for n in nums.split()}


BORDER = set()  # trains of a card that do not stop in the kraj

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
                        'couple': e and L.get('couples', {}).get((s_['name'], e['off']))})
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
    assert tr or len([1 for t in platforms(q['stop']).values() for _ in t]) < 2, (q['stop'], q['dir'], q['next'], 'has several tracks, none named')
    b = [f'{SAME[q["stop"]]} in your game' if q['stop'] in SAME else '', f'track {tr}' if tr else '']  # a stop without a track number has one track only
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
    via = {a: b + ' – ' for a, b in (x['L'].get('game') or {}).get('via', {}).items()}  # {(new stop, next stop): 'waypoint x,y (why)'} typed before that stop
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
        step.append((int(num(last)), 1, f"after entry {num(last)} ({_short(last['stop'])}) add: " + ' – '.join(via.pop((seq[z]['stop'], seq[z]['next']), '') + _words(seq[z], iv, tr[z]) for z in blk)))
    assert not via, (lid, via, 'waypoint for a stop that is no new entry')
    for n, t in (x['L'].get('game') or {}).get('waypoints_in', {}).items():  # after an entry that stays: {its number in the game: 'waypoint x,y (why)'}
        r = next(sv[j] for j in pr.values() if int(num(sv[j])) == n)
        assert tuple(int(z) for z in re.match(r'waypoint (\d+),(\d+)', t).groups()) in TRACK, (lid, t, 'no track there')
        step.append((n, 1, f"after entry {n} ({_short(r['stop'])}) add: {t}"))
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
        if e and int(r['min_loading_pct'] or 0):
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
    if g.get('text'):  # nothing to type yet, in the card's own words
        return g['text']
    if g.get('new'):
        txt = 'Not in your save: ' + g['new']
        if g.get('type_it'):
            txt += ' To type, in order: ' + full_round(x) + '; and again.'
        return txt
    s = SAVE_LINES[str(g['line'])]
    n = int(s['convoy_count'] or 0)
    for r in SAVE_ENT[str(g['line'])]:  # a waypoint that stays has track under it
        assert not r['stop'].startswith('[') or int(r['entry']) + 1 in g.get('waypoints_out', []) or (int(r['x']), int(r['y'])) in TRACK, (g['line'], r['entry'], 'a waypoint without track')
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


OBJ = {  # type: the vehicles of one unit in the game, in order
    '650': 'VZ-RegioJet-650_2-dukzelenozluta-650 + VZ-RegioJet-650_2-dukzelenozluta-651',
    '640': 'VZ-RegioJet-640_2-dukzelenozluta-640 + VZ-RegioJet-640_2-dukzelenozluta-642 + VZ-RegioJet-640_2-dukzelenozluta-641',
    'RJ 654': 'VZ-RegioJet-654-dukzelenozluta-654 + VZ-RegioJet-654-dukzelenozluta-954',
    'DLB 654': 'VZ-DieLanderbahnCZ-654-vogtlandbahn-654-A + VZ-DieLanderbahnCZ-654-vogtlandbahn-654-M + VZ-DieLanderbahnCZ-654-vogtlandbahn-654-B',
    '845': 'VZ-GWTrainRegio-845-dukzelenooranzova-845 + VZ-GWTrainRegio-845-dukzelenooranzova-945',
    '818': 'VZ-AZDPraha-818-svestkovadraha-818-A + VZ-AZDPraha-818-svestkovadraha-818-M + VZ-AZDPraha-818-svestkovadraha-818-B',
    '841.2': 'VZ-CeskeDrahy-841_2-dukzelenobila-841_2',
    'ČD 847': 'VZ-CeskeDrahy-847-najbrt2-847 + VZ-CeskeDrahy-847-najbrt2-847b',
    'ČD 642': 'VZ-CeskeDrahy-642-dukzelenobila-642a + VZ-CeskeDrahy-642-dukzelenobila-642b',
    'DB 642': 'VZ-DBRegio-642-dbcervena-642A + VZ-DBRegio-642-dbcervena-642B'}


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
            if 'To type' in t and L['id'] not in getattr(mod, 'FULL_OF', {}):  # what can't be typed yet is said on the card only
                chg[L['id']] = {'line': L['name'], 'text': t}
    chg.update(getattr(mod, 'MOVED_CHANGES', {}))  # published cards that move to this page
    assert not any('VEH' in n.split() for L in mod.LINES for n in L['notes'])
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
        fo = getattr(mod, 'FULL_OF', {})  # their html stays in areas_html, where the option full of the other sheet's card finds it
        d['full_of'] = {c: {'json': f'{page_id}_rail.json', 'id': i} for i, c in fo.items()}
        d['full_lines'], d['lines'] = [l for l in d['lines'] if l['id'] in fo], [l for l in d['lines'] if l['id'] not in fo]
        json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        print('wrote', path, [l['id'] for l in d['lines']])


def typed(x, lid, new, name):
    """the save's line lid once card x is typed into it, as a save line of its own (new), so that a second change list can start from it"""
    seq, tr = _round(x), track_of(x, lid)
    first = key(_short_key(SAVE_ENT[str(lid)][0]['stop']))
    i0 = next(i for i, q in enumerate(seq) if key(q['stop']) == first)
    iv, rows = x['L']['every'], []
    for n, i in enumerate(list(range(i0, len(seq))) + list(range(i0))):
        q, e = seq[i], seq[i]['e']
        rows.append({'line_id': new, 'entry': str(n), 'stop': SAME.get(q['stop'], q['stop']), 'x': '0', 'y': '0', 'platform': tr[i] or '', 'stop_type': q['type'],
                     'every_min': str(iv) if e else '', 'offset_min': str(e['off']) if e else '', 'also_at_min': ','.join(map(str, e['also'])) if e else '',
                     'departure_window_min': leave_of(iv) if e else '', 'min_loading_pct': '0', 'couple_line_id': '', 'couple_line_name': '', 'couple_max_wait_min': '0'})
    SAVE_ENT[new] = rows
    SAVE_LINES[new] = {'line_id': new, 'name': name, 'convoy_count': str(x['vehicles'])}


def existing():
    """the published cards of the kraj: their values against the save (nothing to type = the owner has them), and their real trains"""
    import importlib
    mods = {m: importlib.import_module(m) for _, m in CARDS.values()}  # before the data is loaded: they add names and legs of their own
    _CACHE.clear()
    by, wd = base.load()
    for cid, (lid, m) in CARDS.items():
        L = dict(next(l for l in mods[m].LINES if l['id'] == cid))
        x = build_line(L, by, wd)
        L['terminal'] = {t['stops'][0]['name'] for t in x['legs']}  # the cards of those pages say terminus, the owner types Terminal
        if L.get('couple'):  # {('out' / 'in', stop): (line, wait)} of the shared builder, in the form of the lists here
            L['couples'] = {(e['stop'], e['off']): L['couple'][k] for k in L['couple'] for e in x['entries'] if e['stop'] == k[1]}
        print(f"== {cid} {L['name']} every {L['every']}, {x['vehicles']} trains" + (f"; save {SAVE_LINES[lid]['name']}, {SAVE_LINES[lid]['convoy_count']} trains" if lid else '; no line of its own checked'))
        if lid:
            for t in changes(x, lid):
                print('    ', t)


# --- Litoměřicko --------------------------------------------------------------------------------------------------------
LI, TR, MO, PO, LO, CL, US, UZ, LM = ('Litoměřice horní nádraží', 'Třebívlice', 'Most', 'Postoloprty', 'Louny', 'Česká Lípa hl. n.', 'Úštěk', 'Ústí nad Labem západ', 'Litoměřice město')
LV, LB, LS, BL = 'Lovosice', 'Libochovice', 'Liběšice', 'Blíževedly'
A_113, A_114, A_072 = 'Litoměřice – Lovosice – Most', 'Postoloprty – Louny – Lovosice – Litoměřice – Česká Lípa', 'Ústí nad Labem – Litoměřice – Štětí'
X = 'crossing with the train the other way'
LINES = [
    {
        'id': 'u10', 'name': 'U10', 'area': A_113, 'svc': '4010', 'every': 120, 'terminal': [LI, MO],
        'rep_out': '25512', 'rep_in': '25515',
        'wait_points': {('out', TR): X, ('in', TR): X},
        'real_ends': {(LI, MO): [(LI, MO)], (MO, LI): [(MO, LI), (MO, LV)]},
        'notes': [
            'Every 2 h from Litoměřice horní nádraží at S:13 and from Most at S:27.',
            'With U10 Třebívlice, Litoměřice – Lovosice – Třebívlice has a train every hour.',
            'Single track: the trains cross at Třebívlice, and at Lovosice with U10 Třebívlice.',
            'Turns: 1 h at Most, 33 min at Litoměřice.',
            f"Vehicles: AŽD 818, one unit (2026 formation; {OBJ['818']}).", LEAVE],
        'game': {'text': 'Nothing to type yet: Os113/1 [U10] Most - Litoměřice hor.n. (0 trains) in your save ends at Bělušice, the first request stop after Most. The track from there to Třebívlice, Lovosice and Litoměřice horní nádraží isn’t built.'},
    },
    {
        'id': 'u10t', 'name': 'U10 Třebívlice', 'area': A_113, 'svc': '4010', 'every': 120, 'terminal': [LI, TR],
        'legs': ['25538', '25539'], 'turns': [3, 10], 'wait_points': {},  # Třebívlice: in 15:56 and a half, out 16:00
        'real_ends': {(LI, TR): [(LI, TR)], (TR, LI): [(TR, LI)]},
        'notes': [
            'Every 2 h from Litoměřice horní nádraží at L:13 and from Třebívlice at S:00, between the U10 trains to Most. One train.',
            'Turns: 4 min at Třebívlice (real), 33 min at Litoměřice.',
            f"Vehicles: AŽD 818, one unit (2026 formation; {OBJ['818']}).", LEAVE],
        'game': {'new': 'the track Lovosice – Třebívlice and Litoměřice horní nádraží aren’t built.'},
    },
    {
        # Postoloprty – Česká Lípa and Postoloprty – Úštěk every 2 h each, together every hour to Úštěk. One round of both: the train from Česká Lípa is in at L:15 and goes on
        # at L:41 to Úštěk, the one from Úštěk is in at S:15 and goes on at S:41 to Česká Lípa. Apart they would need 4 + 3 trains
        'id': 'u11', 'name': 'U11', 'area': A_114, 'svc': '4011', 'every': 120, 'circuit': True, 'terminal': [PO, CL, US],
        'legs': ['6111', '6112', '6137', '6136'], 'turns': [10, 10, 10, 10],
        'wait_points': {(n, st): X for n, sts in (('6111', (LO, LB, LS, BL)), ('6112', (BL, LS, LB, LO)), ('6137', (LO, LB, LS)), ('6136', (LS, LB, LO))) for st in sts}
        | {('6111', LI): 'important station', ('6112', LI): 'important station', ('6137', LI): 'important station', ('6136', LI): 'important station'},
        'real_ends': {(PO, CL): [(PO, CL), ('Louny město', CL), (US, CL)], (PO, US): [(PO, US), (LO, US), ('Louny město', US), (LV, US), (PO, LI)],
                      (CL, PO): [(CL, PO)], (US, PO): [(US, PO), (US, 'Louny město'), (US, 'Libochovice město'), (LI, PO), (LB, PO)]},
        'notes': [
            'Every hour Postoloprty – Louny – Lovosice – Litoměřice – Úštěk, every second train on to Česká Lípa.',
            'From Postoloprty at S:41 to Česká Lípa and at L:41 to Úštěk; back from Česká Lípa at S:34 and from Úštěk at S:22.',
            'One line for both: the train from Česká Lípa goes on to Úštěk, the one from Úštěk to Česká Lípa (26 min at Postoloprty). The round takes 12 h, so 6 trains; two lines would need 7.',
            'Single track: the trains cross at Louny, Libochovice, Lovosice, Liběšice and Blíževedly, and U52 at Čížkovice and Radonice nad Ohří (two tracks there, a waypoint on one of them; nobody stops).',
            'Turns: 26 min at Postoloprty, 1 h 18 min at Česká Lípa, 50 min at Úštěk.',
            f"Vehicles: ČD 841.2, one car (2027 formation; {OBJ['841.2']}).", LEAVE],
        'works': 'Works: Správa železnic plans buses Litoměřice horní nádraží – Blíževedly from 6 August to 3 November 2027.',
        'game': {'new': 'the track Louny – Lovosice – Litoměřice – Česká Lípa isn’t built. Postoloprty – Louny is: type the built part.'},
    },
    {
        'id': 'u11-built', 'name': 'U11 (built part)', 'area': A_114, 'svc': 'none', 'every': 60, 'terminal': [PO, LO], 'temporary': 'built part', 'same_vehicles_as': 'U11',
        'legs': [{'cut': ('6111', PO, LO)}, {'cut': ('6112', LO, PO)}], 'turns': [2, 10], 'wait_points': {}, 'part_of': 'u11', 'also_real': '26701 26702 26703 26704 26705 26707 26709',
        'tracks': {(PO, 'Březno u Postoloprt'): '2', ('Březno u Postoloprt', 'Louny město'): '2', ('Březno u Postoloprt', PO): '1', ('Louny město', 'Březno u Postoloprt'): '1', (LO, 'Louny střed'): '4 at 1832,1627'},
        'notes': [
            'The part your track has: Postoloprty – Louny every hour, from Postoloprty at :41 and from Louny at :59. One train.',
            'It is the only train at Březno u Postoloprt. U52 (Lounsko · Chomutovsko) runs through there every 2 h.',
            'Turns: 3 min at Louny (the real stay), 26 min at Postoloprty.',
            f"Vehicles: ČD 841.2, one car, as U21 and U22 have ({OBJ['841.2']}).", AUTO],
        'game': {'new': 'a new line.', 'type_it': True},
    },
    {
        'id': 'u32l', 'name': 'U32 Litoměřice', 'area': A_072, 'svc': '4032', 'every': 120, 'terminal': [UZ, LM],
        'rep_out': '6473', 'rep_in': '6472', 'wait_points': {},
        'real_ends': {(UZ, LM): [(UZ, LM)], (LM, UZ): [(LM, UZ)]},
        'tracks': {(UZ, 'Ústí nad Labem-Střekov'): '4', (LM, 'Ústí nad Labem-Střekov'): '2'},
        'notes': [
            'Fast trains Ústí nad Labem západ – Litoměřice město every 2 h, between S32 and U32 Štětí: from Ústí nad Labem západ at L:38, from Litoměřice at S:11. One train.',
            'It stops only at Ústí nad Labem-Střekov.',
            'Turns: 10 min at Litoměřice (real), 62 min at Ústí nad Labem západ.',
            'Tracks: Ústí nad Labem západ 4, because S32, U32 Štětí and R23 use 3 and R23 stands on 5; Litoměřice 2.',
            f"Vehicles: RegioJet 654, one unit of two cars, as your U13 trains have ({OBJ['RJ 654']}).", LEAVE],  # RegioJet ÚK (3752) runs it, as U5, U13 and U16; S32 and U32 Štětí are RegioJet's (3246)
        'game': {'new': 'a new line.', 'type_it': True},
    },
]
link_parts(LINES)
LEFT_OUT = {
    'S4 Ústí (Trains: PID): early and late trains, and the trains Ústí nad Labem – Roudnice nad Labem in hours without a train to Praha': '6900 6902 6970 6943 6944 6945 6946 6947 6948 6951 6953 6989',
    'S32 (Trains: PID): the early train from Mělník, and Ústí nad Labem západ 17:03 and 23:03 – Mělník': '6400 6419 6425',
    'S43 (Trains: PID): the 19:59 from Neratovice runs on to Roudnice nad Labem': '6988',
    'U21 (Trains: PID): the last trains, change at Straškov': '19641 19627',
    'U10: the first and last trains, only Litoměřice – Lovosice or to and from Ústí nad Labem': '25545 25546 25547 25548 25549',
    'U11: the shuttle Postoloprty – Louny in hours without a through train': '26701 26702 26703 26704 26705 26707 26709',
    'U11: Litoměřice – Lovosice and Litoměřice – Libochovice, early and late': '6170 6172 6174 6173 6175 6153 6140',
    'U54: early and late trains Ústí nad Labem – Roudnice nad Labem – Hněvice, and one pair to Lovosice at noon': '1480 1481 1482 1483 1484 1485 1486 1487 6850 6851 6853 6881 6962',
}
NOT_MODELLED = [
    '<b>U54:</b> Ústí nad Labem 12:42 – Lovosice and back 13:04, and the trains between Děčín, Ústí nad Labem and Roudnice nad Labem before 7:00 and after 21:00. S4 Ústí, R20 and U52 run on this road all day. Your Os090/1 has no trains: nothing to type.',
    '<b>U10 early and late:</b> Lovosice 1:12 and 4:43 – Litoměřice, Litoměřice 21:13 – Ústí nad Labem and back 22:26, Litoměřice 0:39 – Lovosice.',
    '<b>U11 on a part of the line:</b> Litoměřice 8:43, 20:43 and 22:13 – Lovosice, Lovosice 21:00 and 22:33 – Litoměřice, Libochovice město 8:24 – Litoměřice, Litoměřice 23:34 – Libochovice město. The shuttle Postoloprty – Louny (from Postoloprty 7:41, 9:41, 11:41, 21:38 and 23:16, from Louny 10:00 and 12:00) runs in hours in which here a U11 runs through.',
    '<b>U32 to and from Mělník:</b> Ústí nad Labem západ 17:03 and 23:03 – Mělník, Mělník 4:52 – Ústí nad Labem západ. Here U32 Štětí ends at Štětí.',
    '<b>U6 Lovosice – Radejčín:</b> no trains until 11 December 2027; bus 097 runs there. The trains Radejčín – Teplice are on Teplicko · Mostecko.',
]
SHARED = {
    A_113: ['Litoměřice – Lovosice – Čížkovice also has U11 every hour.'],
    A_114: ['Čížkovice – Louny – Postoloprty also has U52 (Lounsko · Chomutovsko) every 2 h.'],
    A_072: ['Ústí nad Labem západ – Litoměřice město: S32 at S:03, U32 Štětí at L:03, U32 Litoměřice at L:38; back S32 at L:26, U32 Štětí at S:26, U32 Litoměřice at S:11. R23 runs every 2 h too.'],
}
INV = {'4010', '4011', '4054'}
# built cards of Trains: PID: RegioJet runs S32 and U32 since 13 December 2026
# Sebuzín, 12:00 - 20:00: two of the four S32 to Ústí stop there (13:40, 17:40), no S32 to Lysá; two of the three trains of the U32 minute from Ústí (15:15, 17:15), no U32 back
_RJ = f"one RegioJet 650, a unit of two cars ({OBJ['650']})"
MOVED_CHANGES = {
    's32': {'line': 'S32', 'text': 'In your save: Os072/1 [S32,U32] Ústí n/L západ - Lysá n/L (2 trains). To type: after entry 37 (Libochovany) add: Sebuzín (track 3). This stop moves here from U32 Štětí. '
                                   'New vehicles: both ČD sets go, 362 and 162 with their three coaches (Bdmtee281, Bdmtee275, Bfhpvee295). On each train comes ' + _RJ + '. The times and the other stops stay.'},
    'u32': {'line': 'U32 Štětí', 'text': 'In your save: Os072/2 [U32] Ústí n/L západ - Štětí (1 train). To type: remove entry 17 (Sebuzín, towards Ústí nad Labem západ). S32 stops there instead; type its list first. '
                                         'New vehicles: the ČD set goes, 162 with its three coaches (Bdmtee281, Bdmtee275, Bfhpvee295). Instead comes ' + _RJ + '. The times and the other stops stay.'},
}

if __name__ == '__main__':
    # run as the module the pages import, so there is one cache and one set of patches
    import jr27_litomericko as me
    if '--existing' in sys.argv:
        me.modules(), me.existing()
    elif '--inventory' in sys.argv:
        me.modules(), me.check_kraj(quiet=False)
    elif not me.LINES:
        me.modules(), me.check_kraj()
    else:
        me.main(me, 'litomericko')
