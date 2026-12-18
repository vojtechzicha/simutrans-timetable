"""Cards of the Kladensko page drawn here (sheets/kladensko.json, spec slug "%kladensko"; 17 Dec 2026).

- Town lines (opt {"town": licence}): the Kladno town lines (MHD Kladno, Arriva City), new cards of this page (data-src "kladensko#l-<licence>",
  data-new), from pipeline/kladensko (schedule.json, config.json). Drawn by kraj/regional.py's Region, with two things of this page's own:
  - "Real departures, whole day" of a leg read at a knot gives the real times at the knot (the times the schedule stands for are those minus the
    running time from the terminal, which no real bus has when its trip starts at the knot), and says where each such trip starts;
  - a row's "no real bus at" is the claims check's list (real departures at that stop, paired one to one);
  - the buses are still to be picked: each Simutrans line shows its need as "to come" places, as the coach does.
- Coaches (opt {"coach": licence}): data/kladensko_coaches.json (../kladensko_coaches.py), new cards of this page (data-new). 000183
  Tjačiv – Kladno, its part in Czechia Kladno – Praha – Brno.
The PID regional cards and the trains come as they are."""
import collections, html, json, os, re
import build as b
import regional
E = lambda s: html.escape(str(s), quote=True)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
_CO = None; _TOWN = None

class Town(regional.Region):
    def __init__(s):
        super().__init__('kladensko')
        s.R = {'lines': collections.defaultdict(list)}          # no buses yet: every Simutrans line shows its need as places to come
        # "no real bus at" in a row's Fit: the slots of the model window with no real bus leaving that stop within 3 minutes, as the claims check
        # pairs them one to one (pipeline/kladensko/data/derived/ghosts.json), not the schedule's own list (it counts knot-read trips as departures
        # and leaves out a trip another leg took: 602 + 601's 15:49 has the real 15:52)
        gh = json.load(open(os.path.join(regional.PIPE, 'kladensko', 'data', 'derived', 'ghosts.json'), encoding='utf-8'))
        for L, x in s.S.items():
            for y in x['sim']:
                for g in y['legs']:
                    if not g['untimed']: g['window']['empty'] = [z['slot'] for z in gh if z['line'] == L and z['name'] == y['name'] and z['fr'] == g['fr'] and z['inwin']]
        # a joined trip listed under the other Simutrans line: 05_schedule gives each real trip to the nearest slot of the legs read between the same
        # points, so the 602 bus that comes back from OAZA as 601 (Navaznosti M row 601/313 -> 602/129, náměstí Svobody 15:52) went to 602's :53.
        # It is the 602 + 601 bus (its :49): listed and counted there, as the claims check pairs it (17 Dec 2026, review).
        for L, name, fr, lic, sp, to in (('225602', '602', 'Kladno, náměstí Svobody', '225602', 129, '602 + 601'),):
            y0 = next(y for y in s.S[L]['sim'] if y['name'] == name); y1 = next(y for y in s.S[L]['sim'] if y['name'] == to)
            g0 = next(g for g in y0['legs'] if g['fr'] == fr and not g['untimed']); g1 = next(g for g in y1['legs'] if g['fr'] == fr and not g['untimed'] and g['to'] == g0['to'])
            t = next(t for t in g0['trips'] if t['lic'] == lic and t['sp'] == sp); g0['trips'].remove(t)
            P = y1['every']; m = t['d'] % P; t = dict(t, dev=min(min((m - r) % P, (r - m) % P) for r in g1['real'])); g1['trips'].append(t)
            for g in (g0, g1):
                tr = [t for t in g['trips'] if 300 <= t['d'] < 1380]
                g['stat'] = dict(g['stat'], n=len(tr), exact=sum(t['dev'] == 0 for t in tr), w3=sum(t['dev'] <= 3 for t in tr), worst=max(t['dev'] for t in tr))
    # the trips the timetable joins (JDF Navaznosti M rows of the versions valid on 15 Dec 2026): 602 trips that run on as 601 at náměstí Svobody,
    # and 602 trips that a 601 bus runs on as; the whole-day lists name them
    JOIN = {('225602', sp): 'on as 601' for sp in (82, 186, 188, 190, 192, 194)} | {('225602', sp): 'on from 601' for sp in (27, 39, 51, 105, 117, 129)}
    def tag(s, t):
        j = s.JOIN.get((t['lic'], t['sp'])); return f' <small>({j})</small>' if j else ''
    def day(s, g):
        if not g.get('knot'):
            # a trip that starts before the leg's first stop (604's U zvonečku trips at náměstí Svobody): say where it starts, as on knot legs
            fr = g['fr']; out = []
            for t in sorted(g.get('trips', []), key=lambda t: t['d']):
                if not 300 <= t['d'] < 1380: continue
                x = hm(t['d']); x = f'<b>{x}</b>' if t['dev'] == 0 else x if t['dev'] <= 3 else f'<span class="warn">{x}</span>'
                if t.get('fr0') and t['fr0'] != fr: x += f' <small>(from {E(t["fr0"].split(", ")[-1])})</small>'
                out.append(x + s.tag(t))
            return ' '.join(out)
        k = g['knot']['stop']; fr = g['fr']; out = []
        for t in sorted(g.get('trips', []), key=lambda t: t['dk']):
            if not 300 <= t['dk'] < 1380: continue
            x = hm(t['dk']); x = f'<b>{x}</b>' if t['dev'] == 0 else x if t['dev'] <= 3 else f'<span class="warn">{x}</span>'
            if t['fr0'] != fr: x += f' <small>(from {E(t["fr0"].split(", ")[-1])})</small>'
            out.append(x)
        return f'<small>at {E(k.split(", ")[-1])}:</small> ' + ' '.join(out)
    def card(s, l, title=None):
        lab, ti, sub, need, body = super().card(l, title)
        x = s.S[l]
        for y in x['sim']:
            empty = f'<p class="brsub">Buses on {E(y["name"])}</p><ul class="vs"></ul>'
            assert empty in body, (l, y['name'])
            body = body.replace(empty, f'<p class="brsub">Buses on {E(y["name"])} · {y["need"]} needed</p><ul class="vs">'
                                + ('<li class="v added"><div class="num">to come</div><div class="vt">no record of the town buses yet; the coordinator picks them (ARRIVA CITY a.s., Kladno)</div></li>') * y['need'] + '</ul>', 1)
        # the times listed for a leg read at a knot are knot times: say so where the list is explained
        body = body.replace('<p class="win">Bold = on the minute, orange = more than 3 min off.</p>',
                            '<p class="win">Bold = on the minute, orange = more than 3 min off. A leg timed from a knot lists the real times at the knot.</p>')
        return lab, ti, sub, need, body

def town_card(cid, opt, group):
    global _TOWN
    if _TOWN is None: _TOWN = Town()
    lab, ti, sub, need, body = _TOWN.card(opt['town'], opt.get('label'))
    data = f'data-src="kladensko#{E(cid)}" data-hash="HASH" data-new="1"'
    return b.article(cid, group['mode'], lab, ti, sub, need, 'buses needed', body, data)

def coach_card(cid, opt, group):
    global _CO
    if _CO is None: _CO = json.load(open(os.path.join(b.HERE, 'data', 'kladensko_coaches.json'), encoding='utf-8'))
    x = _CO[opt['coach']]
    data = f'data-src="kladensko#{E(cid)}" data-hash="HASH" data-new="1"'
    return b.article(cid, 'coach', x['label'], E(x['title']), E(x['sub']), x['need'], 'coaches needed', x['body'], data)

def card(cid, opt, spec, group):
    if opt.get('coach'): return coach_card(cid, opt, group)
    if opt.get('town'): return town_card(cid, opt, group)
    raise KeyError(cid)
