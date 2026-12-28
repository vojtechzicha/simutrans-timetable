"""read by set_lines.py (exec): lines not typed, coverage, network state and the To check list (its numbers from data/derived/measure.json, written by measure.py)"""
import re
_H = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
c['lines'] = LINES
c['unmodelled'] = {
 '802': 'Night bus Teplice – Dubí, three rounds between 23:33 and 4:03. All its stops but Dubí, Bystřice, škola have other lines.',
 '803': 'Night bus Teplice – Duchcov – Osek, three rounds between 23:33 and 4:09. All its stops are on 486 and MHD Teplice 102, 104 and 105.',
 '804': 'Night bus Teplice – Krupka, three rounds between 23:32 and 4:27. All its stops are on 485 and the trolleybuses.',
 '819': 'Night trolleybus Dopravní podnik – Nová Ves (until 12 December number 119), 22:27 to 4:24. Only the stop Bystřanská has no other line; Bystřanská u přejezdu is on 102 and 484.',
 '587282': 'The loop of MHD Bílina 281 and 283, eight times between 4:31 and 10:45 and once at 13:53; 281 and 283 run it every half hour. Na Výsluní and hřbitov have only its 8:20 and 9:45.',
 '000289': 'Coach (Trans Natsional) Teplice – Praha – Brno – Olomouc – Ostrava – Ukraine: from Teplice at 12:30, in Teplice at 1:25, every day but by turns on two timetables. It may not carry passengers between two stops in Czechia.'}
c['coverage_exceptions'] = {
 'Dubí, Bystřice, škola': 'Two of the sixteen real buses of 480 in the afternoon (13:04, 17:52); the stops gymnázium and Dlouhá beside it are on 480 and 492.',
 'Řehlovice': 'One bus of 481 in the afternoon (14:43); 457 from Ústí nad Labem stops there every hour or two.', 'Řehlovice, Brozánky, rozcestí': 'The same bus of 481 as Řehlovice.',
 'Teplice, Sobědruhy, Rudné doly': 'One bus of 483 each way (13:45, 14:07); the others stop at Sobědruhy, as here.',
 'Bělušice, obecní úřad': 'Served only on call, by one bus of 504 (13:48); 660 (Litoměřicko page) stops at the turn of the village, and 545 Odolice in the village of Bělušice towards Odolice.',
 **{x: 'Only on the coach 000289.' for x in ('Brno, ÚAN Zvonařka', 'Olomouc, autobusové nádraží', 'Ostrava, ÚAN')}}
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026, read on Tuesday 12 January 2027', 'Teplice, Duchcov and Bílina run their regular timetables; no diversion is known there.'],
 ['in', '545 in two halves until 11 April 2027', 'The road Bečov – Volevčice is closed, and Lužice – Svinčice until 31 January. From 12 April the line runs Lužice – Most – Volevčice – Bečov – Odolice again; then its card changes.'],
 ['out', '570915 CHEMSTAV Litvínov – Most – Louny – Praha and 580924 FlixBus Teplice – Havířov', 'They ended on 12 December 2026.'],
 ['out', '526 Litvínov – Osek, Dlouhá Louka and 112 Teplice – Jeníkov, Oldřichov, Barbora', 'They run on Saturdays, Sundays and holidays only. 111 of Teplice runs on a few days a year with old trolleybuses.'],
 ['out', 'Coaches to Ukraine 000049, 000335 and 000424', 'From Teplice, 000335 also from Most. They carry nobody inside Czechia.'],
 ['out', 'Coach 141100 (FlixBus) Praha – Karlovy Vary', 'On the Karlovarsko page. It stops at Most on some trips only.'],
 ['out', 'Coaches 721390 and 721392 Brno and Znojmo – Praha – Most', 'Their last timetables are from 2018 and 2017; they seem not to run any more.'],
 ['out', '660 Lovosice – Most', 'On the Litoměřicko page.'], ['out', '565, 721, 733 and the RegioJet coach 152101 at Most, 732 at Litvínov', 'On the Lounsko · Chomutovsko page.'],
 ['out', 'Town buses and trams of Most and Litvínov', 'On their own page.']]

# To check: one entry per card whose typed buses are more than 5 minutes from some real ones: (hand sentence, the other way in words or None)
HAND = {
 '480': ('', None), '481': ('Malhostice has four buses in the afternoon here and one in reality.', None), '484': ('', 'the real departures, every 480, on two lines, with the school loops between two rounds: 3 buses instead of 4, and more values to type.'),
 '485': ('Of 23 real trips of 485 12:00–20:00, 22 are within 5 minutes of a typed bus, 23 within 15, the farthest (13:10 from Řetenice, sídliště) 6. It has 16 buses each way here and 11 or 12 in reality, because the real ones run every half hour only from 13:19 to 17:20.',
         'every 40 minutes on 485 and 486: 7 buses instead of 9 and twelve departures each way on each line, but between 13:00 and 17:00 only six each way instead of the real seven or eight, and the quarter-hour rhythm with 491 and 492 is lost.'),
 '486': ('It has 16 buses each way here and 12 in reality.', 'as under 485.'), '488': ('', None),
 '491': ('Six real buses run on to Osek or start there; here 486 goes there.',
         'every 40 minutes on 491 and 492: 5 buses instead of 7 and twelve departures each way on each line, but between 13:00 and 17:00 only six each way instead of the real seven or eight, and the quarter-hour rhythm with 485 and 486 is lost.'),
 '492': ('Three real buses in the evening run on to Hrob or start there.', 'as under 491.'),
 '493': ('It really ends at Mikulov.', 'every 160 with two values instead of six: 1 bus too, but the 12:13 from Teplice and the 17:58 from Moldava are 20 and 32 minutes off.'),
 '106': ('On the road Nová Ves – Anger every real trip has a typed trolleybus within 5 minutes, 16 each way for 14 real ones; Kladruby and Přítkov have four each way for two, 15 or 45 minutes away from the real ones.',
         '106 every 60, a second line to Anger every 120 and 106 Proboštov every 120 on the real minutes: 4 trolleybuses instead of 5, but Anger has 12 each way for 14 real ones.'),
 '102': ('', None), '103': ('', None), '105': ('', '105 and 107 as two lines: 6 trolleybuses instead of 5.'), '108': ('', None), '104': ('', None),
 '109': ('', 'every 60 on the real minutes: 2 buses instead of 1.'), '110': ('', None),
 '501': ('', 'on its real minutes (Bílina :23, Litvínov :45): 5 buses instead of 4.'),
 '502': ('That trip has no slot; 482 leaves at 14:03 on the same road, but not to Velvěty.', 'the 13:49 on a line of its own, every 480: 1 bus more.'),
 '503': ('The bus from Úpoř back to Bílina leaves at 14:35 here, really at 13:27.', 'Úpoř and Velvěty as two lines with their real minutes, every 480: 1 bus more.'), '504': ('', None),
 '506': ('That is an extra bus after school.', None), '508': ('', 'the real departures, every 480: 1 bus with turns of 0 and 1 minute at Lukov, eight values instead of two.'),
 '587281': ('', None), '587283': ('', None), '521': ('', 'the real departures, every 480: 2 buses too, ten values instead of two.'),
 '524': ('That is the last bus of the day.', '524 and 501 as two lines: 5 buses instead of 4.'), '525': ('', None),
 '529': ('That is a short trip that brings the bus to Litvínov. The 16:30 to Most is on 543.', 'the 7:08 and 8:00 on a line of their own, every 480: 1 bus more.'),
 '544': ('The 18:20 to Strupčice and the 18:18 to Braňany start at Most in reality.', None), '545': ('', None),
 '580916': ('That is the fourth coach at the peak.', 'the 16:55 on a line of its own, every 480: 1 coach more.')}
PAIRS = {'485', '486', '491', '492', '490', '483', '524', '501'}   # two of them on one Simutrans line: the entry says whose trips are counted
ALWAYS = {'106', '485'}                                          # an entry although every real trip has a typed bus within 5 minutes
_AL = {'Teplice, Olympia': 'Teplice, Srbická', 'Proboštov': 'Proboštov, Přítkov', 'Měrunice, rozcestí': 'Měrunice', 'Teplice, Benešovo náměstí': 'Teplice, Hlavní nádraží'}
def _cover(tr):
    """the fewest buses that can run these real trips as they are, each leaving from the stop where it arrived"""
    n = len(tr); pl = lambda x: _AL.get(x, x); m = {}
    adj = [[j for j in range(n) if j != i and pl(tr[i]['to']) == pl(tr[j]['fr']) and tr[i]['arr'] < tr[j]['dep']] for i in range(n)]
    def go(i, seen):
        for j in adj[i]:
            if j in seen: continue
            seen.add(j)
            if j not in m or go(m[j], seen): m[j] = i; return True
        return False
    return n - sum(go(i, set()) for i in range(n))
_M = os.path.join(ROOT, 'data', 'derived', 'measure.json'); _S = os.path.join(ROOT, 'data', 'derived', 'schedule.json'); c['owner_checks'] = []
if os.path.exists(_M) and os.path.exists(_S):
    M_ = json.load(open(_M, encoding='utf-8')); SCH = {k_: x_ for k_, x_ in json.load(open(_S, encoding='utf-8')).items() if k_[0] != '_'}; missing = []
    for L_ in LINES:
        if L_ == '107': continue                          # on the card of 105
        tr = M_.get(L_, dict(trips=[]))['trips']; ok = [t for t in tr if t['dev'] is not None]; sims_ = SCH.get(L_, dict(sim=[]))['sim'] or [y for x in SCH.values() for y in x['sim'] if any(L_ in g['lines'] for g in y['legs'])]
        if not tr or not sims_ or not ok: continue
        far = max(ok, key=lambda t: t['dev'])
        if far['dev'] <= 5 and L_ not in ALWAYS: continue
        if L_ not in HAND: missing.append((L_, far['dev'])); continue
        w = 'coach' if L_ in COACHES else 'trolleybus' if L_ in TROLLEY else 'bus'; pl_ = lambda n: f'{n} {w}' + ('' if n == 1 else 'es')
        sh = lambda x: x.split(', ')[0] if re.search('autobusové nádraží|náměstí Míru$', x) or x in ('Litvínov, nádraží', 'Most, nádraží', TH) else x.split(', ')[-1] if x.count(', ') and x.split(', ')[0] in ('Teplice', 'Bílina') else x
        n5, n15 = sum(t['dev'] <= 5 for t in ok), sum(t['dev'] <= 15 for t in ok); b_ = sum(y['need'] for y in sims_); hand, alt = HAND[L_]
        ty = '; '.join(f"{y['name']} every {y['every']}, {pl_(y['need'])}" for y in sims_)
        of_ = f'real trips of {L_}' if L_ in PAIRS else 'real trips'
        if far['dev'] <= 5 and hand.startswith(('On the road', 'Of 23 real')): what = f'{ty}. {hand}'          # the hand sentence counts by itself
        elif far['dev'] <= 5: what = f"{ty}. All {len(tr)} {of_} 12:00–20:00 have a typed {w} within 5 minutes." + (' ' + hand if hand else '')
        else: what = f"{ty}. Of {len(tr)} {of_} 12:00–20:00, {n5} {'is' if n5 == 1 else 'are'} within 5 minutes of a typed {w}" + (f', {n15} within 15' if n15 > n5 else '') + f", the farthest ({_H(far['dep'])} from {sh(far['fr'])}) {far['dev']}." + (' ' + hand if hand else '')
        ex = _cover(tr); d_ = max(collections.Counter(t['sp'] % 2 for t in tr).values()); nl = -(-d_ // 8)
        form = 'the real departures, every 480' + (f', on {["", "", "two", "three", "four"][nl]} lines (a row holds eight)' if nl > 1 else '')
        c['owner_checks'].append([L_, what, alt or f"{form}: at least {pl_(ex)}" + (f' instead of {b_}, and more values to type.' if ex != b_ else ', and more values to type.')])
    if missing: print('To check without a hand entry:', missing)
