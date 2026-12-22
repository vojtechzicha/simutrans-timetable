"""config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state of the Pardubicko sheet. The rows and minutes are in design.py, the counts used in the texts in facts.py:
this file holds the words. Minutes, running times, buses and numbers of trips are worked out here from the design and the real trips. Edit and rerun scripts/run.py."""
import json, math, sys
from design import *
from facts import look, dep, real_need, cand, FAR, IN
c = json.load(open(P_, encoding='utf-8'))
NUM = 'no one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen'.split()
w = lambda n: NUM[n] if n < len(NUM) else str(n)
W = lambda n: w(n).capitalize()
bus = lambda n: f'{n} bus' + ('es' if n != 1 else '')
def lst(xs, last=' and '): xs = list(xs); return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + last + xs[-1]
def sh(z): return z.replace('Terminál HD', 'Terminál HD').replace('autobusové nádraží', 'bus station').replace('autobusová stanice', 'bus station').replace('BUS terminál', 'bus terminal').replace('železniční stanice', 'railway station')
END = {'Pardubice, Hlavní nádraží': 'Pardubice', 'Hradec Králové, Terminál HD': 'Hradec Králové', 'Holice, autobusové nádraží': 'Holice', 'Horní Jelení, náměstí': 'Horní Jelení', 'Chrudim, autobusová stanice': 'Chrudim',
       'Chlumec nad Cidlinou, železniční stanice': 'Chlumec', 'Lázně Bohdaneč, autobusové nádraží': 'Lázně Bohdaneč', 'Rohovládova Bělá, BUS terminál': 'Rohovládova Bělá', 'Vysoké Mýto, autobusové nádraží': 'Vysoké Mýto',
       'Heřmanův Městec, náměstí': 'Heřmanův Městec', 'Chrast, náměstí': 'Chrast', 'Dašice, náměstí': 'Dašice', 'Choceň, železniční stanice': 'Choceň', 'Rychnov nad Kněžnou, nemocnice': 'Rychnov', 'Vysoké Chvojno, Soběslavova': 'Vysoké Chvojno',
       'Praha, ÚAN Florenc': 'Praha', 'Poběžovice u Holic, točna': 'Poběžovice', 'Dobřenice, bytovky': 'Dobřenice', 'Čeperka, obecní úřad': 'Čeperka', 'Syrovátka, železniční stanice Dobřenice': 'Syrovátka', 'Rybitví, Uma': 'Rybitví'}
end = lambda z: END.get(z) or sh(z)
def mins(every, sl):
    """the departures of a row, as the cards say them"""
    d = dep(every, sl)
    if every <= 30: return lst(f':{m % 60:02d}' for m in sorted({m % 60 for m in d}))
    if every == 60: return f':{d[0] % 60:02d}'
    if every == 120: return f':{d[0] % 60:02d} in {"even" if d[0] // 60 % 2 == 0 else "odd"} hours'
    return lst(hm(m) for m in d)
def R(L, fr='', to='', notto=''):
    """the real trips of line L that pass fr between 12:00 and 20:00 and later to (by default: that leave their first stop then)"""
    n = 0
    for t in T[L]:
        i = next((k for k, s in enumerate(t['S']) if fr in s), None) if fr else 0
        if i is None or not IN(t['times'][i]) or i == len(t['S']) - 1: continue
        if to and not any(to in s for s in t['S'][i + 1:]) or notto and any(notto in s for s in t['S'][i + 1:]): continue
        n += 1
    return n
# ------------------------------------------------------------------------------------------------ the road of each row there and back: (out, back)
VIA = {
 '600': ('Hrobice – Opatovice – Březhrad', 'the same way'), '601': ('Ráby – Kunětice – Dříteč – Bohumileč – Borek – Vysoká nad Labem', 'the same way'),
 '602': ('Staré Hradiště – Stéblová – Staré Ždánice – Osice – Syrovátka', 'the same way'), '617': ('Libišany – Opatovice', 'the same way'), '700': ('Mikulovice', 'the same way'),
 '701': ('Mikulovice – Ostřešany – Nemošice', 'the same way'), '716': ('Mikulovice – Pardubice, Masarykovo náměstí – Semtín', 'the same way'),
 '200': ('Sezemice – Holice – Borohrádek – Kostelec nad Orlicí – Vamberk', 'the same way'), '610': ('Sezemice – Časy – Holice – Ostřetín', 'through Ostřetín, Holice, Choteč and Sezemice'),
 '610 Holice': ('Sezemice – Choteč – Dolní Ředice', 'through Časy'), '603': ('Sezemice – Lukovna – Dražkov – Rokytno – Bohumileč – Borek – Býšť – Chvojenec', 'through Býšť, Borek, Bohumileč, Dražkov and Lukovna'),
 '603 Bělečko': ('Sezemice – Choteč, odbočka – Rokytno – Býšť – Hoděšovice', 'through Býšť, Rokytno, Choteč, odbočka and Sezemice'),
 '650': ('Dolní Roveň – Holice – Vysoké Chvojno – Býšť – Nový Hradec Králové', 'the same way and through Prachovice'), '650 Bělečko': ('Vysoké Chvojno – Býšť – Bělečko – Hoděšovice', 'straight through Býšť and Vysoké Chvojno'),
 '609': ('Dašice – Prachovice – Dolní Roveň – Jaroslav', 'the same way without Prachovice'),  '611': ('Ostřetín – Jaroslav – Zámrsk', 'the same way'),
 '612 Koudelka': ('Staré Holice', 'the same way'), '613': ('Podlesí', 'the same way'), '614': ('Jaroslav – Týnišťko – Radhošť', 'straight, by Jaroslav'), '615': ('Horní Jelení – Újezd u Chocně – Běstovice', 'the same way'),
 '616': ('Roveňsko – Dolní Roveň – Uhersko', 'the same way without Roveňsko'), '616 Čeradice': ('Dolní Roveň – Uhersko', 'the same way'), '607': ('Lázně Bohdaneč – Křičeň – Rohovládova Bělá – Vápno', 'the same way without Křičeň'),
 '635': ('Přelovice – Rohovládova Bělá – Dobřenice', 'the same way'), '620': ('Břehy – Přelovice – Živanice – Lázně Bohdaneč – Staré Ždánice', 'the same way without Přelovice'),
 '620 Lohenice': ('Lohenice – Mělice – Živanice – Lázně Bohdaneč – Staré Ždánice', 'through Živanice, Přelovice and Břehy'), '620 Mělice': ('Lohenice', 'the same way'),
 '628': ('Břehy – Sopřeč – Žáravice – Vyšehněvice', 'through Vlčí Habřina, Sopřeč and Břehy'), '605': ('Staré Jesenčany – Choltice – Svojšice – Lipoltice', 'straight, through Lipoltice, Choltice and Barchov'),
 '605 Heřmanův Městec': ('Staré Jesenčany – Choltice – Svojšice – Stojice', 'through Stojice, Choltice, Jeníkovice and Barchov'), '621 Bílé Vchynice': ('Semín – Kladruby – Tetov – Hlavečník', 'through Tetov, Újezd u Přelouče, Kladruby and Semín'),
 '621 Labské Chrčice': ('Semín – Kladruby – Řečany – Selmice', 'through Selmice, Řečany, Kladruby and Semín'), '622': ('Strašov – Vápno – Přepychy – Újezd u Přelouče', 'the same way'), '622 Káranice': ('Nové Město – Stará Voda – Chudeřice', 'the same way'),
 '623': ('Zdechovice – Morašice – Chvaletice', 'through Chvaletice and Zdechovice'), '623 Staré Čívice': ('Chvaletice – Morašice – Zdechovice – Přelouč', 'through Přelouč, Zdechovice, Morašice, Chvaletice and Kojice'),
 '000174': ('Hradec Králové', 'the same way')}
EXTRA = {
 '617': 'The 15:10 passes Opatovice, obecní úřad at 15:35 and the 15:46 leaves it at 15:52, as the real bus does.', '614': 'At Sedlíšťka the bus turns in the same minute, as in the timetable.',
 '620 Mělice': 'At Mělice the bus turns in a minute or less, as in the timetable.', '650': 'The bus stands at Hradec Králové for an hour and forty minutes.',
 '000174': 'The coach turns at Praha at once, as in the timetable; the afternoon repeats are 14:00 and 16:30.'}
WHOLE = {   # lines with loops or more than two rows: the whole sentence, {n} buses
 '603 Bukovina': 'Every 480, {n}, four rows with one time each: Sezemice, zámostí 13:10 to Bukovina (15 minutes), 13:27 back to Sezemice, pošta (12 minutes), Sezemice, Havlíčkova 13:40 through Bukovina and Borek to Býšť, škola (28 minutes), 14:11 back through Borek and Dražkov (25 minutes).',
 '680': 'Every 60, {n}: Sezemice, pošta :40 – Koloděje – Veská – Počaply – Sezemice, pošta, one way round, {rt0} minutes. One row.',
 '608': 'Every 120, {n}, four rows with one time each: Pardubice :10 in even hours through Úhřetice, Stíčany, Zájezdec and Rosice to Chrast ({rt0} minutes), :50 in odd hours back through Dolní Bezděkov and Úhřetice ({rt1} minutes), Pardubice :10 in odd hours through Dolní Bezděkov ({rt2} minutes), Chrast :50 in even hours back through Rosice, Zájezdec and Stíčany ({rt3} minutes).',
 '612': 'Every 480, {n}, four rows with one time each: Holice 13:46 through Borohrádek, Zdelov and Čermná to Horní Jelení ({rt0} minutes), 15:00 back as 615 ({rt1} minutes), Holice 15:46 to Borohrádek, railway station ({rt2} minutes), 16:22 back ({rt3} minutes).',
 '624': 'Every 480, {n}, four rows with one time each: Přelouč 13:50 to Brloh, Benešovice (6 minutes), 13:57 back (8 minutes), 15:00 to Valy, Veselská (12 minutes), 15:12 back to the railway station (5 minutes). At both ends the bus turns in a minute or less, as in the timetable.',
 '625': 'Every 120, {n}, two loops from the railway station: :25 in even hours through Lipiny, Jankovice, Litošice, Sovolusky, Podhořany, Urbanice, Pelechov and Brloh, {rt0} minutes; :25 in odd hours through Brloh, Lipoltice, Podhořany, Semtěš, Litošice and Jankovice, {rt1} minutes.',
 '625 Semtěš': 'Every 480, {n}, four rows with one time each: the railway station 12:56 to Urbanice ({rt0} minutes), 13:17 back to Jaselská through Pelechov ({rt1} minutes), Jaselská 14:10 to Semtěš ({rt2} minutes), 14:40 back ({rt3} minutes). At both ends the bus turns in a minute or less, as in the timetable.',
 '625 Lipoltice': 'Every 480, {n}, three rows with one time each: Jaselská 14:22 round through Brloh, Lipoltice, Podhořany, Sovolusky and Pelechov to the railway station ({rt0} minutes), the railway station 15:25 through Brloh and Pelechov to Lipoltice ({rt1} minutes), 15:42 back through Poběžovice and Jedousov, Loděnice ({rt2} minutes).',
 '627': 'Every 160, {n}, four rows with one time each: Přelouč 14:26 through Jedousov to Heřmanův Městec ({rt0} minutes), 15:14 back through Veselí ({rt1} minutes), 16:01 out through Veselí ({rt2} minutes), 16:33 back through Jedousov ({rt3} minutes).',
 'MHD Přelouč': 'Every 60, {n}, three rows: the railway station :08 to Lipiny ({rt0} minutes), Lipiny :25 through the railway station to Štěpánov ({rt1} minutes), Štěpánov :46 to the railway station and round the centre ({rt2} minutes). The bus is always on the road, with 2 or 3 minutes at each end.'}
def why(s):
    n = need(s['every'], s['legs']); G = s['legs']
    if s['name'] in WHOLE: return WHOLE[s['name']].format(n=bus(n), **{f'rt{i}': g['rt'] for i, g in enumerate(G)})
    a, b = G; sa, sb = slots(s['every'], G); out, back = VIA[s['name']]
    at = lambda g, sl: lst(g.get('at') or [hm(tmin(z) - g['knot_rt']) for z in g['knot_at']]) if s['every'] == 480 else mins(s['every'], sl)
    t = f"Every {s['every']}, {bus(n)}: {sh(a['fr'])} {at(a, sa)} – {out} – {sh(a['to'])}, {a['rt']} minutes; {end(b['fr'])} {at(b, sb)} back {back}, {b['rt']} minutes."
    return (t + ' ' + EXTRA.get(s['name'], '')).strip()
def jas(L):
    """the school-time trips that start or end at Přelouč, Jaselská, one stop beyond the railway station, where no row of the line calls"""
    J = 'Přelouč, Jaselská'; a = [hm(t['dep']) for t in T[L] if IN(t['dep']) and t['S'][0] == J]; e = [t for t in T[L] if IN(t['dep']) and t['S'][-1] == J]
    assert not any(J in g['stops'] for s in D[L]['sims'] for g in s['legs']) and len({t['S'][0] for t in e}) <= 1
    b = lst(hm(t['dep']) for t in e) + ' from ' + end(e[0]['S'][0]) if e else ''; s = 's' if len(e) == 1 else ''
    x = f"the {lst(a)} really start{'s' if len(a) == 1 else ''} at Přelouč, Jaselská" if a else ''; y = '' if not e else f"the {b} end{s} there" if a else f"the {b} really end{s} at Přelouč, Jaselská"
    z = ' and '.join(v for v in (x, y) if v); return z[0].upper() + z[1:] + ', one stop beyond the railway station.'
# ------------------------------------------------------------------------------------------------ notes
N = {}
N['600'] = ("Pardubice – Hrobice – Opatovice – Hradec Králové every hour, at :35 from Pardubice and :40 from Hradec Králové, as most real buses. The 16:35 from Pardubice stands for the real 16:50. More real buses leave Pardubice at 14:05 and Hradec Králové at 14:10 and 15:10; "
  "the 14:05 and the 17:35 take the faster road without Březhrad and Pohřebačka.")
N['601'] = (f"Pardubice – Kunětice – Dříteč – Borek – Vysoká nad Labem – Hradec Králové every hour, at the real :35 from Pardubice. Simplified: {w(R('601', 'Pardubice, Hlavní'))} real buses leave Pardubice and {w(R('601', 'Terminál HD'))} Hradec Králové; the 14:45 and the 15:45 from there are real minutes, the others leave 10 to 20 minutes earlier. "
  "The first three from Pardubice and four of those back miss Bohumileč, Újezd and the golf resort. The 13:35 and the 15:35 go through Ohrazenice, where city lines 13, 17 and 30 run.")
N['602'] = (f"Pardubice – Stéblová – Staré Ždánice – Dobřenice every two hours with one bus. Simplified: {w(R('602', 'Pardubice, Hlavní'))} real buses leave Pardubice between 12:00 and 20:00 at uneven minutes. The 15:16 and the 17:10 end at Syrovátka, where 635 goes on, and the 18:45 at Stéblová. The 13:40 goes through Ohrazenice, where city lines 13, 17 and 30 run.")
N['617'] = "Hradec Králové – Libišany – Opatovice – Čeperka, two round trips at their real minutes. The 15:10 really ends at Opatovice, obecní úřad and the bus waits there; here it goes on to Čeperka and back in that time."
N['700'] = (f"Pardubice – Mikulovice – Chrudim every 20 minutes. Simplified: {w(R('700', 'Pardubice, Hlavní'))} real buses each way, every 15 to 20 minutes from Pardubice between 13:00 and 14:00 and between 15:10 and 16:10, about every half hour later. "
  "The 13:30, 15:10, 15:30, 15:50 and 16:10 from Pardubice and the 16:20 and 16:40 from Chrudim are real minutes. Every 30 would be one bus short each way.")
N['701'] = "Chrudim – Ostřešany – Nemošice – Pardubice, zdravotnická škola, two round trips in the afternoon at their real minutes."
N['716'] = "Chrudim – Pardubice – Semtín – Rybitví, Uma, one round trip in the afternoon at its real minutes; the other one is in the morning."
N['200'] = ("Pardubice – Holice – Borohrádek – Kostelec nad Orlicí – Rychnov nad Kněžnou every two hours, run by CAR - TOUR (650200) and Transdev (661200) in turn; the real buses leave within seven minutes of these times. Left off: the 17:02 from Rychnov, which ends at Borohrádek. "
  "Five buses run from Rychnov to Borohrádek between 12:00 and 20:00 and four the other way. The 14:07 misses Borohrádek, railway station and the 18:07 ends at Rychnov, střed.")
N['610'] = (f"Pardubice – Sezemice – Holice – Horní Jelení on two lines, as the real buses run: 610 leaves Pardubice every hour at :32 through Časy and comes back through Choteč, 610 Holice leaves in odd hours at :02 through Choteč and comes back through Časy. With 200 in even hours there is a bus to Holice about every half hour. "
  f"Simplified: {w(R('610', 'Pardubice, Hlavní'))} real buses leave Pardubice, {w(R('610', 'Pardubice, Hlavní', 'Horní Jelení, náměstí'))} of them for Horní Jelení, and {w(R('610', 'Holice, autobusové', 'Pardubice, Hlavní'))} come back, {w(R('610', 'Horní Jelení, náměstí', 'Pardubice, Hlavní'))} of them from Horní Jelení. "
  "The 13:02 and the 15:02 really go on to Horní Jelení, where 610 comes every hour.")
N['603'] = (f"Pardubice – Sezemice – Býšť every hour at :20, by turns on two roads: 603 through Lukovna, Dražkov, Rokytno and Borek to Vysoké Chvojno and back through Borek, Dražkov and Lukovna, 603 Bělečko out and back by Choteč, odbočka and Rokytno. 603 Bukovina runs the early-afternoon trips from Sezemice to Bukovina and to Býšť, škola at their real minutes. "
  f"Simplified: {w(R('603', 'Pardubice, Hlavní'))} real buses leave Pardubice, nearly each on a road of its own. The 15:20 and the 17:22 go on to Holice and no bus comes back from there in the afternoon; in the morning three come from Holice. 650 runs between Chvojenec and Holice every hour.")
N['680'] = f"Sezemice – Koloděje – Veská – Počaply – Sezemice, one way round, every hour with one bus. Simplified: {w(R('680'))} real rounds between 12:50 and 18:00, within ten minutes of these; three of them end at Sezemice, zámostí."
N['650'] = (f"Dašice – Holice – Vysoké Chvojno – Býšť – Hradec Králové. 650 runs the whole way every two hours by the straight road, 650 Bělečko between Holice and Hradec Králové in the other hours, out through Bělečko and Hoděšovice. Simplified: {w(R('650', 'Holice, autobusové', 'Býšť, hostinec'))} real buses leave Holice for Býšť, "
  f"{w(R('650', 'Holice, autobusové', 'Terminál HD'))} of them for Hradec Králové, and {w(R('650', 'Terminál HD'))} come from there. Three buses run from Holice to Dašice (13:18, 15:30 and 19:04), the 15:30 through Prachovice as here; none comes back in the afternoon, here every bus does.")
N['609'] = (f"Pardubice – Dašice – Dolní Roveň – Jaroslav – Horní Jelení every hour, at the real :35 from Pardubice. Simplified: {w(R('609', 'Pardubice, Hlavní'))} real buses leave Pardubice; the 14:40 and the 16:35 go to Horní Jelení, the others end at Jaroslav, Ostřetín or Dašice. {W(R('609', 'Horní Jelení, náměstí'))} come back from Horní Jelení. "
  "The way out goes through Prachovice, as the 13:35 and the 15:35 do. The 14:40, the 19:37 and the 16:27 back take the road by Dašice, Mrazírny.")
N['608'] = (f"Pardubice – Úhřetická Lhota – Hrochův Týnec – Chrast every hour, by turns through Stíčany and through Dolní Bezděkov, at the real :10 from Pardubice and :50 from Chrast. Each bus goes out by one road and comes back by the other. Really {w(R('608', 'Pardubice, Hlavní'))} buses out and {w(R('608', 'Chrast, náměstí'))} back; "
  "the 12:10 from Pardubice ends at Hrochův Týnec and the 19:10 from Chrast leaves at 18:50 here.")
N['611'] = ("Holice – Jaroslav – Vysoké Mýto, two round trips. The 15:16 and the 15:46 back are real. The 14:14 from Vysoké Mýto passes Jaroslav at 14:29, when the real bus to Holice starts there; the 13:45 from Holice brings the bus and has no real one. Left off: the 16:25 from Ostřetín, motorest to Holice, 9 minutes. "
  "Line 814 (Svitavsko) runs on this road too.")
N['612'] = ("Holice – Borohrádek – Zdelov – Čermná – Horní Jelení once in the afternoon, at its real minute. The bus comes back to Holice as 615 and then runs the 15:46 to Borohrádek and the 16:22 back, all real minutes. 612 Koudelka is the short midday trip to Holice, Koudelka and back, also at its real minutes.")
N['613'] = f"Holice – Podlesí – Poběžovice u Holic every hour with one bus. {W(R('613', 'Holice, autobusové'))} real buses each way between 13:15 and 17:45, all within 5 minutes of these."
N['614'] = "Horní Jelení – Jaroslav – Radhošť – Sedlíšťka and back once in the afternoon, at the real minutes; no other bus runs to Radhošť. Left off: the short trips between Jaroslav and Horní Jelení (13:57, 15:58 and 16:06), 609 runs there every hour."
N['615'] = ("Holice – Horní Jelení – Choceň every two hours with one bus; the 14:45 from Holice and the 15:35 from Choceň are real minutes. Really three buses each way between Horní Jelení and Choceň. The 15:00 from Horní Jelení to Holice is on the card of 612; the 17:34 and the 19:35 are left off, 610 runs there every hour.")
N['616'] = ("Holice – Dolní Roveň – Uhersko – Trusnov every 90 minutes; the 13:20, 14:50 and 16:20 from Holice are real minutes. 616 Čeradice is the 12:20 on to Moravany, Čeradice and back, the only bus of Čeradice. Really the 16:20 goes from Uhersko to Dašice. Left off: that last part (16:41) and the 13:18 from Uhersko, railway station to Holice.")
N['607'] = ("Pardubice – Lázně Bohdaneč – Rohovládova Bělá – Chlumec nad Cidlinou every hour, at the real :10 from Pardubice and :45 from Chlumec, run by UMBRELLA (650607) and BusLine KHK (611607). Every bus runs the whole way here; really the 13:13 from Pardubice ends at Vápno, "
  "the 16:45 from Chlumec at Rohovládova Bělá and the 18:40 at Lázně Bohdaneč. In the morning the 6:00 from Pardubice runs on from Chlumec to Nový Bydžov as 151, with the passengers on board.")
N['635'] = ("Lázně Bohdaneč – Rohovládova Bělá – Dobřenice – Syrovátka every two hours with one bus. Simplified: three real buses towards Syrovátka (12:40 and 14:36 from Lázně Bohdaneč, 16:48 from Rohovládova Bělá) and four back (13:16, 15:12, 15:57 and 18:00), of which only the 13:16 goes to Lázně Bohdaneč.")
N['620'] = (f"Přelouč – Lázně Bohdaneč – Hradec Králové every hour, by turns through Břehy and Přelovice (620) and through Lohenice and Mělice (620 Lohenice); every bus back runs through Břehy, as really. 620 Mělice is the short round to Mělice, the only way back from there: the 14:14 of 620 and the 12:48 of the Přelouč town line. "
  f"Simplified: {w(R('620', 'Přelouč, ', 'Terminál HD'))} real buses each way between Přelouč and Hradec Králové at uneven minutes, and one more to Lázně Bohdaneč (13:44, back 14:23). " + jas('620'))
N['628'] = (f"Přelouč – Břehy – Sopřeč – Rohovládova Bělá every 80 minutes with one bus. Simplified: {w(R('628', 'Přelouč, ', 'Rohovládova Bělá'))} real buses leave Přelouč at uneven minutes and {w(R('628', 'Rohovládova Bělá'))} leave Rohovládova Bělá, two of these only for Sopřeč. The 19:30 really goes through Strašov, where 622 stops. " + jas('628'))
N['605'] = (f"Pardubice – Choltice every hour, by turns to Sovolusky (605) and to Heřmanův Městec (605 Heřmanův Městec), one bus each. The 14:37 and the 15:40 from Pardubice and the 15:47 from Sovolusky are real minutes. Simplified: {w(R('605', 'Pardubice, Hlavní'))} real buses leave Pardubice and {w(R('605', 'Choltice, náměstí', 'Pardubice, Hlavní'))} come back; "
  "others only run between Choltice and Svojšice, Sovolusky or Heřmanův Městec. The 17:15 and the 19:09 run straight to Barchov, without Staré Jesenčany and Dubany, where 606 stops too. The 14:32 from Heřmanův Městec really goes round by Veselí, the only bus from there to Pardubice. Left off: the 12:20 from Choltice through Lipoltice to Heřmanův Městec.")
N['627'] = (f"Přelouč – Choltice – Svinčany – Heřmanův Městec with one bus, by turns through Jedousov and through Veselí. The 14:26 and the 16:01 from Přelouč and the 15:14 from Heřmanův Městec are real minutes. Simplified: {w(R('627', 'Přelouč, ', 'Choltice, náměstí'))} real buses leave Přelouč at uneven minutes, one of them only for Choltice.")
N['621'] = (f"Přelouč – Semín – Kladruby nad Labem every hour, by turns to Bílé Vchynice and to Labské Chrčice, one bus each. The 16:25, 17:25 and 18:25 from the railway station are 2 minutes later here. Simplified: {w(R('621', 'Přelouč, ', 'Semín'))} real buses leave Přelouč. The way back from Labské Chrčice goes through Řečany, "
  "for the short trips between Řečany, Selmice and Labské Chrčice (12:25, 13:40, 14:10 and 14:40). The 12:40 from Řečany to Bílé Vchynice has no slot of its own. The 18:25 really ends at Hlavečník and comes back from there at 19:15; here the bus goes on to Bílé Vchynice first. " + jas('621'))
N['622'] = (f"Přelouč – Strašov – Újezd u Přelouče – Chlumec nad Cidlinou every 90 minutes with one bus. Simplified: {w(R('622', 'Přelouč, ', 'Újezd'))} real buses leave Přelouč, {w(R('622', 'Přelouč, ', 'Chlumec nad Cidlinou, železniční'))} of them for Chlumec, and {w(R('622', 'Chlumec nad Cidlinou, železniční', 'Přelouč, '))} come back. "
  "The 13:40 goes through Semín, where 621 stops. 622 Káranice is the real round from Chlumec to Káranice. " + jas('622'))
N['623'] = ("Přelouč – Zdechovice – Chvaletice – Řečany every two hours, and the shift bus between Řečany and the Staré Čívice industrial zone (623 Staré Čívice) at its real minutes, the only bus of Kojice. The 16:25 and the 18:25 from Přelouč and the 15:30 from Řečany are real minutes. "
  "Simplified: the 16:25 and the 18:25 really end at Chvaletice and the 18:52 back starts there. Left off: the 14:24 from Řečany to Zdechovice and back, both lines run there.")
N['624'] = "Two short rounds from Přelouč at their real minutes, one to Brloh, Benešovice and one to Valy, Veselská; no other bus stops there."
N['625'] = (f"The villages south of Přelouč. 625 runs two loops by turns with one bus, out through Lipiny, Jankovice and Sovolusky and home through Pelechov and Brloh, then the other way round; both go by Podhořany. 625 Semtěš is one bus with a round to Urbanice and a round to Semtěš, 625 Lipoltice one with the 14:22 loop from Jaselská and a round to Lipoltice, home through Poběžovice and Jedousov; all these at their real minutes. "
  f"Simplified: {w(len([t for t in T['625'] if IN(t['dep'])]))} real trips on many roads. The 16:25, 17:25 and 18:25 of the loops are real minutes; the 16:25 really goes by Škudly and Kozašice, where the 14:10 to Semtěš runs. At 15:25 two buses leave Přelouč for Brloh, really one. The 13:22 from Podhořany really ends at Přelouč, Jaselská, one stop beyond the railway station.")
N['655101'] = ("One bus runs the town line: at :08 from the railway station to Lipiny, back and on to Štěpánov, then at :46 back to the station and round the centre. The 15:25, 15:46 and 16:08 are real minutes. Really two rounds go to Štěpánov (15:39 and 16:39 from the station) and one to hřbitov (13:40), "
  "and the 14:24 from Jaselská turns at Jihlavská. The round to Mělice (12:48, back 12:58) is on the card of 620.")
N['000174'] = "Coach VOVA AD Praha – Hradec Králové – Pardubice – Poland – Ukraine on Tuesdays, Thursdays and Saturdays; here its part in Czechia. In Pardubice it comes from abroad at 6:00 and leaves for abroad at 11:10."
assert set(N) == set(D), set(N) ^ set(D)

# ------------------------------------------------------------------------------------------------ To check: what is typed against the real trips, counted
def grp(xs):
    o = {}
    for z, m in xs: o.setdefault(z, []).append(m)
    return '; '.join(f'{z} {lst(hm(m) for m in sorted(v))}' for z, v in o.items())
OTHER = {   # another way where it isn't simply the real minutes every 480
 '700': 'every 30, 2 buses: 16 each way instead of the real 17.', '608': 'two lines every 120 with one bus each, 2 buses instead of 3: every trip then leaves 8 to 10 minutes off its real minute.', '622': 'every 60 at the real :40, 2 buses instead of 1: eight each way.',
 '628': 'every 60, the same 1 bus: eight each way, every real bus from both ends within 15 minutes.', '613': 'every 90, the same 1 bus: five or six each way, up to half an hour from the real ones.',
 '680': 'every 90, the same 1 bus: five or six rounds, up to 40 minutes from the real ones.', '627': 'two lines every 120, one through Jedousov and one through Veselí, 2 buses instead of 1.',
 '610': '610 Holice on to Horní Jelení as the real 13:02 and 15:02, the same 1 bus: then twelve buses each way run to Horní Jelení.',
 '611': 'only the real 15:16 and 15:46, the same 1 bus.', '650': '650 only between Holice and Hradec Králové, 1 bus fewer; Dašice then has no bus from Holice.', '617': 'turning at Opatovice at 15:35, four rows instead of two.',
 '200': 'the 17:02 as a line of its own, back empty, 1 bus more.', '620': 'without 620 Mělice, 1 bus fewer; Mělice then has no bus back to Přelouč.',
 '000174': 'none: the coach runs once on its days.'}
SKIP = {'701', '716', '614', '624', '612', '000174'}                       # on their real minutes, or the card says all of it
def nm1(z): return end(z).replace('Přelouč, bus station', 'Přelouč').replace('Přelouč, railway station', 'Přelouč')
chk = []
for L in D:
    if L in SKIP: continue
    rows, tr, near, hit = look(L); far = []; idle = []; ty = [f"{s['name'] if len(D[L]['sims']) > 1 else 'Typed'} every {s['every']}" for s in D[L]['sims'] if s['every'] < 480]
    ex = [t for t in tr if near[id(t)] and near[id(t)][1] == 0 and rows[near[id(t)][0]][0]['every'] == 480]          # typed on an exact row of their own: no real bus for an interval slot
    for q, (s, g, sl) in enumerate(rows):
        if g.get('untimed') or s['every'] == 480: continue
        if ex: hit[q] = [m for t in tr if t not in ex for p, m, n in cand(t, [(a, b) for a, b, _ in rows]) if p == q]
        idle += [(nm1(g['fr']), m) for m in dep(s['every'], sl) if not any(abs(m - x) <= FAR for x in hit[q])]
    for t in tr:
        b = near[id(t)]
        if b is None or abs(b[1]) > FAR: far.append((nm1(t['S'][0]), t['dep']))
    if L == '615': far = [x for x in far if x[1] != tmin('15:00')]          # typed on 612
    if L == '655101': far = [x for x in far if x[1] not in (tmin('12:48'), tmin('12:58'))]
    if not far and not idle and L not in ('611', '617'): continue
    nb = sum(need(s['every'], s['legs']) for s in D[L]['sims']); rn = real_need(tr)
    own = {'611': 'The 13:45 from Holice has no real bus.', '617': 'The 15:10 runs on from Opatovice to Čeperka and back without a real bus.'}.get(L, '')
    txt = ' '.join(x for x in (lst(ty) + '.' if ty else 'Typed on the real minutes.', own, f'Real trips more than {FAR} minutes from a slot: {grp(far)}.' if far else '', f'Slots with no real bus within {FAR} minutes: {grp(idle)}.' if idle else '') if x)
    alt = OTHER.get(L) or 'the real minutes, every 480: ' + (f'at least {bus(rn)} instead of {nb}, and' if rn > nb else f'the same {bus(nb)}, but' if rn == nb else f'{bus(rn)} instead of {nb}, but') + ' a row for nearly every trip.'
    chk.append([c['line_labels'].get(L, L), txt, alt])
c['owner_checks'] = chk
strip = lambda g: {k: v for k, v in g.items() if k[0] != '_'}
c['lines'] = {L: dict(core=x['core'], note=N[L], sim=[dict(name=s['name'], every=s['every'], legs=[strip(g) for g in s['legs']], why=why(s), **({'window': s['window']} if s.get('window') else {})) for s in x['sims']]) for L, x in D.items()}
# ------------------------------------------------------------------------------------------------ stops with no line, lines left out
c['coverage_exceptions'] = {
 'Pardubice, Ohrazenice, škola': 'Three trips from Pardubice (601 at 13:35 and 15:35, 602 at 13:40). City lines 13 and 17 stop there all afternoon.',
 'Staré Hradiště, Na Hledíku': 'Three trips from Pardubice (601 at 13:35 and 15:35, 602 at 13:40). City line 30 stops there; Staré Hradiště, hostinec has 600, 601 and 602.',
 'Staré Hradiště, obecní úřad': 'Three trips from Pardubice (601 at 13:35 and 15:35, 602 at 13:40). City line 30 stops there; Staré Hradiště, hostinec has 600, 601 and 602.',
 'Dašice, Mrazírny': 'Three trips of 609 (14:40 and 19:37 from Pardubice, 16:27 from Dašice). 814 (Svitavsko) stops there; the other stops in Dašice are on 609.',
 'Uhersko, železniční stanice': 'One trip of 616 (13:18), the only bus from there to Holice. 651 and 782 (Chrudimsko) stop there, but do not go to Holice.'}
c['unmodelled'] = {
 '000273': 'The coach Charkov – Pardubice ends at Praha on 15 December and does not come to Pardubice. It is on the Ostrava buses page.',
 '649': 'Dašice – Chroustovice – Luže: one morning trip (Luže 6:18) and the 11:57 from Dašice to Chroustovice. All its stops are on 651 (Chrudimsko).',
 '653': 'Pardubice – Úhřetická Lhota – Dašice: two morning trips (6:50 and 8:05). Its stops are on 608 and 609, those in Kostěnice on 652 (Chrudimsko).'}
_t = {z for x in D.values() for s in x['sims'] for g in s['legs'] for z in g['stops']}
assert not [z for z in c['coverage_exceptions'] if z in _t], 'an excepted stop is on a line'
_k = {'Kostěnice, obecní úřad', 'Kostěnice, železniční stanice'}; assert all(z in _t | _k for t in T['653'] for z in t['S']), '653: a stop with no other line'
c['network_state'] = [['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable; no diversion is in force on 15 December.']]
sys.path.insert(0, os.path.join(PIPE, 'audit')); from history import clean_config; clean_config(c)
json.dump(c, open(P_, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(D), 'lines,', sum(len(x['sims']) for x in D.values()), 'Simutrans lines,', sum(len(s['legs']) for x in D.values() for s in x['sims']), 'rows,', sum(need(s['every'], s['legs']) for x in D.values() for s in x['sims']), 'buses')
if os.environ.get('SHOW'):
    for L, x in c['lines'].items():
        print(f"\n[{L}] {x['note']}")
        for s in x['sim']: print(f"   {s['name']}: {s['why']}")
    print(); [print(o) for o in c['owner_checks']]
