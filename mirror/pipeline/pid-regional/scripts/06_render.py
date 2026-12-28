"""One oblast's sheet: python 06_render.py <oblast id>  ->  "<config.output_html>" in the working folder root.

schedule.json (05_schedule of odis-regional-hko), roster.json (04_vehicles), game.json (05b_game), line_class.json and
config.json. The page is the ODIS regional sheets' (style.html, copied from odis-regional-hko/templates), with the shared
sticky bar (line badges, section links, a vehicle search over every [data-v]); the display helpers slot_clock, leg_rows,
day_line and knot_text are those of odis-regional-hko/scripts/06_render.py (a script, so not importable).
Every bus is a 3-line cell, as on the Prague bus sheet: PID number · operator · garage / full type · length / pak core · livery
(garage from the 29 Sep register by car id, at render time; 22 Nov 2026).
"""
import collections, html, json, os, re, sys
from common import HOME, DER, PIPE

OID = sys.argv[1]; BASE = os.path.join(HOME, 'oblasti', OID); D = os.path.join(BASE, 'data', 'derived')
PROJECT = os.path.dirname(PIPE)
E = lambda s: html.escape(str(s), quote=True)
ld = lambda n, dflt=None: json.load(open(os.path.join(D, n), encoding='utf-8')) if os.path.exists(os.path.join(D, n)) else dflt
CF = json.load(open(os.path.join(BASE, 'config.json'), encoding='utf-8'))
SH = json.load(open(os.path.join(HOME, 'config.json'), encoding='utf-8'))
S = ld('schedule.json'); COV = S.pop('_coverage'); C = ld('line_class.json'); R = ld('roster.json', dict(lines={}, totals={}))
GM = ld('game.json', {}); T = ld('trips.json')
# the save export the game blocks compare with (config.game_regional_label; 30 Oct 2026 until 3 Dec 2026)
GAMEDAY = json.load(open(os.path.join(HOME, 'config.json'), encoding='utf-8')).get('game_regional_label', '30 Oct 2026')
LOOP = CF['all_termini_are_loops']
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
LAB = lambda L: C[L].get('label', L) if L in C else L
def lkey(L): lab = LAB(L); return (0 if lab.isdigit() else 1, int(lab) if lab.isdigit() else 0, lab)

# ---------------------------------------------------------------- vehicle cell: operator · garage, type · length, pak (22 Nov 2026)
# Owner, 22 Nov 2026: "The PID files do not say which Arriva City - only arriva city. Look at prague local buses, do it everywhere
# with the proper amount of information." -> the Prague bus sheet's cell: number · operator · garage / full type · length /
# pak core · livery. The garage is read here, at render time, from the seznam-autobusu register of 29 Sep (praha-bus
# vehicles_<date>.json, codes expanded per operator by praha-bus assets/bus_types.json) by the bus's car id, so no bus moves.
# It is shown only when the register's operator is the live map's operator (a car id of a bus sold since names the old
# operator's garage); operators the register does not cover show "garage not in the register".
_PB = os.path.join(PIPE, 'praha-bus')
REG = json.load(open(os.path.join(_PB, 'data', 'derived', 'vehicles_2026-09-29.json'), encoding='utf-8'))
_BT = json.load(open(os.path.join(_PB, 'assets', 'bus_types.json'), encoding='utf-8'))
REG_OPS = {v['operator'] for v in REG.values()}
OPN = {'ARRIVA CITY': 'Arriva City', 'ARRIVA STŘEDNÍ ČECHY': 'Arriva Střední Čechy', 'STENBUS': 'Stenbus', 'ABOUT ME': 'About Me',
       'MARTIN UHER': 'Martin Uher', 'ČSAD POLKOST': 'ČSAD Polkost', 'UMBRELLA CITY LINES': 'Umbrella City Lines', 'ARANEA': 'Aranea',
       'DPP': 'Dopravní podnik hl. m. Prahy'}   # the Prague bus sheet's spellings (praha-bus 05_render OPN)
def _opk(o): return OPN.get(o, o).lower()
LIVN = {'pidsedocervena': 'PID grey-red', 'pidcervenomodrobila': 'PID red-white-blue', 'dppcervenobila': 'DPP red-white',
        'mestskacervenobila': 'city red-white', 'veoliacervenoseda': 'Veolia red-grey', 'bila': 'white', 'tyrkysovozluta': 'turquoise-yellow',
        'dppcervena': 'DPP coach red', 'bilofialova': '90 years white-purple', 'ikea': 'IKEA wrap'}
UNNAMED = collections.Counter()      # (operator, garage code) printed without a full name: a build warning, as on the Prague sheet
_R2 = os.path.join(HOME, 'data', 'derived', 'register_2026-11-22.json')
REG2 = json.load(open(_R2, encoding='utf-8')) if os.path.exists(_R2) else {}
def _norm_op(o):
    o = re.sub(r',?\s*(spol\. s r\.\s*o\.|s\.\s*r\.\s*o\.|a\.\s*s\.|s\.r\.o\.|a\.s\.)\s*$', '', (o or '').strip(), flags=re.I)
    return re.sub(r'\W+', '', OPN.get(o, o).lower())
def _same_op(a, b): a, b = _norm_op(a), _norm_op(b); return bool(a) and (a == b or a.startswith(b) or b.startswith(a))
def garage(v):
    """(garage text, is a raw code, the register lists the bus): ('', False, True) = in the register with no garage (an
    operator with one site lists none)"""
    r = REG.get(str(v.get('car_id') or ''))
    if r and _opk(r['operator']) == _opk(v.get('operator', '')):
        if r.get('garage') and r['garage'] != '?':
            return r['garage'], bool(r.get('garage_code')), True
        return '', False, True
    # the operators the 29 Sep register lacks, read on 22 Nov 2026 in the owner's browser (scripts/register_2026_11_22.py)
    r2 = REG2.get(str(v.get('car_id') or '')) if v.get('car_id') else REG2.get(f"num:{v.get('operator', '')}|{v.get('num', '')}")
    # also a bus whose 29 Sep entry names another operator (sold or moved since): its 22 Nov card
    if r2 and _same_op(r2['operator'], v.get('operator', '')):
        return (r2['garage'], False, True) if r2.get('garage') else ('', False, True)
    code = (v.get('garage') or '').strip()   # roster's own code (04_vehicles), only when the car id is not in the register
    if not code or r: return '', False, False
    m = {**_BT['garages'], **_BT['garages_by_operator'].get(v.get('operator', ''), {})}
    return (m[code], False, True) if m.get(code) else (code, True, True)
def gar_html(v):
    g, raw, listed = garage(v)
    if not g:
        return '' if listed else ' <small style="color:var(--muted);font-family:var(--font-body)">· garage not in the register</small>'
    if raw:
        UNNAMED[(v.get('operator', ''), g)] += 1
        return f' · <abbr title="Depot code in the seznam-autobusu.cz register; full name not known">{E(g)}</abbr>'
    return f' · {E(g)}'
def opname(v): return OPN.get(v.get('operator', ''), v.get('operator', '')) or '?'
def blen(v):
    """length: the register's measured length of the type (praha-bus bus_types.json length_m), else 04_vehicles' (from the
    type name); articulated types whose name carries no length (18C, Lion's City G, Citaro G / GÜ) are 18 m, not the 12 m
    04_vehicles falls back to"""
    ty = v.get('type') or ''
    if ty in _BT['length_m']: return f"{_BT['length_m'][ty]:g} m"
    if re.search(r"\b18\s?C\b|Lion’s City G\b|Lion's City G\b|Citaro\b.*\bG(Ü)?\b", ty): return '18 m'
    # 04_vehicles' tlen falls back to "12 m" when the type name holds no length; print only a length the name states
    named = (re.search(r'(\d+)[,._](\d)\s*M\b', ty, re.I) or re.search(r'\b(\d{2})\s*M\b', ty, re.I)
             or re.search(r'\b(?:NB|NBG|CN|BN|C|ICN|CNG|NS|NC|ICNG|EBN)\s+(\d{1,2})(?:[,.](\d))?\b', ty)
             or re.search(r'\bLE\s+(\d{2})\b', ty) or re.search(r'Urbino\s+(\d{2})', ty)
             or re.search(r'Dekstra|Stratos|Midi|Sprinter|Master|Rosero|Neocity', ty, re.I))
    return v.get('len', '') if named else 'length not known'
def btype(v):
    t = v.get('full') or v.get('type') or '?'
    return 'type not known (the live map names none)' if t.strip() == '?' else t

def slot_clock(P, r):
    if 60 % P == 0: return ':%02d' % (r % 60)
    ts = sorted(t % 1440 for t in range(r, r + 1440, P))
    if P >= 240: return ' · '.join(hm(t) for t in ts)
    return ' · '.join(hm(t) for t in ts if 720 <= t < 1200) + ' …'

def through_legs(L, s):
    """indexes of legs marked "through" in lines.json: the real bus goes on as the next leg's line at the leg's end without a
    timetable there, so the card shows the two legs as one entry (owner, 6 Dec 2026, MHD Benešov 2 + 4: "Do not put Terminál
    if it is a through bus, only in the stop list mark which part is 2 and which is 4")"""
    sp = next((x for x in CF['lines'].get(L, {}).get('sim', []) if x.get('name') == s['name']), None)
    if not sp or len(sp['legs']) != len(s['legs']): return set()
    lg = s['legs']
    return {i for i, x in enumerate(sp['legs']) if x.get('through') and i + 1 < len(lg) and lg[i]['to'] == lg[i + 1]['fr']
            and not lg[i]['untimed'] and not lg[i + 1]['untimed']}

# Oblasti rendered with the 18 Dec 2026 fixes (south fixer). (1) Timing rows use the slot's own trip: the old pick took the day's
# first trip (every trip is 0 min off the slot mod 60 on an every-60 line), so a trip ending at the stop or an early trip timed the
# row; on the other oblasti it also changes Kladensko 365 / 619 / 625, Mělnicko 466, Mladoboleslavsko 315 / 718 / 736, Nymbursko
# 430 / 434 and Rakovnicko 404. (2) The stop list writes each timed stop at the shortest interval its slots repeat at, as the
# table does (332 Neveklov said "every 120, Offset 52, Also at 112" where the table says "every 60, Offset 52"), and an empty
# return's first stop is marked by the lines.json leg key `empty` (west's). Add an oblast here once its built cards have change lists for what moves.
FIX_18DEC = {'benesovsko', 'pribramsko', 'praha-zapad', 'berounsko', 'rakovnicko', 'kladensko', 'melnicko', 'mladoboleslavsko',
             'nymbursko', 'kolinsko', 'kutnohorsko', 'praha-vychod'}   # all oblasti since 18 Dec 2026 (owner session, change lists on the cards)
# Built cards kept on the old pick (fewest moves): 315 was built on 18 Dec from the old values; its Bakov / Mnichovo Hradiště rows are
# 87 / 98 min after Černý Most, real for the 13:40 and 14:40 trips (the new pick, 82 / 93 min, fits 15:40-17:40). Both are real minutes.
FIX_18DEC_KEEP = {('mladoboleslavsko', '315')}
def fix18(line): return OID in FIX_18DEC and (OID, str(line)) not in FIX_18DEC_KEEP
# stop 1 of a stop list says 'numbered X from here' when the round's last leg has another number (north review, 18 Dec 2026: 443, 599, 694,
# 737 + 412). Opt-in per oblast: on the other oblasti it would change their joint lines' cards (built ones included); add them with change lists.
NORTH_STOP1 = {'melnicko', 'mladoboleslavsko', 'nymbursko'}
# owner, 28 Dec 2026: where the number changes anywhere in the list, stop 1 always has its number too
STOP1_ALWAYS = {'melnicko', 'benesovsko', 'berounsko', 'kladensko', 'kolinsko', 'kutnohorsko', 'mladoboleslavsko', 'nymbursko', 'praha-vychod', 'praha-zapad', 'pribramsko', 'rakovnicko'}

def leg_rows(s, timed=(), stands=None, L_=None):
    stands = stands or {}
    def stand_of(stop, to):
        d = stands.get(stop) or {}
        return d.get(to) or d.get('*')
    snew = CF['lines'].get(L_, {}).get('stands_new', {})     # stands filled in since the last build: yellow (owner, 10 Dec 2026)
    def yel(stop, *to): return ' style="background:#ffd84d;color:#201b1c"' if any(t in snew.get(stop, []) for t in to) else ''
    P = s['every']; rows = []; thr = through_legs(L_, s)
    for i, g in enumerate(s['legs']):
        if i - 1 in thr: continue          # the second half of a through bus: shown in the row before
        h = s['legs'][i + 1] if i in thr else None
        end = h['to'] if h else g['to']
        stop = f"{E(g['fr'])} <span class=\"arr\">→ {E(end)}</span>"
        # which stand the line uses at a transfer stop (lines.json stands; owner, 3 Dec 2026: "mark each line which takes which
        # stand ... so I don't accidently put more than one line to one")
        if stands.get(end, {}).get('arrive'): stop += f'<br><small>{E(stands[end]["arrive"])}</small>'
        stc = (f'<td class="n"{yel(g["fr"], end, g["to"])}><b>{E(stand_of(g["fr"], end) or stand_of(g["fr"], g["to"]) or "")}</b></td>' if stands else '')
        if g['untimed']:
            lab_ = 'leaves on arrival; takes passengers at every stop' if leg_spec(L_, s, i).get('board') else 'empty return; leaves on arrival'
            rows.append(f'<tr><td>{stop}</td>{stc}<td class="n sv">0</td><td class="n">–</td><td>–</td><td class="fit">no timetable ({lab_}), {g["rt"]} min</td></tr>')
            continue
        sets = g['set']; P_ = P
        # written at the shortest interval the slots repeat at (3 Dec 2026, 370 / 340: every 120 at 19, 56, 79, 116 is every 60 at
        # 19, 56; the old rule folded only fully even sets)
        ss = {v % P for v in sets}
        for p in range(1, P):
            if P % p == 0 and len(ss) >= 2 and {(x + p) % P for x in ss} == ss:
                P_ = p; sets = sorted({v % p for v in sets}); break
        reals = [((v + 60 + (1 if LOOP else 0)) % P_) for v in sets]
        off = f'<span class="sv">{sets[0]}</span><small class="real">{slot_clock(P_, reals[0])}</small>'
        also = ' '.join(f'<span class="sv">{v}</span><small class="real">{slot_clock(P_, r)}</small>' for v, r in zip(sets[1:], reals[1:])) or '–'
        st = g['stat']; win = g['window']
        fit = f"{st['exact']} of {st['n']} real departures on the minute, {st['w3']} within 3 min; {g['rt']} min to {E(g['to'].split(', ')[-1])}"
        if h:   # a through bus: no departure time at the stop where it changes line number (owner, 6 Dec 2026, MHD Benešov 2 + 4)
            tot = (h['real'][0] - g['real'][0]) % P + h['rt']
            fit = (f"{st['exact']} of {st['n']} real departures on the minute, {st['w3']} within 3 min; {tot} min to {E(end.split(', ')[-1])}; "
                   f"through bus: {E(LAB(g['lines'][0]))} to {E(g['to'].split(', ')[-1])}, on as {E(LAB(h['lines'][0]))}")
        if g.get('knot'): fit += f"; timed at the terminal so the bus passes {E(g['knot']['stop'])} at {', '.join(slot_clock(P, r) for r in g['knot']['at'])} ({g['knot']['rt']} min on)"
        if g.get('joint'): fit += f"; set {g['joint']['moved']} min off its best fit ({slot_clock(P, g['joint']['fit'])}) so the buses turn in the shortest round"
        chk = f'<small>window slot without a real departure: {", ".join(hm(t) for t in win["empty"])}</small>' if win['empty'] else ''
        if P_ != P: fit += f"; written as every {P_}: its slots repeat every {P_} min within the every-{P} line"
        if leg_spec(L_, s, i).get('fit'): fit = E(leg_spec(L_, s, i)['fit']); chk = ''; win = dict(win, empty=[])
        rows.append(f'<tr{" class=chk" if win["empty"] else ""}><td>{stop}</td>{stc}<td class="n sv">{P_}</td><td class="n">{off}</td><td>{also}</td><td class="fit">{fit}{chk}</td></tr>')
        # a timing point on the way (lines.json timed_stops; owner, 3 Dec 2026, Ostředek: "have there scheduled stop"): the bus
        # leaves it at the real minute (a through stop keeps the real minute, no loop rule): slot + running time to it
        # in route order (owner, 3 Dec 2026: "Ostředek and Divišov in the wrong order for the back trip"), and each row's clock
        # times are those of the same buses as the terminal row (13:20 → 13:46 → 14:00), not a list of its own from 12:00
        lead = sorted({t % 1440 for r in g['real'] for t in range(r, r + 1440, P) if 720 <= t % 1440 < 1200})
        for k in sorted(g.get('knots', []), key=lambda k: k['rt']):
            if k['stop'] not in timed or k['stop'] in (g['fr'], g['to']): continue
            # timed from the trips the window slots stand for, each at its own minute at the stop (3 Dec 2026: a median
            # running time put 38 rows 1-3 min off and 113 rows on minutes no slot trip has); a stop no slot trip passes
            # at a repeating minute gets no row (a timing point there would hold the bus for a departure that does not exist)
            TI = {(x['lic'], x['sp']): x for x in T.get(L_, [])}
            if leg_spec(L_, s, i).get('only'):   # west fix 2: a joint leg (opt-in key `only`) runs other lines' trips: read them too
                TI = {(x['lic'], x['sp']): x for l_ in dict.fromkeys([L_] + list(g.get('lines') or [])) for x in T.get(l_, [])}
            offs = []
            for s_ in g['window']['slots']:
                cand_ = [x for x in g.get('trips', []) if min((x['d'] - s_) % P, (s_ - x['d']) % P) <= 3]
                if not cand_: continue
                if fix18(L_):
                    # the slot's own trip: nearest by the minute of the interval, then by the clock; a trip that ends at the stop does
                    # not leave it (18 Dec 2026: on every-60 lines every trip of the day is 0 min off the slot mod 60, so the day's
                    # first trip timed the row: 846's 5:17, which ends at Loket at :27, while the buses leave Loket at :32)
                    # 18 Dec 2026 (846 + 847): when the nearest trip ends at the stop (17:17 ends at Loket), the next nearest on the same slot
                    # that passes it times the row (13:17, 15:17)
                    # Where no trip of the slot passes the stop but the Simutrans leg goes on beyond it (354: the 354 trips end at Mochov and
                    # the bus leaves there as 662 to Kounice), the trip that ends there times the row, at its arrival, as before the fix.
                    srt = sorted(cand_, key=lambda x: (min((x['d'] - s_) % P, (s_ - x['d']) % P), abs(x['d'] - s_)))
                    got = None
                    for x_ in srt:
                        tt = TI.get((x_['lic'], x_['sp']))
                        if tt and k['stop'] in tt['stops'][:-1]: got = (x_, tt); break
                    if not got and k['stop'] != g['to']:
                        for x_ in srt:
                            tt = TI.get((x_['lic'], x_['sp']))
                            if tt and tt['stops'] and tt['stops'][-1] == k['stop']: got = (x_, tt); break
                    if got:
                        x_, tt = got; ts_ = tt['times'][tt['stops'].index(k['stop'])]; offs.append((ts_ - x_['d'], s_, ts_))
                    continue
                tt = TI.get((min(cand_, key=lambda x: min((x['d'] - s_) % P, (s_ - x['d']) % P))['lic'],
                             min(cand_, key=lambda x: min((x['d'] - s_) % P, (s_ - x['d']) % P))['sp']))
                x_ = min(cand_, key=lambda x: min((x['d'] - s_) % P, (s_ - x['d']) % P))
                if tt and k['stop'] in tt['stops']:
                    ts_ = tt['times'][tt['stops'].index(k['stop'])]; offs.append((ts_ - x_['d'], s_, ts_))
            if not offs or max(o_[0] for o_ in offs) - min(o_[0] for o_ in offs) > 3: continue
            rt_ = max({o_[0] for o_ in offs}, key=lambda v: sum(1 for o_ in offs if o_[0] == v))
            # how far the typed minute (slot + running time) is from each slot trip's real minute there
            k = dict(k, rt=rt_, dev=[max(min((o_[1] + rt_ - o_[2]) % P, (o_[2] - o_[1] - rt_) % P) for o_ in offs)])
            ks = sorted({(r + k['rt']) % P for r in g['real']})
            tp = P
            for p_ in range(1, P):
                if P % p_ == 0 and len(ks) >= 2 and {(x + p_) % P for x in ks} == set(ks): tp = p_; break
            kr = sorted({x % tp for x in ks}); kt = [(x - 60) % tp for x in kr]
            def kclock(r_):
                if 60 % tp == 0: return ':%02d' % (r_ % 60)
                # every 480: all three clock times, as the terminal row (one time of 12:00-20:00 read as 12:55 for a 20:55 passing)
                if tp >= 480 and fix18(L_): return slot_clock(tp, r_)
                ts = [(x + k['rt']) % 1440 for x in lead if (x + k['rt']) % tp == r_ % tp]
                return ' · '.join(hm(x) for x in ts) + (' …' if tp < 240 else '')
            koff = f'<span class="sv">{kt[0]}</span><small class="real">{kclock(kr[0])}</small>'
            kal = ' '.join(f'<span class="sv">{v}</span><small class="real">{kclock(r)}</small>' for v, r in zip(kt[1:], kr[1:])) or '–'
            dev = max(k.get('dev') or [0])
            _sl = stand_of(k['stop'], g['to'])
            rows.append(f'<tr><td>{E(k["stop"])} <span class="arr">→ {E(g["to"])}</span><br><small>timing point on the way, real minute</small></td>'
                        + (f'<td class="n"{yel(k["stop"], g["to"])}><b>{E(_sl or "")}</b></td>' if stands else '') + f'<td class="n sv">{tp}</td><td class="n">{koff}</td><td>{kal}</td><td class="fit">{k["rt"]} min after {E(g["fr"].split(", ")[-1])}; '
                        + (f'on the real minute' if dev == 0 else f'up to {dev} min off the real minute (as the slot at the terminal)') + '</td></tr>')
    return ''.join(rows)

def day_line(g):
    out = []; kn = g.get('knot')
    for t in sorted(g.get('trips', []), key=lambda t: t['d']):
        if not 300 <= t['d'] < 1380: continue
        lab = (f"[{kn['stop'].split(', ')[-1]} {hm(t['dk'])}]" if kn and t['fr0'] != g['fr'] else hm(t['d'])) + ('' if t['line'] == g['lines'][0] else f" ({LAB(t['line'])})")
        if t['dev'] == 0: out.append(f'<b>{lab}</b>')
        elif t['dev'] <= 3: out.append(f'{lab}<sup>±{t["dev"]}</sup>')
        else: out.append(f'<span class="warn">{lab}<sup>{t["dev"]}</sup></span>')
    return ' '.join(out)

def knot_text(g, P):
    """the time the modelled bus passes each core point. On a leg with no slot in the window, 05_schedule's model times are
    the slots' minutes of the cycle, not clock times, so its deviations are read mod the interval and the passing times
    are written as clock times of the day"""
    out = []
    for k in g.get('knots', []):
        if not k['model']: continue
        ds = [min(d % P, P - d % P) for d in k['dev'] if d is not None]
        ts = k['model'] if g['window']['slots'] else sorted({(t + n * P) % 1440 for t in k['model'] for n in range(1440 // P)})
        ts = [t for t in ts if 300 <= t % 1440 < 1380] or ts
        out.append(f"{E(k['stop'])} {', '.join(hm(t) for t in ts[:4])}" + (f" (real within {max(ds)} min)" if ds else ''))
    return '; '.join(out)

def vcell(v, kind):
    p = v.get('pak') or {}
    cls = {'seen': 'v seen', 'designed': 'v added', 'nn': 'v spare'}[kind]
    paks = (f'<span class="pak">{E(p.get("core", "?"))} · {E(LIVN.get(p.get("liv"), p.get("liv", "?")))}</span>' if p.get('ok') else
            f'<span class="pak subst">requested: {E(p.get("want") or p.get("core") or "?")}</span>')
    why = (f'<span class="addn" style="color:var(--ok)">seen on {E(v["seen"])}</span>' if kind == 'seen' else
           f'<span class="addn">{E(v.get("why", "").replace("kept from the published sheet: kept from the published sheet", "kept from the published sheet"))}</span>' if kind == 'designed' else
           f'<span class="addn">not needed here: seen on {E(v.get("seen", ""))}' + (f'; counted on {E(v["elsewhere"])}' if v.get('elsewhere') else '') + '</span>')
    return (f'<li class="{cls}"><span class="num veh" data-v="{E(v["num"])}"><b>{E(v["num"])}</b> · {E(opname(v))}{gar_html(v)}</span>'
            f'<span class="vt">{E(btype(v))}{"" if (v.get("type") or "?").strip() == "?" else " · " + E(blen(v))}</span>{paks}{why}</li>')

def game_block(L, sims):
    g = GM.get(L) or {}; rows = g.get('game', [])
    if not rows and LAB(L).startswith('MHD'):
        return f'<p class="lnote"><b>In the game:</b> a town line; the save export of {E(GAMEDAY)} holds only the lines named 100300–100999, so check it in the game.</p>'
    if not rows:
        return f'<p class="lnote"><b>In the game:</b> no line {E(LAB(L))} in the save (export of {E(GAMEDAY)}): a line to build.</p>'
    parts = []
    for r in rows:
        bits = [f"{r['convoys']} bus{'es' if r['convoys'] != 1 else ''}" if r['convoys'] else 'no buses', f"{r['stops']} stops"]
        if r['missing']: bits.append('missing ' + ', '.join(r['missing'][:12]) + (' …' if len(r['missing']) > 12 else ''))
        if r['extra']: bits.append('not served by the real line: ' + ', '.join(r['extra'][:8]) + (' …' if len(r['extra']) > 8 else ''))
        if not r['missing'] and not r['extra']: bits.append('stops match')
        if r['fixes']: bits.append(f"{len(r['fixes'])} halt name{'s' if len(r['fixes']) > 1 else ''} spelt differently")
        parts.append(f"<b>{E(r['name'])}</b>: " + '; '.join(E(b) for b in bits))
    extra = ''
    if len(sims) > len(rows): extra = f' The card has {len(sims)} Simutrans lines and the save {len(rows)}: the others are lines to build (or the owner may extend a game line).'
    return f'<p class="lnote"><b>In the game:</b> ' + ' · '.join(parts) + E(extra) + '</p>'

def sim_spec(L, s):
    return next((x for x in CF['lines'].get(L, {}).get('sim', []) if x.get('name') == s['name']), {})

def leg_spec(L, s, i):
    """the lines.json leg behind schedule leg i (18 Dec 2026: the opt-in keys board / empty / fit)"""
    lg = (next((x for x in CF['lines'].get(L, {}).get('sim', []) if x.get('name') == s['name']), {}) or {}).get('legs', [])
    return lg[i] if len(lg) == len(s['legs']) else {}

def route_map(m):
    """lines.json route_map: a line whose two directions take different roads (340 Roztoky; owner, 10 Dec 2026). The way out is
    red, the way back blue, a road this service does not use dashed grey."""
    Y = dict(upper=44, lower=126)
    def path(road, dy, col, rev):
        y = Y[road] + dy
        pts = [(10, 85 + dy), (125, 85 + dy), (150, y), (330, y), (352, 85 + dy), (430, 85 + dy)]
        if rev: pts = pts[::-1]
        ax, d = (236, -1) if rev else (244, 1)
        return (f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="2.5" stroke-linejoin="round"/>'
                f'<path d="M{ax + 7 * d} {y} l{-9 * d} -5 v10 z" fill="{col}"/>')
    o, b = m['out'], m['back']; out = ''
    for r in ('upper', 'lower'):
        if r not in (o, b): out += f'<polyline points="125,85 150,{Y[r]} 330,{Y[r]} 352,85" fill="none" stroke="var(--rule2)" stroke-width="2" stroke-dasharray="4 4"/>'
    out += path(o, -3, 'var(--accent)', False) + path(b, 3, 'var(--vp)', True)
    def tx(x, y, t, anchor='middle', col='var(--ink)', w=500): return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{col}" font-weight="{w}">{E(t)}</text>'
    for x in (10, 125, 352, 430): out += f'<circle cx="{x}" cy="85" r="5.5" fill="var(--surface)" stroke="var(--ink)" stroke-width="2"/>'
    out += tx(4, 71, m['start'], 'start', w=600) + tx(116, 106, m['split'], 'end', w=600) + tx(361, 71, m['join'], 'start', w=600) + tx(436, 106, m['end'], 'end', w=600)
    for i, t in enumerate(m['upper']): out += tx(240, 31 - 13 * (len(m['upper']) - 1 - i), t, col='var(--ink2)')
    for i, t in enumerate(m['lower']): out += tx(240, 147 + 13 * i, t, col='var(--ink2)')
    for r, y in (('upper', 65), ('lower', 115)):
        w = [x for x, on in (('out', o == r), ('back', b == r)) if on]
        if w: out += tx(240, y, f'{" and ".join(w)}, numbered {m[r + "_number"]}', col='var(--accent)' if w == ['out'] else 'var(--vp)' if w == ['back'] else 'var(--ink)', w=600)
    return (f'<svg viewBox="0 0 440 158" role="img" aria-label="Route map" style="display:block;width:100%;max-width:560px;margin:6px 0 4px;font:500 11.5px var(--font-body)">{out}</svg>')

def stop_list(L, s):
    """lines.json stop_list: the Simutrans line's whole round as one numbered list, the order the stops are typed in (owner, 10 Dec
    2026). A stop with a typed time is bold; a through bus's change of number is marked, with no time there."""
    thr = through_legs(L, s); li = []; P = s['every']
    multi = len({LAB(g['lines'][0]) for g in s['legs']}) > 1
    for i, g in enumerate(s['legs']):
        num = LAB(g['lines'][0]); prev = LAB(s['legs'][i - 1]['lines'][0])
        for j, z in enumerate(g['stops'][:-1]):
            if j: li.append(f'<li>{E(z)}</li>'); continue
            note = ''
            if i - 1 in thr: note = f'no time; numbered {num} from here'
            elif g['untimed']:
                sp_ = leg_spec(L, s, i)
                note = 'no time' + (f'; numbered {num} from here' if sp_.get('board') and num != prev or not i and multi and OID in STOP1_ALWAYS else '') + ('; everyone gets off' if sp_.get('empty') else '')
            else:
                P_, sets = P, g['set']
                if fix18(L):
                    ss = {v % P for v in sets}
                    for p_ in range(1, P):
                        if P % p_ == 0 and len(ss) >= 2 and {(x + p_) % P for x in ss} == ss: P_ = p_; sets = sorted({v % p_ for v in sets}); break
                note = f'every {P_}, Offset {sets[0]}' + (f', Also at {", ".join(str(v) for v in sets[1:])}' if len(sets) > 1 else '')
                if i: note += '; turns round' + (f', numbered {num} from here' if num != prev else '')
                elif num != prev and OID in NORTH_STOP1 or multi and OID in STOP1_ALWAYS: note += f'; numbered {num} from here'
            li.append(f'<li><b>{E(z)}</b> <small style="color:var(--ink2)">({E(note)})</small></li>' if i - 1 not in thr else f'<li>{E(z)} <small style="color:var(--ink2)">({E(note)})</small></li>')
    last = s['legs'][-1]['stops'][-1].split(', ')[-1]
    return (f'<p style="font-size:13px;margin-top:8px"><b>Stops to type, in order</b></p><ol style="margin:2px 0 4px;padding-left:28px;font-size:13px;columns:2 210px;column-gap:24px">{"".join(li)}</ol>'
            f'<p style="font-size:13px;color:var(--ink2)">Then {E(last)} again, stop 1.</p>')

checks = []
def card(L):
    x = S[L]; c = C[L]; ros = {r['name']: r for r in R['lines'].get(L, [])}
    need = sum(s['need'] for s in x['sim']); an = x['anchor']
    head = (f'<header><a class="badge" href="#l-{E(L)}">{E(LAB(L))}</a><div class="hd"><h3>{E(c["name"])}</h3>'
            f'<p>{E(", ".join(c.get("operators", [])))} · licence {", ".join(c["lics"])} · {c["trips"]} trips on the day, {c["first"]}–{c["last"]} · modelled at {hm(an["anchor"])}'
            + (f' (busiest {hm(an["busiest"][0])}–{hm(an["busiest"][1])})' if an.get('busiest') and an.get('moved') else '') + '</p></div>'
            f'<div class="cnt"><b>{need}</b><span>buses needed</span></div></header>')
    n = len(x['sim'])
    # a card whose trips are all typed on another card's Simutrans line (18 Dec 2026: 344, 379, 440, 866, 480, 692, 493, 538, 391) says so
    if n == 0: body = '<p class="lnote"><b>0 Simutrans lines:</b> its trips are typed on another card’s Simutrans line (the note says which).</p>'
    else: body = f'<p class="lnote"><b>{n} Simutrans line{"s" if n != 1 else ""}:</b> ' + '; '.join(f"{E(s['name'])} every {s['every']}, {s['need']} bus{'es' if s['need'] != 1 else ''}" for s in x['sim']) + '.</p>'
    if not c.get('why', '').startswith('district'): body += f'<p class="lnote"><b>Why on this sheet:</b> {E(c.get("why", ""))}.</p>'
    if x.get('note'): body += f'<p class="lnote">{E(x["note"])}</p>'
    if x.get('core'): body += f'<p class="lnote"><b>Core points:</b> {" · ".join(E(s) for s in x["core"])}</p>'
    body += game_block(L, x['sim'])
    for s in x['sim']:
        P = s['every']; r = ros.get(s['name'], {})
        body += (f'<div class="sched"><h4>Simutrans line {E(s["name"])} · every {P} min · {s["need"]} bus{"es" if s["need"] != 1 else ""}</h4>'
                 + (f'<p class="lnote">{E(s["why"])}</p>' if s.get('why') else '')
                 + (route_map(sim_spec(L, s)['route_map']) if sim_spec(L, s).get('route_map') else '')
                 + f'<div class="tw0"><table class="st2"><thead><tr><th>Entry</th>{'<th class="n">Stand</th>' if CF['lines'].get(L, {}).get('stands') else ''}<th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{leg_rows(s, CF['lines'].get(L, {}).get('timed_stops', ()), CF['lines'].get(L, {}).get('stands'), L)}</tbody></table></div>'
                 + (stop_list(L, s) if sim_spec(L, s).get('stop_list') else ''))
        dets = []; thr = through_legs(L, s)
        for i, g in enumerate(s['legs']):
            if g['untimed']: continue
            if leg_spec(L, s, i).get('fit'): pass
            elif g['window']['empty'] or any(t['dev'] > 3 and (g.get('win') or s['window'])[0] <= t['d'] < (g.get('win') or s['window'])[1] for t in g.get('trips', [])):  # west fix 2: a leg's own window
                checks.append((L, s['name'], g, s))
            if i - 1 in thr: continue
            kt = knot_text(g, P)
            if i in thr:   # a through bus: one stop list, each part marked with its line
                h = s['legs'][i + 1]; kh = knot_text(h, P)
                hs = h['stops'][1:] if h['stops'] and h['stops'][0] == g['stops'][-1] else h['stops']
                stops = (f'<b>{E(LAB(g["lines"][0]))}:</b> {" – ".join(E(z) for z in g["stops"])} · '
                         f'<b>{E(LAB(h["lines"][0]))}:</b> {" – ".join(E(z) for z in hs)}')
                dets.append(f'<p><b>{E(g["fr"].split(", ")[-1])} →</b> real departures, whole day (at the terminal; bold = on the minute, orange = off the pattern, min off in superscript): {day_line(g)}</p>'
                            + (f'<p class="win">Passes: {"; ".join(x for x in (kt, kh) if x)}</p>' if kt or kh else '') + f'<p class="win">Stops: {stops}</p>')
                continue
            dets.append(f'<p><b>{E(g["fr"].split(", ")[-1])} →</b> real departures, whole day (at the terminal; bold = on the minute, orange = off the pattern, min off in superscript'
                        + (f'; [brackets] = a trip that starts beyond the terminal, at its time at {E(g["knot"]["stop"])}' if g.get('knot') else '') + f'): {day_line(g) or E(leg_spec(L, s, i).get('fit', ''))}</p>'
                        + (f'<p class="win">Passes: {kt}</p>' if kt else '') + f'<p class="win">Stops: {" – ".join(E(z) for z in g["stops"])}</p>')
        # a through bus does not wait at the stop where it changes line number as at a terminal
        nowait = {f"{s['legs'][i + 1]['fr']} ({i + 2})" for i in thr} | {s['legs'][i + 1]['fr'] for i in thr if sum(g['fr'] == s['legs'][i + 1]['fr'] for g in s['legs']) == 1}
        waits = '; '.join(f"{E(k.split(', ')[-1] if isinstance(k, str) else k)} {', '.join(str(w) for w in v)} min" for k, v in s['waits'].items() if k not in nowait)
        body += f'<p class="need">Window {hm(s["window"][0])}–{hm(s["window"][1])}. Buses: {s["need"]}, following each bus round the slots with the real running times (waits at the terminals: {waits}).</p>'
        body += f'<details><summary>Whole day and stops</summary>{"".join(dets)}</details></div>'
        vs = ''.join(vcell(v, 'seen') for v in r.get('seen', [])) + ''.join(vcell(v, 'designed') for v in r.get('designed', []))
        short_ = s['need'] - len(r.get('seen', [])) - len(r.get('designed', []))
        if short_ > 0: SHORT.append(f"{L} {s['name']}: needs {s['need']}, has {s['need'] - short_}")
        if short_ > 0:   # a line new since the live-map days: no bus of its operator was free (3 Dec 2026, X399, 697)
            # a bus that did run it but is counted on another line: name it and its type (10 Dec 2026, 597 / 623 said "no bus ran")
            ran = [v for v in r.get('not_needed', []) if v.get('elsewhere')]
            more = f'{short_} more bus{"es" if short_ > 1 else ""}'
            if ran: vs += f'<li>{more} needed: {E(ran[0]["num"])} ran it, but is counted on {E(ran[0]["elsewhere"].split(" ", 1)[-1])}. Take another {E(btype(ran[0]))}.</li>'
            else: vs += f'<li>{more} needed: no {"other " if short_ < s["need"] else ""}bus has been seen on this line yet.</li>'
        body += f'<p class="brsub">Buses on {E(s["name"])}</p><ul class="vs">{vs or "<li>pending</li>"}</ul>'
        if r.get('not_needed'):
            body += f'<details class="nn"><summary>{len(r["not_needed"])} more seen, not needed on {E(s["name"])}</summary><ul class="vs">{"".join(vcell(v, "nn") for v in r["not_needed"])}</ul></details>'
    return f'<article class="card" id="l-{E(L)}">{head}{body}</article>'

SHORT = []   # Simutrans lines with fewer buses than they need: the build fails (owner, 18 Dec 2026, 594 + 595: "how could you even put a line without a bus on?")
mod = sorted(S, key=lkey)
other = CF['other_sheets']; comp = other.get('praha_bus', {}).get('lines', [])
unm = sorted((L for L in C if L not in S and L not in comp), key=lkey)
cards = ''.join(card(L) for L in mod)
nav = ''.join(f'<a class="badge sm" href="#l-{E(L)}">{E(LAB(L))}</a>' for L in mod)

comp_html = ''
if comp:
    comp_html = (f'<h2 id="prague">On the Prague bus sheet</h2><p class="sub">{E(other["praha_bus"]["why"])}. They are listed here and not repeated; '
                 f'their buses are counted there.</p>'
                 '<div class="types"><table class="tlist"><thead><tr><th>Line</th><th>Route</th><th>On the day</th></tr></thead><tbody>'
                 + ''.join(f'<tr><td><a class="badge sm" href="{E(other["praha_bus"]["url"])}">{E(LAB(L))}</a></td><td>{E(C[L]["name"])}</td><td>{C[L]["trips"]} trips</td></tr>' for L in sorted(comp, key=lkey))
                 + '</tbody></table></div>')
unm_html = ''
if unm:
    unm_html = ('<h2 id="unmodelled">Not modelled</h2><p class="sub">Lines with no Simutrans line, and why.</p>'
                '<div class="types"><table class="tlist"><thead><tr><th>Line</th><th>Route</th><th>On the day</th><th>Why</th></tr></thead><tbody>'
                + ''.join(f'<tr><td><span class="badge sm" style="background:var(--muted)">{E(LAB(L))}</span></td><td>{E(C[L]["name"])}</td><td>{C[L]["trips"]} trips{(", " + C[L]["first"] + "–" + C[L]["last"]) if C[L]["first"] else ""}</td><td>{E(CF["unmodelled"].get(L, ""))}</td></tr>' for L in unm)
                + '</tbody></table></div>')

def chk_badge(L):
    """an owner check names a line (badge linking to its card) or the whole sheet (plain label)"""
    k = (L.split() or [''])[0]
    return f'<a class="badge sm" href="#l-{E(k)}">{E(LAB(k))}</a>' if k in S else f'<span class="badge sm" style="background:var(--muted)">{E(L)}</span>'
chk_rows = ''.join(f'<tr class="chk"><td>{chk_badge(L)}</td><td colspan="2"><b>Chosen here, to confirm:</b> {E(t)}</td><td colspan="2"><b>Alternative:</b> {E(alt)}</td></tr>'
                   for L, t, alt in CF.get('owner_checks', []))
for L, name, g, s in checks:
    P = s['every']; W = s['window']
    W = g.get('win') or s['window']   # a leg's own window (west fix 2)
    off = [t for t in g['trips'] if t['dev'] > 3 and W[0] <= t['d'] < W[1]]
    chk_rows += (f'<tr><td><a class="badge sm" href="#l-{E(L)}">{E(LAB(L))}</a></td><td>{E(name)}</td><td>{E(g["fr"])} → {E(g["to"].split(", ")[-1])}</td>'
                 f'<td>every {P} at {", ".join(slot_clock(P, r) for r in g["real"])}</td><td>'
                 + '; '.join([f"slot {hm(t)} has no real departure" for t in g['window']['empty']] + [f"{hm(t['d'])} is {t['dev']} min off" for t in off]) + '</td></tr>')

# in the game: lines to build, game lines to fix
gl_rows = ''
for L in mod:
    g = GM.get(L, {}); rows = g.get('game', [])
    if not rows and LAB(L).startswith('MHD'): gl_rows += f'<tr><td><a class="badge sm" href="#l-{E(L)}">{E(LAB(L))}</a></td><td>not in the export (town line)</td><td>check it in the game</td></tr>'; continue
    if not rows and not S[L]['sim']: gl_rows += f'<tr><td><a class="badge sm" href="#l-{E(L)}">{E(LAB(L))}</a></td><td>none</td><td>nothing to build: its trips are on another card’s Simutrans line</td></tr>'; continue
    if not rows and CF['lines'].get(L, {}).get('game_none'): gl_rows += f'<tr><td><a class="badge sm" href="#l-{E(L)}">{E(LAB(L))}</a></td><td>none</td><td>{E(CF["lines"][L]["game_none"])}</td></tr>'; continue   # south3, 18 Dec 2026
    if not rows: gl_rows += f'<tr><td><a class="badge sm" href="#l-{E(L)}">{E(LAB(L))}</a></td><td>none</td><td>build {len(S[L]["sim"])} Simutrans line{"s" if len(S[L]["sim"]) > 1 else ""}</td></tr>'; continue
    gtodo = CF['lines'].get(L, {}).get('game_todo', {})
    for r in rows:
        todo = (['add buses'] if not r['convoys'] else []) + (['stops differ'] if r['missing'] or r['extra'] else []) + ['set the timetable']
        if not S[L]['sim']: todo = ['nothing to set for this card: its trips are typed on another card’s Simutrans line (the card says which)']
        if r['name'] in gtodo: todo = [gtodo[r['name']]]
        gl_rows += f'<tr><td><a class="badge sm" href="#l-{E(L)}">{E(LAB(L))}</a></td><td>{E(r["name"])} ({r["convoys"]} buses, {E(r["state"])})</td><td>{E(", ".join(todo))}</td></tr>'
    # a save line whose PID line has no card (Not modelled, or typed on this card's line): its row under this card (lines.json game_extra,
    # 18 Dec 2026: 100649 under 631, 100570 under 404), so every bus in the save has an instruction
    for gname, gtext in CF['lines'].get(L, {}).get('game_extra', {}).items():
        r = next((r for x in GM.values() for r in x.get('game', []) if r['name'] == gname), None)
        if r: gl_rows += f'<tr><td><a class="badge sm" href="#l-{E(L)}">{E(LAB(L))}</a></td><td>{E(r["name"])} ({r["convoys"]} buses, {E(r["state"])})</td><td>{E(gtext)}</td></tr>'

# operators, types, pak
units = []
for L, rs in R['lines'].items():
    for r in rs:
        # one block per operator and garage (22 Nov 2026: "do not say which Arriva City")
        for v in r['seen']: units.append(((opname(v), garage(v)[0]), L, r['name'], v, 'seen'))
        for v in r['designed']: units.append(((opname(v), garage(v)[0]), L, r['name'], v, 'designed'))
dep = collections.defaultdict(list)
for u in units: dep[u[0]].append(u)
dep_html = ''; depnav = []
for b in sorted(dep, key=lambda b: (-sum(len(dep[x]) for x in dep if x[0] == b[0]), b[0], -len(dep[b]), b[1])):
    k = re.sub(r'\W+', '', (b[0] + ' ' + b[1]).lower())
    lab = b[0] + (f' · {b[1]}' if b[1] else (' · garage not known' if any(x[0] == b[0] and x[1] for x in dep) else ''))
    sub = f'garage {b[1]}' if b[1] else ('operator; the register names no garage' if any(garage(u[3])[2] for u in dep[b]) else 'garage not in the register')
    depnav.append(f'<a href="#d-{k}" data-dep="{k}">{E(lab)} <b>{len(dep[b])}</b></a>')
    byt = collections.defaultdict(list)
    for u in dep[b]: byt[u[3].get('full') or u[3].get('type')].append(u)
    rows = ''.join(f'<div class="dl"><span class="dc">{len(us)}</span><span></span><div><p class="mixline">{E(ty)}</p><ul class="vs">'
                   + ''.join(f'<li class="v {"seen" if kd == "seen" else "added"}"><span class="num veh" data-v="{E(v["num"])}"><b>{E(v["num"])}</b> · line {E(nm_)}</span><span class="pak">{E((v.get("pak") or {}).get("core", "?"))}</span></li>'
                             for _, L, nm_, v, kd in sorted(us, key=lambda u: str(u[3]['num']))) + '</ul></div></div>'
                   for ty, us in sorted(byt.items(), key=lambda x: -len(x[1])))
    dep_html += f'<div class="depot" id="d-{k}" data-depot="{k}"><header><h3>{E(b[0])}<small>{E(sub)}</small></h3><b class="core">{len(dep[b])}</b></header>{rows}</div>'
pk = collections.Counter(); pinfo = {}
for _, L, nm_, v, kd in units:
    p = v.get('pak') or {}; kk = (v.get('full') or v.get('type'), v.get('paint', ''), p.get('obj') or p.get('want'))
    pk[kk] += 1; pinfo[kk] = p
pak_rows = ''.join(f'<tr><td>{E(t)}<br><span class="pak">{E(paint or "paint not in the register")}</span></td><td class="mono">{"" if pinfo[k]["ok"] else "requested: "}{E(o or "none")}</td><td>{E(LIVN.get(pinfo[k].get("liv", ""), pinfo[k].get("liv", "")))}</td><td class="n">{pinfo[k].get("length") or ""}</td><td class="n">{n}</td></tr>'
                   for k, n in sorted(pk.items(), key=lambda x: -x[1]) for t, paint, o in [k])

cov_html = (f'<h2 id="coverage">Coverage</h2><p class="sub">Stops served 13:00–19:00: {COV["served"]}. On this sheet\'s Simutrans lines {COV["here"]}, '
            f'on other sheets {len(COV["elsewhere"])}, not covered {len(COV["uncovered"])}.</p>')
if COV['uncovered']:
    cov_html += '<div class="types"><table class="tlist"><tbody>' + ''.join(f'<tr><td>{E(s)}</td><td>{", ".join(E(LAB(x)) for x in v["lines"])}</td><td>{E(v["why"])}</td></tr>' for s, v in COV['uncovered'].items()) + '</tbody></table></div>'

tot_need = sum(s['need'] for L in mod for s in S[L]['sim'])
tot_seen = sum(len(r['seen']) for L in mod for r in R['lines'].get(L, [])); tot_des = sum(len(r['designed']) for L in mod for r in R['lines'].get(L, []))
nsim = sum(len(S[L]['sim']) for L in mod)
style = open(os.path.join(HOME, 'scripts', 'style.html'), encoding='utf-8').read().replace('{{TITLE}}', E(CF['title']))
# Owner, 2 Dec 2026: the sheet says what to build, not how it was made. CF["notes"] keeps the design record; the page shows
# sheet_intro, sheet_good_to_know and sheet_options (kb/rules/sheet-wording.md).
intro = CF.get('sheet_intro') or ''
good_html = ''.join(f'<li>{E(x)}</li>' for x in CF.get('sheet_good_to_know') or [])
good_html = f'<ul class="sub" style="margin:6px 0 0;padding-left:20px">{good_html}</ul>' if good_html else ''
opt_html = ''.join(f'<li>{E(x)}</li>' for x in CF.get('sheet_options') or [])
opt_html = f'<p class="sub">Pooling you could choose (not applied):</p><ul class="sub" style="margin:0 0 10px;padding-left:20px">{opt_html}</ul>' if opt_html else ''
_nd = CF.get('network_day_label_en') or CF['vehicle_day_label_en']
# the in-game change list (kb/rules/in-game.md, owner 2 Dec 2026): built lines whose card changed, what to type; one entry
# id="chg-<card id>" per line, which the site opens for an amber line (lines.json ingame_changes)
_ig = CF.get('ingame_changes') or {}
chg_html = ''
# transfer stops and their stands (lines.json stations; owner, 3 Dec 2026: Ostředek and Divišov, náměstí for 406, counts from
# the village session): per stop, a row per direction with its stands and the lines on them
st_html = ''
# transfer stops (lines.json stations; owner, 3 Dec 2026: "I need STOP NAME - direction - stand and list of lines"): one table,
# a row per stand, grouped by stop and direction (each direction a row of stands, 1 = the stand a bus reaches last)
_trs = []
for st in CF.get('stations') or []:
    rows_ = [(d['direction'], s_['stand'] + (f"\n{s_['note']}" if s_.get('note') else ''), s_['lines']) for d in st['rows'] for s_ in d['stands']]
    if st.get('waiting_bays'): rows_.append(('waiting bays', str(st['waiting_bays']), st.get('waiting_note', [])))
    for i_, (dr, sd, ls) in enumerate(rows_):
        first_dir = i_ == 0 or rows_[i_ - 1][0] != dr
        ndir = sum(1 for r_ in rows_[i_:] if r_[0] == dr) if first_dir else 0
        # count only the run of this direction from here
        if first_dir:
            ndir = 0
            for r_ in rows_[i_:]:
                if r_[0] != dr: break
                ndir += 1
        _trs.append('<tr>' + (f'<td rowspan="{len(rows_)}"><b>{E(st["name"])}</b>' + (f'<br><small>{E(st["note"])}</small>' if st.get('note') else '') + '</td>' if i_ == 0 else '')
                    + (f'<td rowspan="{ndir}">{E(dr)}</td>' if first_dir else '')
                    + f'<td><b>{E(sd.split(chr(10))[0])}</b>' + (f'<br><small>{E(sd.split(chr(10))[1])}</small>' if chr(10) in sd else '') + f'</td><td>{"<br>".join(E(x) for x in ls)}</td></tr>')
if _trs:
    st_html = ('<p class="sub">The hubs: stops where buses meet on purpose (a bus waits there on the timetable for its connection). '
               'Every line of the connections there has a timed entry at its real minute, so the buses can meet in the game. A bay '
               'holds one bus: PID\'s stands keep their numbers, and a stand where buses stand at once is a row of bays (A1, A2 or 2a, '
               '2b; 1 is the bay reached last, for the bus that comes in first). Lines that never meet there share a bay. Each card '
               'gives its bay in the Stand column.' + (' A yellow stand was filled in or corrected on 10 December.' if any(x_.get('stands_new') for x_ in CF['lines'].values()) else '') + '</p>'
               '<div class="types"><table class="tlist"><thead><tr><th>Stop</th><th>Direction</th><th>Stand</th><th>Lines</th></tr></thead><tbody>'
               + ''.join(_trs) + '</tbody></table></div>')
if st_html: st_html = '<h2 id="stations">Transfer stops</h2>' + st_html
if _ig.get('items'):
    chg_html = (f'<h2 id="changes">{E(_ig.get("title", "In the game: changes"))}</h2>'
                + (f'<p class="sub">{E(_ig["lede"])}</p>' if _ig.get('lede') else '')
                + '<ul class="sub" style="padding-left:20px">' + ''.join(
                    f'<li id="chg-l-{E(x["card"])}"><a href="#l-{E(x["card"])}"><b>{E(x.get("label", x["card"]))}</b></a><ul>'
                    + ''.join(f'<li>{E(y)}</li>' for y in x['lines']) + '</ul></li>' for x in _ig['items']) + '</ul>')
_days = (f'Timetable and buses of {_nd}.' if _nd == CF['vehicle_day_label_en'] else f'Timetable of {_nd}; buses as seen on {CF["vehicle_day_label_en"]}.')
page = f'''{style}
<header class="top">
  <div style="flex:1;min-width:min(100%,420px)">
    <p class="eyebrow">PID regional buses · {E(CF["oblast_name"])} (okres {E(CF["okres"])}) · {E(_nd)}</p>
    <h1>{E(CF["title"])}</h1>
    <p class="lede">PID buses of okres {E(CF["okres"])}. {E(intro)} {E(_days)}</p>
  </div>
  <div class="stats">
    <div class="stat"><b>{tot_need}</b><span>buses needed</span></div>
    <div class="stat"><b>{tot_seen}</b><span>seen on the live map</span></div>
    <div class="stat"><b>{tot_des}</b><span>designed</span></div>
    <div class="stat"><b>{len(mod)}</b><span>lines modelled</span></div>
    <div class="stat"><b>{nsim}</b><span>Simutrans lines</span></div>
  </div>
</header>
<div class="controls">
  <nav class="nav lines" aria-label="Lines"><span class="lab">Lines</span>{nav}</nav>
  <nav class="nav dnav" aria-label="Sections">{'<a href="#changes">Changes in the game</a>' if chg_html else ''}{'<a href="#stations">Transfer stops</a>' if st_html else ''}<a href="#checks">To check</a><a href="#game">In the game</a>{'<a href="#prague">On the Prague sheet</a>' if comp else ''}{'<a href="#unmodelled">Not modelled</a>' if unm else ''}<a href="#coverage">Coverage</a><span class="lab">Operators</span>{"".join(depnav)}<a href="#pak">Pak128 objects</a></nav>
  <input type="search" id="q" placeholder="Find vehicle, e.g. 9513" aria-label="Find vehicle number"><span id="hits" aria-live="polite"></span>
</div>

{chg_html}
{st_html}
<h2>How to read the line cards</h2>
<p class="sub"><b>Typing the values.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at (at most 7). Offsets count from 01:00 and every terminal is a loop, so each value is the real departure − 61 (mod the interval); the real minute is under each value. Every 0: no timetable, the bus leaves on arrival. Where the timetable turns a bus in 0 minutes, the row keeps the real minute and the entry's automatic Leave up to lets it go.</p>
<p class="sub"><b>Reading a card.</b> Each destination or shift variant is its own Simutrans line; shift lines repeat every 480. Orange: a trip more than 3 min off the pattern. Buses swap lines in reality, so the totals here are higher than the operators run. The game block compares the line with the save of {E(GAMEDAY)}.</p>
{good_html}

<h2 id="checks">To check</h2>
<p class="sub">Choices you may want to flip, with the alternative; then rows whose pattern misses a real departure by more than 3 min.</p>
{opt_html}
<div class="types"><table class="tlist"><thead><tr><th>Line</th><th>Simutrans line</th><th>Entry</th><th>Pattern</th><th>In the window</th></tr></thead><tbody>{chk_rows}</tbody></table></div>

<h2 id="lines">Lines</h2>
<div class="grid">{cards}</div>

<h2 id="game">In the game</h2>
<p class="sub">What the save of {E(GAMEDAY)} needs: lines to build, and game lines whose stops, buses or timetable differ.</p>
<div class="types"><table class="tlist"><thead><tr><th>Line</th><th>Game line</th><th>To do</th></tr></thead><tbody>{gl_rows}</tbody></table></div>

{comp_html}
{unm_html}
{cov_html}

<h2 id="depots">Operators</h2>
<p class="sub">Buses by operator, garage and type.</p>
<div class="depots">{dep_html}</div>

<h2 id="pak">Pak128 objects</h2>
<p class="sub">The pak128 object for each bus type; "requested" means the object isn't built yet.</p>
<div class="types"><table><thead><tr><th>Real type and paint</th><th>Pak128 object</th><th>Livery</th><th class="n">Length</th><th class="n">Buses</th></tr></thead><tbody>{pak_rows}</tbody></table></div>


<script>
(function(){{
  var c=document.querySelector('.controls'); function h(){{document.documentElement.style.setProperty('--stick',(c.offsetHeight+8)+'px')}} h(); addEventListener('resize',h);
  const q=document.getElementById('q'), hits=document.getElementById('hits');
  const all=[...document.querySelectorAll('.veh[data-v]')];
  q.addEventListener('input',()=>{{
    const s=q.value.trim(); let first=null, n=0;
    for(const el of all){{
      const on = s.length>=2 && el.dataset.v.split('+').some(c=>c.toLowerCase().startsWith(s.toLowerCase()));
      el.classList.toggle('hit',on);
      if(on){{ n++; const hid=el.closest('details:not([open])'); if(!first || (first.closest('details:not([open])') && !hid)) first=el; }}
    }}
    hits.textContent = s.length>=2 ? (n? n+' found':'not found') : '';
    if(first){{ const d=first.closest('details'); if(d) d.open=true; first.scrollIntoView({{block:'center'}}); }}
  }});
  [].forEach.call(c.querySelectorAll('a[data-dep]'),function(a){{
    a.addEventListener('click',function(e){{
      var t=document.querySelector('[data-depot="'+a.getAttribute('data-dep')+'"]');
      if(t){{ e.preventDefault(); t.scrollIntoView({{block:'start'}}); }}
    }});
  }});
}})();
</script>
'''
out = os.path.join(PROJECT, CF['output_html'])
open(out, 'w', encoding='utf-8').write(page)
if UNNAMED: print('WARNING garage codes on the page without a full name (add them to praha-bus assets/bus_types.json):', dict(UNNAMED))
print('wrote', out, len(page), 'bytes;', tot_need, 'buses,', tot_seen, 'seen,', tot_des, 'designed;', len(checks), 'rows to check')
if SHORT:   # a line with no bus cannot run in the game: regroup the trips the way the real buses run them, or give it a designed bus
    sys.exit(f'FAIL {OID}: Simutrans lines short of buses: ' + '; '.join(SHORT))
