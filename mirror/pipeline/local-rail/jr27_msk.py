"""Shared part of the train cards of the Moravskoslezský kraj pages (22 Dec 2026): jr27_msk_karvinsko.py, jr27_msk_frydecko_tesinsko.py,
jr27_msk_novojicinsko.py, jr27_msk_opavsko.py, jr27_msk_bruntalsko.py. JR2027, Mon–Fri 11–15 Jan 2027, save export of 22 Dec 2026.

The 2 Dec parts (jr27_odis_*.py, Trains ODIS.html) are not touched; card ids o-… are kept for cards that move.
- load(): the shared loader plus every made-up or altered leg of the five pages (each explained where it is made).
- build_line(): the shared builder's line plus real_nums, stay (an entry's own words), bus (replacement buses: typed a minute earlier at the ends).
- of a card's line: tracks {(stop, next stop): track, 'n at x,y' where two tracks have the number}, like [save lines whose tracks added stops take],
  arrive {stop: track} (an entry of its own on arrival, all off), couples {(stop, offset): (line, wait)}, slots {(stop, direction): ([offsets], real times)}.
- check_kraj(): every workday train that stops in the kraj is on one of the five pages' cards, on another sheet's card (named) or left out with a
  reason (LEFT_OUT of each page); the build stops on an undecided train and on one decided twice.
- changes(): the save's line(s) against the card, entry by entry along the round: stops in / out, timetable old → new, stop types, tracks, Leave up to.
- write(): kraj/data/<page>_rail.json (the format of svitavsko_rail.json) plus 'sections' (left-out trains) and 'changes' (one entry per card).

python3 jr27_msk_<page>.py                 checks and the summary
python3 jr27_msk_<page>.py --write         also writes the part
python3 jr27_msk.py --inventory            every train of the kraj with its decision
"""
import collections
import csv
import json
import os
import re
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_012_014_235 as base  # noqa: E402
import build_trains as bt  # noqa: E402

PAGES = ['karvinsko', 'frydecko-tesinsko', 'novojicinsko', 'opavsko', 'bruntalsko']
NAME = {'karvinsko': 'Karvinsko · Orlovsko · Havířovsko', 'frydecko-tesinsko': 'Frýdecko · Těšínsko', 'novojicinsko': 'Novojičínsko',
        'opavsko': 'Opavsko · Hlučínsko', 'bruntalsko': 'Bruntálsko'}
MODULE = {p: 'jr27_msk_' + p.replace('-', '_') for p in PAGES}
DATA = os.path.join(HERE, '..', 'kraj', 'data')

base.FULL.update({
    'Frenštát p.R.': 'Frenštát pod Radhoštěm', 'Frenštát p.R. město': 'Frenštát pod Radhoštěm město',
    'Chotěbuz (Kocobędz)': 'Chotěbuz', 'Třinec-Konská (Trzyniec-Końska)': 'Třinec-Konská', 'Vendryně (Wędrynia)': 'Vendryně',
    'Střítež (Trzycież)': 'Střítež', 'Ropice-Zálesí (Ropica-Zalesie)': 'Ropice-Zálesí', 'Dolní Benešov - Zábřeh': 'Dolní Benešov-Zábřeh',
    'Nové Heřminovy z': 'Nové Heřminovy', 'Skrbovice z': 'Skrbovice', 'Pocheň z': 'Pocheň', 'Karlovice zastávka z': 'Karlovice zastávka',
    'Vrbno p.Prad.zast. z': 'Vrbno pod Pradědem zastávka', 'Třemešná ve Sl.ú.r.': 'Třemešná ve Slezsku (narrow gauge)',
    'Svrčinovec zast. z': 'Svrčinovec zastávka',
})
base.CATS.update({'50': 'EC', '63': 'IC', '69': 'Ex', '94': 'SC', '209': 'rj', '9003': 'LE', '9004': 'RJ', '70': 'EN'})

# --- the save of 22 Dec 2026 ----------------------------------------------------------------------------------------
SAVE_DAY = '22 December 2026'
bt.SAVE_DIR = os.path.join(HERE, 'data', 'raw', 'save', '2026-12-22')
bt.SAVE_LINES, bt.SAVE_ENT = bt.load_save()
SAVE_LINES, SAVE_ENT = bt.SAVE_LINES, bt.SAVE_ENT
SAME = {'Dobratice-Vojkovice': 'Dobratice nad Prašivou', 'Střítež': 'Střítež u Českého Těšína', 'Klokočov': 'Klokočkov',
        'Mošnov, Ostrava Airport': 'Letiště Leoše Janáčka Ostrava', 'Albrechtice u Českého Těšína': 'Albrechtice u Českého Těšín',
        'Hlubočky-Mariánské Údolí': 'Hlubočky-Mariánské údolí'}  # the timetable's name -> the save's


def key(n):
    return bt.norm(SAME.get(n, n))


with open(os.path.join(bt.SAVE_DIR, 'msk_stops.tsv'), encoding='utf-8') as _f:
    RAIL_STOPS = set().union(*(bt.norms(r['name']) for r in csv.DictReader(_f, delimiter='\t') if int(r['rail_tracks'] or 0) > 0))
for _e in SAVE_ENT.values():
    for _r in _e:
        if not _r['stop'].startswith('['):
            RAIL_STOPS |= bt.norms(_r['stop'])


def in_save(n):
    return key(n) in RAIL_STOPS


# --- the data and the altered legs ----------------------------------------------------------------------------------
_load = base.load
_CACHE = []
MO, MZ = 'Mosty u Jablunkova', 'Mosty u Jablunkova zastávka'
SU, VI, BU = 'Suchdol nad Odrou', 'Vítkov', 'Budišov nad Budišovkou'
NAD = json.load(open(os.path.join(HERE, 'data', 'raw', 'nad140', '900140_2026-12-22.json'), encoding='utf-8'))


def _st(name, arr, dep, **kw):
    return dict({'name': name, 'arr': arr, 'dep': dep, 'req': False}, **kw)


def load():
    if _CACHE:
        return _CACHE[0]
    by, wd = _load()
    wd = [r for r in wd if r['stops']]

    # S2 to Mosty u Jablunkova zastávka (owner, 10 Dec 2026): no train may stand there (both tracks are the main line), so as the save's
    # Os320/2 does, it drops everyone at the zastávka, waits empty on track 1 at Mosty and goes back to pick up. Os 3419 + Mosty :53 – :00 +
    # zastávka; zastávka S:04, Mosty :06, then the minutes of Os 3430 an hour earlier (on time again at Bystřice :26).
    out, back = by['3419'], by['3430']
    z = out['stops'][-1]['arr']
    assert out['stops'][-1]['name'] == MZ and back['stops'][0]['name'] == MO and int(z) == 950, 'S2 changed: redo the zastávka legs'
    by['S2 zast out'] = dict(out, num='3419 with the wait at Mosty u Jablunkova', stops=out['stops'][:-1] + [
        _st(MZ, z, z + 1, type='all off', track='1'), _st(MO, z + 3, 960, note='track 1, stop type all off', type='all off', track='1'), _st(MZ, 963, None)])
    m = back['stops'][0]['dep'] - 60
    by['S2 zast back'] = dict(back, num='3430 an hour earlier from the zastávka', stops=[
        _st(MZ, None, 964, note='picks up, goes back'), _st(MO, m, m)] + [
        dict(s, arr=s['arr'] - 60, dep=None if s['dep'] is None else s['dep'] - 60) for s in back['stops'][1:]])

    # S33 13313: Os 13313 (Budišov 16:38) leaves Vítkov at 17:01, not 17:05, on the minutes of Os 13311 an hour later, so that it crosses the next
    # train going out at Odry like every other hour (same arrival at Suchdol, :52).
    a, b = by['13313'], by['13311']
    na, nb = [s['name'] for s in a['stops']], [s['name'] for s in b['stops']]
    assert na == nb and int(a['stops'][-1]['arr']) == int(b['stops'][-1]['arr']) + 60, 'S33 changed: redo S33 13313'
    k = na.index(VI)
    st = [dict(s) for s in a['stops'][:k]] + [dict(a['stops'][k], dep=b['stops'][k]['dep'] + 60)] + [
        dict(s, arr=s['arr'] + 60, dep=None if s['dep'] is None else s['dep'] + 60) for s in b['stops'][k + 1:]]
    by['S33 13313'] = dict(a, num='13313', stops=st, raw=[])

    # S3/S4: Hranice 16:18 → Bohumín 17:47 (Os 3319), then on to Petrovice on the minutes Os 3311 has from Bohumín (13:49), 4 h later
    a, b = by['3319'], by['3311']
    nb = [s['name'] for s in b['stops']]
    k = nb.index('Bohumín')
    assert a['stops'][-1]['name'] == 'Bohumín' and int(a['stops'][-1]['arr']) == int(b['stops'][k]['arr']) + 240, 'S3/S4 changed: redo the round'
    by['S3/S4 back'] = dict(a, num='3319', raw=[], stops=[dict(s) for s in a['stops'][:-1]] + [
        dict(a['stops'][-1], dep=b['stops'][k]['dep'] + 240)] + [
        dict(s, arr=s['arr'] + 240, dep=None if s['dep'] is None else s['dep'] + 240) for s in b['stops'][k + 1:]])

    # Bohumín – Chałupki: at Chałupki (two passenger tracks, both used by Ex1 and Ex4) everyone gets off, the train waits on freight track 3 and
    # comes back to pick up for Os 2963 (18:03)
    a, b = by['2958'], by['2963']
    ch = a['stops'][-1]
    assert ch['name'] == 'Chałupki' and b['stops'][0]['name'] == 'Chałupki', 'Chałupki changed'
    t0 = b['stops'][0]['dep'] - 120
    by['CH out'] = dict(a, num='2958', stops=a['stops'][:-1] + [
        _st('Chałupki', ch['arr'], ch['arr'] + 1, type='all off', track='1'), _st('Chałupki', ch['arr'] + 3, t0 - 2, note='track 3, stop type all off', type='all off', track='3'),
        _st('Chałupki', t0 - 1, None)], raw=[])

    # replacement buses for S11 / S12, all JR2027: line 900140 (ČD Bus), every trip of an ordinary workday
    for n, t in NAD.items():
        rec = {'num': '140/' + n, 'svc': 'NAD', 'all5': True, 'raw': [],
               'stops': [_st(s[0], s[1], s[2]) for s in t['stops']]}
        rec['stops'][0]['arr'] = None
        rec['stops'][-1]['dep'] = None
        by[rec['num']] = rec
        wd.append(rec)
    _CACHE.append((by, wd))
    return by, wd


base.load = load

# --- the builder ------------------------------------------------------------------------------------------------------
_build_line = base.build_line


def build_line(L, by, wd):
    x = _build_line(L, by, wd)
    if L.get('real_nums'):
        x['real'] = [(o, d, sorted((by[n] for n in nums.split()), key=lambda r: r['stops'][0]['dep'])) for o, d, nums in L['real_nums']]
    ends = {(t['stops'][0]['name'], 'towards ' + t['stops'][-1]['name']) for t in x['legs']}
    keep = []
    seen = collections.Counter()
    for e in x['entries']:
        k = (e['stop'], e['dir'])
        seen[k] += 1
        if L.get('bus') and k in ends:  # every bus end is a loop: a minute before the real departure
            real = e['off']
            e['off'] = (e['off'] - 1) % L['every']
            e['also'] = [(a - 1) % L['every'] for a in e['also']]
            e['real'] = f':{real % 60:02d} every hour (typed a minute earlier)'
        if k in L.get('slots', {}):  # two departures that are not a round interval apart (S33 Budišov: 13:08 and 15:15)
            sl, e['real'] = L['slots'][k]
            e['off'], e['also'] = sl[0], sl[1:]
        lab = L.get('stay', {}).get(k + (seen[k],)) or L.get('stay', {}).get(k)
        if lab == '-':  # an entry the design leaves without a timetable
            continue
        if lab:
            e['stay'] = lab.replace('{}', e['stay'])
        keep.append(e)
    x['entries'] = keep
    x['timed'] = {e['stop'] for e in keep}
    return x


base.build_line = build_line
_page = base.page


def page(lines, **kw):
    h = _page(lines, **kw)
    for x in lines:  # the bus cards' list is line 900140, not trains
        if x['L'].get('bus'):
            i = h.index(f'<h3 id="{x["L"]["id"]}">')
            j = h.index('Real workday trains.', i)
            h = h[:j] + 'Trips of line 900140 on workdays, in the 2027 timetable.' + h[j + len('Real workday trains.'):]
    return h


base.page = page


class _All(set):
    """the stretch inventory of the shared builder is replaced by check_kraj(), train by train"""
    def __contains__(self, x):
        return True


# --- the kraj's stations ----------------------------------------------------------------------------------------------
AREA = {
    'karvinsko': {  # okres Karviná and Ostrava-město (the two Ostrava pages have no trains)
        'Bohumín', 'Dolní Lutyně', 'Dětmarovice', 'Závada', 'Petrovice u Karviné', 'Karviná hl. n.', 'Louky nad Olší', 'Chotěbuz', 'Český Těšín',
        'Albrechtice u Českého Těšína', 'Horní Suchá', 'Havířov-Suchá', 'Havířov střed', 'Havířov', 'Šenov', 'Ostrava hl. n.', 'Ostrava-Stodolní',
        'Ostrava střed', 'Ostrava-Kunčičky', 'Ostrava-Kunčice', 'Ostrava-Bartovice', 'Ostrava-Vítkovice', 'Ostrava-Svinov', 'Ostrava-Třebovice',
        'Ostrava-Mariánské Hory', 'Polanka nad Odrou', 'Vratimov'},
    'frydecko-tesinsko': {  # okres Frýdek-Místek
        'Paskov', 'Lískovec u Frýdku', 'Frýdek-Místek', 'Baška', 'Pržno', 'Frýdlant nad Ostravicí', 'Frýdlant nad Ostravicí zastávka',
        'Frýdlant nad Ostravicí-Nová Dědina', 'Ostravice zastávka', 'Ostravice', 'Čeladná', 'Kunčice pod Ondřejníkem', 'Dobrá u Frýdku-Místku',
        'Dobratice-Vojkovice', 'Horní Tošanovice', 'Hnojník', 'Střítež', 'Ropice-Zálesí', 'Ropice', 'Ropice zastávka', 'Třinec-Konská', 'Třinec',
        'Třinec centrum', 'Vendryně', 'Bystřice', 'Hrádek', 'Návsí', 'Bocanovice', MO, MZ},
    'novojicinsko': {  # okres Nový Jičín
        'Jistebník', 'Studénka', 'Studénka město', 'Velké Albrechtice', 'Bílovec', 'Sedlnice', 'Mošnov, Ostrava Airport', 'Skotnice', 'Příbor',
        'Kopřivnice zastávka', 'Kopřivnice', 'Štramberk', 'Ženklava', 'Veřovice', 'Mořkov hlavní trať', 'Hostašovice', 'Frenštát pod Radhoštěm',
        'Frenštát pod Radhoštěm město', 'Hladké Životice', 'Hladké Životice místní nádraží', SU, 'Jeseník nad Odrou', 'Stachovice', 'Fulnek',
        'Šenov u Nového Jičína', 'Nový Jičín město', 'Mankovice', 'Odry', 'Odry-Loučky', 'Jakubčovice nad Odrou', 'Heřmánky'},
    'opavsko': {  # okres Opava
        'Klokočov', VI, 'Čermná ve Slezsku', 'Svatoňovice', BU, 'Děhylov', 'Jilešovice', 'Háj ve Slezsku', 'Lhota u Opavy', 'Mokré Lazce', 'Štítina',
        'Opava-Komárov', 'Opava východ', 'Opava západ', 'Vávrovice', 'Holasovice', 'Skrochovice', 'Opava zastávka', 'Malé Hoštice', 'Velké Hoštice',
        'Kravaře ve Slezsku', 'Kravaře-Kouty', 'Dolní Benešov-Zábřeh', 'Dolní Benešov', 'Kozmice', 'Hlučín', 'Štěpánkovice', 'Bolatice', 'Chuchelná',
        'Kylešovice', 'Branka u Opavy', 'Hradec nad Moravicí'},
    'bruntalsko': {  # okres Bruntál
        'Úvalno', 'Krnov-Cvilín', 'Krnov', 'Brantice', 'Zátor', 'Milotice nad Opavou', 'Bruntál', 'Valšov', 'Lomnice u Rýmařova', 'Dětřichov nad Bystřicí',
        'Břidličná lesy', 'Břidličná', 'Břidličná zastávka', 'Velká Štáhle', 'Jamartice', 'Rýmařov', 'Nové Heřminovy', 'Kunov', 'Skrbovice', 'Široká Niva',
        'Pocheň', 'Karlovice', 'Karlovice zastávka', 'Vrbno pod Pradědem zastávka', 'Vrbno pod Pradědem', 'Krásné Loučky', 'Linhartovy', 'Město Albrechtice',
        'Třemešná ve Slezsku', 'Jindřichov ve Slezsku', 'Třemešná ve Slezsku (narrow gauge)', 'Liptaň', 'Dívčí Hrad', 'Horní Povelice', 'Amalín',
        'Slezské Rudoltice', 'Koberno', 'Bohušov', 'Osoblaha'},
}
KRAJ = set().union(*AREA.values())
# outside the kraj, on the kraj's trains
BEYOND = {'Hranice na Moravě', 'Bělotín', 'Polom', 'Valašské Meziříčí', 'Moravský Beroun', 'Domašov nad Bystřicí', 'Jeseník', 'Česká Ves bazén',
          'Hradec-Nová Ves', 'Mikulovice', 'Písečná', 'Głuchołazy', 'Cieszyn', 'Chałupki', 'Čadca', 'Svrčinovec zastávka'}


def long_distance_cards():
    """train number -> card ids of Trains long distance.html (its 'Real workday trains' lists)"""
    P = open(os.path.join(HERE, '..', '..', 'Trains long distance.html'), encoding='utf-8').read()
    out = {}
    heads = list(re.finditer(r'<h3 id="([^"]+)">(.*?)</h3>', P, re.S))
    for i, m in enumerate(heads):
        sec = P[m.start():heads[i + 1].start() if i + 1 < len(heads) else len(P)]
        k = re.search(r'Real workday trains\.(.*?)</p>', sec, re.S)
        for n in re.findall(r'\((?:[A-Za-z]+) (\d+)', k.group(1)) if k else []:
            out.setdefault(n, []).append(m.group(1))
    return out


LD_WRONG = {  # listed on that sheet's SC card only because they start at Bohumín or Praha, and really other trains
    '2950', '2952', '2954', '2956', '2958', '2960', '2962', '2964', '302', '306', '416', '213', '217', '443'}
LD_SINGLE = {  # no card on Trains long distance, named there under Not modelled
    '1000': 'single RegioJet train (early)', '1019': 'single RegioJet train (late, to Bohumín)', '1022': 'single RegioJet night train',
    '1023': 'single RegioJet night train', '1005': 'single RegioJet train to Ostrava', '1014': 'single RegioJet train from Ostrava',
    '1248': 'single Leo Express train Petrovice u Karviné 20:47 – Praha', '546': 'single Ex1 train Návsí 5:18 – Praha',
    '547': 'single Ex1 train Praha – Návsí 22:42', '442': 'night train Čadca – Praha', '130': 'EC Budapest – Warszawa, one pair a day',
    '131': 'EC Warszawa – Budapest, one pair a day', '406': 'night train Břeclav – Chałupki', '417': 'night train part Chałupki – Bohumín',
    '110': 'part of an Ex1 train Chałupki – Bohumín', '111': 'part of an Ex1 train Bohumín – Chałupki',
    '303': 'IC part Chałupki – Bohumín (Warszawa – Bohumín)', '307': 'IC part Chałupki – Bohumín (Warszawa – Bohumín)',
    '302': 'IC part Bohumín – Chałupki (Bohumín – Warszawa)', '306': 'IC part Bohumín – Chałupki (Bohumín – Warszawa)',
    '416': 'night train part Bohumín – Chałupki', '443': 'night train Praha – Čadca', '213': 'part of an EC Bohumín – Zebrzydowice',
    '217': 'part of an EC Bohumín – Zebrzydowice',
    '212': 'part of an EC Zebrzydowice – Bohumín', '216': 'part of an EC Zebrzydowice – Bohumín'}


def modules():
    import importlib
    return {p: importlib.import_module(MODULE[p]) for p in PAGES}


def check_kraj(quiet=True):
    """{train: decision} for every workday train that stops in the kraj"""
    by, wd = load()
    have = {s['name'] for r in wd for s in r['stops']}
    assert KRAJ <= have, ('station names not in the data', sorted(KRAJ - have))
    ld = long_distance_cards()
    where = {}
    twice = []

    def put(n, t):
        if n in where and where[n] != t:
            twice.append((n, where[n], t))
        where.setdefault(n, t)
    for p, m in modules().items():
        for L in m.LINES:
            if L['id'].endswith('-built'):
                continue
            x = base.build_line(L, by, wd)
            for _, _, rs in x['real']:
                for r in rs:
                    t = ('card', p, L['id'], L['name'])
                    if r['num'] in where and (L.get('shared_trains') == 'ALL' or r['num'] in L.get('shared_trains', '').split()):
                        continue  # a train on two cards on purpose (S7 changes trains at Český Těšín; a pair that splits)
                    put(r['num'], t)
        for why, nums in m.LEFT_OUT.items():
            for n in nums.split():
                put(n, ('left out', p, None, why))
    out, gaps = [], []
    for r in sorted((r for r in wd if r['stops'][0]['dep'] is not None), key=lambda r: (str(r['svc']), r['stops'][0]['name'], r['stops'][0]['dep'])):
        if r['svc'] == 'NAD' or not KRAJ & {s['name'] for s in r['stops']}:
            continue
        t = where.get(r['num'])
        if t is None and r['num'] in ld and r['num'] not in LD_WRONG:
            t = ('long distance', None, ' '.join(ld[r['num']]), 'Trains: long distance')
        if t is None and r['num'] in LD_SINGLE:
            t = ('left out', 'long distance', None, LD_SINGLE[r['num']])
        out.append((r, t))
        if t is None:
            gaps.append(f"{r['num']} [{r['svc']}] {r['stops'][0]['name']} {base.hm(r['stops'][0]['dep'])} – {r['stops'][-1]['name']}")
    nums = {r['num'] for r, _ in out}
    stray = sorted(n for n in where if n not in nums and not n.startswith('140/'))
    if twice:
        sys.exit('Decided twice: ' + '; '.join(map(str, twice[:20])))
    if stray:
        sys.exit('Named, but no workday train of the kraj: ' + ', '.join(stray))
    if gaps:
        sys.exit(f'Undecided trains ({len(gaps)}): ' + '; '.join(gaps))
    c = collections.Counter((t[0], t[1] or '', t[2] or '') for _, t in out)
    print(f'Kraj: {len(out)} workday trains; on cards {sum(v for k, v in c.items() if k[0] == "card")}, on long-distance cards '
          f'{sum(v for k, v in c.items() if k[0] == "long distance")}, left out {sum(v for k, v in c.items() if k[0] == "left out")}')
    if not quiet:
        for r, t in out:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t[0]}: {t[2] or ''} {t[3]} ({t[1] or ''}) |")
    return out


# --- the change list ----------------------------------------------------------------------------------------------------
TYPE = {'terminal': 'Terminal', 'regular': 'Regular', 'all_off': 'All off', 'only_load': 'Only load', 'only_unload': 'Only unload', 'hold': 'Hold'}


def _round(x):
    """one round of a line as the schedule is typed: [{stop, dir, next, e (timed entry or None), type, track}]"""
    L = x['L']
    ents = list(x['entries'])
    seq = []
    legs = x['legs']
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
                o_ = base.offset(s_['dep'] - (1 if L.get('bus') and j == 0 else 0) + x['shifts'][k], L['every'])
                if o_ in [ents[0]['off']] + ents[0]['also']:  # a station can come twice in a leg (waiting tracks)
                    e = ents.pop(0)
            nx = t['stops'][j + 1]['name']
            seq.append({'stop': s_['name'], 'dir': d, 'next': nx, 'e': e,
                        'type': (s_.get('type') or ('terminal' if j == 0 and s_['name'] in term else 'regular')).replace(' ', '_'),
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
    """{track number: [tiles of each rail track with that number]} of a station, from the full export (the tram tracks left out)"""
    if not _PLAT:
        d = json.load(open(os.path.join(bt.SAVE_DIR, 'full_export.json'), encoding='utf-8'))
        rail = {i for i, w in enumerate(d['tracks']['ways']) if w['waytype'] == 'rail'}
        ti = collections.defaultdict(set)
        for t in d['tracks']['tiles']:
            ti[(t[0], t[1])].add(t[4])
        for st in d['stops']:
            for q in st['platforms']:
                xy = [(z['x'], z['y']) for z in q['tiles']]
                if q['kind'] == 'track' and any(ti[z] & rail for z in xy):
                    for n in bt.norms(st['name']):
                        _PLAT.setdefault(n, {}).setdefault(q['number'], []).append(sorted(xy))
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
    sv = [r for r in SAVE_ENT[str(lid)] if not r['stop'].startswith('[')]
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
    items = []
    gone = [j for j in range(len(sv)) if j not in pr.values()]
    runs = []
    for j in gone:
        if runs and runs[-1][-1] == j - 1:
            runs[-1].append(j)
        else:
            runs.append([j])
    for r in runs:  # first what goes
        items.append('remove ' + (f'entries {num(sv[r[0]])}–{num(sv[r[-1]])}' if len(r) > 1 else f'entry {num(sv[r[0]])}') + ' (' + ', '.join(_short(sv[j]['stop']) for j in r) + ')')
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
        at, name, ents = int(num(last)), _short(last['stop']), SAVE_ENT[str(lid)]
        j = at  # waypoints on the way to a stop that goes keep their place before the new stops (from jr27_plk.py, 23 Dec 2026)
        while j < len(ents) and ents[j]['stop'].startswith('['):
            j += 1
        if at < j < len(ents) and j + 1 in {int(num(sv[g])) for g in gone}:
            at, name = j, 'waypoint'
        items.append(f"after entry {at} ({name}) add: " + ' – '.join(_words(seq[z], iv, tr[z]) for z in blk))
    leave = []
    for i, q in enumerate(seq):
        if i not in pr:
            continue
        r, e = sv[pr[i]], q['e']
        old = None
        if r['every_min'] and int(r['every_min']):
            old = (int(r['every_min']), int(r['offset_min']), sorted(int(a) for a in r['also_at_min'].split(',')) if r['also_at_min'] else [])
        new = (iv, e['off'], sorted(e['also'])) if e else None
        c = []
        if old != new:
            c.append(f'remove the timetable ({_val(*old)})' if new is None else f'set {_val(*new)}' if old is None else
                     f'offset {old[1]} → {new[1]}' if old[0] == new[0] and old[2] == new[2] else f'{_val(*old)} → {_val(*new)}')
        if r['stop_type'] != q['type']:
            c.append(f"stop type {TYPE[r['stop_type']]} → {TYPE[q['type']]}")
        if q['track'] and _spot_of(r) != tr[i]:
            c.append(f"track {r['platform']} → {tr[i]}")
        w = r['departure_window_min']
        if new and old and not leave_of(iv) and w and int(w) != iv // 2:  # automatic is half the gap
            c.append(f'Leave up to {w} → automatic')
        if c:
            items.append(f"entry {num(r)}, {q['stop']} ({q['dir']}): " + ', '.join(c))
        if new and leave_of(iv) and (r['departure_window_min'] or '') != leave_of(iv):
            leave.append((q['stop'], r['departure_window_min'] if old and r['departure_window_min'] else 'automatic'))
    if leave:
        nt = sum(1 for i, q in enumerate(seq) if q['e'] and i in pr)
        by = collections.OrderedDict()
        for n, o in leave:
            by.setdefault(o, []).append(n)
        if len(leave) == nt and len(by) == 1:
            items.append(f'Leave up to {leave_of(iv)} min on every timed entry (now {next(iter(by))})')
        else:
            items.append(f'Leave up to {leave_of(iv)} min on every timed entry (now ' + '; '.join(f"{o} at {', '.join(n)}" for o, n in ((o, list(dict.fromkeys(n))) for o, n in by.items())) + ')')
    return items


# --- run and write --------------------------------------------------------------------------------------------------------
def chg_text(L, x):
    """the card's change list (text) from GAME: {'line': save line id, 'trains': words, 'extra': [...], 'auto': bool, 'none': words}"""
    g = L.get('game')
    if not g:
        return None
    if g.get('new'):
        txt = 'Not in your save: ' + g['new']
        if g.get('type_it'):
            txt += ' To type, in order: ' + full_round(x) + '; and again.'
        return txt
    s = SAVE_LINES[str(g['line'])]
    n = int(s['convoy_count'] or 0)
    items = changes(x, g['line']) if g.get('auto', True) else []
    items = [i for i in items if not any(k in i for k in g.get('hide', []))]
    if g.get('round'):
        items.append('the round, in order: ' + full_round(x, g['line']) + '; and again')
    items += g.get('extra', [])
    need = x['vehicles']
    if g.get('trains'):
        items.append(g['trains'])
    elif n != need:
        items.append(f'trains {n} → {need}')
    head = f"In your save: {s['name'].replace('!! ', '').replace('! ', '')} ({n} train{'s' if n != 1 else ''}). "
    n_ = ' (entry numbers as they are before any change)' if any(re.match(r'(remove|after) entr', i) for i in items) else ''
    return head + (f'To type{n_}: ' + '; '.join(items) + '.' if items else 'Nothing to type.') + (' ' + g['after'] if g.get('after') else '')


def main(mod, page_id):
    by, wd = load()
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
    check_kraj()
    for x in lines:  # schedule length (the arrival entries counted)
        n = len(_round(x))
        assert n < 256, (x['L']['id'], n)
    path = os.path.abspath(os.path.join(DATA, f'{page_id}_rail.json'))
    left = '<li>' + '</li><li>'.join(mod.NOT_MODELLED) + '</li>'
    if '--write' in sys.argv:
        os.environ['RAIL_PART'] = path
    if len(lines):
        base.run(mod.LINES, None, _All(), along=True, inv_svcs=mod.INV, shared=mod.SHARED, not_modelled=mod.NOT_MODELLED)
    if '--write' in sys.argv:
        d = json.load(open(path, encoding='utf-8'))
        d['sections'] = {'unmodelled': left, 'references': getattr(mod, 'REFERENCES', [])}
        d['changes'] = [dict(id='chg-' + k, **v) for k, v in chg.items()]
        d['gone'] = getattr(mod, 'GONE', {})
        json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        print('wrote', path, [l['id'] for l in d['lines']])


if __name__ == '__main__':
    # run as the module the pages import, so there is one cache and one set of patches
    import jr27_msk as me
    if '--inventory' in sys.argv:
        me.check_kraj(quiet=False)
    else:
        me.check_kraj()
