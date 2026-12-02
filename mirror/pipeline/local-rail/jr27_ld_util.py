"""Helpers for the JR2027 long-distance parts jr27_ld_brno.py and jr27_ld_ostrava.py (2 Dec 2026). Run in each part's own
process, so the patches below never reach another sheet.

- Station names: the JR2027 data writes 'Brno-Kr. Pole'; the cards use the full name.
- Categories: the data's commercial train types (EC, IC, SC, rj, RJ, LE) for the real-train lists.
- Line numbers for the coverage check: RegioJet, Leo Express and the foreign railways' trains have no CIS line number;
  they get 'RJ', 'LE' or 'EC-<carrier>' so each line can scope its own trains.
- foreign(): a train with its foreign end as the game has it. The data ends at the first point beyond the border
  (Kúty, Zebrzydowice, Hohenau, Čadca, Chałupki …). The card keeps the real time there when the game has that
  station; every further station in the game counts 10 min (MD-CR rule), and points the game does not have are left
  out (their time still counts as the base).
- depot(): a synthetic empty run between a passenger terminus and the depot, 15 min (the R9 / R19 depot rule).
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Brno-Kr. Pole': 'Brno-Královo Pole', 'Žďár n.S.': 'Žďár nad Sázavou', 'Ždírec n.D.': 'Ždírec nad Doubravou',
                  'Březová n. Svit.': 'Březová nad Svitavou', 'Skalice n. Svit.': 'Skalice nad Svitavou',
                  'Pardubice-Rosice n.L.': 'Pardubice-Rosice nad Labem', 'N. Město na M.': 'Nové Město na Moravě'})
base.CATS.update({'50': 'EC', '63': 'IC', '69': 'Ex', '94': 'SC', '209': 'rj', '9003': 'LE', '9004': 'RJ', '70': 'EN'})
base.DEPOTS |= {'Praha odstavné nádraží', 'Brno odstavné nádraží', 'Praha-Malešice', 'Bohumín odstavná stanice'}
HOP = 10
PSEUDO = {'3246': 'RJ', '3949': 'RJ', '3990': 'RJ', '3752': 'RJ', '3616': 'LE'}

_FIX = []


def fix(f):
    """register f(by_num) to run after the data is loaded"""
    _FIX.append(f)
    return f


_load = base.load


def load():
    by_num, wd = _load()
    for r in list(by_num.values()) + wd:
        if r['svc'] is None:
            l0 = next((l for l in r['raw'] if base.PA & set(l['act'])), r['raw'][0])
            ru = l0.get('ru') or ''
            r['svc'] = PSEUDO.get(ru, f'EC-{ru}')
    for f in _FIX:
        f(by_num)
    return by_num, wd


base.load = load


def _raw_time(r, name, kind):
    for l in r['raw']:
        if base.full(l['name']) == name and l.get(kind) is not None:
            return l[kind]
    return None


def foreign(by_num, num, key, out=(), back=(), start=None, end=None):
    """by_num[key]: train `num`, cut to start/end (CZ stations), with its foreign end as the game has it.
    out: the game's stations beyond the border after the train's last Czech stop, in order (first = nearest).
    back: the game's stations before its first Czech stop, in travel order (last = nearest the border)."""
    r = by_num[num]
    st = [dict(s) for s in r['stops']]
    names = [s['name'] for s in st]
    if start:
        st = st[names.index(start):]
    if end:
        st = st[:[s['name'] for s in st].index(end) + 1]
    st[0]['arr'] = None
    st[-1]['dep'] = None
    raw = r['raw']
    if out:
        last = raw[-1]
        assert last.get('cc') and last['cc'] != 'CZ', (num, 'does not leave the country', last['name'])
        out = list(out)
        if st[-1]['name'] == out[0]:  # the first foreign station is already a passenger stop in the data
            out.pop(0)
            st[-1]['dep'] = st[-1]['arr']
            last = {'name': st[-1]['name'], 'arr': st[-1]['arr']}
        else:
            st[-1]['dep'] = _raw_time(r, st[-1]['name'], 'dep')
        t = last['arr']
        for k, nm in enumerate(out):
            if not (k == 0 and nm == last['name']):
                t += HOP  # a further station in the game (or the first, when the data's point is not in the game)
            st.append({'name': nm, 'arr': t, 'dep': t, 'req': False})
        st[-1]['dep'] = None
    if back:
        first = raw[0]
        assert first.get('cc') and first['cc'] != 'CZ', (num, 'does not come from abroad', first['name'])
        back = list(back)
        if st[0]['name'] == back[-1]:
            back.pop()
            st[0]['arr'] = st[0]['dep']
            first = {'name': st[0]['name'], 'dep': st[0]['dep']}
        else:
            st[0]['arr'] = _raw_time(r, st[0]['name'], 'arr')
        t = first['dep']
        pre = []
        for k, nm in enumerate(reversed(back)):
            if not (k == 0 and nm == first['name']):
                t -= HOP
            pre.insert(0, {'name': nm, 'arr': t, 'dep': t, 'req': False})
        if pre:
            pre[0]['arr'] = None
            st[0]['arr'] = st[0]['arr'] if st[0]['arr'] is not None else st[0]['dep']
        else:
            st[0]['arr'] = None
        st = pre + st
    rec = dict(r, num=key, stops=st, all5=r['all5'])
    by_num[key] = rec
    return rec


def depot(by_num, key, a, b, t_a=None, t_b=None, minutes=15):
    """a synthetic empty run a -> b: give t_a (departure at a) or t_b (arrival at b)"""
    if t_a is None:
        t_a = t_b - minutes
    if t_b is None:
        t_b = t_a + minutes
    by_num[key] = {'num': key, 'svc': None, 'all5': True, 'depot': True, 'raw': [],
                   'stops': [{'name': a, 'arr': None, 'dep': t_a, 'req': False},
                             {'name': b, 'arr': t_b, 'dep': None, 'req': False}]}
    return by_num[key]


def at(by_num, num, name, kind='dep'):
    """a stop's time on a train (passenger stops)"""
    s = next(s for s in by_num[num]['stops'] if s['name'] == name)
    return s[kind] if s[kind] is not None else s['arr' if kind == 'dep' else 'dep']
