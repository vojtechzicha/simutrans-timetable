"""config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state of the Svitavsko sheet. The rows are in design.py, the minutes in minutes.py, the counts
used in the texts in facts.py: this file holds the words. Trip counts, minutes, running times and buses are worked out here from the design and the real trips, so a changed row
changes its text. Edit and rerun scripts/run.py. SHOW=--texts prints the texts."""
import json, re, sys
from design import *
from facts import look, slots, deps, real_need, FAR
c = json.load(open(P_, encoding='utf-8'))
NUM = 'no one two three four five six seven eight nine ten eleven twelve'.split()
w = lambda n: NUM[n] if n < len(NUM) else str(n)
bus = lambda n: f'{n} bus' + ('es' if n != 1 else '')
def lst(xs, last=' and '): xs = list(xs); return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + last + xs[-1]
END = {SZ: 'Svitavy railway station', 'Biskupice, Zálesí': 'Zálesí', 'Kunčina, Nová Ves, točna': 'Nová Ves', 'Jevíčko, Zadní Arnoštov': 'Zadní Arnoštov', 'Litomyšl, Pazucha': 'Pazucha'}
E_ = lambda z: END.get(z, z.split(', ')[0])
def mins(every, g):
    d = deps(every, g)
    if every == 60: return f':{d[0] % 60:02d}'
    if every == 120: return f':{d[0] % 60:02d} in {"even" if d[0] // 60 % 2 == 0 else "odd"} hours'
    return lst(hm(m) for m in d)
def R(L, fr='', to='', window=(720, 1200)):
    """how many real trips of line L pass fr between 12:00 and 20:00 (default: leave their first stop then) and call at to later"""
    n = 0
    for t in T[L]:
        i = next((k for k, s in enumerate(t['S']) if fr in s), None) if fr else 0
        if i is None or not window[0] <= t['times'][i] < window[1] or i == len(t['S']) - 1 or to and not any(to in s for s in t['S'][i + 1:]): continue
        n += 1
    return n
def is_(n, L, fr='', to=''): got = R(L, fr, to); assert got == n, (L, fr, to, 'text says', n, 'real', got); return w(n)
# ------------------------------------------------------------------------------------------------ the road of each row: (out, back)
VIA = {
 '036': ('Litomyšl – Vysoké Mýto – Holice', ''), '800': ('Městečko Trnávka – Moravská Třebová', ''), '801': ('Strakov – Janov', ''), '802': ('Hradec nad Svitavou', ''), '803': ('', ''),
 '804': ('Hradec nad Svitavou – Banín – Lavičné – Bělá – Vítějeves', ''), '808': ('Lačnov – Opatovec', ''),
 '809': ('Hradec nad Svitavou – Radiměř – Banín – Rohozná', ' straight by Radiměř, obecní úřad'), '811': ('Vendolí – Karle – Trstěnice, škola – Čistá', ''),
 '811 Vendolí': ('Vendolí, točna – Karle – Trstěnice – Čistá', ''), '850': ('Hradec nad Svitavou – Březová', ''),
 '851': ('Hradec nad Svitavou – Sklené – Pohledy – Březová', ''), '852': ('Brněnec – Chrastavec', ''), '853': None,
 '910 Luková': ('Opatov – Anenská Studánka – Trpík – Luková', ' by Rudoltice, Damníkov and Luková'),
 '814': ('Vysoké Mýto – Holice – Dašice', ''), '814 Holice': ('Zámrsk – Ostřetín', ''), '816': ('Dolní Újezd – Horní Újezd – Budislav', ' by Horní Újezd, Jiříkov and Václavky'),
 '816 Desná': ('Dolní Újezd – Desná – Budislav', ' by Horní Újezd'), '816 Budislav': ('Dolní Újezd – Desná – Poříčí', ''), '818': ('České Heřmanice', ''),
 '819': ('Morašice – Újezdec – Vidlatá Seč – Jarošov – Suchá Lhota', ' by all the villages, without Újezdec and Suchá Lhota'), '819 Haberka': ('Morašice – Vidlatá Seč – Jarošov', ' by the short road through Makov, Haberka'),
 '901': ('Sloupnice – Řetová', ''), '901 Vlčkov': ('Litomyšl, Záhradí – Němčice', ''), '921': ('Cerekvice – Řídký', ''), '921 Nová Sídla': ('Cerekvice – Horky – Nová Sídla – Morašice, škola', ' by Morašice, škola and Nová Sídla, without Horky'),
 '824': ('Lubná – Zrnětín – Desná – Dolní Újezd', ' by Horní Újezd, Desná, Podháj and Lubná'), '824 Krásnoves': ('Sebranice – Horní Újezd, Krásnoves – Dolní Újezd', ' by Horní Újezd, Desná, Podháj and Lubná'),
 '825': ('Polička, Lezník', ''), '827': ('Široký Důl, Flídr – Lubná – Sebranice', ''), '827 Střítež': ('Střítež – Široký Důl – Lubná – Sebranice', ''), '828': ('Květná', ''), '828 Pomezí': ('Pomezí – Květná', ''),
 '833': ('Kamenec – Sádek', ''), '834': ('Modřec – Jedlová – Bystré – Svojanov', ''), '835': ('Korouhev – Nedvězí', ''), '839': ('Pomezí – Stašov', ''), '839 Bohuňov': ('Pomezí – Stašov – Rohozná – Svojanov', ''),
 '840': ('Modřec – Jedlová – Bystré – Trpín, Hlásnice', ' by Kněževes and Trpín, Hlásnice, without Modřec'), '141': ('Telecí – Pustá Rybná – Krásné', ''),
 '861 Velké Opatovice': ('Křenov – Slatina – Velké Opatovice', ' by Velké Opatovice, without Slatina'), '861 přehrada': ('Křenov – Březina, důl Anna – the dam (přehrada)', ' by the dam, without důl Anna'),
 '862': ('Chornice – Vrážné – Březinky – Hartinkov – Vysoká', ''), '864': ('Rudná – Křenov', ''),
 '865': ('Bezděčí – Stará Roveň – Bohdalov', ''), '881': ('Kunčina', ''), '883': ('Gruna – Radkov – Malíkov', ''), '884': ('the sanatorium (léčebna)', ''),
 '721852': ('Mohelnice – Moravská Třebová – Svitavy – Litomyšl – Vysoké Mýto – Holice', '')}
VIA['853'] = ('Brněnec – Bělá – Banín – Vítějeves – Svojanov', ' by Vítějeves, Banín and Bělá, without Svojanov')
EXTRA = {
 '800 Biskupice': 'The bus turns in the same minute, as the real one does.', '802': 'At Radiměř the bus turns in one to four minutes, as the real one does. The 11:43 from Radiměř repeats at 19:43, when no real bus runs.',
 '808': 'The bus turns at Dětřichov in a minute, as the real one does.', '833': 'The bus turns at Telecí in a minute, as the real one does.', '881': 'The bus turns at Nová Ves in a minute, as the real one does.',
 '814': 'The 11:20 from Litomyšl repeats at 19:20, when no real bus runs.',
 '884': 'The bus leaves Zadní Arnoštov two and five minutes after the real 12:36 and 15:38, so that it has time to turn.',
 '901 Vlčkov': 'The bus turns at Vlčkov in the same minute, as the real one does.', '850': 'The way out calls at the Svitavy railway station too, as the real 14:34 does.',
 '852': 'No real bus leaves Študlov at 18:45.', '840': 'The way out goes by Trpín, Hlásnice, točna as the real 14:35 does.', '865': 'The way back is the road of the real 12:20.', '862': 'The way back is the road of the real 12:10.', '141': 'The way back is the road of the real 14:27.'}
FULL_ = {   # lines whose rows are more than there and back
 '800 Biskupice': 'Every 480, {n}: Jevíčko 15:03 to Biskupice, Zálesí, 11 minutes; 15:14 back, 13 minutes.',
 '880 + 882': 'Every 60, {n}: 880 from Svitavy :03 to Moravská Třebová, 38 minutes; 882 from there at :48 round Staré Město and Borušov, 28 minutes; 880 back to Svitavy at :20, 38 minutes. Three rows, one time each.',
 '805': 'Every 240, {n}, four rows with one time each: Svitavy 13:05 and 17:05 round by Opatovec, 45 minutes; Česká Třebová 14:10 and 18:10 round by Opatovec, 45 minutes; Svitavy 15:05 and 19:05 by Třebovice, 45 minutes; Česká Třebová 12:20 and 16:20 straight, 40 minutes.',
 '864 Jevíčko': 'Every 480, {n}, four rows: Březová 13:30 – Brněnec – Želivsko – Křenov – Městečko Trnávka – Chornice – Jevíčko, 72 minutes; Jevíčko 14:47 by Petrůvka to Brněnec, 63 minutes; Brněnec 15:55 to Křenov, 18 minutes. Everyone gets off there and the bus goes back to Březová empty, without a time.',
 '680075': 'Every 480, {n}: Praha, Černý Most 15:00 – Čáslav – Heřmanův Městec – Chrudim – Chrast – Skuteč – Proseč – Polička, 188 minutes; Polička 16:45 back the same way, 190 minutes.',
 '830': 'Every 480, {n}: Hradec Králové 13:25 – Pardubice – Chrudim – Chrast – Luže – Proseč – Polička, 169 minutes. The way back has no time: the bus leaves Polička when it arrives.',
 'MHD Polička 1 + 2 + 3': 'Every 240, {n}, four rows with one time each, all from the bus station and back: line 1 at 13:10 and 17:10 (housing estate, Široký Důl, Střítež; 20 minutes), line 2 at 13:45 and 17:45 (round the town; 30 minutes), '
        'line 3 at 15:05 and 19:05 (dam and Modřec; 20 minutes), line 1 again at 15:30 and 19:30.',
 'MHD Litomyšl': 'Every 360, {n}, one circuit in four rows: bus station 12:15 (Nedošín ring, Záhradí loop, Nedošín ring the other way), 14:15 (Trstěnická, Nedošín ring, Pazucha), Pazucha 15:25 (Nedošín ring), bus station 16:30 (Záhradí loop, Nedošín ring, sports ground). '
        'The bus passes the bus station several times on the way without a time.',
 '721852': 'Every 480, one coach: Olomouc 7:35 – ' + VIA['721852'][0] + ' – Hradec Králové, 165 minutes; Hradec Králové 11:40 back the same way, 170 minutes.'}
TIMES = {'816 Budislav': 'Budislav', '884': None}
def why(name, every, legs):
    n = need(every, legs)
    if name in FULL_: return (FULL_[name].format(n=bus(n)) + ' ' + EXTRA.get(name, '')).strip()
    a, b = legs; v, back = VIA[name]
    if every == 480: ta, tb = (lst(hm(tmin(z) - g.get('knot_rt', 0)) for z in (g.get('at') or g['knot_at'])) for g in legs)
    else: ta, tb = mins(every, a), mins(every, b)
    return (f'Every {every}, {bus(n)}: {E_(a["fr"])} {ta} – ' + (v + ' – ' if v else '') + f'{E_(a["to"])}, {a["rt"]} minutes; {E_(b["fr"])} {tb} back{back or " the same way"}, {b["rt"]} minutes. ' + EXTRA.get(name, '')).strip()
# ------------------------------------------------------------------------------------------------ notes
N = {}
N['036'] = f"Express Svitavy – Litomyšl – Vysoké Mýto – Holice – Hradec Králové every hour, at :05 from both ends as the real buses. {is_(5, '036', SZ).capitalize()} real buses leave Svitavy and {is_(8, '036', HK, SZ)} come back: from Svitavy there is none at 16:05 and none after 17:05."
N['800'] = (f"Jevíčko – Moravská Třebová – Svitavy every hour, within five minutes of the real buses except the 13:32 from Svitavy. {is_(7, '800', SA).capitalize()} real buses run each way; the 17:50 from Jevíčko ends at Moravská Třebová. "
  "One afternoon bus goes to Biskupice, Zálesí and back (800 Biskupice): three stops in Biskupice have no other bus.")
N['801'] = (f"Svitavy – Janov – Litomyšl every hour. Simplified: really {is_(7, '801', SA, LI)} buses go to Litomyšl and {is_(8, '801', LI)} come back, at uneven minutes. Some of them start or end at the Svitavy bus station, here all go to the railway station; the 13:25 and the 17:12 to Litomyšl really miss Strakov.")
N['802'] = f"Svitavy – Hradec nad Svitavou – Radiměř at the minutes of the real trips, {is_(4, '802', SA)} out and {is_(3, '802', 'točna')} back. Three of the seven also stop at the Svitavy railway station."
N['803'] = f"Svitavy – Kamenná Horka, {is_(3, '803', SA)} trips each way at their real minutes."
N['804'] = f"Svitavy – Hradec nad Svitavou – Banín – Vítějeves – Bohuňov, {is_(3, '804', SA)} trips each way at their real minutes. 853 runs through Bělá, Banín and Vítějeves too."
N['805'] = (f"Svitavy – Opatov – Česká Třebová every two hours with one bus, by turns round by Opatovec and straight. Simplified: {is_(3, '805', SA)} real buses each way. The 17:05 out and the 14:10 back go round by Opatovec, the only buses from there to Opatov and Česká Třebová besides one of 910 to Anenská Studánka; "
  "the 12:05 and 15:05 out go by Třebovice. All but the 12:05 leave within five minutes of a bus here; the 18:15 back really goes straight.")
N['808'] = (f"Svitavy – Lačnov – Opatovec – Dětřichov every 90 minutes; the 16:08 from Svitavy and the 16:34 back are real minutes, the 14:35 and the 15:01 three minutes off. Simplified: {is_(5, '808', SA)} real buses each way, about an hour apart until 15:00, then 90 minutes and two hours.")
N['809'] = (f"Svitavy – Radiměř – Rohozná – Svojanov every two hours. Simplified: {is_(4, '809', SA)} real buses each way at uneven minutes. Three of the four go out by Banín and three of the four come back straight, as here; the 14:39 out really goes straight and the 16:47 back goes by Banín.")
N['811'] = (f"Svitavy – Vendolí – Karle – Čistá – Litomyšl every hour, by turns by Trstěnice, škola (811) and round by Vendolí, točna (811 Vendolí): neither stop has another bus. Simplified: {is_(7, '811', SA, LI)} real buses go to Litomyšl at :15 to :25 and {is_(5, '811', LI, SA)} come back, "
  f"with short trips from Litomyšl to Čistá and Karle in between; {is_(2, '811', 'Trstěnice, škola', LI)} each way call at Trstěnice, škola and one each way at Vendolí, točna.")
N['850'] = (f"Svitavy – Hradec nad Svitavou – Březová – Brněnec every 90 minutes, between the buses of 851. Simplified: {is_(4, '850', SA)} real buses each way at uneven minutes. The 15:37 from Svitavy and the 16:18 from Brněnec are two and three minutes off. Two of the trips back start at the Březová railway station.")
N['851'] = (f"Svitavy – Sklené – Pohledy – Březová – Brněnec every 90 minutes. Simplified: {is_(6, '851', SA)} real buses go out and {is_(4, '851', 'Pohledy, bytovka', SA)} come back, at uneven minutes; the 13:30, 15:32 and 16:32 out end at Březová and the 12:41 back starts there.")
N['852'] = (f"Březová – Brněnec – Chrastavec – Študlov, the only bus of Chrastavec and Študlov, at the real minutes: {is_(4, '852', PO, 'Študlov, točna')} trips to Študlov and {is_(3, '852', 'Študlov, točna')} back. The 14:40 out and the 12:45 back really run from and to Březová, the others start or end at Brněnec: "
  "there the bus leaves at the real 12:30, 15:45 and 18:30.")
N['853'] = (f"Březová – Bělá – Banín – Vítějeves – Svojanov – Bohuňov every 90 minutes. Simplified: {is_(5, '853', BN)} real buses go out and {is_(3, '853', 'Vítějeves, zdravotní', BN)} come back. The 12:03 and 16:20 out and the 12:45 and 13:56 back go straight, without Lavičné and Banín; "
  "the 13:15 and the 13:56 back turn at Vítějeves and the 16:20 ends at Svojanov.")
N['880'] = (f"Svitavy – Koclířov – Moravská Třebová every hour, and in the wait at Moravská Třebová the same bus runs the loop of 882 through Staré Město and Borušov. Everyone gets off at the bus station, where the number changes. Two buses; two separate lines need three. "
  f"The real buses leave within seven minutes of these ({is_(6, '880', SA)} from Svitavy, none at 12:03 and 17:03, {is_(7, '880', MT, SA)} back, {is_(5, '882')} loops), only the 12:16 loop is half an hour off.")
N['882'] = 'On the card of 880: the same buses run both.'
N['910'] = ("Svitavy – Opatov – Anenská Studánka – Trpík – Luková – Lanškroun every two hours: the 13:35 and 15:35 from Svitavy and the 12:30 and 14:30 from Lanškroun are real minutes. Simplified: the 15:35 really ends at Anenská Studánka, and the third bus from Lanškroun, at 16:40, goes straight to Luková, without Rudoltice and Damníkov. "
  "The fast 910 by Rudoltice is on Orlickoústecko as 910 + 870: its buses run on from Lanškroun as 870 with the passengers on board.")
N['814'] = (f"Litomyšl – Vysoké Mýto – Holice – Dašice – Pardubice at the real minutes: the 14:25 out and the 15:53 and 17:18 back (814). The 11:20 from Litomyšl, which passes Holice after noon, is typed too, because two buses come back. Vysoké Mýto – Holice every 160 minutes (814 Holice). "
  f"Simplified: {w(5)} short trips really run there, two out and three back. 036 runs between Litomyšl and Holice every hour too, with few stops.")
N['816'] = (f"Litomyšl – Dolní Újezd – Proseč on two roads, each every two hours: by Horní Újezd (816, Litomyšl :00) and by Desná (816 Desná, Litomyšl :50). Litomyšl – Desná – Budislav every two hours too (816 Budislav). From Proseč both lines come back by Horní Újezd, 816 also past Jiříkov and Václavky, which have no other bus. "
  f"Simplified: {is_(12, '816', LI)} real buses leave Litomyšl and 11 come back, all but two within 15 minutes of these; the short ones really turn at Desná, Poříčí or Budislav.")
N['818'] = f"Litomyšl – České Heřmanice – Choceň every hour. Really {is_(6, '818', LI)} buses go to Choceň and {is_(8, '818', 'Choceň, železniční', LI)} come back, all but the 18:22 from Litomyšl within nine minutes of these; one runs on to Choceň, kino and two start there."
N['819'] = (f"Litomyšl – Morašice – Nové Hrady every hour, by two buses that take turns: 819 goes out by Újezdec and Suchá Lhota, 819 Haberka comes back by the short road through Makov, Haberka. Simplified: {is_(6, '819', LI)} real buses go out and {is_(5, '819', 'Nové Hrady, náměstí')} come back.")
N['901'] = (f"Litomyšl – Sloupnice – Ústí nad Orlicí every hour, about 4 minutes before the real buses from Litomyšl and 3 minutes after most of them from Ústí nad Orlicí: so two buses are enough, on the real minutes it would be three. {is_(7, '901', LI, 'Ústí').capitalize()} real buses each way, the 17:25 from Ústí nad Orlicí only to Sloupnice; "
  "some miss the hospital and the shopping zone there. 901 Vlčkov is the only bus of Vlčkov and runs its two trips at their real minutes. The line runs on a detour timetable until 31 May 2027, without Nedošín and Kornice on the way out of Litomyšl.")
N['921'] = (f"Vysoké Mýto – Cerekvice – Litomyšl on two roads, each every two hours: straight by Řídký (921) and by Horky, Nová Sídla and Morašice (921 Nová Sídla). Simplified: {is_(7, '921', VM)} real buses go to Litomyšl, five of them by Nová Sídla, and {is_(8, '921', LI)} come back, four on each road. A fifth trip to Litomyšl by Nová Sídla would need a second bus.")
N['824'] = (f"Polička – Sebranice – Lubná – Desná – Dolní Újezd – Litomyšl every two hours, back by Horní Újezd, and one trip each way at its real minutes by Horní Újezd, Krásnoves, a stop with no other bus (824 Krásnoves). Simplified: {is_(4, '824', PL)} real buses leave Polička, three by Desná, within five minutes of these, and the 16:45 by Krásnoves; "
  f"{is_(3, '824', LI)} come back, at 12:50, 14:50 and 17:30, the first by Desná.")
N['825'] = f"Fast bus Polička – Litomyšl every hour: Polička :35 and Litomyšl :03, as most real buses. {is_(5, '825', PL).capitalize()} real buses go to Litomyšl, none after 15:35, and {is_(4, '825', LI)} come back, at 14:03, 15:03, 16:10 and 19:03."
N['827'] = (f"Polička – Široký Důl – Lubná – Sebranice – Litomyšl every hour, by turns by Flídr (827) and by Střítež (827 Střítež). Simplified: {is_(9, '827', LI)} real buses come from Litomyšl, most of them at about :45, {is_(5, '827', PL, LI)} go there at uneven minutes, and one goes from Polička to Široký Důl and back.")
N['828'] = (f"Polička – Květná – Svitavy on two lines every 80 minutes that take turns: straight to the bus station (828) and by Pomezí to the railway station (828 Pomezí). Simplified: {is_(9, '828', PL)} real buses go to Svitavy, every half hour until 15:10 and then two more, and {is_(11, '828', SA, PL)} come back.")
N['830'] = f"Long line Hradec Králové – Pardubice – Chrudim – Proseč – Polička. {is_(1, '830').capitalize()} afternoon trip, the 13:25 from Hradec Králové at its real minute; no real bus goes the other way in the afternoon."
N['833'] = f"Polička – Sádek – Telecí, {is_(2, '833', PL)} trips each way at their real minutes. 141 stops at the same places every two hours."
N['834'] = (f"Polička – Modřec – Jedlová – Bystré – Svojanov – Bohuňov every two hours: the 12:40, 14:40 and 16:40 from Polička are real minutes, Bohuňov leaves a minute before the real 15:45. {is_(3, '834', PL).capitalize()} real buses go out and {is_(2, '834', BO)} come back, the other one at 12:45. "
  "The 16:40 out and the 15:45 back really miss Modřec. The bus is always on the road, with two minutes at each end.")
N['835'] = f"Polička – Korouhev – Nedvězí – Bystré every two hours: the 14:53 and 16:53 from Polička and the 15:23 from Bystré are real minutes. Simplified: {is_(3, '835', PL)} real buses each way; the 16:53 ends at Nedvězí."
N['839'] = (f"Polička – Pomezí – Stašov – Rohozná every two hours, and the one real trip each way on to Bohuňov at its real minutes (839 Bohuňov: 15:45 from Polička, 14:06 from Bohuňov). Simplified: {is_(5, '839', PL)} real buses each way in all, at uneven minutes; the 14:45 and the 16:45 from Polička are real ones.")
N['840'] = (f"Polička – Jedlová – Bystré – Olešnice every hour: Polička :35 as the real buses, at Bystré towards Polička about :07. Every bus goes round by Trpín, Hlásnice, točna, which has no other bus. {is_(6, '840', PL).capitalize()} real buses each way, one out and three back by Hlásnice; the 15:35 from Polička and the 12:04 and 17:04 back run only between Polička and Bystré, and the 17:35 ends at Trpín.")
N['141'] = f"Polička – Telecí – Pustá Rybná – Krásné – Svratka every two hours, within three minutes of the {is_(4, '141', PL)} real buses each way. From Svratka only the real 14:27 goes by Krásné, here all do; the 18:27 ends at Pustá Rybná."
N['861'] = (f"Moravská Třebová – Křenov – Jevíčko every hour, by turns by Velké Opatovice and by the dam (přehrada). Simplified: {is_(6, '861', MT)} real buses to Jevíčko, and a seventh from Křenov (16:14); {is_(7, '861', J)} back, five of them by the dam. Two of the buses to Jevíčko go by Slatina and one by Březina, důl Anna.")
N['862'] = f"Jevíčko – Chornice – Vrážné – Kladky every two hours; the 17:15 from Jevíčko and the 16:00 from Kladky are real minutes. Simplified: {is_(3, '862', J, 'Kladky')} real buses each way and a short one to Víska (13:55, back 14:00); one each way goes by Hartinkov, which has no other bus."
N['864'] = ("Brněnec – Křenov – Městečko Trnávka, two trips each way at their real minutes (864), and the three trips of another real bus (864 Jevíčko): the 13:30 from Březová to Jevíčko, the 14:47 back to Brněnec and the 15:55 from Brněnec to Křenov. Želivsko, the stop Petrůvka in Městečko Trnávka and the Chornice railway station have no other bus. "
  "The real 13:25 from Městečko Trnávka runs on from Brněnec to Březová, where 850, 851 and 852 go.")
N['865'] = f"Městečko Trnávka – Bezděčí – Stará Roveň – Vranová Lhota every two hours. Simplified: {is_(3, '865', 'Městečko Trnávka, kulturní', 'Vranová Lhota')} real buses each way and a short one to Stará Roveň (13:30, back 13:46). The 14:52 and 16:21 from Vranová Lhota really go straight, about 20 minutes faster."
N['881'] = f"Moravská Třebová – Kunčina – Nová Ves every hour, within nine minutes of the real buses: {is_(6, '881', MT)} from Moravská Třebová and {is_(5, '881', 'Kunčina, Nová Ves, točna')} back, none of them at 17:08."
N['883'] = f"Moravská Třebová – Gruna – Malíkov – Městečko Trnávka every two hours. Simplified: {is_(4, '883', MT)} real buses each way. The 15:50 from Moravská Třebová and the 16:14 back turn at Malíkov, and the 18:35 misses it."
N['884'] = f"Jevíčko – sanatorium (léčebna) – Zadní Arnoštov, {is_(3, '884', J)} trips each way at the real minutes from Jevíčko. The 14:30 really turns at the sanatorium and the 15:30 goes straight to Zadní Arnoštov; here every trip serves both."
N['685001'] = "One bus runs the three town lines 1, 2 and 3 in turn; it changes number at the bus station, where everyone gets off. Three separate lines would need three buses. Simplified: between 12:00 and 20:00 the real bus makes this round once, here it runs twice instead of standing for five hours."
N['685002'] = "A loop round the town, really at 13:45. On the card of MHD Polička 1: one bus runs the three town lines in turn."
N['685003'] = "A loop to the dam and Modřec, really at 15:05. On the card of MHD Polička 1: one bus runs the three town lines in turn."
N['685010'] = "One bus runs the whole town line: rings through Nedošín and Lány, a loop through Záhradí, and trips to Pazucha and Trstěnická. The Simutrans line is its real afternoon from 12:15 to 17:32 as one circuit, repeated every six hours."
N['721852'] = "Coach Olomouc – Svitavy – Litomyšl – Hradec Králové at its real minutes, one trip each way a day. The line is named Veselí nad Moravou – Praha, but no trip of this timetable goes beyond these two cities. The afternoon repeats, 15:35 and 19:40, have no real coach."
N['680075'] = ("Coach Praha – Čáslav – Chrudim – Skuteč – Proseč – Polička. It runs only on some days: the 15:00 from Praha on Fridays, the 16:45 from Polička on Sundays and holidays, with a few exceptions, and neither between 24 December and 2 January. Its other trips are not typed: Chrudim – Praha at 12:12 and Polička – Pardubice at 19:00 on Fridays, "
  "Pardubice – Polička and back on Saturdays and Sundays, and on Sundays Pardubice – Chrudim at 17:45, Chrudim – Pardubice at 18:05 and Praha – Slatiňany at 21:00.")
# ------------------------------------------------------------------------------------------------ to check: what differs from the real trips
OTHER = {
 '839': 'every 90 minutes to Rohozná only, 1 bus instead of 2, but no bus on to Bohuňov.',
 '864': None,
 '852': None,
 '036': 'every two hours (Svitavy 13:05, 15:05, 17:05; Hradec Králové the same), 2 buses instead of 4, but then only half of the real buses from Hradec Králové.',
 '804': None,
 '808': 'every 60 (Svitavy :35, Dětřichov :01, the real minutes until 15:00), also 1 bus, eight each way.',
 '811': 'both ends at :20 and :00 as most real buses, 3 buses instead of 2.',
 '814': '814 Holice at the real minutes, every 480: 2 buses instead of 1. 814 every 240 (Litomyšl 14:25, Pardubice 15:57): 1 bus instead of 2, but no bus near the real 17:18.',
 '824': 'one line every 240 with four rows, by Desná and by Krásnoves in turn: 1 bus instead of 2, but Zrnětín would have two buses to Litomyšl, really three.',
 '825': 'every 90 minutes (Polička 12:35, Litomyšl 12:03), also 1 bus, five from Polička and six from Litomyšl.',
 '828': 'one line every 60 with four rows at the real minutes (Polička :10 and :40, Svitavy :20 and :55), 3 buses instead of 2. As two lines it would take 4.',
 '830': None, '833': None,
 '834': 'the real trips every 480, 2 buses instead of 1.', '835': 'the real trips every 480, 2 buses instead of 1.',
 '880': '880 every 60 and 882 on its own every 90, 3 buses instead of 2.', '901': 'Litomyšl :41 and Ústí nad Orlicí :28 as most real buses, 3 buses instead of 2.',
 '685001': 'the round every 480, only the four real trips, also 1 bus.', '685010': None, '721852': None, '802': None, '805': 'the three real trips each way every 480, by Třebovice out and straight back, also 1 bus; Opatovec would then have no bus to or from Opatov and Česká Třebová.', '803': None, '884': None}
E2 = lambda z: E_(z) if E_(z) != 'Městečko Trnávka' or 'kulturní' in z else z.split(', ')[-1]
def grp(items):
    g = {}
    for k, m in items: g.setdefault(k, []).append(m)
    return '; '.join(f'{k} {", ".join(hm(x) for x in sorted(v))}' for k, v in g.items())
chk = []
for L in D:
    if L in OTHER and OTHER[L] is None or not D[L]['sims']: continue
    rows, tr, near, hit = look(L); far = []; idle = []; sims = D[L]['sims']
    if L == '685001': rows = [(s, g) for s in sims for g in s['legs']]; chk.append([L, 'Typed every 240: lines 1, 2, 3 and 1 at 13:10, 13:45, 15:05 and 15:30, as in reality, and again at 17:10, 17:45, 19:05 and 19:30, when no real bus runs.', OTHER[L]]); continue
    if L == '680075': chk.append([L, 'Typed at the real 15:00 from Praha (Fridays) and 16:45 from Polička (Sundays). The coach from Praha is at Polička at 18:08, after the 16:45, so the round takes 2 coaches; really there is one.', 'Polička at 18:12 instead of 16:45: 1 coach.']); continue
    if L == '880':
        r2, t2, n2, h2 = look('882'); tr = tr + t2; near.update(n2)
        rows = [(s, g) for s in sims for g in s['legs']]; hit = {0: hit.get(0, []), 1: h2.get(0, []), 2: hit.get(1, [])}
        near = {k: (v and (v[0], {0: 0, 1: 2}[v[1]], v[2], v[3], v[4]) if k not in n2 else v and (v[0], 1, v[2], v[3], v[4])) for k, v in near.items()}
    pooled = {}
    for q, (s, g) in enumerate(rows): pooled.setdefault((g['fr'], g['to']), []).extend(hit.get(q, []))
    for q, (s, g) in enumerate(rows):
        if s['every'] == 480: continue
        idle += [(E2(g['fr']), m) for m in deps(s['every'], g) if not any(abs(m - x) <= FAR for x in pooled[g['fr'], g['to']])]
    for t in tr:
        b = near[id(t)]
        if b and rows[b[1]][0]['every'] < 480:
            best = min((abs((b[3] + b[2] - m + s['every'] // 2) % s['every'] - s['every'] // 2) for s, g in rows if (g['fr'], g['to']) == (rows[b[1]][1]['fr'], rows[b[1]][1]['to']) for m in slots(s['every'], g)), default=0)
            if best > FAR: far.append((E2(t['S'][0]), t['dep']))
    if not far and not idle: continue
    ty = [f"{s['name']} every {s['every']}" for s in sims if s['every'] < 480]; nb = sum(need(s['every'], s['legs']) for s in sims); rn = real_need(tr)
    txt = 'Typed: ' + lst(ty) + '.' + (f' Real trips more than {FAR} minutes from a slot: {grp(sorted(set(far)))}.' if far else '') + (f' Slots with no real bus within {FAR} minutes: {grp(sorted(set(idle)))}.' if idle else '')
    chk.append([L, txt, OTHER.get(L) or f'the real minutes, every 480: at least {bus(rn)}' + (f' instead of {nb}.' if rn != nb else ', the same as here.')])
c['owner_checks'] = chk
strip = lambda g: {k: v for k, v in g.items() if k[0] != '_'}
c['lines'] = {L: dict(core=x['core'], note=N[L], sim=[dict(name=s['name'], every=s['every'], legs=[strip(g) for g in s['legs']], why=why(s['name'], s['every'], s['legs']), **({'window': s['window']} if s.get('window') else {}))
                                                          for s in x['sims']]) for L, x in D.items()}
# ------------------------------------------------------------------------------------------------ stops with no line, lines of other pages
c['coverage_exceptions'] = {'Choceň, kino': 'A stop five minutes past the railway station, on three afternoon trips of 818 (Litomyšl 16:55, Choceň 12:31 and 18:31). Six lines of the neighbouring pages stop there all afternoon: 903, 926, 940 and 943 (Orlickoústecko), 615 (Pardubicko) and 222 (Královéhradecký kraj).'}
c['unmodelled'] = {
 'Třebařov, Koruna, Rychnov na Moravě': '860 and 870, on Orlickoústecko.', 'Němčice, Zhoř and Člupek; Litomyšl, Záhradí, Invekta': '930 and 933, on Orlickoústecko.', 'Sloupnice, lihovar': '932, on Orlickoústecko.',
 'Březová nad Svitavou – Rozhraní – Letovice': '273 (728273), on Blanensko · Boskovicko.', 'Jevíčko, Jaroměřice and Slatina, the lines of Jihomoravský kraj': '251, 272, 290 and 291, on Blanensko · Boskovicko.', 'Jevíčko – Jaroměřice – Konice': '935 (780935), on Prostějovsko.',
 'Korouhev, dolní, pošta and kostel': '135 (842135), on Žďársko.', 'Pustá Kamenice; Borová, pletárna': '832, 770 and 831, on Chrudimsko.', 'Gruna, Žipotín; Borušov, Svojanov': '251 (933251) and 241 (933241) to Mohelnice, on Zábřežsko · Mohelnicko.',
 'Coach Brno – Svitavy – Litomyšl – Hradec Králové (371)': 'On the page Brno: buses.', 'Coach Konice – Moravská Třebová – Králíky – Hanušovice (780853)': 'On Prostějovsko.',
 'Litomyšl, Kornice, Končiny': 'No bus until 31 May 2027, while 901 runs on its detour.'}
c['unmodelled']['Mohelnice – Vranová Lhota'] = '245 (933245), on Zábřežsko · Mohelnicko.'
c['unmodelled']['Coach Plzeň – Praha – Litomyšl – Ukraine (000324)'] = 'No coach has ever been recorded on it, so it seems not to run.'
c['network_state'] = [
 ['in', 'Polička, bus station and railway station', 'The regional buses set everyone down at the railway station and start at the bus station beside it, so both are in the stop lists. The time is typed at the bus station.'],
 ['in', '901 Litomyšl – Ústí nad Orlicí, detour until 31 May 2027', 'The detour timetable is typed; it misses Nedošín and Kornice on the way out of Litomyšl.'],
 ['in', 'Timetables valid from 13 December 2026', 'Every other line runs its regular timetable.'],
 ['out', 'Moravská Třebová – Mohelnice (680885)', 'It runs only on Sundays and holidays.']]
sys.path.insert(0, os.path.join(PIPE, 'audit')); from history import clean_config; clean_config(c)
json.dump(c, open(P_, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
tot = sum(need(s['every'], s['legs']) for x in D.values() for s in x['sims'])
print(sum(1 for x in D.values()), 'lines,', sum(len(x['sims']) for x in D.values()), 'Simutrans lines,', sum(len(s['legs']) for x in D.values() for s in x['sims']), 'rows,', tot, 'buses')
if '--texts' in os.environ.get('SHOW', ''):
    for L, x in c['lines'].items():
        print(f"\n[{L}] {x['note']}")
        for s in x['sim']: print(f"   {s['name']}: {s['why']}")
    print(); [print(o) for o in c['owner_checks']]
