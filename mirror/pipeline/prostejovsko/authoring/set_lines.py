"""config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state of the Prostějovsko sheet. The rows are in design.py, the minutes in minutes.py, the
counts used in the texts in facts.py: this file holds the words. Numbers of trips, minutes, running times and buses are worked out here from the design and the real trips,
so a changed row changes its text. Edit and rerun scripts/run.py."""
import json, re, sys
from design import *
from facts import look, slots, deps, real_need, FAR
c = json.load(open(P_, encoding='utf-8'))
NUM = 'no one two three four five six seven eight nine ten eleven twelve'.split()
w = lambda n: NUM[n] if n < len(NUM) else str(n)
bus = lambda n: f'{n} bus' + ('es' if n != 1 else '')
def sh(z):
    z = z.replace('autobusové stanoviště', 'bus station').replace('autobusová stanice', 'bus station').replace('autobusové nádraží', 'bus station').replace('železniční stanice', 'railway station')
    return z.replace('Prostějov, Průmyslová zóna B', 'Průmyslová zóna B')
def lst(xs, last=' and '): xs = list(xs); return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + last + xs[-1]
def mins(every, g):
    """the departures of a row, as the cards say them"""
    s = slots(every, g); d = deps(every, g)
    if 60 % every and every < 60 and every != 40: return ', '.join(hm(m) for m in d[:3]) + f' and so on every {every} minutes'
    if every <= 30: return lst(f':{m % 60:02d}' for m in sorted({m % 60 for m in d}))
    if every == 60: return f':{s[0] % 60:02d}'
    if every == 40: return ', '.join(hm(m) for m in d[:3]) + ' and so on every 40 minutes'
    if every == 120: return f':{d[0] % 60:02d} in {"even" if d[0] // 60 % 2 == 0 else "odd"} hours'
    return lst(hm(m) for m in d)
def R(L, fr='', to='', window=(720, 1200)):
    """the real trips of line L that pass fr between 12:00 and 20:00 and later to (by default: that leave their first stop then)"""
    n = 0
    for t in T[L]:
        i = next((k for k, s in enumerate(t['S']) if fr in s), None) if fr else 0
        if i is None or not window[0] <= t['times'][i] < window[1]: continue
        if i == len(t['S']) - 1 or to and not any(to in s for s in t['S'][i + 1:]): continue
        n += 1
    return n
PV_, KO_ = 'Prostějov, autobusová stanice', 'Konice, autobusová stanice'
# ------------------------------------------------------------------------------------------------ the road of each row: (out: stops on the way, back: words)
VIA = {
 '400': ('Olšany – Olomouc, Fakultní nemocnice', ''), '400 Bystročice': ('Olšany – Bystročice – Olomouc, Tržnice plocha', ' straight, by Tržnice plocha and Olšany'),
 '401': ('Smržice – Čelechovice – Slatinky', ' the same way'), '402': ('Držovice, hlavní zastávka', ''), '412': ('Vrahovice – Biskupice – Vrbátky – Olšany', ' the same way'),
 '404': ('Bedihošť – Hrubčice – Tovačov', ' by Tovačov, Hrubčice, Kralice and Bedihošť, ZŠ'), '404 Biskupice': ('Mubea – Kralice – Biskupice, hřbitov – Tovačov', ' by Tovačov, Hrubčice and Bedihošť'), '405': ('Mubea – Kralice – Hrubčice – Tovačov', ' the same way'), '405 Bedihošť': ('Bedihošť, ZŠ – Kralice – Hrubčice – Tovačov', ' by Hrubčice, Otonovice and Mubea'),
 '406': ('Brodek – Dobromilice', ' by Víceměřice, ÚSP'), '408': ('Vranovice – Otaslavice – Brodek – Ondratice', ' the same way'), '409': ('Určice – Dětkovice – Vranovice', ' straight, by Vranovice and Kelčice'),
 '410': ('Určice – Dětkovice – Alojzov', ' the same way'), '957': ('Brodek – Želeč – Drysice – Pustiměř', ' the same way'),
 '430': ('Mostkovice – Plumlov – Soběsuky – Krumsín', ' the same way'), '430 Ohrozim': ('Ohrozim – Soběsuky – Krumsín', ' the same way'),
 '431': ('Plumlov – Drahany – Bousín – Niva – Otinoves', ' the same way'), '434': ('Ohrozim – Vícov – Ptení, Holubice – Lipová – Buková', ' the same way, and by Plumlov, Ohrozimská'),
 '435 Skřípov': ('Brodek u Konice, Lhota – Skřípov – Suchdol', ' the same way, but not by Lhota'), '431 Nové Sady': ('Otinoves, pohostinství – Nové Sady – Niva – Drahany – Plumlov', ' by Bousín, Niva and Nové Sady'), '435': ('Suchdol – Brodek u Konice', ''), '961': ('Plumlov – Hamry – Vícov – Malé Hradisko', ' the same way'),
 '961 Boskovice': ('Plumlov – Protivanov – Buková – Benešov – Žďárná', ' by Žďárná, tábor Metra, Protivanov and Plumlov'), '961 Benešov': ('Plumlov – Protivanov – Buková – Benešov – Žďárná', ' the same way, and by Velenov'), '961 Hamry': ('Mostkovice – Soběsuky – Žárovice', ''),
 '436': ('Kostelec – Ptení – Suchdol – Brodek u Konice', ' the same way'), '437': ('Kostelec – Lutotín – Ptení – Stražisko', ' by Stražisko, Ptení and Kostelec'),
 '437 Maleny': ('Kostelec – Lešany – Ptení', ' the same way'), '438': ('Kostelec – Hluchov – Přemyslovice', ' the same way'),
 '439': ('Budětsko – Laškov – Drahanovice – Těšetice – Ústín', ' the same way'), '439 Lutín': ('Přemyslovice – Pěnčín – Čechy pod Kosířem – Drahanovice – Luběnice – Lutín – Hněvotín', ' the same way, from Přemyslovice by Nová Dědina and Budětsko'),
 '440': ('Kostelec – Čechy pod Kosířem – Pěnčín – Laškov – Konice – Hvozd – Ludmírov', ' the same way, but not by Laškov, čekárna'), '441': ('Kostelec – Čechy pod Kosířem – Pěnčín – Laškov – Raková – Bohuslavice – Polomí', ' the same way'),
 '442': ('Bohuslavice – Laškov – Pěnčín – Drahanovice – Těšetice – Ústín', ' the same way'), '444': ('Skřípov – Horní Štěpánov, Pohora', ''), '445': ('Dzbel – Šubířov', ' the same way'),
 '446': ('Ladín – Ponikev – Ludmírov – Kladky', ' the same way'), '447': ('Ochoz – Hvozd – Vojtěchov – Milkov', ' by Hvozd, Na srdéčku and Ladín'), '447 Březsko': ('Konice, ZŠ', ''),
 '935': ('Dzbel – Šubířov – Jaroměřice', ' the same way'), '301': ('Konice, ZŠ – Raková – Bohuslavice – Polomí – Luká', ' by Vojtěchov, Luká, Polomí, Bohuslavice and Raková'),
 '931': ('Bedihošť – Čelčice – Klenovice – Uhřičice', ' the same way'), '931 Zlín': ('Kojetín – Kroměříž – Hulín – Holešov – Fryšták', ' the same way'),
 '932': ('Bedihošť – Čehovice – Čelčice – Klenovice – Tvorovice', ' the same way'), '932 Skalka': ('Výšovice – Skalka – Čelčice – Klenovice – Němčice – Dřínov', ' the same way'),
 '932 Pivín': ('Čelčice – Klenovice – Ivaň', ' by Klenovice and Čelčice'), '933': ('Výšovice – Vřesovice – Dobromilice – Němčice – Vrchoslavice – Dřínov', ' the same way'),
 '934': ('Žešov – Výšovice – Vřesovice – Dobromilice – Nezamyslice – Tištín – Morkovice', ' the same way, by Víceměřice, Jitřenka but not by Žešov'), '934 Němčice': ('Víceměřice, Jitřenka', ' by Mořice'),
 'MHD Prostějov 2': ('Šárka – Brněnská', ''), 'MHD Prostějov 4': ('Vápenice – Drozdovice – Čechovice', ''), 'MHD Prostějov 5': ('Vrahovice – bus station – Plumlovská', ''),
 'MHD Prostějov 7': ('Drozdovice – bus station – Železárny – Mubea', ''), 'MHD Prostějov 9': ('Železárny – bus station – Plumlovská', ''), 'MHD Prostějov 11': ('Vápenice – Hřbitov', ' by Agrostav'),
 'MHD Prostějov 16': ('nemocnice – Vápenice', ''), 'MHD Prostějov 19': ('Pojišťovna – nemocnice', ''), 'MHD Prostějov 21': ('Šárka – Okružní – rybník', ''),
 'MHD Prostějov 32': ('Arkáda – sídliště Edvarda Beneše – Pojišťovna', ''), 'MHD Prostějov 32 OC': ('sídliště Edvarda Beneše – nemocnice', ''), 'MHD Prostějov 41': ('Újezd – Drozdovice', ''),
 'MHD Prostějov 61': ('Plumlovská – nemocnice – koupelky', ''), '780853': ('Moravská Třebová – Česká Třebová – Ústí nad Orlicí – Žamberk – Králíky', ' the same way')}
EXTRA = {
 '961 Boskovice': 'The real 12:10 and 14:40 from Boskovice take this road back.',
 '961 Benešov': 'The way back is the road of the real 17:10 from Boskovice to Protivanov and of the 18:00 on from there, probably the same bus.',
 '447 Březsko': 'The 15:23 and the 15:34 stand for the 438 that really goes on from Konice to Březsko and back. The 16:31 is the real 16:27.',
 '447': 'The real 14:03 starts at Na srdéčku and the 15:33 ends at Hvozd; here every trip runs from Konice or to it. The 16:05 is the real bus that leaves Hvozd at 16:05; here it is there at 16:19.',
 '961 Hamry': 'The real 13:21 runs to Plumlov, Ohrozimská (13:29) and probably on as 434 through Ohrozim (13:51); here it goes by Plumlov like the other two. At 13:45 a 961 to Protivanov leaves too; really there is one bus then.',
 '435 Skřípov': 'The real 13:15 back and 14:19 out, which go through Skřípov.',
 '431 Nové Sady': 'The real 12:25 and 14:40. The 14:40 ends at Otinoves, pohostinství; here it runs on to Baldovec, where the 12:25 starts.',
 '431': 'The afternoon trips back each leave out Bousín or Niva; the typed road calls at both, as the real 10:45.',
 '404 Biskupice': 'The real 14:15 and 15:40, each on its own road.',
 '404': 'The 11:25 is typed because its bus runs the 13:35 back; it repeats at 19:25, when no real bus runs. The real 11:25 goes by Kralice instead of Bedihošť, and the 15:00 back by Kralice straight to Prostějov.',
 '400 Bystročice': 'The bus stands at the Olomouc bus station for about an hour before it goes back.',
 '402': 'The bus turns at Držovice, točna in a minute, as the real one does.',
 '406': 'Only the real 14:50 back calls at Víceměřice, ÚSP.',
 '430 Ohrozim': 'The way back calls at Mostkovice, VOP as the real 14:13 does.',
 '449': '', '935': 'The 11:40 is typed because its bus runs the 12:48 back. It repeats at 19:40, when no real bus runs.',
 '931 Zlín': '', '932 Pivín': 'The bus turns at Pivín in a minute, as the real one does.',
 '932 Skalka': 'Back from Unčice to Němčice the real trips are numbered 933.',
 '934 Němčice': 'The bus turns at Nezamyslice in a minute, as the real one does.',
 'MHD Prostějov 2': 'The bus is always on the road, with 2 minutes at each end.',
 '780853': 'The timetable repeats every eight hours and one round takes longer, so it needs 2 coaches (really one).'}
LOOPS_406 = ('Every 240, {n}, four rows: Otaslavice, pošta {t0} by Brodek and Dobromilice to Nezamyslice, ZŠ, {r0} minutes; Nezamyslice {t1} back by Víceměřice, ÚSP, as the real 14:50, {r1} minutes; Otaslavice {t2} out again, {r2} minutes; '
  'Nezamyslice {t3} back by Brodek, Ondratice and Sněhotice, {r3} minutes.')
LOOPS = {   # lines whose rows are loops, or more than there and back: {n} buses, {t0} the departures and {r0} the minutes of the first row, and so on
 '433': 'Every 480, {n}, three rows with one time each: Protivanov, ZŠ {t0} and {t1} round Bousín, Drahany, Otinoves and Niva back to ZŠ, {r0} minutes; ZŠ {t2} the other way round, by Niva first, {r2} minutes. The 14:15 really starts '
        'at Protivanov at 14:20, and the 12:45 and 15:26 end there.',
 '406': LOOPS_406,
 '409': 'Every 160, {n}, four rows, two roads by turns: Prostějov, bus station {t0} by Určice, Dětkovice and Vranovice to Otaslavice, {r0} minutes; Otaslavice {t1} back straight, {r1} minutes; Prostějov {t2} by Kelčice, Dobrochov, Kobeřice and Brodek '
        'to Otaslavice, {r2} minutes; Otaslavice {t3} back straight, {r3} minutes.',
 '437': 'Every 240, {n}, four rows: Prostějov, bus station {t0} by Lutotín, Bílovice, Ptení and Stražisko to Konice, {r0} minutes; Konice {t1} back straight, {r1} minutes; Prostějov {t2} straight by Ptení and Stražisko, {r2} minutes; Konice {t3} back, {r3} minutes. '
        'Lutotín and Bílovice have no other bus in the afternoon; really only the 12:50 goes there.',
 '443': 'Every 480, {n}, three rows with one time each, the real loops: Konice, bus station {t0} by Skřípov first, then Brodek, Suchdol and Runářov, {r0} minutes; {t1} by Runářov first, and by Brodek, Lhota, {r1} minutes; {t2} by Runářov first, {r2} minutes.',
 '444': 'Every 480, {n}, four rows with one time each, all real: Konice, bus station {t0} round Runářov, Suchdol, Brodek and Skřípov, {r0} minutes; {t1} round Skřípov, Brodek, Suchdol, Lipová and Runářov, {r1} minutes; {t2} by Skřípov and Horní Štěpánov, Pohora to '
        'Horní Štěpánov, točna, {r2} minutes; {t3} back to Konice, {r3} minutes.',
 '444 + 445': 'Every 480, {n}, three rows with one time each, all real: Konice, bus station {t0} straight to Skřípov, LINAPLAST (numbered 444), {r0} minutes; LINAPLAST {t1} by Šubířov and Dzbel to Konice, {r1} minutes; Konice {t2} by Dzbel to Šubířov and back to Konice, {r2} minutes.',
 '446': 'Every 480, {n}, four rows with one time each: Konice, bus station {t0} by Konice, ZŠ and Ladín to Kladky, ZŠ, {r0} minutes; Kladky {t1} back, {r1} minutes; Konice {t2} by Kladky to Vysoká, {r2} minutes; Vysoká {t3} back to Konice, {r3} minutes, at Kladky at 16:02.',
 '448': 'Every 480, {n}: Konice, bus station {t0} by Štarnov, Nová Dědina and Budětsko back to Konice, {r0} minutes; {t1} the other way round, by Konice, ZŠ and Budětsko first, {r1} minutes.',
 '449': 'Every 480, {n}, four rows with one time each: Ptení, ZŠ {t0} to Stínava ({r0} minutes), {t1} back ({r1} minutes), {t2} to Lipová, točna ({r2} minutes), {t3} back ({r3} minutes).',
 'MHD Prostějov 32 OC': 'Every 480, {n}, four rows with one time each, all real: bus station {t0} by sídliště Edvarda Beneše and nemocnice to Plumlovská OC, {r0} minutes; {t1} back, {r1} minutes; bus station {t2} the same way, but by Arkáda, {r2} minutes; {t3} back by Arkáda, {r3} minutes.'}
GEN = ('točna', 'ZŠ', 'náměstí', 'pošta', 'bus station', 'railway station', 'Sigma', 'restaurace', 'nákupní středisko', 'hasičská zbrojnice', 'obecní úřad')
def end(z):
    """the short name of a far end, for its second mention: Podivice, Maleny, Ospělov; the town where the stop has a general name; Olomouc and the town lines in full"""
    z = sh(z); a, _, b = z.partition(', ')
    if a == 'Prostějov' and b not in GEN: return b
    if a in ('Olomouc', 'Konice') or not b: return z
    if a == 'Plumlov': return b
    return a if b in GEN or a in ('Raková u Konice', 'Myslejovice') else b
def why(name, every, legs):
    n = need(every, legs)
    if name in LOOPS:
        f = {'n': bus(n)}
        for i, g in enumerate(legs): f[f't{i}'] = mins(every, g) if every < 480 else lst(hm(tmin(z) - g.get('knot_rt', 0)) for z in (g.get('at') or g['knot_at'])); f[f'r{i}'] = g['rt']
        return LOOPS[name].format(**f)
    a, b = legs; v, back = VIA[name]; x = EXTRA.get(name, ''); town = name.startswith('MHD')
    f = lambda z: end(z) if town and z != PV_ else 'bus station' if town else sh(z)
    if every == 480: ta, tb = (lst(hm(tmin(z) - g.get('knot_rt', 0)) for z in (g.get('at') or g['knot_at'])) for g in legs)
    else: ta, tb = mins(every, a), mins(every, b)
    t = f'Every {every}, {bus(n)}: {f(a["fr"])} {ta} – {v} – {f(a["to"])}, {a["rt"]} minutes; {f(a["to"]) if town else end(a["to"])} {tb} back{back}, {b["rt"]} minutes.'
    return (t + ' ' + x).strip()
# ------------------------------------------------------------------------------------------------ notes
N = {}
N['400'] = (f"Prostějov – Olšany – Olomouc every 45 minutes, on two lines that take turns: 400 straight to Tržnice plocha, 400 Bystročice out through Bystročice and on to the bus station. Every bus back runs straight. "
  f"Simplified: the real buses leave at uneven minutes, {w(R('400', PV_, 'Olomouc, Tržnice'))} from Prostějov to Olomouc between 12:00 and 20:00, four of them by Bystročice, and {w(R('400', 'Olomouc, Tržnice', PV_))} back. The short trips have no line of their own (Olomouc 12:05 to Olšany, Prostějov 14:45 to Lutín, Lutín 14:15 and 15:15 to Prostějov, and Olšany 15:05 to Olomouc and 15:07 to Prostějov): 400 stops at Olšany, and between Lutín and Prostějov 401 and 412 run. "
  "Licence 891400 (VOJTILA TRANS) runs some of the trips.")
N['401'] = (f"Prostějov – Smržice – Čelechovice – Slatinice – Lutín, Sigma every hour, at :30 from both ends. Simplified: {w(R('401', PV_))} real buses each way at uneven minutes, two of them only between Prostějov and Čelechovice, Světničky.")
N['402'] = (f"Prostějov – Držovice every hour, there and back in half an hour. {w(R('402', PV_)).capitalize()} real buses each way, most of them within 15 minutes of these; the 14:50 from Prostějov also calls at sídliště Edvarda Beneše.")
N['412'] = ("Prostějov – Biskupice – Vrbátky – Olšany – Lutín, Sigma every 80 minutes, one bus that is always on the road. Simplified: the real buses run in pieces: three from Prostějov, three back to it, and between Biskupice and Olšany six trips each way. "
  "The 13:40 and the 14:35 from Prostějov really miss Biskupice.")
N['404'] = ("Prostějov – Tovačov – Přerov, three trips each way at their real minutes, on two lines: 404 out by Bedihošť and Hrubčice, 404 Biskupice at 14:15 by Kralice and Biskupice. The three real buses each take a road of their own. Between Prostějov and Tovačov 405 runs too.")
N['405'] = (f"Prostějov – Kralice – Hrubčice – Tovačov – Oplocany every 80 to 100 minutes, by turns by Mubea (405) and by Bedihošť, ZŠ (405 Bedihošť); every bus back runs by Mubea, those of 405 Bedihošť also by Hrubčice, Otonovice, where the real 14:11 starts. Simplified: {w(R('405', PV_))} real buses each way at uneven minutes, two of the five out by Bedihošť (13:45 and 14:55); some turn at Tovačov or Hrubčice, and the 16:00 from Oplocany comes back by Biskupice.")
N['406'] = "Otaslavice – Brodek – Dobromilice – Nezamyslice every two hours; every second bus back goes round by Ondratice and Sněhotice. Simplified: four real buses each way. The 16:30 from Nezamyslice goes round by Ondratice; the 13:25 ends at Brodek, and the 14:07 of 408 from there to Ondratice, Sněhotice and Otaslavice is probably the same bus. The real 12:55 from Otaslavice is probably the bus that comes from Prostějov as 409."
N['408'] = ("Prostějov – Otaslavice – Brodek – Podivice every two hours, at the minutes of the real 14:40, 16:40 and 18:40 out and the 15:40 back. Left off: two trips from Brodek, the school round at 13:10 by Želeč, Ondratice and Sněhotice to Otaslavice, and the 14:07 by Otaslavice to Prostějov; "
  "every second 406 from Nezamyslice runs through Ondratice and Sněhotice in their place.")
N['409'] = (f"Prostějov – Otaslavice every 80 minutes, by turns by Určice and by Dobrochov, Kobeřice and Brodek; every bus back runs straight. The 12:25 and the 16:20 out and the 17:05 back are real minutes; the real 12:25 runs straight by Kelčice. Simplified: really seven buses go out, three by Určice, one straight and three by Dobrochov (two of them end at Brodek), and {w(R('409', 'Otaslavice', PV_))} come back; "
  "the 12:25 probably goes on from Otaslavice as 406 at 12:55.")
N['410'] = ("Prostějov – Určice – Myslejovice, Kobylničky every hour, at :50 from Prostějov and :40 back, as most real buses. Really none leaves Prostějov between 16:45 and 18:45 or Kobylničky between 12:45 and 14:00 and after 17:40. "
  "The 14:50 and the 16:45 miss Dětkovice, and the 14:50 calls at Myslejovice, točna.")
N['957'] = ("Prostějov – Brodek – Drysice – Vyškov every hour, at :45 from Prostějov and :47 from Vyškov; from 13:43 to 18:47 the real buses leave within ten minutes of these. Two of them (13:47 and 17:57 from Vyškov) miss Želeč. The short trips of 957 at the Vyškov end are on Vyškovsko.")
N['430'] = (f"Prostějov – Prostějovičky every hour, by turns through Plumlov (430) and through Ohrozim (430 Ohrozim), as the real buses do. Simplified: {w(R('430', PV_))} real buses from Prostějov and {w(R('430', 'Prostějovičky, točna'))} from Prostějovičky at uneven minutes; the 16:54 and the 19:45 from Prostějovičky "
  "only go to Žárovice, where 431 and 961 stop.")
N['431'] = ("Prostějov – Plumlov – Drahany – Rozstání, Baldovec every 90 minutes, and one round by Nové Sady (431 Nové Sady). The 13:40, 15:10 and 16:40 from Prostějov and the 15:00 and 16:30 back are real minutes. "
  f"Really {w(R('431', PV_))} buses go out and {w(R('431', 'Rozstání, Baldovec, točna'))} come back in the afternoon; the 18:45 is followed at Baldovec by a 433 to Protivanov (19:55).")
N['433'] = "Loops from Protivanov through Bousín, Drahany, Otinoves and Niva, three on a workday afternoon, at their real minutes. The evening trip from Rozstání (19:55) is left off."
N['434'] = (f"Prostějov – Ohrozim – Vícov – Holubice – Lipová – Protivanov every 90 minutes. Simplified: {w(R('434', PV_))} real buses out at uneven minutes and {w(R('434', 'Lipová, točna', PV_))} back from Lipová; some start or end at Lipová or Buková, and the 12:15 goes by Plumlov, Ohrozimská and Ptení. "
  "Two more start at Plumlov, Ohrozimská (13:29 and 17:11), a minute or less after a 961 from Hamry or Protivanov gets there, probably the same bus. They are left off: this line and 430 Ohrozim stop there.")
N['435'] = "Lipová – Suchdol – Brodek u Konice – Horní Štěpánov, two school-time trips each way at their real minutes: one bus runs straight (435), the other through Skřípov (435 Skřípov)."
N['961'] = (f"Prostějov – Plumlov – Protivanov every hour, by turns to Protivanov (961) and on to Boskovice (961 Boskovice and 961 Benešov, which come back on two roads), and the three school rounds to Hamry, točna at their real minutes (961 Hamry). Simplified: {w(R('961', PV_))} real buses leave Prostějov: seven to Protivanov, one of them on to Boskovice, and three to Hamry, točna; one of those, the 13:45, runs on to Vícov and comes back from there (14:20). "
  "The 14:40 and the 15:45 to Protivanov miss Žárovice and Hamry. The 15:08 school loop from Protivanov to Buková is left off, 434 runs there. The 961 of Blanensko runs on this road too: once to Prostějov and back (17:35, ten minutes before the 17:45), and more often beyond Protivanov.")
N['436'] = "Prostějov – Kostelec – Ptení – Suchdol – Horní Štěpánov every 90 minutes; the 15:15 from Prostějov and the 12:30 and 18:30 from Horní Štěpánov are real minutes. Simplified: four real buses each way at uneven minutes. The 14:40 from Prostějov really misses Lešany and Zdětín."
N['437'] = (f"Prostějov – Kostelec – Ptení – Stražisko every hour, by turns to Konice (437) and to Stražisko, Maleny (437 Maleny). The 13:40 and the 15:40 to Konice and the 16:35 back are real minutes. Simplified: {w(R('437', PV_))} real buses leave Prostějov between 12:50 and 16:10 and none later, some only to Ptení; {w(R('437', 'Ptení', PV_))} come back. 436 runs on the same road as far as Ptení.")
N['438'] = ("Prostějov – Kostelec – Přemyslovice – Konice every hour, at :40 from Prostějov and :44 from Konice; most real buses leave within ten minutes of these. Simplified: five real buses out and six back; the 15:30 and the 18:55 out and the 19:35 back only run between Prostějov and Přemyslovice, and the 14:40 goes on from Konice to Březsko (447 Březsko). The 11:50 from Prostějov and the 12:50 from Konice go by Nová Dědina, čekárna and ZŠ, where 439 Lutín and 448 stop.")
N['439'] = (f"Konice – Olomouc on two roads: 439 by Laškov, Těšetice and Ústín every 160 minutes, 439 Lutín by Přemyslovice, Čechy pod Kosířem, Luběnice and Lutín every two hours. Simplified: the {R('439')} real afternoon trips run on many roads; five go to Olomouc and five come from there. "
  "The short trips (Přemyslovice 13:00, Lutín 14:35, Čechy pod Kosířem 15:05 and 16:02, Konice 16:20, Pěnčín 17:00) lie on these two roads and those of 440 and 442.")
N['440'] = (f"Prostějov – Kostelec – Pěnčín – Laškov – Konice – Kladky every 90 minutes. Simplified: {w(R('440', PV_))} real buses leave Prostějov, four of them for Kladky, and three come back; one more leaves Kladky at 20:10. Between Prostějov and Budětsko there are five buses here for the real six: the 13:45 has no slot. 440 runs at 13:13 and 14:43, 438 to Konice at 13:40 and 441 to Laškov at 14:00. Half of the real buses out go by Laškov, čekárna, the others straight.")
N['441'] = ("Prostějov – Kostelec – Pěnčín – Raková – Polomí – Luká every 90 minutes; the 12:30, the 17:00 and the 13:38 back are real minutes. Simplified: really only the 12:30 and the 13:38 run to Luká, the others end at Polomí (the 19:40 at Bohuslavice). Licence 781441 (FTL) has one short round to Čechy pod Kosířem (15:40, back 16:10); it has no line of its own.")
N['442'] = ("Raková – Bohuslavice – Laškov – Pěnčín – Těšetice – Olomouc every 90 minutes; the 12:32 from Raková and the 18:30 from Olomouc are real minutes. Simplified: really three buses go to Olomouc and four come back; the 12:32 misses Bohuslavice, and the 15:00 from Olomouc goes by Hačky.")
N['443'] = "Three loops from Konice through Runářov, Suchdol, Brodek and Skřípov at their real minutes. The two loops numbered 444 are on its own card."
N['444'] = "The real afternoon of 444 from Konice: a loop by Runářov at 12:20, a loop by Lipová at 14:35, the only direct bus between Konice and Lipová, and a round to Horní Štěpánov (16:35, back 17:46). The 13:45 to Skřípov, LINAPLAST is on card 445."
N['445'] = "The shift buses of Skřípov, LINAPLAST and a round to Šubířov, at their real minutes: Konice 13:45, numbered 444, to LINAPLAST; 14:05 as 445 back by Šubířov; 15:05 to Šubířov and back to Konice. Between Konice and Šubířov 935 runs too."
N['446'] = "Konice – Ladín – Kladky, two rounds at their real minutes, one of them on to Vysoká. The real bus leaves Vysoká at 15:18 and stands at Kladky, ZŠ until 16:02; here it leaves Vysoká at 15:55. The 13:51 from Kladky to Na srdéčku is left off: 440 runs there."
N['447'] = "Two short lines from Konice, most of them at their real minutes: 447 to Hvozd and Ospělov, 447 Březsko to Březsko. One more real round, to Hvozd and back (12:30, back 12:55), is left off: 440 runs to Hvozd."
N['448'] = "Two school loops from Konice through Nová Dědina and Budětsko at their real minutes. The other trips of 448, between Konice, Raková, Bohuslavice, Polomí and Luká (12:13 to 13:00, and 17:15 from Konice), are left off: 301, 441 and 442 run there."
N['449'] = "The school bus of Ptení at its Monday, Thursday and Friday times. On Tuesday and Wednesday the same four trips leave at 15:00, 15:07, 15:15 and 15:34."
N['935'] = "Konice – Dzbel – Šubířov – Jevíčko, the real afternoon trips."
N['301'] = ("Konice – Raková – Bohuslavice – Luká – Hvozd every two hours with one bus; the 12:50 from Hvozd is a real minute. The line also stands for the trips of 448 on this road. Simplified: really three buses go out (13:40, 14:21 and 17:15, the last as 448) and three come back, two of them from Luká; only the 12:50 starts at Hvozd. "
  "The 13:40 probably goes on from Luká as 304 to Litovel. Left off: the 12:35 from Konice to Hvozd, where 440 runs, a second bus from Hvozd at 12:50, straight to Luká (12:55), and the 14:24 from Litovel to Kladky (304 on Olomoucko, 440).")
N['931'] = ("Prostějov – Kojetín every 90 minutes, and one bus to Zlín and back. The 16:50 from Prostějov is a real minute. Simplified: four real buses each way between Prostějov and Kojetín, one of them to Zlín and two from it. The 11:30 from Zlín (Kroměříž 12:30, Prostějov 13:27) is no through bus here: 150 leaves Zlín at 11:25, the 931 of the Kroměřížsko page leaves Kroměříž at 12:30, and this line leaves Kojetín at 13:02. "
  "The other half of 931 (licence 771931, Kroměříž – Kojetín – Prostějov) is on the Kroměřížsko page.")
N['932'] = (f"Prostějov – Čelčice – Němčice every two hours on each of two roads, from Prostějov about an hour apart, from Němčice about 30 and 90 minutes: 932 by Bedihošť and Čehovice, 932 Skalka by Výšovice and Skalka and on to Dřínov and Unčice. 932 Pivín is two rounds between Skalka, lázně, Ivaň and Pivín. Simplified: the {R('932')} real afternoon trips run on many roads; "
  "those to Obědkovice and Tovačov (13:40, 16:05, back 14:07) are left off: 931, 404 and 405 run there. The line runs on a detour timetable until 1 December 2027.")
N['933'] = (f"Prostějov – Dobromilice – Němčice – Dřínov – Unčice every 90 minutes; with 934 there is a bus to Dobromilice every 35 to 55 minutes. Simplified: {w(R('933', PV_))} real buses out and {w(R('933', '', PV_))} back at uneven minutes. The 14:35 out and the 15:12 back go by Nezamyslice, and the 14:55 out and the 15:30 back "
  "run straight between Výšovice and Němčice. The other half of 933 (licence 771933, Morkovice – Dřínov) is on the Kroměřížsko page. The line runs on a detour timetable until 1 December 2027.")
N['934'] = (f"Prostějov – Dobromilice – Nezamyslice – Morkovice – Uhřice every 90 minutes, and two rounds between Němčice and Nezamyslice. Simplified: {w(R('934', PV_))} real buses leave Prostějov, two of them only for Vřesovice; beyond Nezamyslice other buses run to Tištín, Morkovice and Uhřice, here they run through. "
  "The real 17:35 from Němčice goes on from Nezamyslice to Tištín and Osíčany (18:06). The line runs on a detour timetable until 1 December 2027.")
N['785002'] = "Bus station – Šárka – nemocnice every 40 minutes with one bus. The eleven real buses each way leave at uneven minutes."
N['785004'] = ("Bus station – Drozdovice – Domamyslice every 24 minutes, 20 buses each way. Really sixteen go out and nineteen come back, at uneven minutes.")
N['785005'] = "Čechůvky – Vrahovice – bus station – nemocnice every 30 minutes, close to the real minutes all afternoon. The five short trips to or from the bus station (Čechůvky 15:50 and 19:03, the bus station 12:55, 15:00 and 16:26) have no line of their own; 412 also runs through Vrahovice."
N['785007'] = "The shift bus between Domamyslice and the industrial zone: 13:20 and 17:20 out, 14:20 and 18:20 back, 2 minutes from the real 13:18 and a minute from the 17:21."
N['785009'] = "Industrial zone – bus station – nemocnice every hour with one bus, at the minutes most of the shift trips keep. Simplified: the real buses run in pieces, six each way at the industrial zone and six or seven at nemocnice."
N['785011'] = "Bus station – Hřbitov – Žešov every hour with one bus. Seven real buses each way."
N['785016'] = "Domamyslice – nemocnice – Držovice, TESCO, two early-afternoon rounds at their real minutes."
N['785019'] = "Bus station – nemocnice – Krasice every 40 minutes with one bus. Eleven real buses each way; about half of them turn at nemocnice, here all go on to Krasice."
N['785021'] = f"Bus station – Šárka – Okružní – nemocnice every two hours with one bus. Four real buses out and three back."
N['785032'] = ("Bus station – Arkáda – sídliště Edvarda Beneše – nemocnice every hour, and two rounds on to the Plumlovská shopping centre at their real minutes. At 13:55 both lines leave the bus station; there is one real bus then, to the shopping centre.")
N['785041'] = "Bus station – Újezd – Domamyslice every two hours with one bus. Four real buses each way at uneven minutes; 4 runs to Domamyslice every 24 minutes."
N['785061'] = "Bus station – nemocnice – Domamyslice every 48 minutes with one bus, ten buses each way. Really ten run from nemocnice to Domamyslice, two of them only from there (14:30 and 14:54), and eight come back from Domamyslice; one more runs from nemocnice to the bus station (17:30). Most of them run between 12:00 and 16:00."
N['780853'] = "Coach HEXIBUS from Konice to the Orlické hory and Hanušovice, Monday to Thursday: Konice 10:25, Hanušovice 17:00. On Fridays and Sundays it runs other trips, some of them to Jeseník."
assert set(N) == set(D), set(N) ^ set(D)

# ------------------------------------------------------------------------------------------------ To check: what is typed against the real trips, counted
INT = [30, 40, 60, 80, 90, 120, 160, 180, 240]
def fewest(every, legs):
    """the fewest buses a there-and-back line needs at this interval, whatever its minutes"""
    a, b = legs; import math; return math.ceil((a['rt'] + b['rt'] + a['lay'] + b['lay']) / every)
def grp(xs):
    """[(stop, minute)] -> 'Prostějov 14:05 and 17:50, Olšany 15:05'"""
    o = {}
    for z, m in xs: o.setdefault(z, []).append(m)
    return '; '.join(f'{z} {lst(hm(m) for m in sorted(v))}' for z, v in o.items())
def nm1(z):
    z = sh(z); return z.split(', ')[0] if z.endswith((', bus station', ', točna', ', pošta', ', náměstí', ', ZŠ', ', restaurace', ', Sigma', ', obecní úřad')) and not z.startswith(('Olomouc', 'Plumlov', 'Protivanov', 'Pavlovice')) else z.replace('Prostějov, ', '')
OTHER = {   # another way where it isn't simply the real minutes every 480
 '440': 'every 60, 3 buses: eight each way for the six or seven real ones out and the three back.', '406': 'every 120 with one road back, the same 1 bus; Sněhotice then has four buses from Brodek for the real six.',
 '785004': 'every 30, the same 2 buses: 16 each way, fewer than the nineteen real ones back.', '785002': 'every 30, 2 buses: 16 each way.', '785005': 'every 20, 3 buses: 24 each way.', '785019': 'every 30, 2 buses: 16 each way.',
 '785061': 'every 60, the same 1 bus: 8 each way.', '785009': 'every 40, 2 buses: 12 each way.', '438': 'every 90, 1 bus: five or six each way, but most of them 15 to 40 minutes from the real buses.',
 '404': 'every 160, 1 bus: also three each way, up to 45 minutes from the real ones.', '961': '961 Hamry with two rounds (12:40 and 14:40), 1 bus fewer.',
 '933': 'every 60, 3 buses: eight each way.', '932': '932 Skalka only to Pavlovice, 1 bus fewer; Unčice then has five buses from Němčice for the seven real ones.',
 '934': 'without 934 Němčice, 1 bus fewer; no other line here then joins Nezamyslice and Němčice.', '431': 'without 431 Nové Sady, 1 bus fewer; Nové Sady then has no bus to Prostějov.',
 '441': 'every 120 only to Polomí, 1 bus: four each way for the real five.', '931': 'with the 11:30 from Zlín typed too, 1 bus more.',
 '785032': 'one line every 60 to the shopping centre, also 2 buses: eight each way instead of ten.',
 '780853': 'the way back from Hanušovice at 14:55 instead of 17:00, 1 coach.', '449': 'the Tuesday and Wednesday times (15:00, 15:07, 15:15, 15:34), the same 1 bus.'}
MORE = {'961': ' At 13:45 two buses are typed for one real one.', '931': ' The 11:30 from Zlín is no through bus.', '785032': ' At 13:55 two buses are typed for one real one.',}
HAND = {   # lines on real minutes that still differ from the timetable
 '446': ('The bus leaves Vysoká at 15:55; the real one leaves at 15:18 and waits at Kladky, ZŠ until 16:02. The 13:51 from Kladky to Na srdéčku is left off.', 'the real 15:18 from Vysoká; the bus then passes Kladky 37 minutes before the real 16:02.'),
 '447': ('The 13:46 from Konice stands for the 14:03 from Na srdéčku, and the 16:05 reaches Hvozd 14 minutes after the real bus leaves there. The round to Hvozd (12:30, back 12:55) is left off.', 'a line for that round, 1 bus more.'),
 '448': ('Only the two school loops are typed. The 12:13, 12:22 and 12:40 between Raková, Polomí and Bohuslavice, the 12:44 from Bohuslavice and the 17:15 from Konice are left off; 301 runs there every two hours.', 'a line for the 12:44 and the 17:15, 1 bus more.'),
 '935': ('Typed at the real minutes. The slot at Konice 19:40 has no real bus: the real one leaves at 11:40.', 'every 160 with the same 1 bus, up to 25 minutes from the real ones.')}
SKIP = {'433', '435', '443', '444', '445', '785007', '785016'}          # exact lines: their cards name the differences
chk = []
for L in D:
    if L in SKIP: continue
    if L in HAND: chk.append([L, *HAND[L]]); continue
    rows, tr, near, hit = look(L); ty = []; idle = []; far = []
    for s in D[L]['sims']:
        if s['every'] < 480: ty.append(f"{s['name'] if len(D[L]['sims']) > 1 else 'Typed'} every {s['every']}")
    for q, (s, g) in enumerate(rows):
        if s['every'] == 480: continue
        idle += [(nm1(g['fr']), m) for m in deps(s['every'], g) if not any(abs(m - x) <= FAR for x in hit.get(q, []))]
    for t in tr:
        b = near[id(t)]
        if b and abs(b[2]) > FAR and rows[b[1]][0]['every'] < 480: far.append((nm1(t['S'][0]), t['dep']))
    if L == '449': chk.append([L, 'The bus has one set of times on Monday, Thursday and Friday (typed) and another on Tuesday and Wednesday.', OTHER[L]]); continue
    if L == '780853': chk.append([L, 'Typed at the real 10:25 and 17:00. One coach runs both in reality; here the next round starts before it is back, so the line has 2.', OTHER[L]]); continue
    if L == '404': chk.append([L, 'Typed with the real minutes, three each way on two lines with 3 buses. The slot at Prostějov 19:25 has no real bus: the real one leaves at 11:25.', OTHER[L]]); continue
    if not far and not idle: continue
    nb = sum(need(s['every'], s['legs']) for s in D[L]['sims']); rn = real_need([t for t in tr])
    head = (ty[0] if len(ty) == 1 else lst(ty)) + '.'
    txt = head + (f' Real trips more than {FAR} minutes from a slot: {grp(far)}.' if far else '') + (f' Slots with no real bus within {FAR} minutes: {grp(idle)}.' if idle else '') + MORE.get(L, '')
    alt = OTHER.get(L) or f'the real minutes, every 480: at least {bus(rn)}' + (f' instead of {nb}.' if rn != nb else ', the same as here.')
    chk.append([L, txt, alt])
c['owner_checks'] = [[c['line_labels'].get(x[0], x[0]) if x[0] != '780853' else 'Coach 780853'] + x[1:] for x in chk]

strip = lambda g: {k: v for k, v in g.items() if k[0] != '_'}
c['lines'] = {L: dict(core=x['core'], note=N[L], sim=[dict(name=s['name'], every=s['every'], legs=[strip(g) for g in s['legs']], why=why(s['name'], s['every'], s['legs']), **({'window': s['window']} if s.get('window') else {}))
                                                          for s in x['sims']]) for L, x in D.items()}
# ------------------------------------------------------------------------------------------------ stops with no line
c['coverage_exceptions'] = {
 'Olšany u Prostějova, sokolovna': 'One trip of 400 (15:05 from Olšany). Line 411 on Olomoucko stops there all day.',
 'Bystročice, Žerůvky, kaplička': 'One trip of 400 (15:05 from Olšany). Line 411 on Olomoucko stops there all day.',
 'Myslejovice, točna': 'One trip of 410 (14:50) runs by it; Myslejovice and Kobylničky are on 410.',
 'Olomouc, Foerstrova': 'A town stop between Dvořákova and Neředín, krematorium, on one trip of 439 (14:05 from Olomouc).',
 'Laškov, Dvorek': 'One trip of 441 (13:38 from Luká); čekárna and Kandia, čekárna in Laškov are on 441 and 442.',
 'Obědkovice, U křížku': 'A second stop in Obědkovice, on four trips of 932 (to Obědkovice, to Tovačov and two back); the village is on 931.',
 'Vrchoslavice, kostel': 'A second stop in Vrchoslavice, on some trips of 933; the village is on 932 Skalka and 933.',
 'Mořice, křižovatka': 'A second stop at Mořice, on the 933 trips that take the straight road to Pavlovice; Mořice, sokolovna is on 932 Skalka and 933.',
 'Němčice nad Hanou, Novosady': 'Two trips of 933 (14:55 from Prostějov, 15:30 from Dřínov) take the straight road past it; two other stops in Němčice have 932, 933 and 934.',
 'Tištín, Trávník': 'One trip of 934 (14:45 from Nezamyslice); Tištín, náměstí is on 934.'}
for z in ('Litovel, autobusové nádraží', 'Litovel, Palackého', 'Litovel, Nasobůrky, Alibona', 'Litovel, Chudobín, pošta', 'Litovel, Nová Ves, rozcestí', 'Litovel, Savín, rozcestí', 'Slavětín, restaurace', 'Luká, Ješov, rozcestí'):
    c['coverage_exceptions'][z] = 'One trip of 301 (Litovel 14:24 to Kladky). Line 304 on Olomoucko stops there all afternoon.'
c['unmodelled'] = {
 '785001': 'Bus station – Hřbitov, three rounds between 9:45 and 12:32. All its stops are on MHD 11 and MHD 2.',
 '785103': 'The works bus to MB Tool in Prostějov has no timetable after 12 December 2026.',
 '780843 and 780848': 'Prostějov – Jedovnice and Prostějov – Olomouc – Bouzov, weekend buses of the summer season.'}
_t = {z for L in ('785011', '785002') for s in D[L]['sims'] for g in s['legs'] for z in g['stops']}; assert all(z in _t for t in T['785001'] for z in t['S']), 'MHD 1: a stop with no other line'
c['network_state'] = [['in', '932, 933 and 934: detour timetables until 1 December 2027', 'Typed as they run now. On 933 the detour leaves out Víceměřice, Jitřenka, and in the afternoon Víceměřice too; 934 serves both.'],
                      ['in', 'Timetables valid from 13 December 2026', 'Every other line runs its regular timetable.']]
sys.path.insert(0, os.path.join(PIPE, 'audit')); from history import clean_config; clean_config(c)
json.dump(c, open(P_, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
tot = sum(need(s['every'], s['legs']) for x in D.values() for s in x['sims'])
print(len(D), 'lines,', sum(len(x['sims']) for x in D.values()), 'Simutrans lines,', sum(len(s['legs']) for x in D.values() for s in x['sims']), 'rows,', tot, 'buses')
if '--texts' in os.environ.get('SHOW', ''):
    for L, x in c['lines'].items():
        print(f"\n[{L}] {x['note']}")
        for s in x['sim']: print(f"   {s['name']}: {s['why']}")
    print(); [print(o) for o in c['owner_checks']]
