"""The Ostrava tram and trolleybus lines of the game (save export of 22 Dec 2026) against the cards, line by line:
    python3 -I kraj/ostrava_koleje_game.py     (after ostrava_koleje.py, which writes the stop lists)
-> data/ostrava_koleje_game.json  {Simutrans line: {card, game, values, stops, once, vehicles: {card, game, missing, extra, object}}}

- values: every schedule row of the card (entry, Departure every, Offset, Also at) against the game's timed entries at that stop. The owner's
  own way of typing is not a difference: an All off entry at the typed value with the departure entry after it at the real minute, one All off
  entry with the untimed departure stop after it, a T stop at the real minute (kb/rules/fork-schedule.md).
- stops: the card's stop list, both ways, against the game's entries in order (waypoints and doubled entries of one stop left out).
- once: a stop the timetable calls at twice in a row and the game once (Nová Ves, vodárna towards the centre on 7, 11, 17): not a difference to type.
- trams / trolleybuses: the fleet numbers in the game's convoy names against the card's counted vehicles, the count, and each one's pak object
  against the type and paint on the card.
Source: ../local-rail/data/raw/save/2026-12-22/msk_line_entries.tsv, msk_convoys.tsv (trolleybus lines have type "road")."""
import csv, difflib, html, json, os, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); ROOT = os.path.dirname(PIPE)
SAVE = os.path.join(PIPE, 'local-rail', 'data', 'raw', 'save', '2026-12-22')
SIM = {'1': '800001', '2': '800002', '3': '800003', '4A': '800004H', '4B': '800004', '5': '800005', '7A': '800007', '7B': '800007V',
       '8A': '800008', '8B': '800008P', '10': '800010', '11': '800011', '12': '800012', '13': '800013', '15': '800015', '17A': '800017',
       '17B': '800017V', '101A': '800101H', '101B': '800101', '102': '800102', '103': '800103', '104': '800104', '105': '800105',
       '106': '800106', '107A': '800107H', '107B': '800107', '108': '800108', '109': '800109'}
KIND = {'0': 'Regular', '1': 'T stop', '2': 'All off', '3': 'Only load', '4': 'Only unload', '5': 'Hold'}
# one stop, two names: the game's (left) and the timetable's
SAME = {'ostrava hlavni nadrazi': 'hlavni nadrazi', 'ostrava svinov': 'svinov', 'mosty': 'svinov', 'nova ves vodarna': 'vodarna',
        'vysoka skola banska technicka univerzita ostrava': 'vsb tuo', 'oc': 'obchodni centrum', 'urad mestskeho obvodu jih': 'umob jih',
        'ostrava vitkovice': 'nadrazi vitkovice', 'kuncicky kostel': 'kostel', 'vs podnikani': 'vysoka skola podnikani',
        'zoologicka zahrada': 'zoo', 'ostrava stodolni': 'stodolni zeleznicni zastavka', 'vozovna kriva': 'plynarny'}   # 8B turns through the depot loop

def norm(s):
    s = re.sub(r'\[[^\]]*\]|<[^>]*>|\([^)]*\)?', '', s.split(' / ')[0])
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    s = re.sub(r'\bnamesti\b|\bnam\.', 'nam', s).replace('centurm', 'centrum')
    p = [x.strip() for x in s.split(',') if x.strip()]; p = [x for x in p if x != 'ostrava'] or p
    k = re.sub(r'[^a-z0-9]+', ' ', p[-1]).strip()
    return SAME.get(k, k)

def tsv(fn):
    R = list(csv.reader(open(os.path.join(SAVE, fn), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    return [dict(zip(R[0], r)) for r in R[1:]]

def game_lines():
    """{number: [entry]} of the 28 game lines; an entry: stop, kind, every, offs (Offset + Also at)"""
    out = {}
    for r in tsv('msk_line_entries.tsv'):
        no = r['line_name'].split(' ')[0]
        if no not in SIM.values() or '{ND' in r['line_name'] or not r['line_name'].split(' ', 1)[1].startswith('Ostrava,'): continue
        ev = int(r['every_min'] or 0)
        out.setdefault(no, []).append(dict(stop=r['stop'].split(' / ')[0], kind=r['stop_type_code'], every=ev, way=r['stop'].startswith('[waypoint'),
                                           offs=sorted(int(x) for x in re.findall(r'\d+', r['offset_min'] + ' ' + r['also_at_min'])) if ev else []))
    return out

def groups(entries):
    """the game's round as calls: consecutive entries of one stop are one call; the round's last call joins its first"""
    out = []
    for e in entries:
        if e['way']: continue
        k = norm(e['stop'])
        if out and out[-1]['k'] == k: out[-1]['e'].append(e)
        else: out.append(dict(k=k, stop=e['stop'], e=[e]))
    if len(out) > 1 and out[0]['k'] == out[-1]['k']: out[0]['e'] = out[-1]['e'] + out[0]['e']; out.pop()
    return out

def value_diff(row, call):
    """None when the game's call has the card's value in one of the owner's ways, else what the game has there"""
    st, real, ev = sorted(row['set']), sorted(row['real']), row['every']
    timed = [e for e in call['e'] if e['every']]
    has = lambda e, v: e['every'] == ev and e['offs'] == v
    if not timed: return dict(none=True)
    if len(timed) == 1 and (has(timed[0], st) or (timed[0]['kind'] == '1' and has(timed[0], real))): return None
    if len(timed) == 2 and timed[0]['kind'] == '2' and has(timed[0], st) and has(timed[1], real): return None
    if len(timed) == 1 and call['k'] == 'plynarny' and has(timed[0], real): return None
    return dict(entries=[dict(kind=KIND[e['kind']], every=e['every'], offs=e['offs']) for e in timed])

def card_vehicles():
    """{Simutrans line: [(numbers, type text, pak text)]}, the counted vehicles of the two 15 Dec states"""
    out = {}
    tx = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
    for fn in ('ostrava/data/derived/2026-12-15/Ostrava trams 15 Dec.html', 'ostrava-trolleybus/data/derived/2026-12-15/Ostrava trolleybuses 15 Dec.html'):
        h = open(os.path.join(PIPE, fn), encoding='utf-8').read()
        for m in re.finditer(r'<article\b[^>]*\bid="l([^"]+)"', h):
            a = h[m.start():h.find('</article>', m.start())]; cur = m.group(1); off = False
            for x in re.finditer(r'<p class="brsub">([\s\S]*?)</p>|<li class="v([^"]*)">([\s\S]*?)</li>', a):
                if x.group(1) is not None:
                    t = tx(x.group(1)); s = re.match(r'Simutrans line (\d+[AB])', t); cur = s.group(1) if s else cur; off = t.startswith('Not needed'); continue
                if off or 'spare' in x.group(2): continue
                vt = re.search(r'<div class="vt">([\s\S]*?)</div>', x.group(3)); vp = re.search(r'<(?:div|span) class="(?:vp|pak)">([\s\S]*?)</(?:div|span)>', x.group(3))
                nums = tuple(re.findall(r'data-v="([^"]+)"', x.group(3)))
                out.setdefault(cur, []).append((nums, tx(vt.group(1)) if vt else '', tx(vp.group(1)) if vp else tx(x.group(3))))
    return out

def game_vehicles():
    out = {}
    for r in tsv('msk_convoys.tsv'):
        no = r['line_name'].split(' ')[0]
        if no not in SIM.values() or '{ND' in r['line_name']: continue
        obj = r['vehicle objects (front first)'].split(' + '); n = re.search(r'\[[^\]]*?(\d{3,4}(?:\s*\+\s*\d{3,4})*)\]', r['convoy_name'])
        out.setdefault(no, []).append((tuple(re.findall(r'\d+', n.group(1))) if n else (), obj[0].replace('VZ-DPOstrava-', ''), r['convoy_name']))
    return out

def main():
    ST = json.load(open(os.path.join(HERE, 'data', 'ostrava_koleje_stops.json'), encoding='utf-8'))
    SCHED = {}
    for p in ('ostrava', 'ostrava-trolleybus'): SCHED.update(json.load(open(os.path.join(PIPE, p, 'data', 'derived', '2026-12-15', 'schedule.json'), encoding='utf-8')))
    GL = game_lines(); CV = card_vehicles(); GV = game_vehicles(); out = {}
    assert set(GL) == set(SIM.values()), set(SIM.values()) - set(GL)
    for cid, legs in ST.items():
        for sim in dict.fromkeys(g['sim'] for g in legs):
            gl = [g for g in legs if g['sim'] == sim]; calls = groups(GL[SIM[sim]]); vals = []; cur = []
            i = next(i for i, g in enumerate(gl) if norm(g['fr']) == calls[0]['k']); gl = gl[i:] + gl[:i]
            for g in gl:
                row = next(r for r in SCHED[g['line']] if r['fr'] == g['fr'] and r['to'] == g['to'] and r.get('every'))
                d = value_diff(row, next(c for c in calls if c['k'] == norm(g['fr'])))
                if d: vals.append(dict(fr=g['fr'], to=g['to'], every=row['every'], set=row['set'], real=row['real'], game=d))
                for j, z in enumerate(g['stops']):
                    if cur and cur[-1]['k'] == norm(z): cur[-1]['n'] += 1 if j else 0; continue
                    cur.append(dict(k=norm(z), stop=z, to=g['to'], n=1))
            if cur[0]['k'] == cur[-1]['k']: cur.pop()
            A, B = [c['k'] for c in cur], [c['k'] for c in calls]; sd = []
            for op, a, z, c, d in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
                if op != 'equal': sd.append(dict(to=cur[min(a, len(cur) - 1)]['to'], after=cur[a - 1]['stop'], before=cur[z % len(cur)]['stop'],
                                                 add=[x['stop'] for x in cur[a:z]], drop=[x['stop'] for x in calls[c:d]]))
            # a stop the timetable calls at twice in a row (two stands) and the game once: both have the stop, so it is only reported
            once = [dict(stop=a['stop'], to=a['to']) for a, z in zip(cur, calls) if not sd and a['n'] > 1 and sum(e['kind'] == '0' for e in z['e']) < a['n']]
            cv = {n: (t, p) for n, t, p in CV[sim]}; gv = {}
            for n, o, nm in GV.get(SIM[sim], []): gv[n or (nm,)] = o
            paint = lambda p: 'dpomodrozluta' if 'blue-yellow' in p else 'dpotyrkysova' if 'turquoise' in p else None
            objd = [(' + '.join(n), cv[n][1], gv[n]) for n in cv if n in gv and (cv[n][1].split(' · ')[0].split(' ')[0] not in gv[n] or (paint(cv[n][1]) and paint(cv[n][1]) not in gv[n]))]
            out[sim] = dict(card=cid, game=SIM[sim], values=vals, stops=sd, once=once,
                            vehicles=dict(card=len(CV[sim]), game=len(GV.get(SIM[sim], [])), missing=[[' + '.join(n), *cv[n]] for n in cv if n not in gv],
                                          extra=[[' + '.join(n), gv[n]] for n in gv if n not in cv], object=objd))
    json.dump(out, open(os.path.join(HERE, 'data', 'ostrava_koleje_game.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for s, d in out.items():
        v = d['vehicles']
        print(s.ljust(5), d['game'].ljust(8), 'same' if not (d['values'] or d['stops'] or v['missing'] or v['extra'] or v['object'] or v['card'] != v['game']) else '')
        for x in d['values']: print('       value ', x['fr'], '->', x['to'], 'card every', x['every'], x['set'], 'real', x['real'], '| game', x['game'])
        for x in d['stops']: print('       stops ', 'towards', x['to'], '| after', x['after'], '| add', x['add'], '| the game also has', x['drop'])
        for x in d['once']: print('       twice in a row on the card, once in the game (nothing to type):', x['stop'], 'towards', x['to'])
        if v['missing'] or v['extra'] or v['object'] or v['card'] != v['game']: print('       vehicles', v)
    print(len(out), 'Simutrans lines;', sum(d['vehicles']['card'] for d in out.values()), 'vehicles on the cards,', sum(d['vehicles']['game'] for d in out.values()), 'in the game')

if __name__ == '__main__': main()
