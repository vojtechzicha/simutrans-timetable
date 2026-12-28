"""Cards of the Mladá Boleslav city page (sheets/mlada-boleslav.json, spec slug "%mlada-boleslav", written by kraj/mlada-boleslav_spec.py): the DPMB
town lines designed in pipeline/mlada-boleslav (bus schedule method, timetable of Tue 15 Dec 2026), drawn by regional.Region like the cards of the
other new sheets. The buses are handed out later (kraj/roster.py): until pipeline/mlada-boleslav/data/derived/roster.json exists, each Simutrans line
shows how many buses it needs and whose, instead of bus numbers. Every card is new: its home is this page (data-src="mlada-boleslav#<card>")."""
import html, json, os, collections
import build as b
import regional
E = lambda s: html.escape(str(s), quote=True)
FOLDER = 'mlada-boleslav'
OPERATOR = 'Dopravní podnik Mladá Boleslav'

class MB(regional.Region):
    """regional.Region with a roster that may not exist yet"""
    def __init__(s, folder):
        D = os.path.join(regional.PIPE, folder, 'data', 'derived'); ld = lambda n: json.load(open(os.path.join(D, n), encoding='utf-8'))
        s.S = ld('schedule.json'); s.cov = s.S.pop('_coverage'); s.C = ld('line_class.json')
        s.R = ld('roster.json') if os.path.exists(os.path.join(D, 'roster.json')) else {'lines': {y['name']: [] for x in s.S.values() for y in x['sim']}}
        s.CF = json.load(open(os.path.join(regional.PIPE, folder, 'config.json'), encoding='utf-8')); s.lab = s.CF.get('line_labels', {}); s.pk = collections.Counter(); s.units = []
        ST_ = json.load(open(os.path.join(regional.PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets'].get(folder, {})
        s.kraj = ST_.get('kraj', 'STC'); s.city = regional.CITY_PAK.get(folder)
        s.mode = {k: l.get('mode', 'A') for l in ST_.get('lines', []) for k in l['lic']}
        s.off = {v: k for k, v in s.CF.get('terminus_alias', {}).items()}
        s.SC = {l: x for x in json.load(open(os.path.join(regional.PIPE, folder, 'scope.json'), encoding='utf-8'))['lines'] for l in x['lic']}
    def stops(s, x):
        """regional.Region.stops, with one addition: the stop where the trips end before an empty run is marked All off (the game's stop
        type: everyone gets off, the bus goes on empty to the stop where its next trip starts)"""
        li = ''; L = x['legs']; multi = len({l for g in L for l in g['lines']}) > 1; n = 0
        for i, g in enumerate(L):
            nx = L[(i + 1) % len(L)]; full_ = g['stops'][:-1] + [s.end(g)]; joins = nx['stops'][0] == full_[-1]
            seq = g['stops'][:-1] if joins else full_
            for j, z in enumerate(seq):
                n += 1; tag = ''
                if j == 0 and multi and (i == 0 or L[i - 1]['lines'][0] != g['lines'][0]): tag = f' <small>(numbered {E(s.L(g["lines"][0]))} from here)</small>'
                if j == len(seq) - 1 and not joins: tag = ' <small>(everyone gets off)</small>'
                if j == 0 and g['untimed'] and g.get('note', '').startswith('empty'): tag += ' <small>(All off)</small>'
                z = regional.re.sub(r' \d\.\d$', '', z); li += f'<li>{"<b>" + E(z) + "</b>" if j == 0 and not g["untimed"] else E(z)}{tag}</li>'
        assert n < 256, (x['name'], n, 'stops')
        return f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol>' + (f'<p>Then {E(L[0]["stops"][0])} again, stop 1.</p>' if joins or s.end(L[-1]) != L[-1]['stops'][-1] else '') + '</div>'
    def card(s, l, title=None):
        """regional.Region.card; on a joint card (lines whose buses change number) the header counts the trips of every line on it, not only
        the host line's"""
        lab, title_, sub, n, body = regional.Region.card(s, l, title)
        ls = sorted({l} | {q for y in s.S[l]['sim'] for g in y['legs'] for q in g['lines']})
        if len(ls) > 1:
            tm = lambda t: int(t.split(':')[0]) * 60 + int(t.split(':')[1]); c = s.C[l]
            old = f' · {c["trips"]} trips on the day, {c["first"]}–{c["last"]}'
            assert sub.endswith(old), (l, sub)
            first = min((s.C[q]['first'] for q in ls), key=tm); last = max((s.C[q]['last'] for q in ls), key=tm)
            sub = sub[:-len(old)] + f' · {sum(s.C[q]["trips"] for q in ls)} trips on the day, {first}–{last}'
        return lab, title_, sub, n, body
_R = None
def region():
    global _R
    if _R is None: _R = MB(FOLDER)
    return _R

def card(cid, opt, spec, group):
    r = region(); L = cid[2:]
    lab, title, sub, n, body = r.card(L, opt.get('label'))
    for y in r.S[L]['sim']:
        if r.R['lines'].get(y['name']): continue
        # no bus handed out yet: the count and the operator in place of the bus list
        empty = f'<p class="brsub">Buses on {E(y["name"])}</p><ul class="vs"></ul>'
        assert empty in body, (cid, y['name'])
        body = body.replace(empty, f'<p class="brsub">Buses on {E(y["name"])}</p><ul class="vs"><li class="v added"><span class="vt">{y["need"]} '
                                   f'bus{"es" if y["need"] > 1 else ""} of {E(OPERATOR)}, not handed out yet</span></li></ul>', 1)
    data = f'data-src="{E(spec["slug"])}#{E(cid)}" data-hash="HASH" data-new="1"'
    return b.article(cid, group['mode'], lab, title, sub, n, 'buses needed', body, data)
