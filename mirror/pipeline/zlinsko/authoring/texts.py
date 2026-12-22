"""read by set_lines.py (exec): coverage exceptions, what is left out, network state, the To check list (its numbers from data/derived/measure.json, written by measure.py)"""
_H = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
UH_, CITY = 'Uherskohradišťsko', 'Zlín · Otrokovice'
c['lines'] = LINES
c['unmodelled'] = {
 '823952': 'Coach Zlín 8:00 – Fryšták – Holešov – Hulín – Vyškov – Brno, one way, Monday–Friday (back only on Saturday and Sunday evening). The 8:05 of 823955 runs between the same ends.'}
CUR = '165'
c['coverage_exceptions'] = {
 'Staré Město, Tovární': f'Only the 14:20 of 170 from Zlín goes that way. 374 and 375 ({UH_}) stop there.',
 'Staré Město, Finská čtvrť': f'Only the 14:20 of 170 from Zlín goes that way. 300, 361, 365 and 375 ({UH_}) stop there.',
 'Staré Město, sokolovna': f'Only the 14:20 of 170 from Zlín goes that way. 300, 361, 365 and 375 ({UH_}) stop there.',
 'Slavičín, železniční stanice': 'Only the 17:20 of 193 from Bojkovice stops there in the afternoon; all other buses use Slavičín, u železniční stanice.',
 'Horní Lideč, škola': 'Of the buses here only the school bus of 501 (Valašské Klobouky 13:30) stops there; it has no slot. 102 and 502 (Vsetínsko · Valašsko) stop there too.',
 'Zlín, Zimní lázně': 'Only the 14:22 of 410 from Provodov stops there, once in the afternoon.',
 'Zlín, Hradská': f'Only the 18:20 of 410 from Zlín goes that way. Line 32 ({CITY}) stops there.',
 'Zlín, Kudlov, střed': f'Only the 18:20 of 410 from Zlín goes that way. Line 32 ({CITY}) stops there.',
 'Zlín, Kudlov, Výhledy': f'Only the 18:20 of 410 from Zlín goes that way. Line 32 ({CITY}) stops there.'}
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable, except 501.'],
 ['out', '442 and 443 Zlín – Fryšták – Lukov, diversion until 28 February 2027', 'The regular timetables are modelled. Until 28 February the buses go round by Fryšták, Dolní Ves instead of Fryšták, náměstí.'],
 ['in', '501 Valašské Klobouky – Valašská Senice, timetable valid until 12 June 2027', 'The diversion timetable is modelled.'],
 ['in', '592 Horní Lideč – Brumov-Bylnice, instead of the S2 trains until 8 February 2027', 'Typed. After that day the line ends and the trains run to Horní Lideč again.']]

# To check: one entry per card: label, the public lines counted, the card's interval lines, a hand sentence
CHECKS = [
 ('160', ['160'], ['160'], ''), ('165', ['165'], ['165', '165 pneumatikárna'], 'The short buses between Otrokovice and Napajedla, hospodářská škola have no slot.'), ('170', ['170'], ['170'], ''),
 ('471', ['471'], ['471'], ''), ('472', ['472'], ['472', '472 Zlín'], ''), ('473', ['473'], ['473'], 'Three of the eleven real buses run to or from Komárov, here every bus does.'),
 ('474', ['474'], ['474'], 'Three of the eleven real buses run between Otrokovice and Komárov by the straight road.'), ('480', ['480'], ['480'], ''), ('460', ['460'], ['460'], ''),
 ('152', ['152'], ['152'], 'The real buses run every 30 minutes only until 17:45 from Zlín and 16:35 from Holešov, here all day.'),
 ('153', ['153'], ['153', '153 peak'], ''), ('154', ['154'], ['154', '154 Mysločovice', '154 Holešov'], ''),
 ('130', ['130'], ['130', '130 Všemina'], ''), ('430', ['430'], ['430'], ''), ('425', ['425'], ['425'], ''), ('432', ['432'], ['432'], ''),
 ('421', ['421'], ['421'], ''), ('431', ['431'], ['431', '431 Slušovice'], ''), ('500', ['500'], ['500'], ''),
 ('440 and 443', ['440', '443'], ['440', '443'], 'The 19:30 of 443 from Držková is the 19:15 of 440 here, and the 16:00 to Vlčková the 16:10.'), ('442', ['442'], ['442', '442 Zlín'], 'One of the three real buses from Zlín goes round Dolní Ves, here all do.'),
 ('192', ['192'], ['192', '192 Kelníky'], ''), ('190, 520 and 521', ['190', '520', '521'], ['190 + 520', '521 + 190', '520'], 'The real 14:30 and 15:20 from Zlín go straight to Uherský Brod, not through Luhačovice, and the real buses of 521 from Luhačovice end at Újezd.'), ('535 and 505', ['535', '505'], ['535 + 505', '535 Luhačovice', '505'], ''),
 ('525, 515 and 193', ['525', '515', '193'], ['525 + 193', '515 + 525', '193 Kochavec', '193 Hostětín'], 'The real 13:15 from Slavičín to Dolní Lhota has no slot.'),
 ('410 and 532', ['410', '532'], ['410', '410 + 532', '532', '532 + 410'], ''), ('411', ['411'], ['411'], ''), ('522', ['522'], ['522', '522 Řetechov', '522 Valaška'], ''), ('122', ['122'], ['122'], ''),
 ('510', ['510'], ['510'], ''), ('503 + 511', ['503', '511'], ['503 + 511'], ''), ('504', ['504'], ['504'], ''), ('592', ['592'], ['592', '592 Bylnice'], ''), ('506', ['506'], ['506', '506 + 523'], ''),
 ('523', ['523'], ['523', '523 Divnice'], 'The school bus Slavičín, ZŠ Vlára 12:40 – Nevšová and back is not typed; 535 stops at both.'), ('516', ['516'], ['516'], ''),
 ('001735', ['001735'], ['001735'], ''), ('822990 and 824990', ['822990', '824990'], ['822990', '824990'], 'Valašské Klobouky – Brno is typed at 176 minutes; at the pace of the real 9:50 (185 minutes) 824990 needs 4 coaches.')]
def cover(tr):
    """the fewest buses that can run these real trips as they are, each leaving from the place where it arrived"""
    n = len(tr); pl = lambda x: x.split(',')[0]; m = {}
    adj = [[j for j in range(n) if j != i and pl(tr[i]['to']) == pl(tr[j]['fr']) and tr[i]['arr'] <= tr[j]['dep']] for i in range(n)]
    def go(i, seen):
        for j in adj[i]:
            if j in seen: continue
            seen.add(j)
            if j not in m or go(m[j], seen): m[j] = i; return True
        return False
    return n - sum(go(i, set()) for i in range(n))
OTHER = {'523': 'a line of its own for the school bus, every 480: 1 bus more.', '001735': 'the 19:10 to Uherský Brod and the 6:50 back on a line of their own, every 480: 1 coach more.'}
_M = os.path.join(ROOT, 'data', 'derived', 'measure.json'); c['owner_checks'] = []
if os.path.exists(_M):
    M_ = json.load(open(_M, encoding='utf-8')); SCH = {y['name']: y for k_, x_ in json.load(open(os.path.join(ROOT, 'data', 'derived', 'schedule.json'), encoding='utf-8')).items() if k_[0] != '_' for y in x_['sim']}
    unit = lambda n, w: f'{n} {w}' + ('' if n == 1 else 'es' if w == 'bus' else 's')
    for lab_, pub, sims_, hand in CHECKS:
        if any(n not in SCH for n in sims_): print('To check: run measure.py and run.py once more,', lab_); continue      # a line renamed since the last schedule
        w = 'coach' if len(pub[0]) == 6 else 'bus'; pl = lambda n: f'{n} {w}' + ('' if n == 1 else 'es')
        tr = [dict(t, L=L_) for L_ in pub for t in M_[L_]['trips']]; ok = [t for t in tr if t['dev'] is not None]; b_ = sum(SCH[n]['need'] for n in sims_); far = max(ok, key=lambda t: t['dev'])
        n5, n15 = sum(t['dev'] <= 5 for t in ok), sum(t['dev'] <= 15 for t in ok); ex = cover(tr)
        ty = '; '.join(f"{n} every {SCH[n]['every']}, {pl(SCH[n]['need'])}" for n in sims_)
        sh = lambda x: x.split(', ')[0] + (', ' + x.split(', ')[1] if x.split(', ')[0] in ('Slavičín', 'Brumov-Bylnice', 'Zádveřice-Raková') else '')
        what = f"{ty}. Of {len(tr)} real trips 12:00–20:00, {n5} {'is' if n5 == 1 else 'are'} within 5 minutes of a typed {w}" + (f', {n15} within 15' if n15 > n5 else '') + (f", the farthest ({_H(far['dep'])} from {sh(far['fr'])}) {far['dev']}." if far['dev'] > 5 else '.')
        if hand: what += ' ' + hand
        c['owner_checks'].append([lab_, what, OTHER.get(lab_) or f"the real departures, every 480: at least {pl(ex)}" + (f' instead of {b_}.' if ex > b_ else ', and many more values to type.')])
