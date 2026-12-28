"""Shared part of the train cards of the Karlovarský kraj pages (28 Dec 2026): jr27_karlovarsko.py, jr27_chebsko.py, jr27_sokolovsko.py.
JR2027, Mon–Fri 11–15 Jan 2027; the game as it was on 28 Dec 2026 (data/raw/save/2026-12-28/full_export.json).

The builder, the altered legs (with_stops, later, part, joined, shifted), the change lists and the words of a card come from jr27_plk.py (imported, never changed); see there for a card's
fields. This module gives it the newer save and has its own check of the kraj and its own main():
- repair(): five RE trains Cheb – Nürnberg have only Cheb as a stop in the data; Schirnding is taken from their locations.
- check_kraj(): every workday train that stops in the kraj, or at Klášterec nad Ohří – Boč and Lubenec – Žlutice beyond its border, has exactly one decision: on a card here, on a
  card or under Left out of another page (OTHER, ELSEWHERE), or left out here with a reason.
- a card's 'later': the save line this full line continues (R15, Ex6, S57), 'later_when': the words for the track.

python3 jr27_<page>.py                 checks and the summary          --write     also writes the part
python3 jr27_<page>.py --changes       the change lists                python3 jr27_kvk.py --inventory    every train of the kraj with its decision
"""
import collections
import importlib
import json
import os
import re
import sys

import jr27_plk as p
from jr27_plk import AUTO, LEAVE, MAKE, MORE, base, bt, joined, later, part, shifted, with_stops  # noqa: F401  (for the pages)

HERE, DATA = p.HERE, p.DATA
PAGES = ['karlovarsko', 'chebsko', 'sokolovsko']
NAME = {'karlovarsko': 'Karlovarsko', 'chebsko': 'Chebsko', 'sokolovsko': 'Sokolovsko'}
MODULE = {q: 'jr27_' + q for q in PAGES}

base.FULL.update({'Karlovy Vary dolní n.': 'Karlovy Vary dolní nádraží', 'Pomezí nad Ohří z': 'Pomezí nad Ohří', 'Svatava zastávka z': 'Svatava zastávka', 'Luh nad Svatavou z': 'Luh nad Svatavou',
                  'Kraslice předm. nz': 'Kraslice předměstí', 'Kraslice-Pod vlek. z': 'Kraslice-Pod vlekem', 'Ústí n. L. hl. n.': 'Ústí nad Labem hl. n.', 'Kralupy n.V.': 'Kralupy nad Vltavou',
                  'Praha Masaryk. n.': 'Praha Masarykovo nádraží'})
OBJ = {  # type: the vehicles of one unit in the game, in order
    '847': 'VZ-CeskeDrahy-847-najbrt2-847 + VZ-CeskeDrahy-847-najbrt2-847b',
    '844': 'VZ-CeskeDrahy-844-najbrt2-844 + VZ-CeskeDrahy-844-najbrt2-844b',
    '814': 'VZ-CeskeDrahy-814_0-zlutozelena-914 + VZ-CeskeDrahy-814_0-zlutozelena-814_0',
    '810': 'VZ-CeskeDrahy-810-najbrt2-810',
    '650.2': 'VZ-CeskeDrahy-650_2-najbrt2-650_2 + VZ-CeskeDrahy-650_2-najbrt2-651_2',
    '818.2': 'VZ-GWTrainRegio-818-oranzovozelena-818_2-A + VZ-GWTrainRegio-818-oranzovozelena-818_2-M + VZ-GWTrainRegio-818-oranzovozelena-818_2-B',
    'agilis': 'VZ-Agilis-650-agilis-650',
    'DLB 650': 'VZ-DieLanderbahn-650-vogtlandbahn-650',
    '612': 'VZ-DBRegio-612-dbcervena-612 + VZ-DBRegio-612-dbcervena-612_5'}
JIH = 'Praha ONJ - skupina C'  # the depot Praha Jih, as the game names it (jr27_ld_north.py)
base.DEPOTS.add(JIH)


# --- the save of 28 Dec 2026 instead of the one jr27_plk.py reads -------------------------------------------------------
def _read_save():
    d = json.load(open(os.path.join(HERE, 'data', 'raw', 'save', '2026-12-28', 'full_export.json'), encoding='utf-8'))
    real = json.load
    json.load = lambda f: d
    try:
        return p.read_save()
    finally:
        json.load = real


p.SAVE_LINES, p.SAVE_ENT, p.SAVE_PLAT = _read_save()
bt.SAVE_LINES, bt.SAVE_ENT = p.SAVE_LINES, p.SAVE_ENT
p._TRACKS.clear()
p._PLAT.clear()
SAVE_LINES, SAVE_ENT = p.SAVE_LINES, p.SAVE_ENT


# --- the data -----------------------------------------------------------------------------------------------------------
def repair(by, wd):
    for n in ('5283', '5284', '5287', '5288', '5292'):
        r = by[n]
        st = [{'name': l['name'], 'arr': l.get('arr'), 'dep': l.get('dep'), 'req': False} for l in r['raw'] if l['name'] in ('Cheb', 'Schirnding')]
        assert len(st) == 2, (n, st)
        st[0]['arr'] = st[1]['dep'] = None
        r['stops'] = st


MAKE.insert(0, repair)
load = p.load

# --- the kraj's stations ------------------------------------------------------------------------------------------------
NOT_OURS = {  # stations on the kraj's lines whose trains other pages cover
    'Rakovník', 'Rakovník západ', 'Senomaty', 'Šanov', 'Pšovlky', 'Švihov u Jesenice', 'Oráčov', 'Kosobody', 'Jesenice', 'Krty', 'Blatno u Jesenice',  # S57 on Berounsko · Rakovnicko
    'Rynholec', 'Řevničov', 'Stochov', 'Nové Strašecí', 'Lužná u Rakovníka', 'Kačice', 'Kladno', 'Kladno-Rozdělov', 'Hostivice', 'Praha hl. n.', 'Praha Masaryk. n.', 'Praha-Bubny',
    'Praha-Dejvice', 'Praha-Veleslavín', 'Kadaň-Prunéřov', 'Málkov', 'Chomutov',  # Lounsko · Chomutovsko, Teplicko · Mostecko
    'Plzeň hl. n.', 'Plzeň-Jižní Předměstí', 'Plešnice', 'Pňovany zastávka', 'Vranov u Stříbra', 'Stříbro', 'Svojšín', 'Ošelín', 'Pavlovice', 'Brod nad Tichou', 'Planá u M.L.', 'Chodová Planá',
    'Pardubice hl. n.', 'Olomouc hl. n.', 'Ostrava-Svinov', 'Ostrava hl. n.'}
KRAJ = {base.full(l.split('\t')[0]) for l in open(os.path.join(HERE, '..', 'registers', 'KVK', '2026-12-28', 'rail_places.tsv'), encoding='utf-8').read().splitlines()[1:]
        if l and l.split('\t')[0] not in NOT_OURS}

# --- the other pages: which trains they have ----------------------------------------------------------------------------
OTHER = {'Tachovsko': ('tachovsko', ('p1z',)), 'Lounsko · Chomutovsko': ('lounsko-chomutovsko', ('u2s',)), 'Teplicko · Mostecko': ('teplicko-mostecko', ('u51',))}
ELSEWHERE = {  # trains under Left out on another page: (page, why): trains
    ('Tachovsko', 'P1Z: early and late trains'): '7303 7363',
    ('Teplicko · Mostecko', 'U51: early and late trains on a part of the line'): '1452 1471',
}


def other_pages():
    out = collections.defaultdict(list)
    for name, (f, cards) in OTHER.items():
        d = json.load(open(os.path.join(DATA, f + '_rail.json'), encoding='utf-8'))
        for card, nums in p._numbers(d['areas_html']).items():
            if card in cards:
                assert nums, (name, card, 'no trains found')
                for z in nums:
                    out[z].append((name, card))
    return out


def _else():
    return {n: (page, None, why) for (page, why), nums in ELSEWHERE.items() for n in nums.split()}


def modules():
    return {q: importlib.import_module(MODULE[q]) for q in PAGES}


def check_kraj(quiet=True, stop=True):
    """{train: decision}; stops on an undecided train, on one decided twice and on one named that is none of the kraj's"""
    mods = modules()
    by, wd = load()
    have = {s['name'] for r in wd for s in r['stops']}
    assert KRAJ <= have, ('station names not in the data', sorted(KRAJ - have))
    others, where, twice = other_pages(), {}, []

    def put(n, t):
        if n in where and where[n] != t:
            twice.append((n, where[n][1:], t[1:]))
        where.setdefault(n, t)
    for q, m in mods.items():
        for L in m.LINES:
            x = base.build_line(L, by, wd)
            for _, _, rs in x['real']:
                for r in rs:
                    if r['num'] in where and r['num'] in L.get('shared_trains', '').split():
                        continue
                    put(r['num'], ('card', q, L['id'], L['name']))
        for why, nums in m.LEFT_OUT.items():
            for n in nums.split():
                put(n, ('left out', q, None, why))
    out, gaps = [], []
    for r in sorted(wd, key=lambda r: (str(r['svc']), r['stops'][0]['name'], r['stops'][0]['dep'] or 0)):
        if not KRAJ & {s['name'] for s in r['stops']} or not r['num'].isdigit():
            continue
        assert r['stops'][0]['dep'] is not None and len(r['stops']) > 1, (r['num'], 'one stop only')
        t, o = where.get(r['num']), others.get(r['num'], [])
        if (t and o) or (t and r['num'] in _else()) or len({z[0] for z in o}) > 1:
            twice.append((r['num'], t and t[1:], o))
        if t is None and o:
            t = ('other page', o[0][0], o[0][1], o[0][0])
        if t is None and r['num'] in _else():
            t = ('left out', *_else()[r['num']])
        out.append((r, t))
        if t is None:
            gaps.append(f"{r['num']} [{r['svc']}] {r['stops'][0]['name']} {base.hm(r['stops'][0]['dep'])} – {r['stops'][-1]['name']}")
    nums = {r['num'] for r, _ in out}
    stray = sorted(n for n in set(where) | set(_else()) if n not in nums)
    bad = []
    if twice:
        bad.append('On two pages or decided twice: ' + '; '.join(map(str, twice[:40])))
    if stray:
        bad.append('Named, but no workday train of the kraj: ' + ', '.join(stray))
    if gaps:
        bad.append(f'Undecided trains ({len(gaps)}): ' + '; '.join(gaps))
    if bad and stop:
        sys.exit('\n'.join(bad))
    if bad:
        print('\n'.join(bad))
    c = collections.Counter(t[0] if t else 'open' for _, t in out)
    print(f'Kraj: {len(out)} workday trains; ' + ', '.join(f'{k} {v}' for k, v in c.items()))
    if not quiet:
        for r, t in out:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t and t[0]}: {t and (t[2] or '')} {t and t[3]} ({t and (t[1] or '')}) |")
    return out


# --- run and write --------------------------------------------------------------------------------------------------------
def build(mod):
    by, wd = load()
    for L in mod.LINES:
        if L.get('works') and L['works'] not in L['notes']:
            L['notes'] = L['notes'][:-2] + [L['works']] + L['notes'][-2:]  # before the vehicles and Leave up to
    lines = [base.build_line(L, by, wd) for L in mod.LINES]
    chg = {}
    for L, x in zip(mod.LINES, lines):
        if L.get('later'):
            L['notes'] = L['notes'][:-2] + [p.later_text(L, x)] + L['notes'][-2:]
        t = p.chg_text(L, x)
        if t:
            L['notes'] = L['notes'] + [t]
            chg[L['id']] = {'line': L['name'], 'text': t}
    return lines, chg


def main(mod, page_id):
    modules()  # every page adds its altered legs before the data is loaded
    lines, chg = build(mod)
    if '--changes' in sys.argv:
        for L in mod.LINES:
            if L.get('later'):
                print(f'- **{L["name"]}** ({L["id"]}), for later: ' + next(n for n in L['notes'] if n.startswith('When the track')))
        for i, v in chg.items():
            print(f'- **{v["line"]}** ({i}): {v["text"]}')
        return
    if '--nocheck' not in sys.argv:
        check_kraj()
    for x in lines:
        n = len(p._round(x))
        assert n < 256, (x['L']['id'], n)
        print(f"{x['L']['id']}: {n} entries, {len(x['entries'])} timed")
    path = os.path.abspath(os.environ.get('RAIL_PART') or os.path.join(DATA, f'{page_id}_rail.json'))
    write = '--write' in sys.argv or 'RAIL_PART' in os.environ
    if write:
        os.environ['RAIL_PART'] = path
    base.run(mod.LINES, None, p._All(), along=True, inv_svcs=mod.INV, shared=mod.SHARED, not_modelled=mod.NOT_MODELLED)
    if write:
        d = json.load(open(path, encoding='utf-8'))
        d['sections'] = {'unmodelled': '<li>' + '</li><li>'.join(mod.NOT_MODELLED) + '</li>', 'references': getattr(mod, 'REFERENCES', []), 'delete': getattr(mod, 'DELETE', {}),
                         'to_check': getattr(mod, 'TO_CHECK', []), 'works': getattr(mod, 'WORKS', '')}
        for l, x in zip(d['lines'], lines):
            for a, b in zip(l['entries'], x['entries']):
                if b.get('every'):
                    a['every'] = b['every']
        d['changes'] = [dict(id='chg-' + i, **v) for i, v in chg.items()]
        d['gone'] = getattr(mod, 'GONE', {})
        json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        print('wrote', path, [l['id'] for l in d['lines']])


if __name__ == '__main__':
    import jr27_kvk as me
    me.check_kraj(quiet='--inventory' not in sys.argv, stop='--inventory' not in sys.argv)
