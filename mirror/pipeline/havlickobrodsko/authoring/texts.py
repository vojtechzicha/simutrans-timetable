"""The texts of the page, read by set_lines.py: TEXT {line: (note, [why of each Simutrans line])}, CHECKS, EXC, UNMOD, STATE. Short, plain English.
W() writes the ends, minutes, running times and buses of a Simutrans line from its own rows and from the last data/derived/schedule.json, so the numbers cannot differ from the
typed values; run.py is run twice after a change of the design. CHECKS are worked out below from the same rows and the real trips."""
SCH = os.path.join(ROOT, 'data', 'derived', 'schedule.json')
NEED = {s['name']: s['need'] for L, x in (json.load(open(SCH, encoding='utf-8')) if os.path.exists(SCH) else {}).items() if L[0] != '_' for s in x['sim']}
SIM = {s['name']: s for x in LINES.values() for s in x['sim']}
_m = lambda v: int(v.split(':')[0]) * 60 + int(v.split(':')[1]); _h = lambda m: f'{m // 60}:{m % 60:02d}'
def times(g, P):
    v = sorted({_m(a) % P for a in g['at']})
    if P == 60: return ' and '.join(f':{x:02d}' for x in v)
    if P == 120: return ', '.join(f":{x % 60:02d} in {'odd' if x // 60 % 2 else 'even'} hours" for x in v)
    t = sorted(m for x in v for m in range(x, 1440, P) if 720 <= m < 1200); t = [_h(m) for m in t]
    return t[0] if len(t) == 1 else ', '.join(t[:-1]) + ' and ' + t[-1]
def W(name, *names, x='', first=None):
    """names: one text per timed row, 'A – via – B' (or 'A – via – A' for a round)"""
    s = SIM[name]; P = s['every']; n = NEED.get(name, 0); g = [q for q in s['legs'] if not q.get('untimed')]; assert len(g) == len(names), name; out = []
    for q, t in zip(g, names):
        a, *r = t.split(' – '); out.append(f"{a} {times(q, P)}" + (' – ' + ' – '.join(r) if r else '') + f", {q['rt']} minutes")
    e = [q for q in s['legs'] if q.get('untimed')]
    return f"Every {P}, {n} bus{'es' if n != 1 else ''}: " + '; '.join(out) + (f"; then {e[0]['rt']} minutes empty to the start" if e else '') + '.' + (' ' + x if x else '')

TEXT = {
# ------------------------------------------------------------------ Havlíčkův Brod: west and south
'190': ('Havlíčkův Brod – Lípa – Úsobí – Smrčná – Jihlava, every hour at the real minutes. Simplified: every bus runs the whole way. Really the 12:13 and the 17:13 from Havlíčkův Brod end at Úsobí, the 14:43 and the 18:43 from Jihlava at Lípa, a bus at 13:16 runs only from Úsobí to Lípa, and at 18:13 from Havlíčkův Brod and at 12:43, 17:43 and 19:43 from Jihlava there is no bus. The real buses that end at Lípa at 13:29 and 15:29 go on as 193 to Štoky.',
  [W('190', 'Havlíčkův Brod, Dopravní terminál – Lípa – Úsobí – Jihlava, bus station', 'Jihlava – Úsobí – Lípa – Havlíčkův Brod')]),
'191': ('Lípa – Úsobí – Herálec – Boňkov and back through Květinov to Havlíčkův Brod, every two hours at the real minutes. From Havlíčkův Brod to Lípa people take 190 (:13), as in reality. Simplified: the 16:32 really ends at Úsobí, the 18:32 from Lípa and the 17:06 and 19:06 from Boňkov have no real bus. Left out: the 12:04 from Herálec to Lípa (the 11:13 from Havlíčkův Brod coming back); the next bus from Herálec to Lípa leaves at 13:09.',
  [W('191', 'Lípa, ZŠ – Úsobí – Herálec – Boňkov', 'Boňkov – Herálec – Úsobí – Lípa – Květinov – Havlíčkův Brod, Dopravní terminál')]),
'192': ('Havlíčkův Brod – Michalovice – Květinov – Herálec – Větrný Jeníkov, every 90 minutes; the 12:13, 15:13 and 18:13 from Havlíčkův Brod are real. Simplified: two real buses are up to 34 minutes away each way, and the 16:05 and the 19:05 from Větrný Jeníkov really end at Herálec.',
  [W('192', 'Havlíčkův Brod, Dopravní terminál – Herálec – Větrný Jeníkov', 'Větrný Jeníkov – Herálec – Havlíčkův Brod')]),
'193': ('Havlíčkův Brod – Okrouhlička – Štoky – Smilov – Šlapanov every two hours at the real minutes, two rounds between Lípa and Štoky, and one bus from Jihlava to Smilov and back that is 195 as far as Štoky. Between Havlíčkův Brod and Štoky there is a bus every hour together with 194. Simplified: the 18:10 really ends at Štoky, the 13:10 from Šlapanov is the real 13:05, and the 19:10 has no real bus.',
  [W('193', 'Havlíčkův Brod, Dopravní terminál – Štoky – Smilov – Šlapanov', 'Šlapanov – Štoky – Havlíčkův Brod'),
   W('193 Lípa', 'Lípa – Suchá – Okrouhlička – Štoky', 'Štoky – Okrouhlička – Suchá – Lípa', x='The real minutes; the way back really ends at Lípa, ZŠ. The real bus comes to Lípa as 190 (13:29 and 15:29); here that is another bus.'),
   W('193 + 195', 'Jihlava, bus station – Štoky – Smilov', 'Smilov – Štoky – Jihlava', x='The number changes at Štoky, náměstí both ways: 195 between Jihlava and Štoky, 193 between Štoky and Smilov. Nobody has to change. The bus turns at Smilov at once, as the real one does. These two trips of 195 are typed only here.')]),
'194': ('Havlíčkův Brod – Skřivánek – Štoky, Zvonějov – Pávov – Jihlava, the quick road, every two hours. Simplified: every bus calls at BOSCH Pávov, really every second one; the 13:10 from Havlíčkův Brod is the real 13:00 and the 14:05 from Jihlava the real 14:00.',
  [W('194', 'Havlíčkův Brod, Dopravní terminál – Skřivánek – BOSCH Pávov – Jihlava, bus station', 'Jihlava – BOSCH Pávov – Skřivánek – Havlíčkův Brod')]),
# ------------------------------------------------------------------ Havlíčkův Brod: east
'210': ('Havlíčkův Brod – Šlapanov – Věžnice – Polná, every 80 minutes, six buses each way between 12:00 and 20:00 as in reality. Simplified: the real buses leave Havlíčkův Brod at :11 and Polná at :16, every hour with a gap in the evening.',
  [W('210', 'Havlíčkův Brod, Dopravní terminál – Šlapanov – Polná, bus station', 'Polná – Šlapanov – Havlíčkův Brod')]),
'211': ('Havlíčkův Brod – Dlouhá Ves – Přibyslav, every 80 minutes from Stavební škola, halfway between the buses of 212, so there is a bus to Přibyslav every 40 minutes. Simplified: the real buses leave Havlíčkův Brod at :08 and Přibyslav at :18 or :22, some of them from and to the square there, and the 19:08 goes round by Stříbrné Hory, where 212 runs.',
  [W('211', 'Havlíčkův Brod, Stavební škola – Dopravní terminál (4 minutes later) – Dlouhá Ves – Přibyslav, railway station', 'Přibyslav – Dlouhá Ves – Havlíčkův Brod, Stavební škola')]),
'212': ('Havlíčkův Brod – Pohled – Stříbrné Hory – Přibyslav, every 80 minutes. Simplified: the real buses leave Havlíčkův Brod at :32 and Přibyslav at :52, four and five of them between 12:00 and 20:00; here there are six each way.',
  [W('212', 'Havlíčkův Brod, Dopravní terminál – Pohled – Přibyslav, railway station', 'Přibyslav – Pohled – Havlíčkův Brod')]),
'213': ('Chotěboř – Jitkov – Oudoleň – Havlíčkova Borová, every 90 minutes; the 12:33 and the 15:33 from Chotěboř and the 14:52 from Havlíčkova Borová are real. Simplified: the other real buses are 30 minutes away. The 13:52 from Havlíčkova Borová really turns at Jitkov and goes to Havlíčkův Brod as 214.',
  [W('213', 'Chotěboř, náměstí TGM – Jitkov – Oudoleň – Havlíčkova Borová', 'Havlíčkova Borová – Oudoleň – Jitkov – Chotěboř')]),
'214': ('Havlíčkův Brod – Ždírec – Česká Bělá – Havlíčkova Borová as 214 and back through Krátká Ves as 215, every two hours. The bus really changes its number at Havlíčkova Borová; at these minutes two lines apart would need 4 buses instead of 2. The other half, out as 215 and back as 214, is on card 215. Together there is a bus every hour each way. Simplified: every bus calls in the village of Ždírec, really the 12:12 and the 14:12, and the 18:12 really ends at Česká Bělá. The 18:10 from Havlíčkova Borová by Krátká Ves is typed at 17:10 and 19:10; at 18:00 a bus runs by Kojetín.',
  [W('214 + 215', 'Havlíčkův Brod, Dopravní terminál – Ždírec – Česká Bělá – Havlíčkova Borová', 'Havlíčkova Borová – Česká Bělá – Krátká Ves – Havlíčkův Brod', x='The number changes at Havlíčkova Borová, where everyone gets off: 214 out, 215 back.')]),
'215': ('Havlíčkův Brod – Pohled – Krátká Ves – Česká Bělá – Havlíčkova Borová as 215 and back through Kojetín as 214, every two hours; the other half is on card 214. Simplified: every bus out calls in the village of Pohled, really the 17:12 and the 19:15. The 14:00 from Havlíčkova Borová stands for the real 14:10 from Jitkov (Česká Bělá 14:17); at Jitkov the buses to Havlíčkův Brod are at 13:17 and 15:17. Every bus back calls at Kojetín and in the village of Ždírec, as the 14:10 does; the real 16:00 only calls at Kojetín. The 12:00 and the 18:00 from Havlíčkova Borová have no real bus.',
  [W('215 + 214', 'Havlíčkův Brod, Dopravní terminál – Pohled – Krátká Ves – Česká Bělá – Havlíčkova Borová', 'Havlíčkova Borová – Česká Bělá – Kojetín – Ždírec – Havlíčkův Brod', x='The number changes at Havlíčkova Borová, where everyone gets off: 215 out, 214 back.')]),
'216': ('Přibyslav – Šachotín – Šlapanov, Kněžská, two rounds at the real minutes.',
  [W('216', 'Přibyslav, Bechyňovo náměstí – Kněžská', 'Kněžská – Přibyslav')]),
'223': ('Chotěboř – Česká Bělá – Žižkovo Pole – Přibyslav, every 90 minutes; the 14:35 and the 17:35 from Chotěboř and the 13:52, 16:52 and 18:22 from Přibyslav are real. Simplified: the other real buses are 30 minutes away, and the 18:22 really ends at Česká Bělá.',
  [W('223', 'Chotěboř, náměstí TGM – Česká Bělá – Přibyslav, railway station', 'Přibyslav – Česká Bělá – Chotěboř', x='The bus turns in 5 minutes at both ends.')]),
# ------------------------------------------------------------------ Havlíčkův Brod: north
'220': ('Havlíčkův Brod – Dolní Krupá – Rozsochatec – Chotěboř, every 80 minutes. Simplified: the real buses leave Havlíčkův Brod at :10 and Chotěboř at :12, six and five of them between 12:00 and 20:00.',
  [W('220', 'Havlíčkův Brod, Dopravní terminál – Dolní Krupá – Chotěboř, railway station', 'Chotěboř – Dolní Krupá – Havlíčkův Brod', x='The bus turns in 5 minutes at Chotěboř and in 2 minutes at Havlíčkův Brod.')]),
'221': ('Havlíčkův Brod – Knyk – Horní Krupá, every hour with one bus; every second one goes on to Horní Krupá, Údolí. The bus back from Údolí at 15:05 runs through at Havlíčkův Brod and goes back to Horní Krupá at 15:32, as the real one does. Simplified: the 12:15 and the 19:15 from Havlíčkův Brod are 17 minutes away. Really the 12:55 from Údolí goes back by Dolní Krupá, where 220 runs. The road works in Masarykova are under To check.',
  [W('221', 'Havlíčkův Brod, Dopravní terminál – Knyk – Horní Krupá – Údolí', 'Údolí – Horní Krupá – Havlíčkův Brod', 'Havlíčkův Brod – Horní Krupá', 'Horní Krupá – Havlíčkův Brod', x='Four rows, one bus: a long round to Údolí, then a short one to Horní Krupá. The bus turns at Údolí in 1 minute, as the real one does (15:04, 15:05).')]),
'222': ('Havlíčkův Brod – Břevnice – Čachotín – Chotěboř, every two hours; the 14:45 and the 16:45 from Havlíčkův Brod and the 13:40 from Chotěboř are real. Simplified: every bus back goes round by Jilem and Sedletín, really the 15:20 and the 17:20 from the square in Chotěboř, here 15:45 and 17:45. The real 11:45 from Havlíčkův Brod is typed at 12:45.',
  [W('222', 'Havlíčkův Brod, Dopravní terminál – Břevnice – Čachotín – Chotěboř, railway station', 'Chotěboř – Jilem – Sedletín – Čachotín – Břevnice – Havlíčkův Brod')]),
'224': ('Chotěboř – Jilem – Kámen – Tis – Habry, every two hours; all buses from Chotěboř are real. Simplified: the buses from Habry leave 16 minutes later than the real ones, so that one bus can run the line. The short round Habry 15:44 – Kámen – Tis – Habry is on card 229, line 229 + 224.',
  [W('224', 'Chotěboř, railway station – Kámen – Tis – Habry, bus station', 'Habry – Tis – Kámen – Chotěboř', x='The bus turns at Habry in 2 minutes.')]),
'225': ('Havlíčkův Brod – Radostín – Kámen – Habry, every hour at the real minutes, and a bus by Zbožice and Kámen to Jilem and back. Simplified: the 13:51 from Habry is typed at 14:11. Zbožice really has a bus at 13:50 and at 15:30 (the 15:13 to Habry goes round by it); here both come with the Jilem bus, and beyond Zbožice its second round, 15:33 and 16:16, has no real bus.',
  [W('225', 'Havlíčkův Brod, Dopravní terminál – Radostín – Kámen – Habry, bus station', 'Habry – Kámen – Radostín – Havlíčkův Brod'),
   W('225 Jilem', 'Havlíčkův Brod, Dopravní terminál – Zbožice – Kámen – Sedletín – Jilem', 'Jilem – Sedletín – Kámen – Havlíčkův Brod')]),
# ------------------------------------------------------------------ Habry, Vilémov, Golčův Jeníkov
'227': ('Chotěboř – Uhelná Příbram – Vepříkov – Habry, two buses each way, and two rounds from Chotěboř to Uhelná Příbram, Pukšice, all at the real minutes. The 16:28 from Pukšice really ends at the square in Chotěboř.',
  [W('227', 'Chotěboř, railway station – Uhelná Příbram – Vepříkov – Habry, bus station', 'Habry – Vepříkov – Uhelná Příbram – Chotěboř', x='The bus turns at Habry in 3 minutes, as the real one does.'),
   W('227 Pukšice', 'Chotěboř, railway station – Uhelná Příbram – Pukšice', 'Pukšice – Uhelná Příbram – Chotěboř', x='The bus turns at Pukšice in 1 or 2 minutes, as the real one does.')]),
'226': ('Vilémov – Uhelná Příbram, two rounds at the real minutes. Simplified: both buses back go by Heřmanice to the school, the real 16:26 ends at the square in Vilémov.',
  [W('226', 'Vilémov, ZŠ – Uhelná Příbram, ZŠ', 'Uhelná Příbram – Vilémov – Heřmanice – Vilémov, ZŠ')]),
'228': ('Habry – Rybníček – Leškovice – Vilémov, two rounds at the real minutes. The 14:45 from Vilémov, ZŠ does not call at Leškovice; really it starts at the square at 14:43.',
  [W('228', 'Vilémov, ZŠ – Leškovice – Habry, bus station', 'Habry – Leškovice – Vilémov, ZŠ', 'Vilémov, ZŠ – Rybníček – Habry', 'Habry – Leškovice – Vilémov, ZŠ', x='Four rows, one bus. It turns at Habry in 2 minutes, as the real one does.')]),
'229': ('Two rounds from Habry with one bus, each every two hours: Habry – Kysibl – Chrtníč – Habry as 229, and Habry – Kámen – Tis – Habry as 224. The 12:51, 14:51 and 16:51 of 229 are real. Of 224 only the 15:44 is real; the other three only come because the bus stands at Habry anyway.',
  [W('229 + 224', 'Habry, bus station – Chrtníč – Habry (229)', 'Habry – Kámen – Tis – Zboží – Habry (224)', x='The number changes at Habry, where everyone gets off.')]),
'172': ('Habry – Golčův Jeníkov, every 90 minutes; the 13:17 and the 16:17 from Habry and the 12:30, 15:30 and 18:30 from Golčův Jeníkov are real. Simplified: the other real buses are 30 minutes away.',
  [W('172', 'Habry, bus station – Golčův Jeníkov, železniční zastávka', 'Golčův Jeníkov – Habry')]),
'170': ('Chotěboř – Borek – Vilémov – Golčův Jeníkov, every 80 minutes. Simplified: the real buses leave Chotěboř at :53 and Golčův Jeníkov at :30, five and six of them between 12:00 and 20:00.',
  [W('170', 'Chotěboř, railway station – Borek – Vilémov – Golčův Jeníkov, železniční zastávka', 'Golčův Jeníkov – Vilémov – Borek – Chotěboř')]),
'171': ('Golčův Jeníkov – Skryje – Zvěstovice – Třemošnice, every two hours, with the round of 173 to Kobylí Hlava before each trip. One bus really runs both; apart they need 2 buses. Simplified: the 14:21 and the 16:01 from Třemošnice are typed at 14:11 and 16:11. The 17:32 from Golčův Jeníkov really ends at Vilémov, Spytice, odbočka; the 12:11 from Třemošnice and the buses from 17:00 on, except this one, have no real bus.',
  [W('173 + 171', 'Golčův Jeníkov, náměstí TGM – Kobylí Hlava – Golčův Jeníkov', 'Golčův Jeníkov – Skryje – Zvěstovice – Třemošnice, bus station', 'Třemošnice – Zvěstovice – Skryje – Golčův Jeníkov', x='The number changes at Golčův Jeníkov, where everyone gets off: 173 on the first row, 171 on the other two.')]),
'173': ('Golčův Jeníkov – Nasavrky – Kobylí Hlava – Golčův Jeníkov, a round of 25 minutes, really at 13:00 and 15:00. Its buses are on card 171, line 173 + 171.', []),
# ------------------------------------------------------------------ Chotěboř, Ždírec
'160': ('Žďár nad Sázavou – Vojnův Městec – Ždírec nad Doubravou, from Žďár every hour at the real minutes, and every second bus on to Chotěboř. From Ždírec to Žďár the buses leave at :34 in even hours and at :02 in odd hours. One more round stands for two real trips: the 13:24 from Ždírec, which goes by Radostín (13:42), and the 14:15 from Žďár, here at 14:17. Simplified: the 13:45 from Žďár really goes on to Chotěboř (Sobíňov 14:28); here Sobíňov has buses at 13:30 and 15:30. The 17:02 from Ždírec is really the 17:24 and ends at Vojnův Městec, and the 18:15 from Chotěboř is really the 18:10 and ends at Ždírec. The 18:45 from Žďár and the 13:02, 15:02 and 19:02 from Ždírec have no real bus. The buses to Chotěboř go by Stržanov, the others by Polnička, u mostku, as most real ones do.',
  [W('160', 'Žďár nad Sázavou, bus station – Vojnův Městec – Ždírec – Chotěboř, náměstí TGM', 'Chotěboř – Ždírec – Vojnův Městec – Žďár nad Sázavou'),
   W('160 Ždírec', 'Žďár nad Sázavou, bus station – Vojnův Městec – Ždírec, railway station', 'Ždírec – Vojnův Městec – Žďár nad Sázavou', x='The bus turns at Žďár in 2 minutes.'),
   W('160 Radostín', 'Ždírec, railway station – Krucemburk – Radostín – Vojnův Městec – Žďár nad Sázavou, bus station', 'Žďár nad Sázavou – Polnička – Vojnův Městec – Ždírec', x='The bus turns at Žďár in 2 minutes; the real one leaves at once.')]),
'161': ('Ždírec nad Doubravou – Oudoleň – Havlíčkova Borová – Přibyslav every two hours, and two rounds from Ždírec to Krucemburk, Vojnův Městec and Radostín. Of these the 15:00 and the 16:46 from Ždírec and the 15:22 from Radostín are real. Simplified: the 12:50 from Přibyslav is typed at 12:11 and 14:11, and the 18:01, here 18:11, really ends at Havlíčkova Borová; the 19:24 from Ždírec has no real bus. The 14:11 from Přibyslav really goes on to Vojnův Městec, and the 15:26 from Ždírec comes from there (15:00). Here people change at Ždírec: to Vojnův Městec there are buses at 15:00 and 15:02, from Vojnův Městec at 14:48 (160).',
  [W('161', 'Ždírec, railway station – Oudoleň – Havlíčkova Borová – Přibyslav, railway station', 'Přibyslav – Havlíčkova Borová – Oudoleň – Ždírec'),
   W('161 Radostín', 'Ždírec, railway station – Krucemburk – Vojnův Městec – Radostín', 'Radostín – Vojnův Městec – Krucemburk – Ždírec', x='The 17:24 from Radostín has no real bus, it brings the bus back.')]),
'162': ('Chotěboř – Bezděkov – Slavíkov – Podmoklany – Ždírec nad Doubravou, every two hours; the 13:35, 15:35 and 17:35 from Chotěboř are real. Simplified: every bus from Chotěboř calls at Kladruby, really the 14:35. The 14:35 from Chotěboř (Slavíkov 15:01) and the 13:37 from Ždírec (Slavíkov 14:02) have no bus of their own, the next ones are an hour away. The 14:57 from Ždírec really does not go through Slavíkov.',
  [W('162', 'Chotěboř, náměstí TGM – Kladruby – Slavíkov – Podmoklany – Ždírec, railway station', 'Ždírec – Podmoklany – Slavíkov – Chotěboř', x='The bus turns at Chotěboř in 2 minutes.')]),
'163': ('Ždírec nad Doubravou – Slavíkov and Ždírec – Slavíkov – Trhová Kamenice, one round each at the real minutes.',
  [W('163', 'Ždírec, railway station – Slavíkov', 'Slavíkov – Údavy – Ždírec', 'Ždírec – Slavíkov – Trhová Kamenice', 'Trhová Kamenice – Slavíkov – Ždírec', x='Four rows, one bus. It turns at Slavíkov in 1 minute, as the real one does.')]),
'164': ('Chotěboř – Libice nad Doubravou – Horní Bradlo, two buses each way at the real minutes. Simplified: the 15:43 from Horní Bradlo goes round by Předboř and Lány as the 12:32 does; the real one takes the straight road and is 13 minutes quicker.',
  [W('164', 'Chotěboř, railway station – Libice – Lány – Horní Bradlo, bus station', 'Horní Bradlo – Lány – Libice – Chotěboř')]),
'165': ('Chotěboř – Libice nad Doubravou – Maleč – Běstvina – Třemošnice, every hour at the real minutes. Every second bus comes back by Borek as 174, as the real one does; two lines apart need 3 buses instead of 2. Every fourth bus from Chotěboř goes by Nová Ves u Chotěboře, Zastrání and Bezlejov instead of Libice, as the real 14:40 does. Simplified: the 18:40 goes that way too, really by Libice and only as far as Chuchel. The 17:33 from Třemošnice really runs by Čečkovice as 165; here it goes by Borek, and 165 leaves at 16:33 and 18:33. The 17:40 and the 19:40 from Chotěboř and the 18:33 and the 19:33 from Třemošnice have no real bus.',
  [W('165', 'Chotěboř, railway station – Libice – Maleč – Běstvina – Třemošnice, bus station', 'Třemošnice – Běstvina – Maleč – Libice – Chotěboř'),
   W('165 + 174', 'Chotěboř, railway station – Libice – Maleč – Běstvina – Třemošnice, bus station (165)', 'Třemošnice – Běstvina – Borek – Nová Ves – Chotěboř (174)', 'Chotěboř – Nová Ves, Zastrání – Bezlejov – Maleč – Běstvina – Třemošnice (165)', 'Třemošnice – Běstvina – Borek – Nová Ves – Chotěboř (174)', x='Four rows, one bus. The number changes at Třemošnice, where everyone gets off: 165 out, 174 back.')]),
'174': ('Třemošnice – Běstvina – Borek – Nová Ves u Chotěboře – Chotěboř, really at 13:33 and 15:33 and only this way in the afternoon. Its buses are on card 165, line 165 + 174.', []),
'166': ('Chotěboř – Víska – Maleč – Klokočov – Seč, every two hours; the 12:43 and the 14:43 from Chotěboř and the 13:32 and the 15:32 from Seč are real. Simplified: the other two real buses each way are an hour from a bus here: from Chotěboř the 13:43, which ends at Klokočov, and the 17:43; to Chotěboř the 12:32 from Seč and the 14:46 from Klokočov.',
  [W('166', 'Chotěboř, railway station – Maleč – Klokočov – Seč, náměstí', 'Seč – Klokočov – Maleč – Chotěboř', x='The bus turns at Seč in 5 minutes.')]),
'757': ('Hlinsko – Ždírec nad Doubravou – Krucemburk, Hluboká, every two hours. Simplified: the real buses leave up to 27 minutes from the ones here. The 14:05 from Hlinsko, which starts by the school and the post office, turns at Benátky and comes back from there at 14:25, 43 minutes after a bus here; the 16:55 ends at Ždírec.',
  [W('757', 'Hlinsko, railway station – Ždírec – Krucemburk, Hluboká', 'Hluboká – Krucemburk – Ždírec – Hlinsko')]),
# ------------------------------------------------------------------ Ledeč, Světlá
'230': ('One bus around Ledeč all afternoon, as in reality: a round by Kožlí, Sechov as 231, then to Číhošť and Leština u Světlé as 230 and back. People from Sechov to Číhošť stay on the bus. Every second bus to Leština goes by Tunochody and Dobrnice, the other by Vrbice, as the real ones do. Simplified: the 13:00 from Ledeč is typed at 12:45 and goes by Vrbice, the 18:15 at 18:45 by Dobrnice, and the 12:30 from Leština at 13:42. The 12:20 and the 18:20 to Sechov have no real bus.',
  [W('230 + 231', 'Ledeč, Husovo náměstí – Kožlí, Sechov – Ledeč (231)', 'Ledeč – Číhošť – Dobrnice – Leština, železniční zastávka (230)', 'Leština – Vrbice – Číhošť – Ledeč (230)', 'Ledeč – Sechov – Ledeč (231)', 'Ledeč – Číhošť – Vrbice – Leština (230)', 'Leština – Vrbice – Číhošť – Ledeč (230)', x='Six rows, one bus. The number changes at Ledeč, Husovo náměstí; the bus stands there 5 minutes and nobody has to get off.')]),
'231': ('Ledeč nad Sázavou – Kožlí, Bohumilice – Sechov – Ledeč, a round of 20 minutes, really at 14:20 and 16:20. Its buses are on card 230, line 230 + 231.', []),
'232': ('Světlá nad Sázavou – Vlkanov – Číhošť, every two hours; the buses from Světlá at 12:50, 14:50 and 16:50 and the 13:35 from Číhošť are real, the 15:40 is typed at 15:35. As far as Vlkanov there is a bus every hour together with 233. The evening buses have no real one.',
  [W('232', 'Světlá, railway station – Vlkanov – Kynice – Číhošť', 'Číhošť – Kynice – Vlkanov – Světlá')]),
'233': ('Světlá nad Sázavou – Vlkanov – Pavlov – Ledeč nad Sázavou, every two hours at the real minutes. The 17:50 really ends at Pavlov; the 19:50 from Světlá and the 18:32 from Ledeč have no real bus. To the 15:50 the real bus comes from Pohleď as 247 (15:48); here that is another bus.',
  [W('233', 'Světlá, railway station – Vlkanov – Pavlov – Ledeč, Husovo náměstí', 'Ledeč – Pavlov – Vlkanov – Světlá')]),
'247': ('Světlá nad Sázavou – Příseka – Pohleď, two rounds at the real minutes. The real bus runs on from the railway station in Světlá, at 14:04 as 240 and at 15:50 as 233, both to Ledeč; here people change. The 15:25 really calls at the railway station on the way out too.',
  [W('247', 'Světlá, Komenského – Pohleď', 'Pohleď – Světlá, railway station – Komenského', x='The bus turns at Pohleď in 2 minutes, as the real one does. It really ends at the railway station.')]),
'240': ('Havlíčkův Brod – Okrouhlice – Světlá nad Sázavou – Ledeč nad Sázavou. Between Havlíčkův Brod and Světlá a bus every hour at the real minutes; every second one from Havlíčkův Brod runs on to Ledeč, without the railway station in Světlá. From Ledeč to Světlá a bus every hour at :05, really at 13:05, 14:05, 14:45, 16:05, 17:15 and 18:15. Simplified: the 14:45 from Ledeč really runs through to Havlíčkův Brod; here people change at the station in Světlá, or wait there with the bus. The 14:45 and the 17:15 also call at Bohemia in Světlá; here the buses to and from Havlíčkův Brod stop there. The 16:26 from Světlá to Ledeč is typed at 16:04. The 18:12 from Havlíčkův Brod has no real bus. To the 14:04 from Světlá the real bus comes from Pohleď as 247 (14:02); here that is another bus.',
  [W('240', 'Havlíčkův Brod, Dopravní terminál – Světlá, Komenského – Ledeč, sídliště Plácky', 'Ledeč – Vilémovice – Světlá, railway station', 'Světlá, railway station – Okrouhlice – Havlíčkův Brod', x='Three rows. On the way back the bus stands 35 minutes at the railway station in Světlá.'),
   W('240 Světlá', 'Havlíčkův Brod, Dopravní terminál – Okrouhlice – Světlá, railway station', 'Světlá – Okrouhlice – Havlíčkův Brod'),
   W('240 Ledeč', 'Světlá, railway station – Vilémovice – Ledeč, sídliště Plácky', 'Ledeč – Vilémovice – Světlá, railway station')]),
'241': ('Havlíčkův Brod – Lipnice nad Sázavou – Dolní Město every hour at the real minutes, every second bus on to Ledeč nad Sázavou. Two roads lead through Krásná Hora: by Svitálka and Křemen, or by Volichov and Vilémovec. Simplified: of the buses to and from Ledeč every second one goes by Volichov; really the 14:15 and the 16:15 from Havlíčkův Brod and the 12:27 from Ledeč. So the 16:15 goes by Křemen and the 16:32 from Ledeč by Volichov. The 18:32 from Ledeč really ends at Lipnice; the 18:15 from Havlíčkův Brod and the 18:06 from Dolní Město have no real bus.',
  [W('241', 'Havlíčkův Brod, Dopravní terminál – Křemen – Lipnice – Dolní Město – Ledeč, Husovo náměstí', 'Ledeč – Dolní Město – Lipnice – Křemen – Havlíčkův Brod'),
   W('241 Volichov', 'Havlíčkův Brod, Dopravní terminál – Volichov – Lipnice – Dolní Město – Ledeč, Husovo náměstí', 'Ledeč – Dolní Město – Lipnice – Volichov – Havlíčkův Brod'),
   W('241 Dolní Město', 'Havlíčkův Brod, Dopravní terminál – Bezděkov – Křemen – Lipnice – Dolní Město, pošta', 'Dolní Město – Lipnice – Křemen – Havlíčkův Brod', x='The 17:15 and the 19:15 really do not go by Bezděkov.')]),
'242': ('Havlíčkův Brod – Lučice – Malčín – Světlá nad Sázavou, every hour at the real minutes. Simplified: every bus runs the whole way. Really the 12:10 from Havlíčkův Brod ends at Lučice and the 19:10 at Malčín, the 15:04 from Světlá ends at Lučice, two each way run on to or start at Bohemia in Světlá, where 240 stops, and there are fewer buses back: four to Havlíčkův Brod between 12:00 and 20:00. The 18:10 from Havlíčkův Brod has no real bus. At Lučice the real buses of the 12:10 and the 15:04 go on as 244 to Olešnice.',
  [W('242', 'Havlíčkův Brod, Dopravní terminál – Lučice – Malčín – Světlá, Komenského', 'Světlá – Malčín – Lučice – Havlíčkův Brod')]),
'243': ('Světlá nad Sázavou, Benetice – Světlá – Sázavka – Habry, every two hours at the real minutes. Simplified: every bus runs from and to Benetice, really two each way; the 18:27 from Komenského is typed at 18:17, and the 19:11 from Habry has no real bus.',
  [W('243', 'Benetice – Světlá, Komenského (11 minutes later) – Sázavka – Habry, bus station', 'Habry – Sázavka – Světlá – Benetice')]),
'244': ('Lučice – Okrouhlice, Olešnice – Havlíčkův Brod, two buses at the real minutes. The real bus comes to Lučice as 242 (the 12:10 from Havlíčkův Brod and the 15:04 from Světlá); here it drives there empty. The 15:23 really starts at Lučice, I, at 15:24.',
  [W('244', 'Lučice, II – Olešnice', 'Olešnice – Okrouhlice – Havlíčkův Brod, Dopravní terminál', x='The bus turns at Olešnice in 1 minute, as the real one does (15:41, 15:42).')]),
'246': ('A one-way round Světlá nad Sázavou – Dolní Město – Lipnice – Broumova Lhota – Světlá, every 80 minutes. Simplified: the real buses leave at 12:50, 14:24, 15:55, 17:05 and 18:03; the 17:05 goes round the other way, and the 18:03 ends at Lipnice.',
  [W('246', 'Světlá, railway station – Dolní Město – Lipnice – Broumova Lhota – Světlá')]),
'248': ('Světlá nad Sázavou – Dolní Město – Trpišovice – Ledeč nad Sázavou, every two hours; the buses from Světlá at 12:50, 14:50 and 16:50 are real, those from Ledeč leave 8 to 11 minutes later than the real ones. Simplified: every bus to Ledeč goes by Mstislavice and by the hospital at Háj, really the 12:50 by the first and the 14:50 by the second. The 17:36 from Ledeč really ends at Dolní Město; the 18:50 from Světlá and the 19:44 from Ledeč have no real bus.',
  [W('248', 'Světlá, railway station – Dolní Město – Trpišovice – Mstislavice – Háj hospital – Ledeč, Husovo náměstí', 'Ledeč – Mstislavice – Trpišovice – Dolní Město – Světlá')]),
'255': ('Ledeč nad Sázavou – Koberovice – Humpolec, with a bus to the hospital at Háj and two buses to and from Jihlava by the motorway, all at the real minutes. The bus that reaches Humpolec at 13:30 as 255 runs on at 13:35 as 260 to Jihlava in reality; here passengers change. From Jihlava the 14:18 and the 15:18 run through to Ledeč. To Jihlava 260 runs from Humpolec every hour at :35 (Jihlavsko); 255 itself goes there by the motorway at 12:10 and 14:10. The 14:10 runs every workday, the 12:10 really only on Fridays; here it brings the bus for the 14:18. Left out: the 13:55 from Humpolec to Jiřice, where buses stop at 13:05 and 15:05.',
  [W('255', 'Ledeč, Husovo náměstí – Koberovice – Humpolec, bus station', 'Humpolec – Koberovice – Vojslavice – Ledeč'),
   W('255 Háj', 'Humpolec, bus station – Koberovice – Vojslavice – Ledeč, Husovo náměstí', 'Ledeč, Husovo náměstí – nemocnice Háj', 'Nemocnice Háj – Ledeč – Podolí – Ledeč – Koberovice – Humpolec', x='Three rows, one bus. It passes Husovo náměstí twice on the way back, at 14:24 and, after Podolí, at 14:35.'),
   W('255 Jihlava', 'Jihlava, bus station – Humpolec – Vojslavice – Ledeč, Husovo náměstí', 'Ledeč – Koberovice – Humpolec, bus station', 'Humpolec, bus station – Jihlava, bus station', x='Three rows. The 15:18 from Jihlava really does not go by Vojslavice.')]),
'251': ('Humpolec – Slavníč – Herálec, Mikulášov, every two hours. Simplified: the 12:29 from Humpolec is typed at 12:24 and the 16:13 at 16:24, and every bus calls at Humpolec, dálnice, really the 14:24 and the 13:09 back. The 17:09 from Mikulášov and the evening buses have no real one.',
  [W('251', 'Humpolec, bus station – Slavníč – Mikulášov', 'Mikulášov – Slavníč – Humpolec', x='The bus turns at Mikulášov in 2 minutes, as the real one does.')]),
# ------------------------------------------------------------------ town lines
'605001': ('Town line 1 of Havlíčkův Brod: Dopravní terminál – hospital – Ledečská – Perknov. Two buses run lines 1 and 12 together: a bus that comes to Perknov as one goes back as the other, as many real ones do. So each line has a bus every hour each way at its usual minutes, and with line 2 there is a town bus to and from Perknov about every 20 minutes. The way back of line 1 is on card 12. Simplified: some real buses of line 1 leave the terminal at :12 or :32 and Perknov at :15 or :30.',
  [W('MHD Havlíčkův Brod 1 + 12', 'Dopravní terminál – Nemocnice – Ledečská – Perknov (1)', 'Perknov – Psychiatrická nemocnice – Nemocnice – Dopravní terminál (12)', x='The number changes at Perknov, where everyone gets off.')]),
'605002': ('Town line 2: Dopravní terminál – Žižkov II – Penny market – Perknov, every hour at the real minutes. Simplified: the extra bus at 14:50 is left out, there are buses at 14:10 and 15:10. Every bus out goes by Zahradnického and every bus back by Nový hřbitov; really four and one of them do, and the 15:10 also calls at Nový hřbitov on the way out.',
  [W('MHD Havlíčkův Brod 2', 'Dopravní terminál – Žižkov II – Zahradnického – Perknov', 'Perknov – Nový hřbitov – Žižkov II – Dopravní terminál')]),
'605003': ('Town line 3: Dopravní terminál – Penny market – Reynkova – Vršovice, every 80 minutes; the round at 14:57 and the 18:57 are real. Simplified: every bus runs to Vršovice, really one in the afternoon does; the others turn at Penny market or at Reynkova, up to 33 minutes from a bus here.',
  [W('MHD Havlíčkův Brod 3', 'Dopravní terminál – Penny market – Reynkova – Vršovice', 'Vršovice – Penny market – Dopravní terminál', x='The bus turns at Vršovice in 2 minutes, as the real one does.')]),
'605004': ('Town line 4: a round Dopravní terminál – Čechova – Dopravní terminál, every two hours. The 14:18 and the 16:18 are real, the 12:18 is really the 12:03, and the 18:18 has no real bus. In the morning one bus also goes to Šmolovy; there 191 and 192 stop at Šmolovy, Lipka.',
  [W('MHD Havlíčkův Brod 4', 'Dopravní terminál – Humpolecká – Čechova – Dopravní terminál')]),
'605005': ('Town line 5 to the factories in the south of the town, at the real minutes for the shifts: two buses to Mírovka and back by Barum, and three to Futaba that come back by Průmyslová and Nový Svět. Simplified: the 13:57 really turns at Barum, so it is at Průmyslová at 14:02, here at 14:09, and at the terminal at 14:09, here at 14:16. The 17:16 from Futaba really goes back by Barum and is at the terminal at 17:22, here at 17:26. The 18:03 really turns at Futaba; it leaves there at 18:50 here too.',
  [W('MHD Havlíčkův Brod 5', 'Dopravní terminál – Barum – Futaba – Mírovka', 'Mírovka – Futaba – Barum – Dopravní terminál', x='The bus turns at Mírovka in 2 minutes at 14:45, as the real one does.'),
   W('MHD Havlíčkův Brod 5 Průmyslová', 'Dopravní terminál – Barum – Futaba', 'Futaba – Průmyslová – Nový Svět – Dopravní terminál', x='The bus turns at Futaba in 2 minutes, as the real one does at 17:16.')]),
'605006': ('Town line 6: Dopravní terminál – Vysočany – Termesivy, every 90 minutes; the 12:47 and the 15:47 are really 12:45 and 15:50. Simplified: the other real buses are about 30 minutes away.',
  [W('MHD Havlíčkův Brod 6', 'Dopravní terminál – Vysočany – Termesivy', 'Termesivy – Vysočany – Dopravní terminál')]),
'605012': ('Town line 12: Dopravní terminál – Penny market – hospital – Psychiatrická nemocnice – Perknov, every hour at its usual minutes. The buses go back as line 1; the way back of line 12 is on card 1. Simplified: some real buses of line 12 leave the terminal at :12 or :52, and the 18:50 and the 19:50 from Perknov run 20 minutes from a bus here. Two real trips run only to or from Penny market.',
  [W('MHD Havlíčkův Brod 12 + 1', 'Dopravní terminál – Nemocnice – Psychiatrická nemocnice – Perknov (12)', 'Perknov – Ledečská – Nemocnice – Dopravní terminál (1)', x='The number changes at Perknov, where everyone gets off. The bus turns there in 2 minutes.')]),
'605022': ('Town line 22: a round Dopravní terminál – Pekárny – Žižkov II – Dopravní terminál, three times in the afternoon at the real minutes.',
  [W('MHD Havlíčkův Brod 22', 'Dopravní terminál – Pekárny – Žižkov II – Dopravní terminál')]),
'169': ('Town line of Chotěboř: a round from the railway station through the square to the rehabilitation institute and back, every hour at the real minutes, and one round to and from the works ACHP. Left out: a second bus at 14:35 that runs only to the square; its stops are on the round of the same minute.',
  [W('MHD Chotěboř 169', 'Chotěboř, railway station – náměstí TGM – rehabilitační ústav – railway station'),
   W('MHD Chotěboř 169 ACHP', 'Railway station – rehabilitační ústav – náměstí TGM – ACHP', 'ACHP – náměstí TGM – railway station')]),
}
EXC = {}                                                                    # every afternoon stop is on a line
UNMOD = {
 '603167': 'Chotěboř – Libice nad Doubravou – Maleč – Chotěboř: only on Saturdays. Its places have 164, 165 and 166.',
 '605011': 'Town line 11 of Havlíčkův Brod, Dopravní terminál – hospital – Ledečská – Perknov: only on Saturdays, Sundays and holidays. Its stops are on lines 1 and 12.'}
STATE = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable, except 221 (under To check).'],
 ['out', '162 Slavíkov 11:00 to Ždírec', 'It does not run on every workday.'],
 ['out', 'Lines of other pages in these towns', 'On Kutnohorsko: 687, 740 and 742 (Ledeč, Kozlov, Golčův Jeníkov, Chotěboř). On Benešovsko: 846 (Ledeč, Kožlí). On Chrudimsko: 754 (Údavy, Horní Bradlo, Trhová Kamenice) and 758 (Krucemburk). On Hradecko · Jičínsko: the coach 610001 (Havlíčkův Brod, Chotěboř, Ždírec). On Jihlavsko: the rest of 195 (Štoky) and 181 (Přibyslav). On Pelhřimovsko: 250 (Havlíčkův Brod), 254 (Dolní Město) and 270 (Světlá). On Žďársko: 157, 158 and 185 (Přibyslav), 158 and 159 (Polnička) and 843168 (Vojnův Městec, Krucemburk, Ždírec).'],
]

# ------------------------------------------------------------------ CHECKS: one entry per card, from the rows and the real trips
def _off(L):
    """per row start of the card: real trips 12:00-20:00 more than 15 minutes from a typed departure on the same road, and typed ones with no real bus within 15 minutes"""
    far, empty, ev = {}, {}, set(); G = {l for s in LINES[L]['sim'] for g in s['legs'] for l in g.get('lines', [L])}; done = set()
    rows = [(s['every'], g, set(g.get('lines', [M]))) for M, x in LINES.items() for s in x['sim'] for g in s['legs'] if not g.get('untimed')]
    for s in LINES[L]['sim']:
        ev.add((s['every'], s['name']))
        for g in s['legs']:
            if g.get('untimed'): continue
            fr, co, gl = g['fr'], g.get('core_to', g['to']), set(g.get('lines', [L]))
            if (fr, co) in done: continue
            done.add((fr, co)); ty = set()
            for P, h, hl in rows:                     # every row of the page that runs one of these lines by fr and then core_to
                if not (hl & gl): continue
                S_ = h['stops']
                if fr not in S_ or co not in S_[S_.index(fr) + 1:]: continue
                o = 0 if h['fr'] == fr else next((t['times'][t['S'].index(fr)] - t['times'][t['S'].index(h['fr'])] for l in hl for t in T[l] if h['fr'] in t['S'] and fr in t['S'][t['S'].index(h['fr']):]), None)
                if o is None: continue
                for a in h['at']: ty |= {m for m in range((_m(a) + o) % P, 1440 + 240, P)}
            re_ = sorted({t['times'][t['S'].index(fr)] for l in gl if l not in CROSS for t in T[l] if fr in t['S'] and co in t['S'][t['S'].index(fr) + 1:]})
            a = [m for m in re_ if 720 <= m < 1200 and min(abs(m - x) for x in ty) > 15]
            b = [m for m in sorted(ty) if 720 <= m < 1200 and m % s['every'] in {_m(v) % s['every'] for v in g['at']} and min((abs(m - x) for x in re_), default=999) > 15]
            if a: far.setdefault(fr, set()).update(a)
            if b: empty.setdefault(fr, set()).update(b)
    return far, empty, ev, G
def _buses(G):
    """the fewest buses that run the real trips of 12:00-20:00 of these lines at their real minutes, turning in the same village"""
    A = sorted({(t['times'][0], t['times'][-1], t['S'][0].split(',')[0], t['S'][-1].split(',')[0], t['sp'], l) for l in G if l not in CROSS for t in T[l] if 720 <= t['times'][0] < 1200}); mt = {}
    def aug(i, seen):
        for j, b in enumerate(A):
            if j not in seen and b[0] >= A[i][1] and b[2] == A[i][3]:
                seen.add(j)
                if j not in mt or aug(mt[j], seen): mt[j] = i; return True
        return False
    return len(A) - sum(aug(i, set()) for i in range(len(A)))
def _lst(d):
    sh = lambda s: s.split(' (okres ')[0].split(' [')[0].replace('Havlíčkův Brod, Perknov', 'Perknov').replace('Havlíčkův Brod, Vršovice', 'Vršovice').replace('Havlíčkův Brod, Termesivy', 'Termesivy').replace(', autobusové nádraží', '').replace(', autobusová stanice', '').replace(', Dopravní terminál', '').replace(', železniční stanice', '').replace(', železniční zastávka', '').replace(', náměstí TGM', '').replace(', Husovo náměstí', '').replace(', náměstí', '').replace(', Stavební škola', '').replace(', sídliště Plácky', '').replace(', Komenského', '').replace(' nad Sázavou', '').replace(' nad Doubravou', '')
    return '; '.join(f"{sh(k)} {', '.join(_h(m) for m in sorted(v))}" for k, v in d.items())
CHECKS = [['Road works', 'Bridge in Masarykova, Havlíčkův Brod, until 31 July 2027: 221 has the timetable of the works. Two of its buses, the 15:05 from Údolí and the 16:00 from Horní Krupá, really leave out PENNY market, Pražská, Husova and Bezručova and are 2 minutes slower. Here all buses of 221 stop there; those stops also have 220, 222, 225 and the town lines. The other lines drive over a temporary bridge.', 'nothing to change when the works end.']]
OWN = {                                                                     # lines at their real minutes with a choice of their own
 '160': ['From Žďár every hour at the real minutes, from Ždírec at :34 in even hours and at :02 in odd ones. The real 17:24 from Ždírec is 22 minutes from a bus here. No real bus leaves Žďár at 18:45 or Ždírec at 13:02, 15:02 or 19:02.', 'a line of its own for the 17:24, every 480, 1 bus more.'],
 '241': ['The buses to and from Ledeč go by Křemen and by Volichov in turn. The 16:15 from Havlíčkův Brod really goes by Volichov (Vilémovec 16:43), the 16:32 from Ledeč by Křemen (17:19).', 'all of them by Volichov, 2 rows less; then Křemen and Svitálka lose one bus each way.'],
 '240': ['Every bus from Ledeč ends at the railway station in Světlá. The real 14:45 runs through to Havlíčkův Brod (15:48); here the nearest ones leave at 14:05, with a change to the 15:11, and at 15:05, with the bus that goes on at 16:11.', 'the buses from Ledeč through by Komenského, 1 bus less; then the station in Světlá loses one of its five buses to Havlíčkův Brod and one of its five from Ledeč.'],
 '229': ['Of the four afternoon rounds of 224 here only the 15:44 is real. They need no bus, the bus of 229 has the time.', '229 every 120 alone and the 15:44 as a line of its own, 1 bus more, or one bus every 480 with four rows of one time (12:51, 14:51, 15:44, 16:51).'],
 '172': ['Typed every 90. The real 15:17 and 17:17 from Habry and the 14:30 and 16:30 from Golčův Jeníkov are 30 minutes from a bus here.', 'every 60 at the real minutes (:17 and :30): also 1 bus, but eight buses each way for four and five real ones.'],
 '605006': ['Typed every 90. The real 13:47, 14:49 and 17:47 from Dopravní terminál are 28 to 32 minutes from a bus here.', 'every 60 at the real minutes (:47 and :56): also 1 bus, but eight buses each way for five real ones.']}
for L, x in LINES.items():
    if not x['sim']: continue
    far, empty, ev, G = _off(L)
    if L in OWN: CHECKS.append([L if L not in c['line_labels'] else c['line_labels'][L], *OWN[L]]); continue
    if not far: continue
    k = sum(NEED.get(z['name'], 0) for M, y in LINES.items() for z in y['sim'] if any(set(g.get('lines', [M])) & G for g in z['legs'] if not g.get('untimed'))) if L != '224' else NEED.get('224', 0); n = {'213': 2}.get(L) or _buses(G)          # 213: the bus of 13:52 goes on from Jitkov as 214
    CHECKS.append([c['line_labels'].get(L, L), f"Typed every {' and every '.join(str(e) for e in sorted({e for e, _ in ev}))}. Real trips more than 15 minutes from a departure here: {_lst(far)}." + (f" Departures here with no real bus within 15 minutes: {_lst(empty)}." if empty else ''),
                   f"the real minutes, every 480: at least {n} bus{'es' if n != 1 else ''} instead of {k}." if n > k else f"the real minutes, every 480, with a time for every trip: {n} bus{'es' if n != 1 else ''}, as here." if n == k else f"the real minutes, every 480, with a time for every trip: {n} buses instead of {k}, but only if each bus ends where its next trip starts."])
