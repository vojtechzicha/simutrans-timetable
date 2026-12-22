"""config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state of the Orlickoústecko sheet. The rows are in design.py, the minutes in minutes.py, the
counts used in the texts in facts.py: this file holds the words. Numbers of trips, minutes, running times and buses are worked out here from the design and the real trips,
so a changed row changes its text. Edit and rerun scripts/run.py."""
import re
from facts import *
c = json.load(open(P_, encoding='utf-8'))
NUM = 'no one two three four five six seven eight nine ten eleven twelve'.split()
w = lambda n: NUM[n] if n < len(NUM) else str(n)
bus = lambda n: f'{n} bus' + ('es' if n != 1 else '')
END = {LA: 'Lanškroun', MT: 'Moravská Třebová', US: 'Ústí nad Orlicí, bus station', UZ: 'Ústí nad Orlicí, railway station', CT: 'Česká Třebová', VM: 'Vysoké Mýto', CK: 'Choceň, kino', CZ: 'Choceň, railway station',
       LE: 'Letohrad, bus station', OEZ: 'Letohrad, OEZ', ZA: 'Žamberk', JA: 'Jablonné', KR: 'Králíky, bus station', KZ: 'Králíky, railway station', LI: 'Litomyšl', DC: 'Dolní Čermná', TT: 'Tatenice', NH: 'Nové Hrady', LU: 'Luže',
       'Třebařov, škola': 'Třebařov', 'Cotkytle, Herbortice, točna': 'Herbortice', VY: 'Výprachtice', 'Horní Heřmanice, křižovatka': 'Horní Heřmanice', 'Hanušovice, železniční stanice': 'Hanušovice',
       'Štíty, závod': 'Štíty, závod', 'Albrechtice, horní konec': 'Albrechtice, horní konec', 'Červená Voda, Moravský Karlov, točna': 'Moravský Karlov', HL: 'Horní Lipka', 'Králíky, Dolní Hedeč, klášter': 'Dolní Hedeč, klášter',
       'Dolní Morava, Velká Morava, konečná': 'Dolní Morava, Velká Morava', 'Jamné nad Orlicí, Na brodě': 'Jamné, Na brodě', 'Sobkovice, kostel': 'Sobkovice', 'Letohrad, kulturní dům': 'Letohrad, kulturní dům',
       'České Petrovice, křižovatka na Adam': 'České Petrovice', 'Slatina nad Zdobnicí, škola': 'Slatina nad Zdobnicí', 'Bartošovice v Orlických horách, obecní úřad': 'Bartošovice', 'Kunvald, Kampelička': 'Kunvald, Kampelička',
       'Bartošovice v Orlických horách, Neratov': 'Neratov', 'Žamberk, divadlo': 'Žamberk, divadlo', 'Rokytnice v Orlických horách, železniční stanice': 'Rokytnice', 'Brandýs nad Orlicí, splav': 'Brandýs nad Orlicí, splav',
       'Kvasiny, Škoda Auto': 'Kvasiny, Škoda Auto', RN: 'Rychnov nad Kněžnou, nemocnice', 'Hradec Králové, Terminál HD': 'Hradec Králové', VA: 'Vamberk', KS: 'Kerhartice, splav', SLO: 'Sloupnice', KH: 'Kostelecké Horky', BH: 'Borohrádek',
       'Proseč, náměstí': 'Proseč', 'Skuteč, náměstí': 'Skuteč', PO: 'Řepníky, Popovec'}
END[JA] = 'Jablonné nad Orlicí'; END[SA] = 'Svitavy'
def sh(z): return END.get(z) or z
def lst(xs, last=' and '): xs = list(xs); return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + last + xs[-1]
def mins(every, g):
    """the departures of a row, as the cards say them"""
    if every == 480: return lst(hm(tmin(z) - g.get('knot_rt', 0)) for z in (g.get('at') or g['knot_at']))
    d = deps(every, g)
    if every == 30: return lst(f':{m:02d}' for m in sorted({m % 60 for m in d}))
    if every == 60: return f':{d[0] % 60:02d}'
    if every == 120: return f':{d[0] % 60:02d} in {"even" if d[0] // 60 % 2 == 0 else "odd"} hours'
    return ', '.join(hm(m) for m in d[:3]) + ' and so on' if len(d) > 3 else lst(hm(m) for m in d)
# ------------------------------------------------------------------------------------------------ the road of each row there and back: (out: stops on the way, back: words)
SAME = ' the same way'
VIA = {
 '860': ('Žichlínek – Rychnov na Moravě, kostel – Staré Město', SAME), '860 Rychnov horní': ('Žichlínek – Rychnov na Moravě, horní – Staré Město', SAME),
 '870': ('Lubník – Tatenice – Krasíkov – Třebařov', ' through Koruna'),
 '906': ('Hylváty – Knapovec – Dolní Houžovec – Horní Dobrouč – Ostrov', ' by Ostrov, Horní Dobrouč, Dolní Houžovec, Knapovec and the hospital'),
 '911': ('Rudoltice – Ostrov – Dolní Dobrouč', SAME), '912': ('Horní Třešňovec – Horní Čermná – Bystřec', SAME), '913': ('Horní Čermná – Dolní Čermná – Verměřovice – Letohrad, bus station', SAME),
 '913 Dolní Čermná': ('Lanškroun, pivovar – Jakubovice', SAME), '934': ('Luková – Damníkov – Třebovice – Rybník', SAME), '935': ('Skuhrov – Ostrov, pošta', SAME),
 '954': ('Heřmanice – Dolní Lipka – Boříkovice – Červená Voda', ' by Červená Voda, Boříkovice and Dolní Lipka'), '950 Štíty': ('Červená Voda – Březná', SAME), '950 Albrechtice': ('Albrechtice, obecní úřad', SAME),
 '964': ('Výprachtice – Čenkovice – Orličky', SAME), '964 Horní Heřmanice': ('Výprachtice – Dolní Heřmanice', SAME), '951': ('Králíky, bus station – Červený Potok – Malá Morava', SAME),
 '980 Dolní Morava': ('Králíky, bus station – Červený Potok', SAME), '961': ('Jamné, škola', SAME),
 '970': ('Lukavice', SAME), '971': ('Letohrad, bus station – OEZ – Šedivec – Nekoř – Pastviny – Klášterec', SAME), '972': ('Černovír – Hnátnice – Písečná', SAME), '972 Žampach': ('Černovír – Hnátnice – Žampach, Hlavná – Písečná', ' straight, by Písečná and Hnátnice'),
 '973': ('Černovír – Lanšperk', SAME), '982': ('Dlouhoňovice – Hejnice – Česká Rybná – Záchlumí – Rybná', SAME), '902': ('Ústí, bus station – Libchavy – Hejnice – Česká Rybná – Žamberk – Kunvald', SAME), '970 OEZ': ('Lukavice', ' by Letohrad, náměstí and Lukavice'),
 '900': ('Dlouhá Třebová – Hylváty', SAME), '903': ('Choceň – Brandýs – Sudslava', SAME), '905': ('Hrádek – Voděrady – Svatý Jiří – Oucmanice', SAME), '920': ('Zálší – Svatý Jiří – Hrádek – Kerhartice', SAME),
 '930': ('Němčice', SAME), '930 Svinná': ('Svinná – Němčice', SAME), '931 Česká Třebová': ('Dlouhá Třebová – Ústí nad Orlicí – Vamberk', ' by Vamberk, Doudleby and Ústí nad Orlicí'),
 '932': ('Řetůvka – Sloupnice – České Heřmanice', SAME), '933': ('Pazucha – Kozlov – Semanín', SAME), '940': ('Choceň – Svatý Jiří – Hrádek – Kerhartice', SAME),
 '923': ('Zádolí – Leština – Nové Hrady', SAME), '923 Javorník': ('Džbánov – Javorník – Libecina, Javorníček – Podhořany – Nové Hrady', SAME), '924': ('Vanice – Řepníky – Střemošice – Luže', ' by Luže, Střemošice, Řepníky and Vanice, náves'),
 '927': ('Vraclav – Stradouň – Jenišovice', SAME)}
ROW = {      # the lines of three or four rows: how each row goes on after its first stop and minute
 '910 + 870': [' as 910 – Opatov – Rudoltice', ' as 870 – Tatenice – Koruna – Třebařov', ' as 870 – Třebařov – Koruna – Tatenice', ' as 910 – Rudoltice – Opatov'],
 '870 + 871': [' as 870 – Lubník', ' by Strážná and Cotkytle, Janoušov', ' as 871 – Cotkytle – Janoušov – Strážná', ''],
 '904 + 907': [' as 904 – Dolní Dobrouč – Lanšperk', ' as 907 – Skuhrov – Ostrov', ' as 907 – Ostrov – Skuhrov', ' as 904 – Lanšperk – Dolní Dobrouč'],
 '950 + 980': [' as 950 – Štíty – Červená Voda', ' as 980 – Mladkov – Pastviny – Klášterec', ' as 980 – Klášterec – Pastviny – Mladkov', ' as 950 – Červená Voda – Štíty'],
 '903 + 940': [' as 903 – Sudslava – Brandýs', ' by Svatý Jiří and Voděrady', ' as 940 – Voděrady – Svatý Jiří', ' by Brandýs and Sudslava'],
 '964 Výprachtice': [' round by Bystřec, Výprachtice and Orličky', ' by Orličky and Čenkovice', ' by Čenkovice and Orličky', ' round by Bystřec, Výprachtice and Orličky'],
 '953': ['', ' through Králíky', ''], '963 + 960': [' – Líšnice – Nekoř', ' as 960 – Mistrovice – Letohrad, bus station', ' as 960 – Letohrad, bus station – Mistrovice', ' – Nekoř – Líšnice'],
 '962': ['', ' back', ' round by Těchonín, Studené and Bredůvka'], '243': ['', '', ' by Bartošovice and Kunvald', ' by Kunvald'],
 '931': [' – Libchavy – Potštejn – Vamberk – Rychnov', ' – Rychnov – Vamberk – Potštejn – Libchavy', '', ' – Potštejn – Libchavy'],
 '991': [' – Vamberk – Kostelec – Týniště – Třebechovice', ' – Třebechovice – Týniště – Kostelec', ''],
 'MHD Ústí nad Orlicí, bus station first': [' by Pod lesem, the railway station, bus station, cemetery, hospital and Hylváty', ' by the bus station, hospital, Hylváty, the railway station and Kerhartice, pošta'],
 'MHD Ústí nad Orlicí, Hylváty first': [' by Kerhartice, pošta, the railway station, Hylváty, hospital, cemetery and bus station', ' by Hylváty, hospital, cemetery, the bus station, railway station and Pod lesem'],
 '943': [' – Skořenice', ' straight by Skořenice', ' – Skořenice – Kostelecké Horky – Čermná', ' by Čermná and Skořenice'],
 '922': [' – Džbánov – Javorník – Bučina – Cerekvice – Bučina – Příluka', ' – Příluka – Bučina – Cerekvice – Hrušová', ' – Hrušová – Cerekvice – Bučina – Příluka', ' – Příluka – Bučina – Cerekvice – Hrušová'],
 '925': [' – Domoradice – Pěšice – Řepníky', ' the same way back', ' – Vraclav – Domoradice', ' by Svařeň and Vanice'],
 '926': [' – Sruby', ' by Dobříkov, Týnišťko and Sruby', ' by Sruby, Dobříkov and Týnišťko', ' – Sruby']}
EXTRA = {
 '910 + 870': 'At Lanškroun the bus goes on with the passengers on board, out after 5 minutes; on the way back it waits there 46 minutes for the real :20.',
 '870 + 871': 'At Tatenice the bus goes straight on with the passengers on board, so that stop gets no time.',
 '904 + 907': 'At Ústí nad Orlicí the bus goes on after 5 or 6 minutes with the passengers on board.',
 '950 + 980': 'At Králíky the bus goes on after 3 or 4 minutes with the passengers on board.',
 '903 + 940': 'At Choceň, railway station the bus goes straight on with the passengers on board, so that stop gets no time.',
 '913': 'At Letohrad, bus station the bus from OEZ calls at :41.',
 '934': 'The 12:35, 15:35 and 18:35 from Lanškroun leave 5 minutes earlier in reality.',
 '950 Štíty': 'The shift bus of the works: with the 8-hour repeats also 4:57, 20:57, 6:03 and 22:03.',
 '950 Albrechtice': 'Albrechtice, bytovky and horní konec have no other bus.',
 '961': 'The bus turns at Jamné in a minute, as the real one does.',
 '973': 'The 13:59 and the 14:59 from Letohrad leave 4 minutes later here, so that one bus runs all of it.',
 '982': 'The 12:25 really turns at Záchlumí, Bohousová and the 18:35 at Česká Rybná.',
 '931 Česká Třebová': 'The 18:44 from Rychnov really ends at Ústí nad Orlicí.',
 '970 OEZ': 'The bus waits at the works for the end of the shift.',
 '931': 'With the 8-hour repeats at 20:26 and 4:26, 22:22 and 6:22 the first two are the shift buses of the works. From Ústí nad Orlicí the bus runs to Vamberk without passengers.',
 '924': 'The 17:15 really ends at Luže; the 18:10 back is typed because every bus out needs one back.',
 '953': 'The bus turns at Dolní Hedeč in a minute, as the real one does.', '962': 'The bus turns at Sobkovice in a minute, as the real one does.',
 '943': 'The bus turns at Kostelecké Horky in a minute, as the real one does.', '925': 'At Popovec the bus turns without a wait, as the real one does.',
 '963 + 960': 'It changes number at Jablonné, autobusová stanice, where it waits 8 minutes. Apart, 963 needs 2 buses and 960 one more.',
 '991': 'From Vamberk the bus runs back to Rychnov without passengers.'}
def why(s):
    name, every, legs = s['name'], s['every'], s['legs']; n = need(every, legs); x = EXTRA.get(name, '')
    if name in ROW:
        o = []
        for i, (g, v) in enumerate(zip(legs, ROW[name])):
            if not pax(g): o.append(f"{sh(g['fr'])} to {sh(g['to'])} empty, without a time"); continue
            if g.get('untimed'): o.append(f"on at once as {g['lines'][0]}{v} to {sh(g['to'])}, {g['rt']} minutes"); continue
            o.append(f"{sh(g['fr'])} {mins(every, g)}{v}{' – ' if ' –' in v else ' to '}{sh(g['to'])}, {g['rt']} minutes" if g['fr'] != g['to'] else f"{sh(g['fr'])} {mins(every, g)}{v} back to {sh(g['to'])}, {g['rt']} minutes")
        k = sum(not g.get('untimed') for g in legs)
        t = f"Every {every}, {bus(n)}, {w(k)} rows with one time each: " + '; '.join(o) + '.'
        t = t.replace(' back to Jablonné nad Orlicí, 10', ' to Jablonné nad Orlicí, 10').replace('back to Vysoké Mýto', 'to Vysoké Mýto')
    else:
        a, b = legs; v, back = VIA[name]
        t = f"Every {every}, {bus(n)}: {sh(a['fr'])} {mins(every, a)} – {v} – {sh(a['to'])}, {a['rt']} minutes; {sh(b['fr'])} {mins(every, b)} back{back}, {b['rt']} minutes."
    return (t + ' ' + x).strip()
# ------------------------------------------------------------------------------------------------ notes
r2 = lambda L, a, b: (R(L, a, b), R(L, b, a))
def cnt(L, a, b):
    x, y = r2(L, a, b); return f'{w(x)} real buses each way' if x == y else f'{w(x)} real buses out and {w(y)} back'
N = {}
N['860'] = (f"Lanškroun – Rychnov na Moravě – Moravská Třebová every hour, by turns straight (860) and by Rychnov, horní (860 Rychnov horní). The 12:40, 13:40, 14:40, 15:40 and 16:40 from Lanškroun and the 12:45, 13:40, 14:45, 16:45 and 18:45 from Moravská Třebová are real minutes. "
  "Simplified: by Rychnov, horní the real buses go twice each way, here every second one. The 14:21 from Třebařov, škola to Lanškroun by Rychnov, horní is left off; 870 and 860 run there.")
N['870'] = (f"Lanškroun – Tatenice – Třebařov – Moravská Třebová every hour, on two lines that take turns, and Lanškroun – Tatenice – Herbortice. 910 + 870 comes from Svitavy as the fast 910 by Rudoltice and runs on through Lanškroun, as the real 15:05, 16:05 and 18:05 from Svitavy do; 870 starts at Lanškroun. "
  "870 + 871 runs on at Tatenice as 871, as the real 12:00 and 15:00 from Lanškroun and the 13:44 from Herbortice do. "
  f"Simplified: {w(R('870', LA, MT))} real buses go out to Moravská Třebová and {w(R('870', MT, LA))} come back. From Moravská Třebová the real 17:45 and 18:45 go straight, here all go by Koruna; out, every second bus does (really only the 18:45). The 15:10 from Lanškroun goes by Žichlínek, where 860 stops; the 14:21 of 860 from Třebařov, škola to Lanškroun is left off.")
N['871'] = ("Tatenice – Strážná – Cotkytle – Herbortice every 90 minutes. On the card of 870: the bus comes from Lanškroun as 870 and runs on at Tatenice. "
  f"Simplified: {w(R('871', TT, 'Cotkytle, obecní'))} real buses out and {w(R('871', 'Cotkytle, obecní', TT))} back at uneven minutes; the 16:14 out and the 16:59 back only reach Cotkytle, and one trip out and two back call at Janoušov, here all do.")
N['910'] = "Svitavy – Opatov – Rudoltice – Lanškroun, the fast buses. On the card of 870: they run on from Lanškroun to Moravská Třebová as 870. The buses of 910 by Luková are on the Svitavsko page." 
N['904'] = ("Dolní Čermná – Dolní Dobrouč – Ústí nad Orlicí – Ostrov – Lanškroun every hour at the real minutes: 904 runs on at Ústí nad Orlicí as 907, and 907 as 904, with the passengers on board. In the afternoon every real 907 from Lanškroun does so, and of the 904 from Dolní Čermná the 13:01, 16:01 and 17:01. "
  "The 17:36 from Lanškroun and the 17:38 from Ústí nad Orlicí really go by Rudoltice, ten minutes longer; 911 runs there every hour.")
N['907'] = "Lanškroun – Ostrov – Ústí nad Orlicí, every hour. On the card of 904: every bus runs on at Ústí nad Orlicí as 904 or comes from there as 904." 
N['906'] = ("Ústí nad Orlicí – Knapovec – Dolní Houžovec – Ostrov – Lanškroun every two hours with one bus. Simplified: the real buses leave Ústí nad Orlicí at 12:50 and 14:30 (only to Dolní Houžovec, back at 13:20 and 15:00) and at 15:40 and 18:40 to Lanškroun, and none comes back from there in the afternoon. Here every bus runs the whole way and back. The real 15:00 from Dolní Houžovec goes by the town railway stop instead of the hospital.")
N['911'] = "Lanškroun – Rudoltice – Ostrov – Dolní Dobrouč – Letohrad every hour, :36 from both ends as in reality. Neither end really has a bus at 17:36. The 12:36 from Lanškroun and the 14:31 from Letohrad also call at Letohrad, OEZ, where 913, 960 and 971 stop."
N['912'] = "Lanškroun – Horní Čermná – Bystřec – Jablonné every hour: Lanškroun :29 as in reality, Jablonné :49 instead of :52. With the real :52 the bus is back a minute too late for the :29 and the line needs 3 buses."
N['913'] = ("Lanškroun – Horní Čermná – Dolní Čermná – Verměřovice – Letohrad every hour: Lanškroun :36 and Letohrad, bus station :41, the real minutes. Here every bus goes on to Letohrad, OEZ, as the real 12:36 and 13:36 do. 913 Dolní Čermná is the short road by Jakubovice, 12:36 and 14:36 out, 13:05 and 15:05 back as in reality. "
  "Left off: the 15:59 from Lanškroun by Horní Třešňovec and Verměřovice to Jablonné, the only bus between Dolní Čermná and Jablonné; 912 runs from Lanškroun and Horní Třešňovec to Jablonné. The 16:36 from Lanškroun goes by Jakubovice and the 17:41 from Letohrad by Horní Třešňovec.")
N['934'] = "Lanškroun – Luková – Damníkov – Třebovice – Česká Třebová every hour: Lanškroun :40, Česká Třebová :37. The 17:35 from Česká Třebová really turns at Třebovice, pila (back 17:53), and none runs at 17:40 from Lanškroun."
N['935'] = ("Česká Třebová – Skuhrov – Ostrov – Lanškroun every two hours with one bus; the 14:33, 16:33 and 18:33 from Česká Třebová are real minutes. Simplified: the real buses also leave at 13:33, they turn at Ostrov, pošta (back 14:06, 15:06 and 17:06) and only the 18:33 goes on to Lanškroun.")
N['950'] = (f"Lanškroun – Štíty – Červená Voda – Králíky – Pastviny – Žamberk every hour at the real minutes: 950 runs on at Králíky as 980 and 980 as 950, with the passengers on board (from Lanškroun at 12:37, 14:37 and 15:37, from Žamberk at 13:32, 14:32, 15:32 and 17:32). "
  f"Simplified: between Lanškroun and Králíky {cnt('950', LA, KR)}, at the same minutes but with gaps of two hours. 950 Štíty is the shift bus of the Štíty works and 950 Albrechtice the school bus to horní konec, both at their real minutes. "
  "The short trips between Králíky, Červená Voda and Moravský Karlov (13:04, 13:22, 16:01 and 17:22) are left off; this line and 954 run there.")
N['954'] = ("Králíky – Heřmanice – Boříkovice – Červená Voda – Moravský Karlov every two hours with one bus; the 15:16 from Králíky and the 14:31 from Moravský Karlov are real minutes. Simplified: the real buses run in pieces: the 12:41 from Králíky ends at Červená Voda and runs straight back as 950, "
  "and the 13:46 turns at Dolní Lipka, horní. Two trips of 950 also join Králíky and Moravský Karlov on the straight road (13:22 out, 16:01 back); they are left off.")
N['964'] = (f"Three lines through Výprachtice: 964 Lanškroun – Jablonné, 964 Horní Heřmanice at the real minutes, and 964 Výprachtice, the real afternoon of one bus from Jablonné: two rounds by Bystřec and back by Orličky, at 12:20 and 14:30, and between them there and back by Orličky. Simplified: only the 15:46 and the 18:21 from Lanškroun and the 15:30 from Jablonné really run the whole way between the two towns; "
  f"the others are pieces to Výprachtice or Orličky. Together there are {w(Y('964', LA, VY))} buses out and {w(Y('964', VY, LA))} back between Lanškroun and Výprachtice (really {w(R('964', LA, VY))} each way) and {w(Y('964', JA, 'Orličky, obecní') - 2)} out and {w(Y('964', 'Orličky, obecní', JA))} back between Jablonné and Orličky (really {w(R('964', JA, 'Orličky, obecní'))} and {w(R('964', 'Orličky, obecní', JA))}).")
N['951'] = ("Králíky – Malá Morava – Hanušovice every two hours with one bus; the 15:19 from Králíky and the 12:06 and the 16:06 from Hanušovice are real minutes, the others have no real 951. The 13:19 stands for the 13:55 of line 227 (Hanušovice – Malá Morava – Králíky), whose trips to Králíky are not typed on the Olomoucký kraj pages.")
N['953'] = ("Králíky town buses to Dolní Hedeč and Horní Lipka, one bus in turn every 160 minutes. The 13:43 and the 16:23 to Dolní Hedeč, the 13:53 and the 16:33 back and the 14:21 from Horní Lipka are real minutes. Simplified: to Horní Lipka the real buses also leave at 12:06 and 16:21, back at 12:21 and 16:36. "
  "The 16:19 really starts at the railway station and the 16:33 ends there.")
N['980'] = ("Žamberk – Pastviny – Mladkov – Králíky every hour is on the card of 950: the buses run on to Lanškroun. 980 Dolní Morava runs from Králíky to Dolní Morava every 90 minutes: the 12:49 and the 14:23 and, back, the 13:18 and the 14:48 are real minutes; the real 15:23 and 17:49 (back 15:48 and 18:18) are half an hour off. "
  "The 18:18 from Dolní Morava really goes on to Žamberk; here change at Králíky.")
N['963'] = ("Žamberk – Líšnice – Nekoř – Jablonné and Jablonné – Mistrovice – Letohrad every hour at the real minutes. The same two buses run both lines: at Jablonné everyone gets off, and the bus goes on with the other number. Here every 960 goes on to Letohrad, OEZ, as the real 13:10 and 14:10 from Jablonné do (back at 13:30 and 14:30); from the Letohrad bus station it leaves at the real :32.")
N['961'] = "Jablonné – Jamné nad Orlicí every 90 minutes with one bus; the 15:20, 16:50 and 18:20 from Jablonné are real minutes, the real 13:20 is half an hour from a bus here. Four real buses each way."
N['962'] = "One bus from Jablonné in turn to Sobkovice and back and round Těchonín, each every two hours. The 13:25, 15:25 and 14:50 are real minutes, the 12:45 and the 17:20 are 5 minutes off. The real 14:20 to Sobkovice and the 15:50 and the 18:25 round Těchonín have no bus here at their time."
N['970'] = f"Letohrad – Lukavice – Žamberk every 30 minutes at the real minutes, Letohrad :06 and :36, Žamberk :05 and :35. Thirteen real buses each way, before 13:00 and after 17:00 only every hour. 970 OEZ is the shift bus of the OEZ works, the real 13:30 from Žamberk and 14:08 back. The 13:05 from Žamberk and the 14:31 from Letohrad also go round by OEZ in reality, here they run straight."
N['971'] = (f"Letohrad – Nekoř – Pastviny – Klášterec – České Petrovice every 80 minutes. Simplified: really {w(R('971', OEZ, 'Nekoř, nám'))} buses go from Letohrad to Nekoř, five of them on to Klášterec and three to České Petrovice, and {w(R('971', 'Nekoř, nám', LE))} come back; here every bus runs the whole way. "
  "Only one trip each way really starts or ends at Letohrad, kulturní dům. The 14:16 from Nekoř by U Lehků is left off.")
N['972'] = "Letohrad – Písečná – Hnátnice – Ústí nad Orlicí every hour, close to the real minutes all afternoon; every second bus to Letohrad goes round by Žampach, Hlavná (972 Žampach), as the real 13:41 and 15:36 do. The 18:32 from Letohrad really goes on to the Ústí nad Orlicí railway station."
N['973'] = "Ústí nad Orlicí – Lanšperk – Letohrad, the fast road between the two towns: three buses out at their real minutes, 13:41, 14:41 and 15:41, and three back. The 16:03 back has no real bus. All its stops also have 904 or 911."
N['982'] = "Žamberk – Hejnice – Česká Rybná – Slatina nad Zdobnicí, three buses each way with one bus. From Žamberk they leave at their real minutes; really only the 15:00 goes to Slatina, the others turn earlier (back from Záchlumí at 12:50 and from Česká Rybná at 19:00)."
N['243'] = "Bartošovice – Kunvald – Žamberk, the four real afternoon trips of one bus, in their real order: 13:34, 13:49, 14:15 and 15:07."
N['902'] = (f"Ústí nad Orlicí – Libchavy – Žamberk – Kunvald – Rokytnice every hour at the real minutes, :41 and :00. Every bus goes by Česká Rybná, really the 11:41 out and those from 15:00 back. The 16:41 really ends at Kunvald and the 19:41 at Žamberk; none leaves Ústí nad Orlicí at 18:41 or Rokytnice at 12:00 and 18:00.")
N['900'] = "Česká Třebová – Dlouhá Třebová – Ústí nad Orlicí every 30 minutes at the real minutes: Česká Třebová :02 and :32, Ústí nad Orlicí :18 and :48 (from 16:23 the real ones leave 5 minutes later). After 17:32 and before 12:32 the real buses run every hour."
N['903'] = (f"Ústí nad Orlicí – Brandýs – Choceň every hour at the real minutes, by turns on to Vysoké Mýto (903) and on as 940 to Sloupnice (903 + 940). The real 15:17 from Ústí nad Orlicí runs on at Choceň as 940 and the 15:04 of 940 from Sloupnice as 903, with the passengers on board. "
  f"Simplified: {w(R('903', US, 'Rviště'))} real buses leave Ústí nad Orlicí and {w(R('903', 'Orlické Podhůří, Rviště', US))} come in; the 16:17 goes to Choceň, kino straight from Podlesí, without Mostek and Brandýs, the 18:37 turns at Rviště and the 15:32 from Choceň ends at Brandýs, here every bus runs the whole way. All five real 940 between Choceň and Sloupnice are on these minutes.")
N['905'] = "Ústí nad Orlicí – Hrádek – Svatý Jiří – Brandýs nad Orlicí every two hours with one bus. All five real trips are on these minutes: 12:16 and 14:16 from Ústí nad Orlicí, 13:04, 15:04 and 17:04 back. The 17:04 really starts at the Brandýs railway station."
N['920'] = "Vysoké Mýto – Zálší – Svatý Jiří – Ústí nad Orlicí, the three real afternoon buses each way."
N['930'] = (f"Česká Třebová – Němčice – Litomyšl every 40 minutes, on two lines that take turns: 930 straight and 930 Svinná through Svinná. Simplified: {w(R('930', CT, LI))} real buses out and {w(R('930', LI, CT))} back at uneven minutes. Only the 14:58 from Česká Třebová really calls at Svinná in the afternoon, and that village has no other bus.")
N['931'] = "The shift bus from Ústí nad Orlicí to Kvasiny and back, which then takes the 17:40 from Vamberk, and 931 Česká Třebová to Rychnov nad Kněžnou, all at their real minutes. The Transdev buses of 931 are on the Rychnovsko page."
N['932'] = (f"Česká Třebová – Sloupnice – Vysoké Mýto every 80 minutes; the 12:21 and the 16:21 from Česká Třebová and the 12:33 and the 16:33 from Vysoké Mýto are real minutes. Simplified: really every second bus runs the whole way and the others turn at Řetůvka or Sloupnice, "
  f"{w(R('932', CT, 'Řetůvka, kř'))} out of Česká Třebová and {w(R('932', VM, SLO))} out of Vysoké Mýto. Here all run through.")
N['933'] = "Litomyšl – Pazucha – Kozlov – Česká Třebová every two hours with one bus; except for the 12:35 from Litomyšl and the 13:20 from Česká Třebová all its real trips are on these minutes."
N['991'] = "Rychnov nad Kněžnou – Hradec Králové at 13:15 and back at 15:05 as far as Vamberk, the two real trips of the afternoon."
N['705100'] = (f"Town line of Ústí nad Orlicí: two buses go round the town in opposite directions, one from the railway station by the bus station first, the other by Hylváty first. Every second round goes out to Kerhartice, splav and the next one starts there. "
  "Simplified: ten real rounds each way leave the railway station at uneven minutes, here twelve; Kerhartice has twelve buses each way, really eight. The two buses take the two roads through Kerhartice (Pod lesem, or pošta and střed) in opposite directions. Two real rounds run by Letohradská instead of Na Štěpnici.")
N['940'] = ("Vysoké Mýto – Choceň – Svatý Jiří – Ústí nad Orlicí every two hours with one bus. Simplified: the real buses leave Vysoké Mýto at 13:15, 15:15 and 18:15 and Ústí nad Orlicí at 15:46, 17:26 and 18:46 (the 17:26 only to Choceň, by Voděrady). "
  "Choceň – Voděrady – Sloupnice is on the card of 903.")
N['943'] = "Choceň – Skořenice – Kostelecké Horky – Borohrádek, one bus at the real minutes: 12:40 and 16:40 to Kostelecké Horky (back 13:05 and 17:05), 15:00 to Borohrádek (back 15:45). The 19:00 and the 19:45 have no real bus."
N['922'] = (f"Vysoké Mýto – Cerekvice – Příluka – Nové Hrady every 80 minutes with one bus, out by turns on two roads: by Džbánov and Javorník, and by Hrušová. Simplified: five real buses go out, at 12:30, 13:45, 15:00, 16:10 and 17:30, and two come back (14:33 and 15:40). "
  "The 13:45 goes by both Džbánov and Hrušová and the 17:30 leaves out Cerekvice.")
N['923'] = (f"Vysoké Mýto – Nové Hrady – Proseč on two roads: 923 by Zádolí and Leština every 80 minutes, 923 Javorník by Džbánov, Javorník and Podhořany every 160. Simplified: four real buses each way run by Zádolí and two each way by Javorník. The 16:05 from Vysoké Mýto by Javorník goes through Leština and ends at Nové Hrady, "
  "and the 13:53 and the 16:50 back by Javorník start there. The short trips between Nové Hrady and Proseč (13:20 and 13:40) and the 18:20 from Luže to Nové Hrady are left off.")
N['924'] = "Vysoké Mýto – Řepníky – Střemošice – Luže – Skuteč, three buses out and three back with one bus. In Vysoké Mýto the 14:30 and the 15:30 really go by Knířov and Vanice, náves, the 12:30, 13:20 and 17:15 by Vanice."
N['925'] = ("Vysoké Mýto – Domoradice – Řepníky – Luže every two hours, and between those trips a round to Řepníky, Popovec, all by one bus. The 13:30 and the 15:30 from Vysoké Mýto are real minutes. Simplified: the 16:45 to Luže goes by Svařeň; the round to Popovec really runs once, at 14:55, straight to Domoradice. "
  "Here it goes out by Vraclav, as the real 17:35 does. The line runs on a detour timetable until 30 June 2027.")
N['926'] = ("Vysoké Mýto – Sruby – Choceň with one bus, by turns on the short road and by Dobříkov and Týnišťko: from Choceň about every 90 minutes, from Vysoké Mýto after one and two hours by turns. The 14:40 and the 15:40 from Vysoké Mýto and the 13:25 from Choceň are real minutes. Simplified: really the 12:40 out and the 15:07, 16:00 and 17:55 back go by Týnišťko, "
  "the others take the short road.")
N['927'] = (f"Vysoké Mýto – Vraclav – Jenišovice – Luže every two hours with one bus; the 18:20 from Vysoké Mýto and the 15:30 from Luže are real minutes. Simplified: the real buses leave at uneven minutes and turn at Vraclav (14:05), Jenišovice (12:05, 16:10) or Luže (14:45, 18:20); here all run to Luže and back through Stradouň. "
  "925 also calls at Vraclav. The line runs on a detour timetable until 30 June 2027.")
assert set(N) == set(D) | {'871', '907', '910'}, set(N) ^ set(D)

# ------------------------------------------------------------------------------------------------ To check: what is typed against the real trips, counted
def grp(xs):
    """[(stop, minute)] -> 'Lanškroun 14:05 and 17:50, Ostrov 15:05'"""
    o = {}
    for z, m in xs: o.setdefault(z, []).append(m)
    return '; '.join(f'{z} {lst(hm(m) for m in sorted(set(v)))}' for z, v in o.items())
OTHER = {   # another way, with its buses
 '907': '',
 '950': 'every 80 between Lanškroun and Králíky, 2 buses, and 980 on its own every 60, 2 buses: the same 4, but nobody rides through at Králíky.', '932': 'the whole road every 120 and the short trips to Řetůvka and Sloupnice every 120, at the real minutes: 4 buses instead of 2.',
 '903': 'every 80 from Ústí nad Orlicí to Vysoké Mýto, 3 buses, and Choceň – Sloupnice on its own, 1 bus: the same 4.', '930': 'every 60 at :10 and :28 and every 120 at :40 and :58, with a bus of its own for Svinná: 4 buses instead of 2.',
 '940': 'Vysoké Mýto at the real :15 in odd hours, the same bus; from Ústí nad Orlicí it then leaves with 905.', '871': '', '923': '923 every 120, 2 buses in all: Leština and Libecina have fewer buses than really.',
 '912': 'Jablonné at the real :52: 3 buses instead of 2.', '922': 'the real minutes, every 480: at least 2 buses and three empty runs back.', '935': 'every 60 to Ostrov, pošta at the real minutes, 1 bus: eight each way instead of the real four.',
 '961': 'every 120, the same bus: four each way as really, two of them at the real minute.', '951': 'every 240, the same bus: only the real minutes, and none from Králíky between 11:19 and 15:19.', '906': 'the real minutes, every 480: 2 buses.',
 '964': 'without 964 Výprachtice, 2 buses: Orličky then has four buses from Jablonné instead of the real five, and none runs by Bystřec.', '980': 'Dolní Morava at the real minutes, every 480, the same bus: four times in each row instead of one.',
 '971': 'every 120, 1 bus: Šedivec and Nekoř then have four buses out instead of the real six.', '927': 'the bus of the timetable every 480, at least 2 buses.', '926': 'the real minutes, every 480: at least 2 buses.', '925': 'without the round to Popovec, the same bus: Popovec then has none.',
 '962': 'the real minutes, every 480: 2 buses.', '953': 'the real minutes, every 480: at least 2 buses.', '954': 'with the 12:41, 13:04, 13:22, 13:46, 16:01 and 17:22 at their real minutes: six rows, the same bus.', '870': 'all of 870 from Svitavy, every 60: 4 buses instead of these 3 (without 870 + 871).',
 '705100': 'every 60, each round out to Kerhartice, the same two buses: eight rounds each way instead of the real ten.', '982': 'the real minutes back (12:50 from Záchlumí, 19:00 from Česká Rybná): 2 buses.', '973': 'every 60, the same bus: eight each way for the real three and two.',
 '905': 'the real minutes, every 480, the same bus.', '920': '', '924': 'every 120, the same bus: four each way.', '943': 'the round to Borohrádek only once in eight hours: a line of its own and 1 bus more.', '972': 'one line every 60 by Žampach, Hlavná, the same 2 buses.', '860': 'one line every 60 by Rychnov, horní, the same 2 buses.',
 '913': 'without 913 Dolní Čermná, 1 bus less: Jakubovice then has no bus.', '934': 'every 80, 1 bus: six each way to Lanškroun as really, but Rybník and Třebovice have one fewer.',
 '970': '970 every 40, 1 bus: twelve each way instead of the real thirteen.', '902': 'every 80, 2 buses: six each way instead of the real seven between Ústí nad Orlicí and Žamberk.', '900': 'every 40, also 3 buses: twelve each way, one fewer than really from Česká Třebová.', '911': 'every 80, also 2 buses.', '904': 'apart, 904 every 60 and 907 every 90, 3 buses as well.',
 '963': 'every 80, 2 buses: six each way, one fewer than really from Žamberk.', '933': 'the real minutes, every 480, the same bus.'}
SKIP = {'243', '920', '931', '991', '933'}          # every bus here is a real one at its own minute
chk = []
for L in D:
    if L in SKIP: continue
    f, i = [t for l in [L] + [a for a, b in HOST.items() if b == L] for t in far(l)], idle(L); f = [(sh(t['S'][0]), t['dep']) for t in f]; i = [(sh(z), m) for z, m in i]
    s_ = D[L]['sims']; ty = lst(f"{s['name']} every {s['every']}" for s in s_) if len(s_) > 1 else f"Every {s_[0]['every']}"
    nb = sum(need(s['every'], s['legs']) for s in s_); rn = real_need([t for t in T[L] if IN(t['dep'])])
    txt = f"{ty}, {bus(nb)}." + (f' Real trips more than {FAR} minutes from a bus here: {grp(f)}.' if f else '') + (f' Buses here with no real one within {FAR} minutes: {grp(i)}.' if i else '')
    chk.append([L, txt, OTHER[L][0].upper() + OTHER[L][1:]])
c['owner_checks'] = [[c['line_labels'].get(x[0], x[0])] + x[1:] for x in chk]

strip = lambda g: {k: v for k, v in g.items() if k[0] != '_'}
c['lines'] = {L: dict(core=x['core'], note=N[L], sim=[dict(name=s['name'], every=s['every'], legs=[strip(g) for g in s['legs']], why=why(s), **({'window': s['window']} if s.get('window') else {})) for s in x['sims']]) for L, x in D.items()}
# the numbers whose buses are on another card
for a, core, z in (('960', [JA, 'Mistrovice, tělocvična', LE], 'Jablonné – Mistrovice – Letohrad, OEZ, every hour. On the card of 963: the same buses run both lines, and everyone gets off at Jablonné.'),
                ('871', [TT, 'Cotkytle, obecní úřad', 'Cotkytle, Herbortice, točna'], N['871']), ('907', [LA, 'Ostrov, pošta', US], N['907']), ('910', [SA, 'Opatov, obecní úřad', LA], N['910'])):
    c['lines'][a] = dict(core=core, note=z, sim=[])
# ------------------------------------------------------------------------------------------------ stops with no line, lines left out
c['coverage_exceptions'] = {
 'Vinary, obecní úřad': 'Three trips of 927 stop here (12:21, 15:53 and 16:47); the others stop at Vinary, zvonička in the same village, where 927 runs both ways every two hours.',
 'Nekoř, rozcestí U Lehků': 'One trip of 971 in the afternoon (14:16 from Nekoř) and one in the morning take this road. Nekoř and Šedivec are on 971.'}
c['unmodelled'] = {
 '241': 'One morning trip, Žamberk 7:22 to Rokytnice through Kunvald; every stop is on 902.',
 '947': 'Lanškroun – Ústí nad Orlicí – Žamberk – Deštné, a winter bus: weekends and holidays from 19 December to 29 March, and 28 to 31 December.',
 '866': 'One evening trip, Lanškroun 22:30 to Rychnov na Moravě through Luková and Trpík. Its stops are on 934 and 860; Trpík is on 910 of the Svitavsko page.',
 '915': 'Lanškroun 14:46 to Bystřec through Horní and Dolní Čermná and back at 15:25, only on Mondays, Tuesdays and Thursdays. Its stops are on 912 and 913.'}
on = {z for x in D.values() for s in x['sims'] for g in s['legs'] for z in g['stops']}
assert all(z in on for t in T['241'] + T['915'] for z in t['S']) and {z for t in T['866'] for z in t['S'] if z not in on} == {'Trpík'}, 'a stop of a left-out line is on no line'
assert R('970', LE, ZA) + 1 == R('970', ZA, 'Letohrad') == 13 and {z for s in D['973']['sims'] for g in s['legs'] for z in g['stops']} <= {z for l in ('904', '911') for t in T[l] for z in t['S']}      # said on the cards of 970 and 973
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable, except the two below.'],
 ['in', '925 and 927 Vysoké Mýto – Luže, detour until 30 June 2027', 'Typed as they run now.'],
 ['out', '917 Horní Heřmanice – Cotkytle – Tatenice – Lanškroun and 968 Jablonné – Sobkovice', 'They have no timetable after 12 December 2026. Cotkytle and Strážná are on 871, the Horní Heřmanice stops on 950 and 964, Sobkovice on 962; Sázava, SZP has no bus any more.']]
sys.path.insert(0, os.path.join(PIPE, 'audit')); from history import clean_config; clean_config(c)
json.dump(c, open(P_, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(D), 'lines,', sum(len(x['sims']) for x in D.values()), 'Simutrans lines,', sum(len(s['legs']) for x in D.values() for s in x['sims']), 'rows,', sum(need(s['every'], s['legs']) for x in D.values() for s in x['sims']), 'buses')
if os.environ.get('SHOW'):
    for L, x in c['lines'].items():
        print(f"\n[{L}] {x['note']}")
        for s in x['sim']: print(f"   {s['name']}: {s['why']}")
    print(); [print(o) for o in c['owner_checks']]
