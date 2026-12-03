"""Drop timed stops that no card row shows (3-4 Dec 2026): a timed_stops entry gets a row only where the line's window slot
trips pass the stop at a repeating minute and the stop is not the leg's own terminal (then the terminal row times it). Reads
each oblast's rendered sheet, so run it after 06_render, then 00_config + 06_render again.
usage: python 08d_prune_timed.py [--dry]"""
import collections, html, json, os, re, sys, unicodedata
from common import HOME
W = os.path.dirname(os.path.dirname(HOME))
OB = {o['id']: o['name'] for o in json.load(open(os.path.join(HOME, 'config.json'), encoding='utf-8'))['oblasti']}
n = term = 0
for o, name in OB.items():
    f = os.path.join(W, 'PID ' + unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode() + '.html')
    t = open(f, encoding='utf-8').read(); have = collections.defaultdict(set)
    for m in re.finditer(r'<article class="card" id="l-([^"]+)">(.*?)</article>', t, re.S):
        for s in re.findall(r'<tr><td>([^<]+?) <span class="arr">[^<]*</span><br><small>timing point on the way', m.group(2)):
            have[m.group(1)].add(html.unescape(s))
    p = os.path.join(HOME, 'oblasti', o, 'lines.json'); H = json.load(open(p, encoding='utf-8'))
    S = json.load(open(os.path.join(HOME, 'oblasti', o, 'data', 'derived', 'schedule.json'), encoding='utf-8'))
    for L, x in H['lines'].items():
        ts = x.get('timed_stops')
        if not ts: continue
        keep = [s for s in ts if s in have.get(L, set())]
        for s in ts:
            if s not in keep:
                n += 1; term += any(s in (g['fr'], g['to']) for sm in S.get(L, {}).get('sim', []) for g in sm['legs'])
        if keep: x['timed_stops'] = keep
        else: x.pop('timed_stops', None); x.pop('timed_stops_why', None)
    if '--dry' not in sys.argv: json.dump(H, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'timed stops without a row: {n} ({term} are the line\'s own terminal)' + (' (dry run)' if '--dry' in sys.argv else ''))
