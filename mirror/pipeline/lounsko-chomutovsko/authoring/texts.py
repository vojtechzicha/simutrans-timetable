"""read by set_lines.py (exec): lines typed on other pages, coverage, network state, the To check list (its numbers from data/derived/measure.json, written by measure.py) and the stop count checks"""
import re
_H = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
KP, RP = 'Kladensko', 'Berounsko · Rakovnicko'
c['lines'] = LINES
c['unmodelled'] = {
 '389': f'Praha – Slaný – Louny – Chomutov is on the {KP} page, the whole way to Chomutov, with a bus every hour between Louny and Chomutov.',
 '415': f'Praha – Žatec – Kadaň is on the {RP} page, the whole way to Kadaň.',
 '708': f'Panenský Týnec – Zlonice – Slaný is on the {KP} page.',
 '711': f'Louny – Ročov – Třeboc – Rakovník is on the {RP} page, the whole way, with the buses to Domoušice, Solopysky.'}
_on = lambda L, page, *st: {x: f'A stop of {L}, which is on the {page} page.' for x in st}
c['coverage_exceptions'] = {
 **_on('389', KP, 'Slaný, železniční zastávka předměstí'), **_on('708', KP, 'Slaný, Petra Hrubého', 'Klobuky, obecní úřad', 'Slaný, průmyslová zóna sever', 'Slaný, Želevčice, obec'),
 **_on('415', RP, 'Žatec, Svatopluka Čecha', 'Svojetín, obecní úřad', 'Chbany, Poláky, točna'), **_on('415 and 711', RP, 'Hředle'),
 **_on('711', RP, 'Krupá', 'Rakovník, Československých legií', 'Rakovník, autobusová stanice', 'Rakovník, sídliště generála Kholla')}
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026, read on Tuesday 12 January 2027', 'Every line runs its regular timetable; no diversion is known in Kadaň, Klášterec, Louny and Žatec.'],
 ['in', '590 Kadaň – Annaberg-Buchholz, timetable until 30 June 2027', 'The diversion is only in Annaberg; the Czech part, which is typed, is the same before and after.']]

# To check: one entry per card whose typed buses are more than 5 minutes from some real ones: (public lines, hand sentence, the other way in words or None)
HAND = {
 '526001': ('', None), '526002': ('', None), '527356': ('', None), '527357': ('', 'the real minutes: 2 buses instead of 1.'),
 '565001': ('Of the four real buses to Obora the 14:10 is exact.', None), '565002': ('', None), '565003': ('', None), '566001': ('Four real buses from the railway station end at Dukelská and two start there; here all run to and from Bezděkov.', None),
 '560': ('', None), '561': ('', None), '565': ('Only the Chomutov 15:25 really goes to Radonice and only the 16:49 comes from there; here every bus of 565 does.', None), '568': ('', None), '569': ('', None),
 '580': ('', None), '586': ('', None), '587': ('', None), '588': ('', None), '591': ('', None), '598': ('The Vilémov 17:02 is the 17:30 from Podbořany here (Vilémov 17:54).', None), '599': ('', None),
 '705': ('', None), '716': ('', None), '721': ('', None), '732': ('The 14:03 from Žatec and the 14:20 from Chomutov have no slot, the next buses run half an hour later or earlier.', None),
 '733': ('The two farthest are the fast buses (Žatec 14:01, Most 14:20).', 'the two fast buses on a line of their own, every 480: 1 bus more.'),
 '735': ('The farthest is the 12:30 from Žatec, which runs only to Bitozeves, škola.', 'the real minutes, every 480: 3 buses instead of 2.'),
 '741': ('', 'the real departures, every 480, all the way to Pnětluky: 2 buses instead of 1.'), '743': ('The farthest is the 13:50 from Libořice.', 'the 13:50 at its minute: 1 bus more.'),
 '744': ('', None),
 '751': ('The farthest is the 15:44 from Kadaňský Rohozec, which really ends at Radonice.', 'the 15:02 to Kadaňský Rohozec on a line of its own, every 480: 1 bus more.'),
 '152101': ('The farthest is the 16:30 to Most.', None)}
def _cover(tr):
    """the fewest buses that can run these real trips as they are, each leaving from the town where it arrived"""
    n = len(tr); pl = lambda x: x.split(',')[0]; m = {}
    adj = [[j for j in range(n) if j != i and pl(tr[i]['to']) == pl(tr[j]['fr']) and tr[i]['arr'] <= tr[j]['dep']] for i in range(n)]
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
        tr = M_.get(L_, dict(trips=[]))['trips']; ok = [t for t in tr if t['dev'] is not None]
        if not tr or L_ not in SCH: continue
        far = max(ok, key=lambda t: t['dev']); none = [t for t in tr if t['dev'] is None]
        if far['dev'] <= 5: continue
        if L_ not in HAND: missing.append((L_, far['dev'])); continue
        w = 'coach' if L_ in ('152101', '156100', '421530') else 'bus'; pl_ = lambda n: f'{n} {w}' + ('' if n == 1 else 'es'); sh = lambda x: x.split(', ')[0] if re.search('nádraží|stanice|náměstí$|sokolovna|ČSAD', x) and not x.startswith('Louny, EPL') else x.split(', ')[-1] if x.count(', ') else x
        n5, n15 = sum(t['dev'] <= 5 for t in ok), sum(t['dev'] <= 15 for t in ok); b_ = sum(y['need'] for y in SCH[L_]['sim']); hand, alt = HAND[L_]
        ty = '; '.join(f"{y['name']} every {y['every']}, {pl_(y['need'])}" for y in SCH[L_]['sim'])
        what = f"{ty}. Of {len(tr)} real trips 12:00–20:00, {n5} {'is' if n5 == 1 else 'are'} within 5 minutes of a typed {w}" + (f', {n15} within 15' if n15 > n5 else '') + f", the farthest ({_H(far['dep'])} from {sh(far['fr'])}) {far['dev']}." + (' ' + hand if hand else '')
        ex = _cover(tr); c['owner_checks'].append([L_, what, alt or f"the real departures, every 480: at least {pl_(ex)}" + (f' instead of {b_}.' if ex > b_ else ', and more values to type.')])
    if missing: print('To check without a hand entry:', missing)
