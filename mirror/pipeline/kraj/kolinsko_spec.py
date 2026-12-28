"""sheets/<id>.json for the three PID okres pages that move word for word (17 Dec 2026): python3 kraj/kolinsko_spec.py kolinsko|kutnohorsko|praha-vychod

The pattern is the Benešovsko pilot (sheets/benesovsko.json): the PID regional cards of the okres sheet as they are (same text, same
hash, so the same built mark), the town lines in their own group, the Trains PID cards that data/kraje.json gives the sheet, and the okres
sheet's own sections. Added here: the Trains PID change list cut to this page's trains, the Trains PID "not modelled" items about them,
and for Kutnohorsko the new S27 card (kraj/kutnohorsko_rail.py -> data/kutnohorsko_rail.json).
Cards and their order: repo data/kraje.json. Nothing is typed or chosen here; every value on the page is the source card's."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build as b

sid = sys.argv[1]
K = json.load(open(os.path.join(b.REPO, 'data', 'kraje.json'), encoding='utf-8'))
me = next(s for k in K['kraje'] for s in k['sheets'] if s['id'] == sid)
SRC = {'kolinsko': 'pid-kolinsko', 'kutnohorsko': 'pid-kutnohorsko', 'praha-vychod': 'pid-praha-vychod'}[sid]
TOWN = {'kolinsko': ('l-2350', 'Kolín town buses'), 'kutnohorsko': (None, None), 'praha-vychod': ('l-2890', 'Říčany town buses')}[sid]
OKRES = {'kolinsko': 'Kolín', 'kutnohorsko': 'Kutná Hora', 'praha-vychod': 'Praha-východ'}[sid]

cards = me['cards']
assert all(c[0] in (SRC, 'trains-pid') for c in cards), 'a card from another sheet'
src = b.src(SRC)
assert set(src.lines) == {c[1] for c in cards if c[0] == SRC}, 'not every card of the okres sheet is on the page'
town = [c for c in cards if c[0] == SRC and TOWN[0] and c[1].startswith(TOWN[0])]
bus = [c for c in cards if c[0] == SRC and c not in town]
rail = [list(c) for c in cards if c[0] == 'trains-pid']

# ---------------------------------------------------------------- trains: the Trains PID items about this page's trains, verbatim
tp = b.src('trains-pid')
def nm_items(part, starts):
    li = re.findall(r'<li>([\s\S]*?)</li>', tp.h2(f'notmodelled-{part}'))
    out = []
    for st in starts:
        x = [i for i in li if b.text_of(i).startswith(st)]
        assert len(x) == 1, (part, st, len(x)); out.append(x[0])
    return out
NM = {
    'kolinsko': nm_items(1, ['S2 at other minutes']) + nm_items(2, ['S1 to and from Kolín', 'S1 at other minutes', 'R41 and R42 outside', 'Engineering works'])
                + nm_items(7, ['012:', '014:']),
    'kutnohorsko': nm_items(2, ['R41 and R42 outside']) + nm_items(6, ['S20 and S20 Čáslav']) + nm_items(7, ['235 město:', '235:']),
    'praha-vychod': nm_items(2, ['S61 :22 / :52']) + nm_items(4, ['S43 and S23 outside']),
}[sid]
RAIL_SUB = {
    'kolinsko': 'R41 Kutná Hora, S20 and S20 Čáslav also serve Kolín; they are on <a href="/sheet/kutnohorsko" target="_top">Kutnohorsko</a>. '
                '010 (Kolín – Česká Třebová) is on <a href="/sheet/pardubicko" target="_top">Pardubicko</a>, S12 (Poříčany) on <a href="/sheet/nymbursko" target="_top">Nymbursko</a>; '
                'R9 (Kolín) is on <a href="/sheet/havlickobrodsko" target="_top">Havlíčkobrodsko</a>.',
    'kutnohorsko': '014 (Kolín – Uhlířské Janovice / Ledečko) is on <a href="/sheet/kolinsko" target="_top">Kolínsko</a>; 212 (Čerčany – Zruč nad Sázavou) is on <a href="/sheet/benesovsko" target="_top">Benešovsko</a>. '
                   'R9 (Kutná Hora, Čáslav) and 212 Zruč nad Sázavou – Havlíčkův Brod are on <a href="/sheet/havlickobrodsko" target="_top">Havlíčkobrodsko</a>.',
    'praha-vychod': 'S1 and S1 Poříčany (Úvaly) and S2 Kolín (Zeleneč, Čelákovice) are on <a href="/sheet/kolinsko" target="_top">Kolínsko</a>; S9 Milovice (Čelákovice, Zeleneč, Říčany, Strančice) and S9 Strančice (Říčany, Strančice) are on <a href="/sheet/benesovsko" target="_top">Benešovsko</a>; S2 Nymburk (Zeleneč, Čelákovice) is on <a href="/sheet/nymbursko" target="_top">Nymbursko</a>; '
                    'S3 and S43 are on <a href="/sheet/melnicko" target="_top">Mělnicko</a> (the S43 item under Trains not modelled is about S23 here).',
}[sid]
if sid == 'kutnohorsko':
    rail.append(['@kutnohorsko_rail', 's27', {'lead': 'Not in the game yet. Your line Os236 [S27] has no stops, and no line of your save calls beyond Čáslav, so the save '
                 'does not show whether the track Čáslav – Třemošnice and its stations are there: check them (Vrdy-Koudelov, Skovice, Žleby, Žleby zastávka, Ronov nad Doubravou, '
                 'Ronov nad Doubravou zastávka, Žlebské Chvalovice, Závratec, Třemošnice), build what is missing, then type the entries into Os236 [S27]. '
                 'The stations from Ronov nad Doubravou to Třemošnice are in okres Chrudim.'}])
    R = json.load(open(os.path.join(HERE, 'data', 'kutnohorsko_rail.json'), encoding='utf-8')); NM = NM + [R['not_modelled_html'].removeprefix('<li>').removesuffix('</li>')]

# a real line split over two pages says so on its own card (16 Dec 2026): the card is drawn here with a lead line and read by build.py
# from data/<id>_t-<card>.html; its typed values and data-hash stay the source card's (check.py checks it as a train card)
LEAD = {
    'kolinsko': {'r41': 'The other R41 line, R41 Kutná Hora (Praha hl. n. :28), is on <a href="/sheet/kutnohorsko" target="_top">Kutnohorsko</a>.',
                 's2k': 'The other S2 line, S2 Nymburk, is on Nymbursko.'},
    'kutnohorsko': {'r41k': 'The other R41 line, R41 Kolín (Praha hl. n. :55), is on <a href="/sheet/kolinsko" target="_top">Kolínsko</a>.'},
    'praha-vychod': {},
}[sid]
for c in rail:
    if c[0] == 'trains-pid' and c[1] in LEAD:
        cid = c[1]; data = f'data-src="trains-pid#{b.E(cid)}" data-hash="{b.E(tp.lines[cid]["hash"])}"'
        f = os.path.join('data', f'{sid}_t-{cid}.html')
        open(os.path.join(HERE, f), 'w', encoding='utf-8').write(b.rail_card('trains-pid', cid, data, lead=LEAD[cid]))
        c[2:] = [{'file': f}]

# ---------------------------------------------------------------- what the page adds about the plan's lines
PLAN = {
    'kolinsko': ['<b>031 Velký Osek – Kolín</b> (licence 230031), to check: the replacement bus for the S2 trains between Kolín and Velký Osek. '
                 'PID ended those works on 11 Dec 2026, and PID\'s timetable for Tuesday 15 Dec 2026 runs S2 through to Kolín with no replacement bus, so it is not modelled. '
                 'The national bus timetable lists it as a replacement line every day from 13 Dec 2026 to 11 Dec 2027 (56 trips on Tuesday 15 Dec): '
                 'before typing S2 Kolín and R42, check on pid.cz and in the ČD notices whether the works go on; if they do, both change between Kolín and Velký Osek.'],
    'kutnohorsko': ['<b>710 Chrudim – Heřmanův Městec – Čáslav</b>: build it from the <a href="/sheet/chrudimsko" target="_top">Chrudimsko</a> page; its buses are counted there, not here.'],
    'praha-vychod': [],
}[sid]

# ---------------------------------------------------------------- buses that run on as another line (bus-sheets.md "Through vehicles are modelled, always").
# Evidence: kraj/data/<id>_through.json (kolinsko_through.py: PID timetable of Tue 15 Dec 2026, block_id; PID live poll of Tue 15 Dec 2026).
# The page states what the buses do and which page types what. The joint Simutrans lines themselves are designed in the PID sheets' lines.json
# (18 Dec 2026: 354 + 662 Kounice, 821 + 772, 662 + 822 Klášterní Skalice, 379 + 666, 740 + 781, 783 + Žehušice); the items say where. Switching turns that save
# no bus are typed apart and named (18 Dec 2026, evening: 679 → 675 at Kolín, 303 ⇄ 344 at Černý Most, 335 → 444 at Kamenice, 687 ⇄ 773 at Uhlířské Janovice).
# 18 Dec 2026 (east, PID-planned run-ons): every pair in PID's own vehicle blocks of 15 Dec has its own item with its verdict (one Simutrans line,
# and where; or why it stays apart): 824 + 821 Vavřinec, 490 + 489, 494 + 685, 582 + 489, 670 + 669 Mečeříž, 669 + 670 Kostelní Hlavno,
# 741 + 740 Bratčice, 743 + 746, 776 + 778 and 795 + 776 (Benešovsko) are new lines.
def link(i, n): return f'<a href="/sheet/{i}" target="_top">{n}</a>'
PV, KO, KH = link('praha-vychod', 'Praha-východ'), link('kolinsko', 'Kolínsko'), link('kutnohorsko', 'Kutnohorsko')
PAGE = {'kolinsko': KO, 'kutnohorsko': KH, 'praha-vychod': PV, 'nymbursko': link('nymbursko', 'Nymbursko'), 'praha-zapad': link('praha-zapad', 'Praha-západ'),
        'benesovsko': link('benesovsko', 'Benešovsko'), 'praha-bus': link('praha-buses', 'Praha buses'), 'melnicko': link('melnicko', 'Mělnicko')}
TH = json.load(open(os.path.join(HERE, 'data', f'{sid}_through.json'), encoding='utf-8'))['pairs']
STOP = {'Kolín,nádraží': 'Kolín, nádraží', 'Kostelec n.Č.l.,nám.': 'Kostelec nad Černými lesy, náměstí', 'Uhlířské Janovice,nám.': 'Uhlířské Janovice, náměstí',
        'Říčany,Masarykovo nám.': 'Říčany, Masarykovo náměstí', 'Ždánice,u Jánů': 'Ždánice, u Jánů', 'Háje': 'Praha, Háje', 'Třebonín,rozc.Chedrbí': 'Třebonín, rozcestí Chedrbí',
        'Čáslav,aut.st.': 'Čáslav, autobusové stanoviště', 'Čáslav,žel.st.': 'Čáslav, železniční stanice', 'Zruč n.Sáz.,Sázavan': 'Zruč nad Sázavou, Sázavan',
        'Kutná Hora,aut.st.': 'Kutná Hora, autobusové stanoviště', 'Černý Most': 'Praha, Černý Most', 'Kamenice,kult.dům': 'Kamenice, kulturní dům',
        'Nádraží Klánovice': 'Praha, Nádraží Klánovice', 'Letňany': 'Praha, Letňany', 'Opatov': 'Praha, Opatov', 'Kobylisy': 'Praha, Kobylisy', 'Sulice,Želivec': 'Sulice, Želivec',
        'Brandýs n.L.-St.Bol.,aut.st.': 'Brandýs nad Labem, autobusové stanoviště', 'Brandýs n.L.-St.Bol.,nádr.': 'Brandýs nad Labem, nádraží',
        'Strančice,žel.st.': 'Strančice, železniční stanice', 'Ždánice,u Jánů': 'Ždánice, u Jánů', 'Bratčice': 'Bratčice', 'Kluky': 'Kluky', 'Kostelní Hlavno,u kostela': 'Kostelní Hlavno, u kostela', 'Budějovická': 'Praha, Budějovická',
        'Mělník,aut.nádr.': 'Mělník, autobusové nádraží', 'Kostelec n.L.,nám.': 'Kostelec nad Labem, náměstí', 'Ondřejov,náměstí': 'Ondřejov, náměstí'}
def stop(s): return ' → '.join(STOP.get(x, x.replace(',', ', ')) for x in s.split(' → '))   # two stops within 800 m: "A → B"
def ev(p):                         # the timetable's blocks and the poll together, one event per (arrival, departure)
    u = {(e['arr'], e['dep']): e for e in p['block'] + p['poll']}
    return [u[k] for k in sorted(u, key=lambda k: k[1].zfill(5))]
def times(p): return ', '.join(e['arr'] if e['arr'] == e['dep'] else f"{e['arr']} → {e['dep']}" for e in ev(p))
def busl(ps): return ', '.join(sorted({str(e['bus']) for p in ps for e in p['poll']}, key=int))
def nm(line, on=None):            # a line with its page, when that is not this page
    on = on or []
    return line if not on or sid in on else f'{line} ({PAGE.get(on[0], on[0])})'
def pr0(a, b): return next((p for p in TH if p['a'] == a and p['b'] == b), None)
# pairs where the bus stands 31-60 min between the two lines (kolinsko_through.py `long`): named when seen twice or more (east review, 18 Dec 2026)
TL = json.load(open(os.path.join(HERE, 'data', f'{sid}_through.json'), encoding='utf-8')).get('long', [])
def prl(a, b): return next((p for p in TL if p['a'] == a and p['b'] == b), None)
def pa(a, b, st=None):              # one pair at one stop over both wait bands (0-30 and 31-60 min) as one event list (east review, 18 Dec 2026:
    ps = [p for p in TH + TL if p['a'] == a and p['b'] == b]          # a return after a longer stand is still a return)
    if not ps: return None
    st = st or ps[0]['stop']; ps = [p for p in ps if p['stop'] == st]
    return dict(a=a, b=b, stop=st, a_on=ps[0]['a_on'], b_on=ps[0]['b_on'], block=[e for p in ps for e in p['block']], poll=[e for p in ps for e in p['poll']])
pr = pa
def wr2(*ps):                       # the waits of pairs' events, "8–12 min" or "46 min"
    m = lambda x: int(x.split(':')[0]) * 60 + int(x.split(':')[1])
    w = sorted({m(e['dep']) - m(e['arr']) for p in ps if p for e in ev(p)})
    return f'{w[0]} min' if w[0] == w[-1] else f'{w[0]}–{w[-1]} min'
wr = wr2
USED_L = set()
def use_l(*ab):
    for a, b in ab:
        if prl(a, b): USED_L.add((a, b))
def n(p): return len(ev(p))
USED = set()
def use(*ab):
    for a, b in ab:
        if pr(a, b): USED.add((a, b))
def group(lines, where_):         # a pool of several lines: every pair among them at each stop (both wait bands), with counts
    short = {(p['a'], p['b'], p['stop']) for p in TH}
    ps = [pa(a, b, st) for a, b, st in sorted({(p['a'], p['b'], p['stop']) for p in TH + TL if p['a'] in lines and p['b'] in lines})]
    ps = sorted([q for q in ps if (q['a'], q['b'], q['stop']) in short or n(q) >= 2], key=lambda p: (-n(p), p['a'], p['b']))
    for p in ps: USED.add((p['a'], p['b'])); USED_L.add((p['a'], p['b']))
    cnt = lambda k: {1: 'once', 2: 'twice'}.get(k, f'{k} times')
    return '; '.join(f"{p['a']} → {p['b']}{'' if p['stop'] == where_ else ' at ' + stop(p['stop'])} {times(p)}" for p in ps), busl(ps)

H354 = lambda other: (f'<b>354 ({PV}) and the 662 Kounice round ({KO})</b> at Mochov, 0 min, every round: 354 from Černý Most goes on to Kounice at {times(pr("354", "662"))}, '
                      f'and comes back into 354 at {times(pr("662", "354"))}. On 15 Dec: 1688 (course 354/11), 1684 (354/12), 8066 (354/14), 8043 (354/15), 1680 and 8040. '
                      f'One Simutrans line: 354 on card 354 ({PV}), every 60, Mochov :27 out and :31 back: out 13:27–16:27 on the minute (12:42 and 18:57 are 354\'s own '
                      f'off-pattern trips from Černý Most, 17:33 is 6 min late); back only 15:31 and 16:31 on the minute, the other rounds leave Kounice at no repeating minute.')
H821 = (f'<b>821 ({KO}) and 772 ({KH})</b> at Horní Kruty, 0–5 min: every afternoon trip of 772 is an 821 bus. In 14:21 (from Ždánice, u Jánů 14:00, where the bus comes in as 824 '
        'from Kolín 13:02) and 16:21 (from Kolín 15:02), on as 772 to Vavřinec; back from Vavřinec 15:21 and 17:21, on as 821 at 15:39 to Kolín (16:58) and 17:39 → 17:44 to Kouřim. '
        f'On 15 Dec: 1610 (course 702/73) and 1611 (702/70), the same rounds on 2 and 3 Nov. Two Simutrans lines every 480 on card 821 ({KO}), one per bus, every trip on its '
        'real minute: 824 + 821 Vavřinec (Kolín 13:02 as 824 by Dolní Chvatliny to Ždánice, 824 → 821 at Ždánice, u Jánů 14:00, 821 → 772 at 14:21, back 15:21, 772 → 821 at 15:39 to Kolín) '
        'and 821 Vavřinec (Kolín 15:02, on as 772 at 16:21, back 17:21, on as 821 at 17:44 to Kouřim).')
H765 = lambda: (f'<b>765 ({PV}) → 435 ({KO})</b> at Říčany, Masarykovo náměstí, {times(pr("765", "435"))} (PID\'s vehicle block; 8666 on 15 Dec, 8653 on 2 Nov): '
                 'a 435 bus that came in at 16:54 runs the 765 short Modletice 17:47 → Říčany in its wait and leaves as 435 at 18:06. Typed apart: the 18:06 is the :03 slot '
                 'of 435 every 60 (3 min late, from Masarykovo náměstí), so a joint line would run that trip twice; the short runs over 765\'s own stops and is listed on card 765.')
H379 = lambda: (f'<b>379 and 666</b> at Brandýs nad Labem, autobusové stanoviště, {wr2(pr("379", "666"), pr("666", "379"))}: 379 → 666 {times(pr("379", "666"))}; 666 → 379 {times(pr("666", "379"))}. '
        'On 15 Dec: 1249 (course 379/12), 8120 (321/61), 1240 (379/14), 1247 (379/11). In the drafts for 4 Jan 379 arrives :16 and 666 leaves :17 (14:17–19:17); 666 arrives :06 and '
        f'379 leaves :07 (15:07–19:07). One Simutrans line: 379 + 666 on card 666. Also 367 → 666 {times(pr("367", "666"))} ({busl([pr("367", "666")])}), back 666 → 367 {times(pr("666", "367"))}, '
        'on 15 Dec only: in the drafts 367 no longer reaches the bus station.')
def CASLAV():
    ps = [pa(a, b_, st) for a, b_, st in sorted({(p['a'], p['b'], p['stop']) for p in TH + TL if p['stop'].startswith('Čáslav') and (p['a'], p['b']) != ('749', '780')})]
    for p in ps: USED.add((p['a'], p['b'])); USED_L.add((p['a'], p['b']))
    return ('<b>Čáslav, autobusové stanoviště and železniční stanice</b>: one pool of ARRIVA buses that change between the Čáslav lines (402, 710, 740, 741, 742, 743, 746, 749, '
            '780, 781, 783), mostly after 30–60 min at the bus station and at no repeating minute. On 15 Dec: '
            + '; '.join(f"{p['a']} → {p['b']} at {stop(p['stop'])} {times(p)} ({busl([p])})" for p in ps) + '. Typed apart, except the items above.')
THROUGH, NOTES = [], {}
if sid in ('kolinsko', 'praha-vychod'): use(('354', '662'), ('662', '354')); THROUGH.append(H354(None))
if sid in ('kolinsko', 'kutnohorsko'): use(('821', '772'), ('772', '821'), ('824', '821')); THROUGH.append(H821)
if sid == 'kolinsko':
    use(('662', '822'), ('679', '675'), ('675', '679')); use_l(('822', '662'))
    THROUGH += ['<b>662 and 822 Klášterní Skalice</b> at Kouřim: the 662 buses stand an hour at Kouřim, and two of them run the Klášterní Skalice round in it. On 15 Dec 8591 came in '
                'at 15:14, ran Kouřim 15:24 → Klášterní Skalice → Kouřim 15:34 and left as 662 at 16:14; 8584 came in at 17:14, ran the 17:24 round (back 17:34) and left at 18:14 (2 Nov: 8587 and 8591, '
                'the same rounds). One Simutrans line: 662 Klášterní Skalice (card 662).',
                f'<b>675 and 679 ({PAGE["nymbursko"]})</b> at Kolín, nádraží, both ways, {wr2(pr("679", "675"), pr("675", "679"))}: 679 → 675 {times(pr("679", "675"))}; 675 → 679 {times(pr("675", "679"))}. '
                'On 15 Dec: 8620 and 8622 (OAD Kolín, courses 702/31 and 702/34) and 1648 (ČSAD POLKOST, course 702/55 on both lines). The 679 buses run every even-hour Cerhenice trip of 675, '
                f'everyone getting off at Kolín. One line would need 2 buses, as many as apart, so they are typed apart: 679 on card 679 ({PAGE["nymbursko"]}), '
                'the Cerhenice trips as line 675 Cerhenice on card 675; the changes and the two 675 → 679 returns are named there.']
    THROUGH += [H765(),
                '<b>MHD Kolín 2 → 9</b> at Kolín, nádraží (PID\'s vehicle block; bus 54981 on 15 Dec): Šťáralka 14:10 → nádraží 14:17 as 2, on at 14:18 as 9 by U Vodárny to '
                'Štítary 14:32, then 2 again from Štítary at 14:37. Typed apart: line 2 is every 20 and its 14:15 slot from Šťáralka has no trip of its own, so this bus '
                'is that slot, leaving 5 min early and coming back to Štítary by 9\'s road (on line MHD Kolín 9); a joint line would run it twice.',
                '<b>MHD Kolín 6 → 1</b> at Kolín, nádraží (PID\'s vehicle block; bus 54784 on 15 Dec): the 13:17 bus comes back from PZKO CEVA at 14:10 → nádraží 14:29 '
                'as 6 and goes on at 14:33 as 1 to Za Jízdárnou. Typed apart: the 14:33 is a start that fills line 1\'s every 20, and 6\'s 14:10 is off its pattern '
                '(line 6 types 13:17 out and 14:40 back, both real trips, the 14:40 by another bus).']
    use(('765', '435'))
    NOTES = {}
if sid == 'kutnohorsko':
    use(('483', '770'), ('770', '483'), ('387', '381'), ('381', '387'), ('781', '741'), ('743', '749'), ('749', '743'), ('740', '781'), ('781', '740'),
        ('741', '740'), ('743', '746'), ('749', '780'), ('776', '778'), ('776', '795'), ('795', '776'), ('782', '786'), ('845', '842'))
    use_l(('773', '687'), ('687', '773'), ('387', '381'), ('381', '387'))
    THROUGH += ['<b>801 and 801 Vrchlice</b> at Kutná Hora, hlavní nádraží: the Vrchlice round is run by trunk buses between their 801 trips, in the wait the card names. On 15 Dec 1826, '
                '1822 and 1825 each came in on 801, ran hlavní nádraží 12:35, 14:35 and 16:35 → Vrchlice, V Cihelně → hlavní nádraží (13:40, 15:40, 17:40) and went on as 801. '
                'Typed as two Simutrans lines (card 801).',
                '<b>783 and 783 Žehušice</b> at Čáslav, autobusové stanoviště: the trunk buses run the Žehušice shorts. On 15 Dec 7642 (course 687/26) ran Kutná Hora 14:16 → Čáslav 15:31, '
                'then Čáslav 15:43 → Žehušice, škola → Čáslav 16:22; 7658 (687/24) ran the 13:48 short (back 14:27), then Čáslav 14:48 → Kutná Hora 16:03, then the 17:43 short. '
                'One Simutrans line: 783 (card 783).',
                f'<b>770 and 483 ({PAGE["benesovsko"]})</b> at Ostředek, 0–1 min: on 15 Dec 7847 (course 770/58) came in on 483 and left as 770 at 14:00 to Benešov, came back at 16:00 and '
                'left as 483 at 16:01. 483 is typed on Benešovsko.',
                f'<b>387 and 381</b> at Praha, Háje: 387 → 381 {times(pa("387", "381"))} ({busl([pa("387", "381")])}), and 381 → 387 {times(pa("381", "387"))} ({busl([pa("381", "387")])}). '
                'Typed apart: the buses are a pool with no repeating sequence. The same bus goes back out as 387 one time and on as 381 another '
                '(13:12 from Uhlířské Janovice → Háje 14:30 → out as 387 at 15:10; 17:12 → Háje 18:30 → on as 381 at 19:00, bus 1686), and the turns come at no fixed minute.',
                f'<b>740 → 781</b> at Okřesaneč, {times(pr("740", "781"))} (7660, 7605): one Simutrans line, 781 Okřesaneč (card 781). Once 781 → 740 at Čáslav, železniční stanice {times(pr("781", "740"))}.',
                f'<b>687 and 773</b> at Uhlířské Janovice, náměstí: 773 → 687 after {wr(pa("773", "687"))}, {times(pa("773", "687"))} ({busl([pa("773", "687")])}); 687 → 773 after {wr(pa("687", "773"))}, '
                f'{times(pa("687", "773"))} ({busl([pa("687", "773")])}). Everyone gets off, and as one line they would need 3 buses, apart 3: typed apart, the changes are named.',
                f'<b>Already one line:</b> 781 → 741 at Potěhy {times(pr("781", "741"))} (card 781); 743 → 749 at Třebonín, rozcestí Chedrbí {times(pr("743", "749"))} and '
                f'749 → 743 at Souňov {times(pr("749", "743"))} (cards 743 and 749).',
                f'<b>741 → 740</b> at Bratčice {times(pr("741", "740"))} (PID\'s vehicle block; 7624 on 15 Dec): the Čáslav 19:13 to Bratčice comes back at once as 740 to Čáslav, '
                'železniční stanice 20:09. One Simutrans line, 741 + 740 Bratčice (card 741).',
                f'<b>743 → 746</b> at Kluky {times(pr("743", "746"))} (PID\'s vehicle block; 7615 on 15 Dec): Čáslav, železniční stanice 13:22 → Kluky, on as 746 to Uhlířské '
                'Janovice 14:50, back as 746 at 15:18 → Čáslav 16:25. One Simutrans line, 743 + 746 (card 746).',
                f'<b>749 → 780</b> at Čáslav, železniční stanice {times(pr("749", "780"))} (PID\'s vehicle block; 7660 on 15 Dec): Petrovice I 17:19 → Čáslav, on as 780 to '
                'Třemošnice. Typed apart: both trips are slots of their lines (Petrovice I :19 of the 749 ring, Čáslav :18 of 780 every 120), so a joint line would run them twice.',
                f'<b>776 → 778</b> at Pertoltice {times(pr("776", "778"))} (PID\'s vehicle block; 7635 on 15 Dec): Zruč 16:35 → Pertoltice, back as 778 to Zruč 17:30. '
                'One Simutrans line, 776 + 778 (card 776).',
                f'<b>795 ({PAGE["benesovsko"]}) and 776</b> at Zruč nad Sázavou, Sázavan: 795 → 776 {times(pr("795", "776"))}, 776 → 795 {times(pr("776", "795"))} (PID\'s vehicle '
                'block; 7828 on 15 Dec): the Vlašim 13:10 bus runs the 776 loop at 14:15 and goes back as 795 at 15:10. One Simutrans line, 795 + 776, on card 795 of the '
                'Benešovsko page.',
                f'<b>782 → 786</b> at Kutná Hora, autobusové stanoviště, {times(pr("782", "786"))} (PID\'s vehicle block; 7629 on 15 Dec): the bus comes from Žižkov, Fučíkova '
                '(14:08, three stops) and leaves as 786. Typed apart: 14:15 is a slot of 786 every 120, so a joint line would run it twice.',
                f'<b>845 → 842 ({PAGE["benesovsko"]})</b> at Dolní Kralovice {times(pr("845", "842"))} (PID\'s vehicle block; 7837 on 15 Dec): the Zruč 18:23 short goes on as '
                '842 to Vlašim. Typed apart: 19:01 is the :01 slot of 842 every 120 (Benešovsko), so a joint line would run it twice.',
                CASLAV()]
    NOTES = {'l-770': f'At Ostředek bus 7847 came in on 483 ({PAGE["benesovsko"]}) and left as 770 at 14:00, and came back at 16:00 and left as 483 at 16:01 (15 Dec). 483 is typed on Benešovsko, apart from this line.',
             'l-387': f'At Praha, Háje some of its buses go on as 381: {times(pa("387", "381"))}, and 381 buses run some of its trips (15 Dec; see Buses that run on).'}
if sid == 'praha-vychod':
    use(('379', '666'), ('666', '379'), ('367', '666'), ('335', '444'), ('444', '335'), ('335', '339'), ('339', '335'), ('391', '211'), ('211', '391')); use_l(('666', '367'))
    g303, b303 = group({'303', '343', '344'}, 'Černý Most')
    gop, bop = group({'328', '357', '385', '363'}, 'Opatov')
    gst, bst = group({'461', '462', '469', '489', '490', '494', '582', '685', '653'}, 'Strančice,žel.st.')
    use(('343', '353'), ('765', '435'))
    THROUGH += [H379(),
                f'<b>343 → 353</b> at Zeleneč {times(pr("343", "353"))} (PID\'s vehicle block of 15 Dec): the Klánovice-sever 13:55 went on as 353 to Horoušánky. '
                'In the drafts for 4 Jan that trip is 343 itself (Zeleneč 14:06 → Mstětice → Horoušánky), so there is no change of line to type.',
                H765(),
                f'<b>303, 344 and 343</b>: one pool of buses on the 303 courses (303/1–8). At Praha, Černý Most 303 → 344 {times(pr("303", "344"))} and 344 → 303 {times(pr("344", "303"))}, '
                f'{wr2(pr("303", "344"), pr("344", "303"))}; at Horoušany, u rybníka 343 → 344 {times(pr("343", "344"))} and 344 → 343 {times(pr("344", "343"))}. '
                f'On 15 Dec: {busl([pr("303", "344"), pr("344", "303")])}. 303 is one line every 30; the 343 Nehvizdy round is inside line 344 on card 344; '
                '303 ⇄ 344 at Černý Most are switching turns, typed apart (joined 8 buses, apart 7).',
                f'<b>335 and 444 ({PAGE["praha-zapad"]})</b> at Kamenice, kulturní dům, both ways, {wr2(pr("335", "444"), pr("444", "335"))}: 335 → 444 {times(pr("335", "444"))}; 444 → 335 {times(pr("444", "335"))}. '
                'The Hlubočinka buses (Budějovická :05) go on at once as 444 at :59, to Davle at 14:59 and to Kamenice, Těptín at 15:59, 16:59 (in a gap of the live map) and 17:59: '
                'one Simutrans line, 335 with the Těptín trips (card 335). The :29 trips to Davle come from 335\'s Radějovice trips, which leave Budějovická at no repeating minute, '
                'and 444 → 335 is at no repeating minute either: those are typed apart, 444 on Praha-západ and the Radějovice trips as line 335 Radějovice (card 335). '
                f'The same ARRIVA CITY buses (courses 332/5–10, 332/30, 332/31) also run 335 → 339 ({PAGE["benesovsko"]}) at Sulice, Želivec {times(pr("335", "339"))} and 339 → 335 at Praha, '
                f'Budějovická {times(pr("339", "335"))}, and 337 → 335 after a longer stand at {"; at ".join(stop(q["stop"]) + " " + times(q) for q in [pa("337", "335", st) for st in sorted({p["stop"] for p in TL if (p["a"], p["b"]) == ("337", "335")})])}. '
                f'On 15 Dec: {busl([pr("335", "444"), pr("444", "335"), pr("335", "339"), pr("339", "335")])}. 339 and 337 are typed apart, on Benešovsko.',
                f'<b>391 and 211 ({PAGE["praha-bus"]})</b> at Praha, Nádraží Klánovice: the 391 buses run the 211 trips between their rounds. 391 → 211 {times(pr("391", "211"))}; '
                f'211 → 391 {times(pr("211", "391"))}. On 15 Dec: 9466 (course 391/35), 9187 (391/34), 9186 (391/33), 9122 (391/36). One Simutrans line, 211 + 391 on Praha buses (card 211).',
                f'<b>328, 357, 385 and 363 ({PAGE["praha-bus"]})</b> at Praha, Opatov and Čestlice: one pool of buses on the 363 and 385 courses. On 15 Dec: {gop} ({bop}). No sequence repeats, so the lines are typed apart.',
                f'<b>Strančice, železniční stanice: 461, 462, 469, 489, 490, 494, 582, 685</b>: one pool of buses on the 385 courses (385/26–38). On 15 Dec: {gst} ({bst}). '
                'The turns in PID\'s own vehicle blocks are typed as joint lines: 490 → 489 at 14:23 → 14:34 (490 + 489, card 489); 494 → 685 at 15:13 → 15:14 (494 + 685, card 685); 582 → 489 at Všestary 13:40 → 13:41 and back '
                '489 → 582 at 14:43 (582 + 489, card 582). 461 → 462 at 14:39 → 14:44 and 18:13 → 18:14 are named only: 462 is an hourly shuttle of its own '
                '(card 462, simplified on the owner\'s word). The other turns are the pool\'s own and typed apart.']
    use(('302', '378'), ('378', '302')); use_l(('378', '302'), ('302', '378'))
    THROUGH.append(f'<b>302 and 378 ({PAGE["praha-bus"]})</b> at Praha, Letňany: 302 → 378 after {wr(pr("302", "378"))}, {times(pr("302", "378"))} (courses 302/1–5: {busl([pr("302", "378")])}); '
                   f'the same buses come back as 302, 378 → 302 after {wr(pr("378", "302"))}, {times(pr("378", "302"))} ({busl([pr("378", "302")])}). '
                   'Typed apart: card 302 runs on PID\'s drafts for 4 Jan, where the Veleň round closes on itself (Letňany :09 → Veleň :30, back :36 → Letňany :58), so the 15 Dec turns '
                   'do not carry over; 378 is on Praha buses.')
    NOTES = {   # l-335: its PID card says it (335 with the 444 Těptín trips, 18 Dec 2026)
             # l-391: its PID card says it (391 + 211 one line on Praha buses card 211, 18 Dec 2026)
             'l-302': f'At Praha, Letňany its buses go on as 378 ({PAGE["praha-bus"]}): {times(pr("302", "378"))} (15 Dec). 378 is typed on Praha buses, apart from this line.',
             'l-346': f'At Praha, Černý Most its buses go on as 367 ({times(pa("346", "367"))}) and 367 buses come back as 346 ({times(pa("367", "346"))}) (15 Dec, the old timetable; see Buses that run on).',
             'l-367': f'At Praha, Černý Most 346 buses go on as 367 ({times(pa("346", "367"))}) and its buses come back as 346 ({times(pa("367", "346"))}) (15 Dec, the old timetable; see Buses that run on).',
             'l-371': f'At Praha, Kobylisy its buses also run 374: 374 → 371 {times(pr("374", "371"))}; 371 → 374 {times(pr("371", "374"))} (15 Dec).',
             'l-374': f'At Praha, Kobylisy its buses also run 371: 374 → 371 {times(pr("374", "371"))}; 371 → 374 {times(pr("371", "374"))} (15 Dec).',
             'l-328': f'At Praha, Opatov and Čestlice its buses also run 357, 385 and 363 ({PAGE["praha-bus"]}): see Buses that run on as another line.',
             'l-357': f'At Praha, Opatov and Čestlice its buses also run 328, 385 and 363 ({PAGE["praha-bus"]}): see Buses that run on as another line.',
             'l-385': f'At Praha, Opatov its buses also run 328, 357 and 363 ({PAGE["praha-bus"]}): see Buses that run on as another line.',
             # l-461, l-490, l-669: their PID cards say it (east run-on lines, 18 Dec 2026)
             }
    use(('669', '670'), ('670', '669'), ('346', '367'), ('367', '346'), ('374', '371'), ('371', '374')); use_l(('367', '346'), ('346', '367'), ('371', '374'), ('354', '398'))
    THROUGH += [f'<b>346 and 367</b> at Praha, Černý Most: 346 → 367 after {wr(pa("346", "367"))}, {times(pa("346", "367"))} ({busl([pa("346", "367")])}, on 367 courses); 367 → 346 after {wr(pa("367", "346"))}, '
                f'{times(pa("367", "346"))} ({busl([pa("367", "346")])}). Typed apart: both cards run on PID\'s drafts for 4 Jan, which give 346 a new route '
                'to Benátky and keep 367 south of the Labe, at new minutes, so the 15 Dec turns do not carry over.',
                f'<b>371 and 374</b> at Praha, Kobylisy: 374 → 371 after {wr(pr("374", "371"))}, {times(pr("374", "371"))}; 371 → 374 after {wr(pr("371", "374"))}, {times(pr("371", "374"))} '
                f'({busl([pr("374", "371"), pr("371", "374")])}): at no repeating minute, typed apart.',
                f'<b>354 → 398 ({PAGE["nymbursko"]})</b> at Praha, Černý Most, {wr(pr("354", "398"))}: {times(pr("354", "398"))} ({busl([pr("354", "398")])}); once back, 398 → 354 {times(pr("398", "354"))} ({busl([pr("398", "354")])}). '
                'These are 398 buses running one 354 round to Mochov between their 398 trips (off 354\'s pattern, card 354): typed apart, 398 on Nymbursko.',
                f'<b>669 and 670</b> (PID\'s vehicle blocks of 15 Dec; the drafts for 4 Jan keep these minutes): 669 → 670 at Kostelní Hlavno, u kostela {times(pr("669", "670"))}; '
                f'670 → 669 at Mečeříž {times(pr("670", "669"))}. Two Simutrans lines every 480 on card 669, one per bus: 670 + 669 Mečeříž (Brandýs, nádraží 12:58 → '
                'Mečeříž as 670, back 13:43 as 669, 669 14:35 → Kostelní Hlavno, back 15:07 as 670) and 669 + 670 Kostelní Hlavno (669 12:56 → Kostelní Hlavno, back 13:40 as 670).']
# what is left: pairs seen twice or more get their own item, the rest one line (every pair of the data file is on the page; kolinsko_check.py)
for p in TH:
    if (p['a'], p['b']) in USED or n(pa(p['a'], p['b'], p['stop'])) < 2: continue
    USED.add((p['a'], p['b'])); USED_L.add((p['a'], p['b'])); q = pa(p['a'], p['b'], p['stop'])
    THROUGH.append(f"<b>{nm(p['a'], p['a_on'])} → {nm(p['b'], p['b_on'])}</b> at {stop(p['stop'])}: {times(q)} ({busl([q]) or 'timetable'}).")
rest_l = [p for p in TL if (p['a'], p['b']) not in USED_L and n(p) >= 2]
for p in rest_l:
    w = [int(e['dep'].split(':')[0]) * 60 + int(e['dep'].split(':')[1]) - int(e['arr'].split(':')[0]) * 60 - int(e['arr'].split(':')[1]) for e in ev(p)]
    assert max(w) - min(w) > 3, ('a 31-60 min pair at a constant wait needs its own item', p['a'], p['b'], w)
if rest_l:
    THROUGH.append('<b>Also, after 31–60 min, at a different wait each time:</b> ' + '; '.join(
        f"{nm(p['a'], p['a_on'])} → {nm(p['b'], p['b_on'])} at {stop(p['stop'])} {times(p)} ({busl([p]) or 'timetable'})" for p in rest_l) + '. Typed apart.')
once = [p for p in TH if (p['a'], p['b']) not in USED]
if once:
    THROUGH.append('<b>Seen once on 15 Dec:</b> ' + '; '.join(f"{nm(p['a'], p['a_on'])} → {nm(p['b'], p['b_on'])} at {stop(p['stop'])} {times(p)}" for p in once) + '.')

# ---------------------------------------------------------------- moved cards whose text this page corrects (17 Dec 2026, reviews): drawn by
# adapters/kolinsko.py, text only (stop lists, notes); typed values and buses stay the source card's (kolinsko_check.py)
CORE = '<p class="lnote"><b>Core points:</b>'
EDITS = {
    'kolinsko': lambda: {
        # the row Uhlířské Janovice :12 runs 15:12 and 16:12 in the window, both via Vavřinec (the :17 trips skip it)
        'l-706': [['Uhlířské Janovice :12 → Zásmuky → Kolín (:13) → Žiželice :57, 105 min.',
                   'Uhlířské Janovice :12 → Vavřinec → Zásmuky → Kolín (:13) → Žiželice :57, 105 min (the :17 trips, 14:17, 17:17 and 18:17, skip Vavřinec).'],
                  ['Skvrňov – Církvice [KH 2] – Církvice, u mlýna', 'Skvrňov – Církvice [KH 2] – Vavřinec – Církvice, u mlýna']],
        # the row Semice :24: 15:24 and 17:24 run via Poříčany, u Hroudů, only 13:24 via Poříčany, škola
        'l-698': [['Chrást [NB] – Poříčany, škola – Poříčany, železniční stanice', 'Chrást [NB] – Poříčany, u Hroudů – Poříčany, železniční stanice'],
                  ['and back at 17:24, 0-minute turn as in the timetable;', 'and back at 17:24 via Poříčany, u Hroudů (13:24 runs via Poříčany, škola), 0-minute turn as in the timetable;']],
    },
    'kutnohorsko': lambda: {
        'l-710': [['its stops by okres: Kutná Hora 12.',
                   'its stops by okres: Kutná Hora 12. Build it from the <a href="/sheet/chrudimsko" target="_top">Chrudimsko</a> page, with the buses named there; the buses below are not counted on this page.']],
    },
    'praha-vychod': lambda: {
    },
}[sid]()
for c, t in NOTES.items():
    EDITS.setdefault(c, []).append([CORE, f'<p class="lnote">{t}</p>{CORE}'])

# ---------------------------------------------------------------- the source sheet's To check, with what the rules decide taken out (each cut must be found once)
def once(h, old, new):
    assert h.count(old) == 1, old[:60]; return h.replace(old, new)
def cut_rows(h, hrefs):
    for hr in hrefs:
        rows = [m for m in re.finditer(r'<tr class="chk">[\s\S]*?</tr>', h) if f'href="#{hr}"' in m.group(0)]
        assert len(rows) == 1, (hr, len(rows)); h = h.replace(rows[0].group(0), '')
    return h
# Kolínsko: 821 Horní Kruty and the 662 Kounice line are not choices (those buses run on as 772 and 354), nor is pooling OAD Kolín / POLKOST lines: where their buses
# really switch (675 / 679 at Kolín) the rule decides, and the other pairs were seen once (Buses that run on). Kutnohorsko keeps its two pooling rows (783, 801) until
# the coordinator merges those lines.
POOL_KO = ('<p class="sub">Pooling you could choose (not applied):</p><ul class="sub" style="margin:0 0 10px;padding-left:20px"><li>pooling the OAD Kolín and POLKOST lines, '
           'whose buses swap lines at Český Brod and Kolín all day</li></ul>\n')
CHECK_FIX = {}

# ---------------------------------------------------------------- numbers for the header
def cnt(c): return int(b.text_of(b.inner('b', b.inner('div', src.article(c[1]), 'cnt'))))
ELSEWHERE = {'kutnohorsko': {'l-710'}}.get(sid, set())      # built and counted on another page (710: Chrudimsko, where the plan puts licence 620710)
buses = sum(cnt(c) for c in town + bus if c[1] not in ELSEWHERE); simlines = sum(src.article(c[1]).count('<div class="sched">') for c in town + bus if c[1] not in ELSEWHERE)
trains = sum(int(b.rail_parts(tp.section(c[1]))['n']) for c in rail if c[0] == 'trains-pid') + (1 if sid == 'kutnohorsko' else 0)

LEDE = {
    'kolinsko': 'The buses and trains of okres Kolín: the Kolín town buses, the regional buses and the trains. Trains of the okres on other pages are named above the train cards.',
    'kutnohorsko': 'The buses and trains of okres Kutná Hora: the regional buses, with the Prague lines 381, 387 and 402 and 710 Chrudim – Čáslav, and the trains. Trains of the okres on other pages are named above the train cards.',
    'praha-vychod': 'The buses and trains of okres Praha-východ: the Říčany town buses, the regional buses around Brandýs nad Labem, Úvaly, Říčany and Strančice, the Prague lines whose outer end is here, and the trains (trains of the okres on other pages are named above the train cards). '
                    'The Brandýs lines 302, 321, 343, 346, 353, 367, 375, 379, 655, 666, 667, 669 and 670 run on PID\'s draft timetables for Monday 4 Jan 2027.',
}[sid] + ' Buses: PID timetable of Tuesday 15 Dec 2026, buses as seen on the PID live map on Monday 2 Nov 2026. Trains: an ordinary workday of 11–15 Jan 2027.'

def card_(c): return ['%kolinsko', c[1], {'from': SRC, 'edits': EDITS[c[1]]}] if c[1] in EDITS else c[:2]
assert set(EDITS) <= {c[1] for c in town + bus}, set(EDITS) - {c[1] for c in town + bus}
groups = []
if town: groups.append(dict(id='town', label='Town', title=TOWN[1], mode='town', cards=[card_(c) for c in town]))
groups.append(dict(id='bus', label='Buses', title='Regional buses', mode='bus', cards=[card_(c) for c in bus]))
groups.append(dict(id='rail', label='Trains', title='Trains', mode='rail', sub=RAIL_SUB, cards=rail))
tc = [c[1] for c in rail if c[0] == 'trains-pid']
sections = [dict(**{'from': 'trains-pid'}, id='changes', new_id='chg', nav='In the game: trains', place='top', only_cards=tc, rename='t-',
                 title='In the game: trains, against the save of 2 Dec 2026')]
# the bus change list (19 Dec 2026, 461 after 462 was simplified): the source sheet's own entries, cut to this page's built bus cards whose
# card changed since the owner marked them (the page register, as benesovsko_text.chg_sections)
_reg = SRC if SRC in b.REG else SRC.removeprefix('pid-')
_marks = (b.REG.get(_reg) or {}).get('lines') or {}
_chb = [c[1] for c in town + bus if c[1] in _marks and c[1] in src.lines and _marks[c[1]]['hash'] != src.lines[c[1]]['hash']]
if _chb and '<h2 id="changes"' in src.html:
    sections.insert(0, dict(id='changes', new_id='chg-buses', nav='Changes: buses', place='top', only_cards=_chb, title='In the game: buses to change', **{'from': SRC}))
for hid, nav in [('stations', 'Transfer stops'), ('checks', 'To check'), ('unmodelled', 'Not modelled'), ('coverage', 'Coverage'),
                 ('game', 'In the game: buses'), ('prague', 'On the Prague bus sheet')]:
    if hid == 'checks' and sid in CHECK_FIX: sections.append(dict(id=hid, nav=nav, html=CHECK_FIX[sid](src.h2(hid)), carried=SRC)); continue
    if hid == 'prague' and src.h2(hid):
        ed = [['>On the Prague bus sheet</h2>', '>On the Praha: buses page</h2>'],
              ['<p class="sub">regional companions of the city lines (through, pooled or interleaved), modelled on the Prague bus sheet with their buses (owner, 30 Oct 2026).',
               '<p class="sub">Regional companions of the city lines (through, pooled or interleaved), modelled on the Praha: buses page with their buses.']]
        h = src.h2(hid)
        for o, n_ in ed: h = once(h, o, n_)
        h, k = re.subn(r'<a class="badge sm" href="https://claude\.ai/artifact/[^"]+">(\d+)</a>', r'<a class="badge sm" href="/sheet/praha-buses#l\1" target="_top">\1</a>', h)
        assert k and 'claude.ai' not in h, k
        sections.append(dict(id=hid, nav='On the Praha: buses page', html=h, edited=SRC, edits=ed)); continue
    if src.h2(hid): sections.append({'from': SRC, 'id': hid, 'nav': nav})
sections.append(dict(id='through', nav='Buses that run on', html='<h2 id="through">Buses that run on as another line</h2><p class="sub">The same bus runs both lines, as seen on Tuesday 15 Dec 2026 (the live map has gaps 11:30–12:11, 16:34–17:22 and 19:37–19:52). Unless an item says otherwise, the lines are typed apart.</p><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in THROUGH) + '</ul>'))
if PLAN: sections.append(dict(id='plan', nav='Plan lines', html='<h2 id="plan">Lines of the okres</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in PLAN) + '</ul>'))
sections.append(dict(id='trainsnm', nav='Trains not modelled', html='<h2 id="trainsnm">Trains not modelled</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in NM) + '</ul>'))
sections += [{'from': SRC, 'id': 'depots', 'nav': 'Operators'}, {'from': SRC, 'id': 'pak', 'nav': 'Pak128 objects'}]

spec = dict(slug=sid, page_title=me['name'], output=f"{me['name']}.html", title=me['name'],
            eyebrow=f'Středočeský kraj · okres {OKRES} · buses: timetable of Tuesday 15 Dec 2026 · trains: 11–15 Jan 2027',
            lede=LEDE, stats=[[str(buses), 'buses needed'], [str(simlines), 'bus lines in Simutrans'], [str(trains), 'trains needed']],
            groups=groups, sections=sections,
            how=['<b>Typing the buses.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at (at most 7). Offsets count from 01:00 and every terminal is a loop, so each value is the real departure minus 61 (mod the interval); the real minute is shown under it. A timing point on the way has no −1: its value is the real time minus 60.',
                 '<b>Typing the trains.</b> Offset is the real time minus 60 (mod the interval), odd hours first; stations keep the real minute. Leave up to: 30 min on lines every 120 or more, automatic on the others. L = odd hours, S = even hours, (x) = request stop.',
                 '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it.'])
out = os.path.join(HERE, 'sheets', sid + '.json')
json.dump(spec, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(out, {g['id']: len(g['cards']) for g in groups}, 'buses', buses, 'simlines', simlines, 'trains', trains, 'sections', [s['id'] for s in sections])
