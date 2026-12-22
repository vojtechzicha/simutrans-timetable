"""Shared part of the train cards of the Olomoucký kraj pages (22 Dec 2026): jr27_olomoucko.py, jr27_prostejovsko.py, jr27_prerovsko.py,
jr27_sumpersko_jesenicko.py, jr27_zabrezsko.py. JR2027, Mon–Fri 11–15 Jan 2027; the game as it was on 22 Dec 2026
(registers/OLK/2026-12-22/save/: every rail line of the kraj and every rail track, from the full export of that day).

Built like jr27_msk.py, from which the change-list part is copied; nothing is imported from it (importing it would turn on its altered legs).
- load(): the shared loader plus the made-up legs of the five pages (each explained where it is made).
- build_line(): the shared builder's line plus real_nums, stay (an entry's own words), slots, real_minutes.
- of a card's line: tracks {(stop, next stop): track, 'n at x,y' where two tracks have the number}, type {(stop, next stop): stop type},
  terminal [stops that are stop type Terminal at a leg's end], couples {(stop, offset): (line, wait)}, slots {(stop, direction): ([offsets], real times)}.
- game: {'line': save line id, 'keep': {save stop: 'words' or None}} : entries of the owner's own that stay (depot sidings).
- check_kraj(): every workday train that stops in the kraj is on exactly one page: on one of these five, on a published page or a page of a
  neighbouring kraj (the train numbers are read from the pages' own 'Real workday trains' lists), or left out with a reason.
- changes(): the save's line against the card, entry by entry along the round: stops in / out, timetable old → new, stop types, tracks, Leave up to.
- write(): kraj/data/<page>_rail.json (the format of the Moravskoslezský parts: with 'sections', 'changes' and 'gone').

python3 jr27_<page>.py                 checks and the summary          --write     also writes the part
python3 jr27_<page>.py --changes       the change lists                python3 jr27_olk.py --inventory    every train of the kraj with its decision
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

PAGES = ['olomoucko', 'prostejovsko', 'prerovsko', 'sumpersko-jesenicko', 'zabrezsko']
NAME = {'olomoucko': 'Olomoucko', 'prostejovsko': 'Prostějovsko', 'prerovsko': 'Přerovsko', 'sumpersko-jesenicko': 'Šumpersko · Jesenicko',
        'zabrezsko': 'Zábřežsko · Mohelnicko'}
MODULE = {p: 'jr27_' + p.replace('-', '_') for p in PAGES}
DATA = os.path.join(HERE, '..', 'kraj', 'data')

base.FULL.update({
    'Loučná n.D.-Filip. z': 'Loučná nad Desnou-Filipová', 'Loučná n.D.-Rejh. nz': 'Loučná nad Desnou-Rejhotice',
    'Rapotín z': 'Rapotín', 'Rapotín zastávka z': 'Rapotín zastávka', 'Velké Losiny zast. z': 'Velké Losiny zastávka',
    'Vikýřovice u penz. z': 'Vikýřovice u penzionu', 'Vikýřovice z': 'Vikýřovice', 'Vikýřovice-Lesní z': 'Vikýřovice-Lesní',
    'Javorník ve Sl.': 'Javorník ve Slezsku', 'Brno-Kr. Pole': 'Brno-Královo Pole', 'Rožnov p.R.': 'Rožnov pod Radhoštěm',
    'Žďár n.S.': 'Žďár nad Sázavou', 'N. Město na M.': 'Nové Město na Moravě', 'Křenovice hor.n.': 'Křenovice horní nádraží',
})
base.CATS.update({'50': 'EC', '63': 'IC', '69': 'Ex', '94': 'SC', '209': 'rj', '9003': 'LE', '9004': 'RJ', '70': 'EN'})
LEAVE = 'Leave up to: 30 min on every timed entry.'
AUTO = 'Leave up to: automatic.'

# --- the save of 22 Dec 2026 ----------------------------------------------------------------------------------------
bt.SAVE_DIR = os.path.join(HERE, '..', 'registers', 'OLK', '2026-12-22', 'save')
bt.SAVE_LINES, bt.SAVE_ENT = bt.load_save()
SAVE_LINES, SAVE_ENT = bt.SAVE_LINES, bt.SAVE_ENT
_norm, _norms = bt.norm, bt.norms


def _fix(n):  # 'Moravský Písek [S9, R13, S61> <330,342>': a bracket the save never closes
    return re.sub(r'\[[^\]\[]*?>', ' ', n)


bt.norm = lambda n: _norm(_fix(n))
bt.norms = lambda n: _norms(_fix(n))
SAME = {'Jívová': 'Jírová'}  # the timetable's name -> the save's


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


def load():
    if _CACHE:
        return _CACHE[0]
    by, wd = _load()
    wd = [r for r in wd if r['stops']]
    for f in MAKE:
        f(by, wd)
    _CACHE.append((by, wd))
    return by, wd


base.load = load

# --- the builder ------------------------------------------------------------------------------------------------------
_build_line = base.build_line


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
    x['entries'] = keep
    x['timed'] = {e['stop'] for e in keep}
    return x


base.build_line = build_line
_page = base.page


def page(lines, **kw):
    # a line whose entries have several departures (slots) gets the Also at column
    h = _page([dict(x, L=dict(x['L'], also=[0] * max(len(e['also']) for e in x['entries']))) if x['L'].get('slots') and not x['L'].get('also') else x for x in lines], **kw)
    h = h.replace('so 1 vehicles)', 'so 1 vehicle)')
    h = re.sub(r'\n?<p class="small muted">Real workday trains\. </p>', '', h)  # built parts: their trains are on the full card
    h = re.sub(r'(<p class="stations">.*?</p>)', lambda m: m.group(1).replace('hl. n..', 'hl. n.'), h, flags=re.S)
    for x in lines:
        for e in x['entries']:
            if e.get('every'):  # its own interval in the row
                a = f'<tr><td>{base.e(e["stop"])}</td><td>{base.e(e["dir"])}</td>'
                old = f'{a}<td class="n">{x["L"]["every"]}</td><td class="n">{e["off"]}</td>'
                i = h.index(old, h.index(f'<h3 id="{x["L"]["id"]}">'))
                also = f', also at {", ".join(str(z) for z in e["also"])}' if e['also'] else ''
                h = h[:i] + f'{a}<td class="n">{e["every"]}</td><td class="n">{e["off"]}{also}</td>' + h[i + len(old):]
    for x in lines:  # a line whose round has the same way several times: its own words for the stations
        t = x['L'].get('stations')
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
OKRES = {
    'olomoucko': {  # okres Olomouc
        'Olomouc hl. n.', 'Olomouc-Nové Sady', 'Olomouc-Smetanovy sady', 'Olomouc-Nová Ulice', 'Olomouc město', 'Olomouc-Hejčín',
        'Olomouc-Řepčín', 'Nemilany', 'Kožušany', 'Blatec', 'Horka nad Moravou', 'Skrbeň', 'Příkazy', 'Senice na Hané',
        'Senice na Hané zastávka', 'Náměšť na Hané', 'Drahanovice', 'Slatinice', 'Třebčín', 'Cholina', 'Myslechovice', 'Odrlice',
        'Litovel', 'Litovel město', 'Litovel předměstí', 'Červenka', 'Červenka zastávka', 'Střeň', 'Štěpánov', 'Grygov',
        'Bystrovany', 'Velká Bystřice', 'Velká Bystřice zastávka', 'Hlubočky-Mariánské Údolí', 'Hlubočky zastávka', 'Hlubočky',
        'Hrubá Voda zastávka', 'Hrubá Voda', 'Hrubá Voda-Smilov', 'Jívová', 'Domašov nad Bystřicí', 'Moravský Beroun',
        'Hlušovice', 'Bohuňovice', 'Štarnov', 'Šternberk', 'Babice u Šternberka', 'Mladějovice', 'Újezd u Uničova', 'Uničov',
        'Uničov zastávka', 'Troubelice střed', 'Troubelice zastávka', 'Nová Hradečná'},
    'prostejovsko': {  # okres Prostějov
        'Prostějov hl. n.', 'Prostějov místní nádraží', 'Vrahovice', 'Kraličky', 'Vrbátky', 'Bedihošť', 'Čelčice', 'Pivín',
        'Doloplazy', 'Nezamyslice', 'Němčice nad Hanou', 'Čelechovice na Hané', 'Kaple', 'Kostelec na Hané', 'Lutotín',
        'Zdětín u Prostějova', 'Ptení', 'Stražisko', 'Čunín', 'Křemenec', 'Konice', 'Jesenec', 'Dzbel'},
    'prerovsko': {  # okres Přerov
        'Přerov', 'Brodek u Přerova', 'Rokytnice u Přerova', 'Prosenice', 'Osek nad Bečvou', 'Lipník nad Bečvou', 'Drahotuše',
        'Hranice na Moravě', 'Hranice na Moravě město', 'Teplice nad Bečvou', 'Černotín', 'Špičky', 'Milotice nad Bečvou', 'Hustopeče nad Bečvou',
        'Bělotín', 'Polom', 'Kojetín', 'Horní Moštěnice', 'Říkovice', 'Věžky', 'Měrovice nad Hanou'},
    'sumpersko-jesenicko': {  # okres Jeseník and ORP Šumperk
        'Šumperk', 'Bludov', 'Bludov lázně', 'Bohutín', 'Bartoňov', 'Ruda nad Moravou', 'Komňátka', 'Bohdíkov', 'Raškov',
        'Hanušovice Holba', 'Hanušovice', 'Hanušovice zastávka', 'Potůčník', 'Jindřichov na Moravě', 'Nové Losiny', 'Branná',
        'Vysoké Žibřidovice', 'Chrastice', 'Staré Město pod Sněžníkem', 'Vlaské', 'Podlesí',
        'Nový Malín', 'Hrabišín', 'Libina', 'Vikýřovice u penzionu', 'Vikýřovice', 'Vikýřovice-Lesní', 'Petrov nad Desnou',
        'Rapotín zastávka', 'Rapotín', 'Velké Losiny zámek', 'Velké Losiny', 'Velké Losiny zastávka', 'Loučná nad Desnou-Filipová',
        'Loučná nad Desnou', 'Loučná nad Desnou-Rejhotice', 'Kouty nad Desnou',
        'Ostružná', 'Ramzová', 'Horní Lipová', 'Lipová Lázně', 'Lipová Lázně zastávka', 'Lipová Lázně jeskyně', 'Jeseník',
        'Česká Ves bazén', 'Písečná', 'Hradec-Nová Ves', 'Mikulovice', 'Vápenná', 'Žulová', 'Tomíkovice', 'Kobylá nad Vidnavkou',
        'Velká Kraš', 'Horní Heřmanice', 'Bernartice u Javorníka', 'Javorník ve Slezsku'},
    'zabrezsko': {  # ORP Zábřeh and ORP Mohelnice
        'Zábřeh na Moravě', 'Zábřeh na Moravě zastávka', 'Postřelmov', 'Lukavice na Moravě', 'Mohelnice', 'Moravičany',
        'Lupěné', 'Hoštejn'},
}
KRAJ = set().union(*OKRES.values())
# the next stations beyond the kraj on its trains, each looked at (22 Dec 2026): none is in the kraj
BEYOND = {'Bezměrov', 'Břest', 'Chropyně', 'Chvalkovice na Hané', 'Dětřichov nad Bystřicí', 'Głuchołazy', 'Hulín', 'Ivanovice na Hané', 'Jeseník nad Odrou',
          'Kroměříž', 'Lhotka nad Bečvou', 'Ostrava hl. n.', 'Ostrava-Svinov', 'Otrokovice', 'Pardubice hl. n.', 'Studénka', 'Suchdol nad Odrou', 'Tatenice',
          'Valašské Meziříčí', 'Vyškov na Moravě', 'Ústí nad Orlicí', 'Červený Potok', 'Česká Třebová'}

# --- the other pages: which trains they have --------------------------------------------------------------------------
PUBLISHED = {  # parts of published pages
    'breclavsko-hodoninsko': 'Břeclavsko · Hodonínsko', 'brnensko': 'Brno-venkov', 'vyskovsko': 'Vyškovsko', 'bruntalsko': 'Bruntálsko', 'opavsko': 'Opavsko · Hlučínsko',
    'novojicinsko': 'Novojičínsko', 'karvinsko': 'Karvinsko · Orlovsko · Havířovsko', 'frydecko-tesinsko': 'Frýdecko · Těšínsko', 'svitavsko': 'Svitavsko',
    'orlickoustecko': 'Orlickoústecko'}
DRAFTS = {'kromerizsko': 'Kroměřížsko', 'valassko': 'Vsetínsko · Valašsko', 'zlinsko': 'Zlínsko', 'slovacko': 'Uherskohradišťsko'}  # Zlínský kraj, designed at the same time
LD = 'Trains: long distance'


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
    for p, n in {**PUBLISHED, **DRAFTS}.items():
        f = os.path.join(DATA, f'{p}_rail.json')
        if os.path.exists(f):
            for card, nums in _numbers(json.load(open(f, encoding='utf-8'))['areas_html']).items():
                if not card.endswith('-built'):
                    for z in nums:
                        out[z].append((n, card))
    for card, nums in _numbers(open(os.path.join(HERE, '..', '..', 'Trains long distance.html'), encoding='utf-8').read()).items():
        for z in nums:
            out[z].append((LD, card))
    return out


ELSEWHERE = {  # trains on no card, named under Not modelled on the page they belong to: (page, why): trains
    (LD, 'R18: early, late and single trains (Zlín, Veselí nad Moravou, Olomouc – Luhačovice, Přerov)'): '880 881 885 892 894 895 897 898 899',
    (LD, 'single early, late and night trains Praha – Ostrava and Ex2 Vsetín 4:56 – Praha'): '546 547 520 1000 1022 1023 1005 1014 1019 1248 442',
    (LD, 'EC Warszawa – Budapest, one pair a day'): '130 131',
    ('Břeclavsko · Hodonínsko', 'S9: early and late trains'): '4231 4247',
    ('Orlickoústecko', '270 Zábřeh and 024: early and single trains'): '3768 3772 3771 3783 20501 20504',
    ('Novojičínsko', 'S3: early and late trains'): '3303 3305 3300 3324',
    ('Frýdecko · Těšínsko', 'Os Mosty u Jablunkova 3:59 – Hranice na Moravě'): '3304',
    ('Bruntálsko', 'S19: early and late trains Bruntál / Krnov – Moravský Beroun'): '3500 3503 3507 3509',
    ('Kroměřížsko', 'S4: early, late and single trains (page not final yet)'): '14211 3911 3935 3937 3939 3983 3980 3982 3984 3986 3944 3981',
    ('Zlínsko', 'S11: early and late trains to and from Přerov (page not final yet)'): '14207 14254 1650',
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
        if not KRAJ & {s['name'] for s in r['stops']} or not r['num'].isdigit():
            continue
        t, o = where.get(r['num']), others.get(r['num'], [])
        o = [z for z in o if not (r['num'] in LD_WRONG and z[0] == LD)]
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
    stray = sorted(n for n in set(where) | set(_ELSE()) if n not in nums)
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


LD_WRONG = set()  # listed on a long-distance card only because they share a stretch with it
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
    """{track number: [tiles of each rail track with that number]} of a station, from save/rail_tracks.tsv"""
    if not _PLAT:
        for r in csv.DictReader(open(os.path.join(bt.SAVE_DIR, 'rail_tracks.tsv'), encoding='utf-8'), delimiter='\t'):
            xy = [tuple(int(v) for v in z.split(',')) for z in r['all_tiles'].split()]
            for n in bt.norms(r['station']):
                _PLAT.setdefault(n, {}).setdefault(r['track'], []).append(sorted(xy))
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
        step.append((int(num(last)), 1, f"after entry {num(last)} ({_short(last['stop'])}) add: " + ' – '.join(_words(seq[z], iv, tr[z]) for z in blk)))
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
    items = g.get('start', []) + (changes(x, g['line']) if g.get('auto', True) else [])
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
    import jr27_olk as me
    me.check_kraj(quiet='--inventory' not in sys.argv)
