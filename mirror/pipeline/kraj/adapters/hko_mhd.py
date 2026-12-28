"""The bus cards of the Havířov page (adapters/havirov.py) and of Karvinsko · Orlovsko · Havířovsko (adapters/karvinsko.py): town and regional lines
alike, drawn from the two sheets designed on 22 Dec 2026 with the regional scripts (pipeline/havirov-karvina-orlova/havirov and pipeline/karvinsko:
authoring/set_config.py -> config.json -> data/derived/schedule.json). regional.Region draws the card; Sheet below adds what these pages need:
a leg on which the same bus runs on under another number (config `through`), an empty leg (`empty`), and the two Podlesí stops under their own names.
Buses: the kraj-wide handout registers/MSK/<date>/roster.json, read by hko_buses.py; a line without its buses stops the build.
Register place: data-src = the old card (SRC), or this page for a line that had no card."""
import collections, html, json, os, re
import build as b, hko_buses, regional
E = lambda s: html.escape(str(s), quote=True)
hm = regional.hm
TOWN, REG, OST, OPA = ('havirov-karvina-orlova-bus-vypravenost', 'odis-regional-havirovsko-karvinsko-orlovsko', 'ostrava-bus-vypravenost', 'odis-opavsko-vitkovsko-hlucinsko')

def bake():
    """the register entry of every source goes into the page (build.py does it for the cards it draws itself)"""
    import sys
    f = sys._getframe(2)
    while f is not None and 'reg' not in f.f_locals: f = f.f_back
    if f is not None and isinstance(f.f_locals['reg'], dict):
        for s in (TOWN, REG, OST, OPA): f.f_locals['reg'].setdefault(s, b.REG.get(s))

class Sheet(regional.Region):
    def __init__(s, folder):
        super().__init__(folder); s.kraj = 'MSK'
        for L, x in s.S.items():
            for y in x['sim']:
                cf = next(z for z in s.CF['lines'][L]['sim'] if z['name'] == y['name'])
                one = len({g['lines'][0] for g in y['legs']}) == 1
                for g, c in zip(y['legs'], cf['legs']):
                    g['through'], g['empty'], g['fill'] = bool(c.get('through')), bool(c.get('empty')), c.get('fill', [])
                    if one: g['lines'] = g['lines'][:1]           # a second number read for the trips only (514 / 513, 535 / 534) is not a change of number
    def day(s, g):
        """the real departures; a row timed at a stop on the way (config `knot`) shows them there: its real trips do not all start where the row does"""
        if not g.get('knot'): return super().day(g)
        return ' '.join(super(Sheet, s).day(dict(g, trips=[dict(t, d=t['d'])])).replace(hm(t['d']), hm(t['d'] + g['knot']['rt'])) for t in sorted(g.get('trips', []), key=lambda t: t['d']) if 300 <= t['d'] < 1380)
    def rows(s, y):
        P = y['every']; out = ''; multi = len({g['lines'][0] for g in y['legs']}) > 1
        for g in y['legs']:
            ent = f'{E(g["fr"])} <span class="arr">→ {E(g["to"])}</span>' + (f'<br><small>as {E(g["lines"][0])}</small>' if multi and not g['empty'] else '')
            if g['untimed']:
                why = 'everyone gets off before; the bus goes there empty' if g['empty'] else E(g['note'])
                out += f'<tr><td>{ent}</td><td class="n sv">0</td><td class="n">–</td><td>–</td><td class="fit">no timetable: {why}; {g["rt"]} min</td></tr>'; continue
            sets = sorted(g['set']); Q = P; ss = {v % P for v in sets}
            for p in range(1, P):
                if P % p == 0 and len(ss) >= 2 and {(v + p) % P for v in ss} == ss: Q = p; sets = sorted({v % p for v in sets}); break
            cell = lambda v: f'<span class="sv">{v}</span><small class="real">{regional.clock(Q, (v + 61) % Q)}</small>'
            import hko_check as k                                 # the same reading as the To check list: a typed departure without a real bus of its own
            st = g['stat']; emp = [v for v in g['window']['slots'] if not any((y['name'], g['fr'], v + q) in k.OWN for q in (-1, 0, 1))]; n = st['n']
            fit = (f'{st["exact"]} of {n} real departures on the minute, {st["w3"]} within 3 min' + (f', at {E(g["knot"]["stop"].split(", ")[-1])}' if g.get('knot') else '') + '; ' if n else '') + f'{g["rt"]} min' + (f'<small>no real bus near {", ".join(hm(t) for t in emp)}</small>' if emp else '')
            out += f'<tr><td>{ent}</td><td class="n sv">{Q}</td><td class="n">{cell(sets[0])}</td><td>{" ".join(cell(v) for v in sets[1:]) or "–"}</td><td class="fit">{fit}</td></tr>'
        return out
    def stops(s, y):
        L = y['legs']; multi = len({g['lines'][0] for g in L}) > 1; li = ''; n = 0
        for i, g in enumerate(L):
            nx = L[(i + 1) % len(L)]; joins = nx['stops'][0] == g['stops'][-1]; seq = g['stops'][:-1] if joins else g['stops']
            for j, z in enumerate(seq):
                n += 1; tag = ''
                if j == 0 and g['empty']: tag = ' <small>(everyone gets off; the bus goes on empty)</small>'
                elif j == 0 and multi and (i == 0 or L[i - 1]['lines'][0] != g['lines'][0]): tag = f' <small>(numbered {E(g["lines"][0])} from here' + (', passengers stay on)' if g['through'] else ')') + '</small>'
                elif j == len(seq) - 1 and not joins: tag = ' <small>(everyone gets off)</small>'
                li += f'<li>{"<b>" + E(z) + "</b>" if j == 0 and not g["untimed"] else E(z)}{tag}</li>'
        s.maxstops = max(getattr(s, 'maxstops', 0), n); assert n < 256, (y['name'], n)
        return (f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol><p>Then {E(L[0]["stops"][0])} again, stop 1.</p></div>')
    def title(s, L):
        import sys; sys.path.insert(0, os.path.join(b.PIPE, 'karvinsko', 'authoring'))
        from hko_lines import EXPAND
        if s.CF['lines'][L].get('title'): return s.CF['lines'][L]['title']          # set in set_config.py: 401 (the ring with 406), 365 (two licences)
        x = s.C[L]['name'].replace('Havířov.Š', 'Havířov,Š').replace('nám-', 'nám.-').replace(' -Ostrava', ' - Ostrava')
        for a, z in EXPAND: x = x.replace(a, z)
        x = re.sub(r'\s*-\s*', ' – ', x.replace('Frýdek-Místek', 'Frýdek§Místek')).replace('§', '-'); x = re.sub(r',(?=\S)', ', ', x).replace('EDĚ', 'Elektrárna Dětmarovice')
        return re.sub(r'\s+', ' ', x)
    def card(s, l, title=None):
        x = s.S[l]; c = s.C[l]; o = [s.C[q] for q in s.CF['lines'][l].get('with', [])]          # another public line on the same card (406 on 401)
        if o: tm = lambda v: int(v.split(':')[0]) * 60 + int(v.split(':')[1]); a = [c] + o; c = dict(lics=[k for q in a for k in q['lics']], trips=sum(q['trips'] for q in a), first=min((q['first'] for q in a), key=tm), last=max((q['last'] for q in a), key=tm))
        need = sum(y['need'] for y in x['sim']); ops = sorted({regional.OPER(s.SC[k]['operator']) for k in c['lics'] if k in s.SC})
        pl = lambda n: f'{n} bus' + ('' if n == 1 else 'es')
        body = f'<p class="lnote"><b>{len(x["sim"])} Simutrans line{"s" if len(x["sim"]) > 1 else ""}:</b> ' + '; '.join(f'{E(y["name"])} every {y["every"]}, {pl(y["need"])}' for y in x['sim']) + '.</p>'
        body += f'<p class="lnote">{E(x["note"])}</p>'
        for y in x['sim']:
            w = '; '.join(f'{E(re.sub(r" [(][0-9]+[)]$", "", k))} {", ".join(map(str, v))} min' for k, v in y['waits'].items() if any(v))
            body += (f'<div class="sched"><h4>Simutrans line {E(y["name"])} · every {y["every"]} min · {pl(y["need"])}</h4>' + (f'<p class="lnote">{E(y["why"])}</p>' if y.get('why') else '')
                     + f'<div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{s.rows(y)}</tbody></table></div>'
                     + f'<p class="need">Waits at the ends: {w}.</p>' + s.stops(y)
                     + '<details><summary>Real departures, whole day</summary>' + ''.join(f'<p><b>{E(g["knot"]["stop"] if g.get("knot") else g["fr"])} →</b> {s.day(g)}</p>' for g in y['legs'] if not g['untimed']) + '<p class="win">Bold = on the minute, orange = more than 3 min off.</p></details></div>')
            body += f'<!--buses {E(y["name"])}-->'
        return title or s.CF['lines'][l].get('badge', l), E(s.title(l)), f'{E(", ".join(ops))} · licence {", ".join(sorted(c["lics"]))} · {c["trips"]} trips on the day, {c["first"]}–{c["last"]}', need, body

# ------------------------------------------------------------------ the register place
def old(slug, cid): return b.src(slug).article(cid) if slug and b.src(slug) else None
def card(sheet, L, cid, group, slug, oid, note=''):
    """one line's card; slug / oid = the old card it continues, or None"""
    bake()
    lab, title, sub, need, body = sheet.card(L)
    if note: body = body.replace('<div class="sched">', f'<p class="lnote">{note}</p><div class="sched">', 1)
    for y in sheet.S[L]['sim']: body = body.replace(f'<!--buses {E(y["name"])}-->', hko_buses.html_of(group['page'], y['name'], y['need'], sheet.C[L]['areas'][0]), 1)
    if slug: data = f'data-src="{E(slug)}#{E(oid)}" data-hash="HASH"'
    else: data = f'data-src="{E(group["page"])}#{E(cid)}" data-hash="HASH" data-new="1"'
    return b.article(cid, group['mode'], lab, title, sub, need, 'buses needed', body, data)
