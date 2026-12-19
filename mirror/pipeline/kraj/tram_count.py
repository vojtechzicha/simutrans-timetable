"""The 01:00 offset count against the game's tram lines (owner, 19 Dec 2026).

On 25 Oct 2026 the Praha and Brno tram pipelines moved to offsets counted from 01:00 ((real - 60 - 1 at loops) mod the interval), but
the game kept the values typed before, counted from midnight. That differs only where the interval does not divide 60 (Praha every 8,
Brno 12 every 14). The owner chose to keep the 01:00 count and retype: every timed entry goes old -> (old - 60) mod interval, which keeps
the owner's own layout (an All off entry at real - 1 and the departure entry after it at the real minute, or one entry).

data/tram-save-2026-12-19.json: the timed entries of the game's tram lines (live snapshot of 19 Dec 2026, 13:06).
Used by praha_koleje_spec.py and brno_koleje_spec.py."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
SAVE = json.load(open(os.path.join(HERE, 'data', 'tram-save-2026-12-19.json'), encoding='utf-8'))
KIND = {1: 'T stop', 2: 'All off', 3: 'Only load', 5: 'Hold'}

def game_lines(prefix, n):
    """the game's tram lines of one card: '100017', '100017K', '100005/6' for prefix '1000', n 17 / 5"""
    rx = re.compile(rf'{prefix}{n:02d}(?!\d)')
    return {k: v for k, v in SAVE['lines'].items() if rx.match(k.split()[0])}

def halt(h):
    h = re.split(r' \[| <| / ', h)[0]
    return re.sub(r'^(Praha|Brno)\s*[-,]\s*', '', h).strip()

def vals(v):
    return str(v[0]) if len(v) == 1 else f'Offset {v[0]}, Also at {", ".join(map(str, v[1:]))}'

def _n(s):
    import unicodedata
    return unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()

def shift_item(lines, rows):
    """the card's item for In the game, or None. rows: the card's rows as (departure stop, Every, typed values, real minutes), each sorted.
    Only timed game entries whose interval does not divide 60 and is the card's own interval count (23 at Královka, every 32 against the
    card's 30, is another design). An entry at a stop of the card is 'midnight' when it equals the real minutes or them - 1, '01:00' when
    it equals them - 60 or - 61. A line with any midnight entry gets every entry old -> (old - 60) mod interval ('midnight'), which keeps
    the owner's layout (All off entry at real - 1, the departure after it at the real minute, or one entry). Otherwise each entry at a stop
    of the card that is neither the typed value nor (after an All off entry at the same stop) the typed value + 1 gets old -> the card's
    value ('fix': 7 at Lehovec, typed with the 1-min loop shift before Lehovec was set as no loop). Returns (mode, text)."""
    sh = lambda vs, d, E: sorted((v + d) % E for v in vs)
    mid = False; ents = []
    for name, gl in lines.items():
        prev = None
        for e in gl['entries']:
            E = e['every']
            if not 60 % E or not any(r[1] == E for r in rows): prev = None; continue
            old = sorted(e['offsets'])
            mine = [r for r in rows if r[1] == E and _n(r[0]).split(',')[-1].strip()[:12] in _n(e['halt'])]
            if any(r[3] and old in (sh(r[3], -1, E), r[3]) for r in mine): mid = True
            after_off = prev is not None and prev['stop_type'] == 2 and prev['halt'] == e['halt']
            ents.append((name, e, old, mine, after_off)); prev = e
    many = len({x[0] for x in ents}) > 1
    lab = lambda name: f'line {name.split()[0][4:].lstrip("0")}: ' if many else ''
    out = []
    for name, e, old, mine, after_off in ents:
        E = e['every']; k = KIND.get(e['stop_type']); where = f'{halt(e["halt"])}{" " + k if k else ""}'
        if mid: out.append((name, f'{where}: {vals(old)} → {vals(sh(old, -60, E))}'))
        elif mine:
            want = sh(mine[0][2], 1, E) if after_off else mine[0][2]
            if old not in [r[2] for r in mine] + [sh(r[2], 1, E) for r in mine]: out.append((name, f'{where}: {vals(old)} → {vals(want)}'))
    if not out: return None
    parts = []
    for name, t in out:
        if parts and parts[-1][0] == name: parts[-1][1].append(t)
        else: parts.append((name, [t]))
    body = ' · '.join(lab(n) + '; '.join(ts) for n, ts in parts)
    if mid: return 'midnight', f'offsets to the 01:00 count (your game counts them from midnight; Every stays): {body}'
    return 'fix', f'as on the card: {body}'
