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
    """one change-list item for a card: old -> new for every timed entry whose interval does not divide 60 and is the card's own interval;
    None when nothing moves or when the game already has the 01:00 values (each entry at a stop of the card equal to that row's values,
    or to them + 1: the departure entry after an All off entry). rows: the card's rows as (departure stop, Every, sorted Offset + Also at).
    An entry at an interval the card does not have (23 at Královka: every 32 against the card's 30) is another design, not the count."""
    parts = []; done = True
    for name, gl in lines.items():
        sub = []
        for e in gl['entries']:
            E = e['every']
            if not 60 % E or not any(r[1] == E for r in rows): continue
            old = sorted(e['offsets']); new = sorted((v - 60) % E for v in old)
            mine = [r[2] for r in rows if r[1] == E and _n(r[0]).split(',')[-1].strip()[:12] in _n(e['halt'])]
            if mine and not any(old == c or old == sorted((v + 1) % E for v in c) for c in mine): done = False
            k = KIND.get(e['stop_type'])
            sub.append(f'{halt(e["halt"])}{" " + k if k else ""}: {vals(old)} → {vals(new)}')
        if sub: parts.append((name.split()[0][4:].lstrip('0') if len(lines) > 1 else '', sub))
    if not parts or done: return None
    body = ' · '.join((f'line {lab}: ' if lab else '') + '; '.join(s) for lab, s in parts)
    return f'offsets to the 01:00 count (your game counts them from midnight; Every stays): {body}'
