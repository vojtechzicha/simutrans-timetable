"""The line designs of the Ústí nad Labem page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed 28 Dec 2026 by the city rules (each line at its own busiest two hours of the afternoon, plain intervals, real minutes) and registers/ULK/briefs/BRIEF.md.
The reasoning is in method-check-2026-12-22.md. Edit and rerun scripts/run.py --audits.

A leg is built from real trips: seg(line, 'H:MM', from, to) is a piece of the trip that leaves its first stop at that time; run(...) joins the
pieces into one leg, with their stops and their running time, so the stop list is always the road of the trips named in the call."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def S(key, pool=None):
    """a full stop name, or the only stop that contains the key"""
    pool = pool or ALL
    if key in pool: return key
    hit = [s for s in pool if key in s]; assert len(hit) == 1, (key, hit); return hit[0]
def seg(L, at, fr=None, to=None):
    """a real trip of line L that leaves its first stop at `at` (cut to fr .. to): (stops, times)"""
    hit = [t for t in T[L] if lib.hm(t['dep']) == at and (fr is None or t['S'][0] == S(fr))]
    assert len(hit) == 1, (L, at, [(t['S'][0], t['S'][-1]) for t in hit]); t = hit[0]; s, m = t['S'], t['times']
    j = len(s) - 1 - s[::-1].index(S(to)) if to else len(s) - 1
    return s[:j + 1], m[:j + 1]
def tail(sg, fr):
    """the piece from stop fr on"""
    i = sg[0].index(S(fr)); return sg[0][i:], sg[1][i:]
def run(lines, at, *segs, **k):
    """one leg over one or more real trips that follow each other without a wait. `lines` = licences whose trips are read on it, the number shown first"""
    st, tm = list(segs[0][0]), list(segs[0][1])
    for s, m in segs[1:]:
        d = tm[-1] - m[0]; assert s[0] == st[-1], (st[-1], s[0]); st += s[1:]; tm += [x + d for x in m[1:]]
    d = dict(fr=st[0], to=st[-1], lines=lines, stops=st, rt=k.pop('rt', tm[-1] - tm[0]))
    if len(segs) > 1: d['core_to'] = segs[0][0][-1]
    if at is not None: d['at'] = at if isinstance(at, list) else [at]
    for x in ('via', 'notvia'):
        if x in k: k[x] = [S(v) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x])
    if at is None and 'knot_at' not in k: d['untimed'] = True
    d.update(k); return d
W1, W2, W3, WA = ('14:00', '16:00'), ('14:30', '16:30'), ('15:00', '17:00'), ('13:30', '15:30')      # a line's own busiest two hours
def sim(name, every, why, *legs, window=W3): return dict(name=name, every=every, legs=list(legs), why=why, window=list(window))
def line(L, core, note, *sims, anchor='16:00'): LINES[L] = dict(core=[S(x) for x in core], note=note, sim=list(sims), anchor=anchor)

U, V = 'Ústí nad Labem, ', 'Trmice, '
DIV, MIR, REV, KB, HOR = U + 'Divadlo', U + 'Mírové náměstí', U + 'Revoluční', U + 'Krásné Březno', U + 'Hornická'
MOJ, SKA, VDP, KLI, PK = U + 'Mojžíř', U + 'Skalka', U + 'Vozovna DP', U + 'Klíše lázně', U + 'Předlice Kolonie'
ST, SP, KIV, MIA = U + 'Severní Terasa', U + 'Staré Předlice', U + 'Karla IV.', U + 'Mírová'
OC, PV, VS, DOB, ZEZ = U + 'Všebořice, obchodní centrum', U + 'Pod Vyhlídkou', U + 'Všebořice', U + 'Dobětice točna', U + 'Žežická'
VN, KO, ME, JM, SS = V + 'Václavské náměstí', 'Koštov, osada', V + 'Metal', V + 'Jezero Milada', V + 'stará škola'
CIR, CHL, BRN, PRE = U + 'Církvice', 'Chlumec', U + 'Brná', 'Přestanov'
STR, VAN, DZ, NEZ = U + 'Strážky', U + 'Vaňov', 'Dolní Zálezly', U + 'Neznabohy'
OL, NK, KOJ, RYJ, SIB, HN = U + 'Olešnice', U + 'Nové krematorium', U + 'Kojetice', 'Ryjice', U + 'Sibiřská', U + 'hlavní nádraží'
BRIDGE = ' The Beneš bridge is closed until the end of May 2027 at the latest; until then the line crosses the Elbe on the Mariánský bridge.'

# ================================================================================================ trolleybuses
line('070', [DIV, MIR, KB, MOJ],
 'Trolleybus 70 Divadlo – Krásné Březno – Neštěmice – Mojžíř, every 15 minutes from 13:46 to 16:46, every 20 before and after. In the morning and until 14:21 some run on to Klíše lázně or start there; here all turn at Divadlo, and 71 serves that road. The 16:03 and 18:28 from Mojžíř end at Mírové náměstí and go home to Všebořice as 84.',
 sim('70', 15, '', run(['070'], '15:01', seg('070', '15:01')), run(['070'], '15:03', seg('070', '15:03'))))

line('071', [VDP, KLI, DIV, MIR, KB, SKA],
 'Trolleybus 71 Vozovna DP – Klíše lázně – centre – Krásné Březno – Skalka, every 15 minutes from 13:37 to 16:22, every 20 before and after. From Skalka it comes back by Předlice Kolonie. At Vozovna DP it leaves again in the minute it comes, as the real ones do, and it waits 16 minutes at Skalka. The 13:20 and 16:27 from Skalka end at Předlice Kolonie.',
 sim('71', 15, '', run(['071'], '15:07', seg('071', '15:07'), lay=0), run(['071'], '15:12', seg('071', '15:12'), lay=2), window=W1), anchor='15:00')

line('072', [ST, MIA, MIR, DIV, U + 'Nové Předlice', SP],
 'Trolleybus 72 Severní Terasa – Stříbrnická – centre – Globus – Staré Předlice, every 30 minutes from 14:05 to 16:35, every 40 before and after. From Staré Předlice it goes by Předlická, as the real ones do from 14:22 to 18:26 except the 15:59; towards Staré Předlice only the 12:50 and 17:10 stop there. Besides these, single trolleybuses go round between Severní Terasa and the centre: out as 72 and back as 88 (13:09, 14:49, 15:49, 16:49), or out as 88 and back as 72 (12:27, 13:42, 14:17, 16:12, 17:27). They change the number in the minute they come; here one trolleybus does both rounds in turn, on a line of its own.',
 sim('72', 30, 'From Staré Předlice it leaves a minute earlier than really, so it has 2 minutes to turn at Severní Terasa.',
     run(['072'], '15:05', seg('072', '15:05')), run(['072'], '14:51', seg('072', '14:52')), window=W1),
 sim('72 + 88', 90, 'First to Mírové náměstí as 72 and on as 88 by Hornická back to Severní Terasa, then to Divadlo as 88 and on as 72 by Stříbrnická back.',
     run(['072', '088'], '14:48', seg('072', '14:49'), seg('088', '15:07'), notvia=[DIV]),
     run(['088', '072'], '15:31', seg('088', '14:17'), seg('072', '14:36', DIV), notvia=[MIR]), window=('14:00', '17:00')), anchor='15:00')

line('073', [KIV, MIR, DIV, SS, VN, KO],
 'Trolleybus 73 Karla IV. – centre – Globus – Trmice, every 30 minutes from 13:52 to 16:52, in turn to Koštov and to Václavské náměstí. Single ones also go by Metal or Jezero Milada (13:12 and 16:52 from Karla IV., 14:33 and 18:04 from '
 'Václavské náměstí, 18:39 from Koštov); here 77 and 89 serve them. At Karla IV. the real trolleybuses go over to another line after each round; here they stay on 73.' + BRIDGE,
 sim('73', 60, 'First to Koštov and back, then to Václavské náměstí and back.',
     run(['073'], '15:22', seg('073', '15:22')), run(['073'], '15:09', seg('073', '15:09')),
     run(['073'], '14:52', seg('073', '14:52'), notvia=[KO]), run(['073'], '15:43', seg('073', '15:43'), notvia=[KO]), ))

line('074', [OC, ST, MIA, KB, SKA, PV],
 'Trolleybuses 74 and 75 each run every 30 minutes, 15 minutes apart, from Všebořice, obchodní centrum over Severní Terasa and Stříbrníky to Krásné Březno; 74 goes on to Skalka, 75 to Pod Vyhlídkou. Before 14:00 and after 16:30 they run every 40. Here one Simutrans line runs both: at the shopping centre everyone gets off, and the trolleybus that came as 74 leaves as 75, and the other way round. From 14:29 to 16:29 one leaves there a minute after the other comes.',
 sim('74 + 75', 30, 'Out and back as 74, then out and back as 75. From Skalka and Pod Vyhlídkou it leaves a minute earlier than really, so it has 2 minutes to turn at the shopping centre.',
     run(['074'], '14:59', seg('074', '14:59')), run(['074'], '15:02', seg('074', '15:03')),
     run(['075'], '15:14', seg('075', '15:14')), run(['075'], '15:17', seg('075', '15:18'))))

line('076', [VS, DIV, MIR, KB, PV],
 'Trolleybus 76 Všebořice – Bukov – centre – Výstupní – Krásné Březno – Pod Vyhlídkou, every 15 minutes from 13:34 to 16:19, every 20 before and after.',
 sim('76', 15, '', run(['076'], '15:04', seg('076', '15:04')), run(['076'], '15:01', seg('076', '15:01'))))

line('080', [KIV, MIR, DIV, U + 'Masarykova nemocnice', ST, MIA],
 'Trolleybus 80 Karla IV. – centre – Beethovenova – Masarykova nemocnice – Severní Terasa – Mírová, every 15 minutes from 13:32 to 16:17, every 20 before and after. Every 30 minutes a short one runs between Karla IV. and Divadlo, a line of its own. '
 '80 and 87 leave Mírová in the same minute, as in reality. The 17:53, 19:20, 19:28 and 19:58 from Karla IV. end in the centre.' + BRIDGE,
 sim('80', 15, '', run(['080'], '15:14', seg('080', '15:14')), run(['080'], '15:02', seg('080', '15:02'))),
 sim('80 Divadlo', 30, '', run(['080'], '15:06', seg('080', '15:06'), notvia=[MIA]), run(['080'], '15:15', seg('080', '15:15'), starts=True)))

line('084', [VS, DIV, MIR, U + 'Stříbrníky', DOB],
 'Trolleybus 84 Všebořice – Bukov – centre – Stříbrníky – Dobětice, every 15 minutes from 13:41 to 16:26, every 20 before and after. The trips to Všebořice that start at Mírové náměstí (16:22 and in the evening) or V Rokli (from 17:19) are trolleybuses going home.',
 sim('84', 15, '', run(['084'], '15:11', seg('084', '15:11')), run(['084'], '15:13', seg('084', '15:13'))))

line('087', [MIA, ST, HOR, DIV, MIR, U + 'Stříbrníky', DOB],
 'Trolleybus 87 Mírová – Severní Terasa – Hornická – centre – Stříbrníky – Dobětice, every 15 minutes from 13:32 to 16:17, every 20 before and after.',
 sim('87', 15, '', run(['087'], '15:02', seg('087', '15:02')), run(['087'], '15:06', seg('087', '15:06'))))

line('088', [MIA, HOR, DIV, MIR, U + 'Výstupní', ZEZ],
 'Trolleybus 88 Mírová – Elba – Hornická – centre – Výstupní – Žežická, every 15 minutes from 13:41 to 16:26, every 20 before and after. The ones that start or end at Severní Terasa and change to 72 in the centre are on the card of 72. In the evening some 88s run to or from Severní Terasa, and the 19:53 from Mírová goes on to Pod Vyhlídkou.',
 sim('88', 15, '', run(['088'], '15:11', seg('088', '15:11')), run(['088'], '15:15', seg('088', '15:15'))))

# ================================================================================================ buses
line('077', [ST, MIA, KLI, VDP, SS, ME, VN],
 'Bus 77 Severní Terasa – Mírová – Klíše – Vozovna DP – Globus – Trmice, every 30 minutes. Every second one goes by Metal and Jezero Milada, the others straight. From Václavské náměstí the real ones do so at 14:17, 15:17, 16:18 and 18:19. Towards it they stop at Metal at 12:50 and 17:10 from Severní Terasa; the 14:05, 15:35 and 16:37 go by Jezero Milada without Metal.',
 sim('77', 60, 'From Severní Terasa it leaves a minute later than really, so it has 2 minutes to turn there.',
     run(['077'], '15:06', seg('077', '17:10'), via=[JM]), run(['077'], '15:57', seg('077', '14:57'), notvia=[JM]),
     run(['077'], '15:36', seg('077', '15:05'), notvia=[JM]), run(['077'], '15:17', seg('077', '15:17'), via=[JM])))

line('078', [VN, VDP, KLI, U + 'Bukov', OC],
 'Bus 78 Trmice, Václavské náměstí – Vozovna DP – Klíše – Bukov – Všebořice, obchodní centrum, hourly with one bus, on the real minutes of 14:15 to 15:45. The real one runs in the morning and from 12:56 to 15:45, five trips to the shopping centre and four back; some start or end at Vozovna DP. The 16:21 from Bukov rondel is the bus of 86 going home.',
 sim('78', 60, '', run(['078'], '14:15', seg('078', '14:15'), knot=U + 'Předlice Jateční'), run(['078'], '14:45', seg('078', '13:16'), core_to=U + 'Předlice Jateční'), window=W1), anchor='15:00')

line('079', [VDP, DIV, U + 'Střekov nádraží', KIV, NK, KOJ],
 'Bus 79 Vozovna DP – Klíše – centre – Střekov, every 30 minutes, in turn to Nová Ves and Kojetice and to Nové krematorium. At Kojetice the bus goes straight on back to the town. The real 14:51 goes to Kojetice as well. The 12:22, 14:36, 16:02 and 17:02 start at Divadlo, '
 'the 15:04 and 16:00 from Kojetice end at Revoluční.' + BRIDGE,
 sim('79', 60, 'First the round by Nová Ves and Kojetice, then to Nové krematorium and back.',
     run(['079'], '15:21', seg('079', '15:21'), seg('079', '15:30', KOJ)), run(['079'], '15:51', seg('079', '13:51')), run(['079'], '15:32', seg('079', '14:32')), window=('13:30', '15:30')), anchor='14:30')

line('081', [CIR, BRN, U + 'Střekov nádraží', MIR, DIV, OC, CHL, PRE],
 'Bus 81 Všebořice – Bukov – centre – Střekov – Brná, every 15 minutes from 13:43 to 16:28; every second one goes on to Církvice. In the west three of four real buses start and end at Chlumec, the fourth at the shopping centre. Here two an hour go to Chlumec, one to Přestanov and one to the shopping centre. The real ones go to Přestanov '
 'at 14:21 from Brná and 15:27 and 16:27 from Církvice, and leave it at 15:26, 16:51 and 17:55. The 17:43 and 18:23 from Církvice end at U Českého Újezdu, the 18:58 at Klíše lázně.' + BRIDGE,
 sim('81 Církvice', 30, '', run(['081'], '14:57', seg('081', '14:57')), run(['081'], '14:49', seg('081', '14:49')), window=WA),
 sim('81 Přestanov', 60, 'From Přestanov it leaves 2 minutes earlier than really, so it has 2 minutes to turn at Brná.',
     run(['081'], '14:21', seg('081', '14:21')), run(['081'], '15:24', seg('081', '15:26', PRE)), window=WA),
 sim('81 Všebořice', 60, 'From the shopping centre it leaves 2 minutes earlier than really, so it has 2 minutes to turn at Brná.',
     run(['081'], '14:51', seg('081', '14:51'), notvia=[CIR, CHL]), run(['081'], '14:11', seg('081', '13:43'), notvia=[CIR, CHL]), window=WA), anchor='14:30')

line('083', [PK, VDP, DIV, HN, U + 'Olšinky', OL],
 'Bus 83 Vozovna DP – Průmyslová – centre – Olšinky – Svádov – Olešnice, every 30 minutes from 13:08 to 17:39, in turn from Předlice Kolonie and from Vozovna DP, as in reality. After 17:42 the real ones no longer go to Předlice Kolonie.' + BRIDGE,
 sim('83', 60, 'Between Vozovna DP and Předlice Kolonie the bus runs empty for a minute.',
     run(['083'], '15:08', seg('083', '15:08')), run(['083'], '14:43', seg('083', '14:43')),
     run(['083'], '15:39', seg('083', '15:39'), notvia=[PK]), run(['083'], '15:13', seg('083', '15:13'), notvia=[PK])))

def dz_out():
    """the 14:57 from Strážky to Dolní Zálezly with the stop Vaňov added behind Hřbitov (really it doesn't call there): 2 minutes more"""
    s, m = seg('085', '14:57'); return s[:-1] + [VAN, DZ], m[:-1] + [m[-2] + 1, m[-1] + 2]
line('085', [STR, NEZ, U + 'Masarykova nemocnice', DIV, HN, VAN, DZ],
 'Bus 85 Strážky – Habrovice – Skorotice – Masarykova nemocnice – centre – Vaňov, every 30 minutes. From Strážky all go by Neznabohy, as the real ones do from 13:57 to 15:57. Dolní Zálezly has one real bus an afternoon each way, 14:57 from Strážky and 16:05 back; here one bus goes there every 2 hours. It also stops at Vaňov on the way out, which the real one does not, and comes back by Neznabohy, as the 12:11 and 13:41 from Vaňov do.',
 sim('85', 120, 'Three of four departures; the fourth is the bus to Dolní Zálezly.',
     run(['085'], ['13:27', '13:57', '14:27'], seg('085', '15:27'), notvia=[DZ]), run(['085'], ['13:41', '14:41', '15:11'], seg('085', '15:11'), notvia=[DZ]), window=('13:00', '17:00')),
 sim('85 Dolní Zálezly', 120, 'At Strážky the bus turns in a minute, as the real one does at 14:27.',
     run(['085'], '14:57', dz_out()), run(['085'], '16:05', seg('085', '16:05', DZ, U + 'Božtěšice obec'), tail(seg('085', '13:41'), U + 'Božtěšice obec'), core_to=STR, lay=0), window=('14:00', '18:00')))

line('086', [VS, U + 'Bukov rondel', NEZ, U + 'Skorotice', STR],
 'Bus 86 Všebořice – Bukov – Skorotice – Habrovice – Strážky, hourly with one bus, as the real one from 12:47 to 15:47. To Strážky all go by Neznabohy; really only the 12:47 and 14:47. The last one from Strážky (16:12) goes straight to Bukov rondel and home as 78.',
 sim('86', 60, 'At Strážky the bus turns in a minute, as the real one does.', run(['086'], '14:47', seg('086', '14:47')), run(['086'], '15:13', seg('086', '15:13'), lay=1)))

line('089', [VN, ME, SS, DIV, MIR, U + 'Pekařská', SIB, RYJ],
 'Bus 89 Trmice – Trmická – centre – Pekařská – Neštěmice, every 30 minutes, in turn to Sibiřská and on to Ryjice: two lines. The bus to Ryjice starts by Metal and Jezero Milada, as the real 14:11, 15:11, 17:11 and 18:12, and comes back that way too; the real ones do that at 13:03 from Ryjice and 17:13 from Sibiřská and go straight in between. The 16:11 ends at Sibiřská, the 13:21 and 16:51 go straight to Ryjice.',
 sim('89 Ryjice', 60, '', run(['089'], '15:11', seg('089', '15:11')), run(['089'], '15:13', seg('089', '13:03', RYJ))),
 sim('89 Sibiřská', 60, '', run(['089'], '14:51', seg('089', '14:51'), notvia=[RYJ]), run(['089'], '15:46', seg('089', '15:46'), notvia=[RYJ])))

line('090', [VDP, KLI, U + 'Kaufland', V + 'Globus', U + 'Pod Svahem', DIV, HN, MIR],
 'Bus 90 Vozovna DP – Klíše – Kaufland – Globus – Pod Svahem – centre, hourly. At Hlavní nádraží everyone gets off, and the bus starts back from Mírové náměstí. The 13:05 from there turns at Pod Svahem, the 13:40 at Globus. After 17:24 the real one leaves Vozovna DP only at 19:24, and Mírové náměstí at 18:35, 20:05 and 22:22.',
 sim('90', 60, '', run(['090'], '15:24', seg('090', '15:24')), run(['090'], '15:15', seg('090', '15:15'))))

line('092', [PV, KB, U + 'Výstupní', U + 'Střekov nádraží', KIV, NK],
 'Bus 92 Pod Vyhlídkou – Krásné Březno – Výstupní – Střekov – Nové krematorium, hourly. It was set up because the Beneš bridge is closed, until the end of May 2027 at the latest, and crosses the Elbe on the Mariánský bridge. The real 12:00, 13:00 and 14:00 from Nové krematorium are 10 minutes off.',
 sim('92', 60, '', run(['092'], '15:10', seg('092', '15:10')), run(['092'], '15:50', seg('092', '15:50'))))

# lines drawn on another card: no Simutrans line of their own, so no card
for L, on in {'075': '74'}.items():
    LINES[L] = dict(core=[], note=f'On the card of {on}.', sim=[], anchor='14:30')
c['lines'] = LINES
c['unmodelled'] = {
 '041': 'Night bus, 23:16 to 4:11. All its stops are on day lines of this page.',
 '042': 'Night bus, 23:10 to 4:18. All its stops are on day lines of this page.',
 '043': 'Night trolleybus, 0:05 to 4:20. All its stops are on day lines of this page.',
 '046': 'Night trolleybus, 23:31 to 4:12. All its stops are on 76.',
 '082': 'One morning bus, Církvice 7:04 to Všebořice, obchodní centrum. Its stops are on 73, 80 and 81.',
 '091': 'One bus a day, Dobětice 4:25 to Vozovna DP. All its stops are on day lines of this page.',
 '901': 'The cable car OC Forum – Větruše, every 15 minutes; it is not a road line.'}
c['coverage_exceptions'] = {
 U + 'Vozovna': 'Named only on two trips of 72 (12:50 and 12:58), in the same minute as U Vozovny, where 72 stops.',
 U + 'OC Forum': 'The cable car only.', U + 'Větruše': 'The cable car only.'}
# 72 + 88 changes its number on the way: at Mírové náměstí and at Divadlo, not at Severní Terasa
c['number_changes'] = {'72 + 88': {'0': ['072', [['Ústí nad Labem, Mírové náměstí', '088']]], '1': ['088', [['Ústí nad Labem, Divadlo', '072']]]}}
c['owner_checks'] = [
 ['071', '71 every 15, 6 trolleybuses. It leaves Vozovna DP in the minute it comes, as the real ones do. If it runs late there, it misses its slot.', 'from Skalka 2 minutes earlier (:10, Offset 9), also 6 trolleybuses, with 2 minutes at Vozovna DP and 14 at Skalka.'],
 ['072', 'The rounds 72 + 88 leave Severní Terasa every 90 minutes, five each way round between 12:00 and 20:00, really four and five. The real ones run at uneven times (they are on the card), up to 41 minutes off.',
  'The real nine times, every 480 minutes, 2 trolleybuses instead of 1.'],
 ['074', '74 and 75 are one line, 7 trolleybuses. The minutes at the shopping centre fit a change from one to the other in every round of the afternoon peak, but whether the real trolleybuses do it is not known.',
  'Two lines with the same values, 4 + 4 trolleybuses.'],
 ['080', '80 and 88 are two lines, 6 + 5 trolleybuses; each waits 11 minutes at Mírová.', 'One line with four rows and the same values, which changes from 80 to 88 at Mírová, 10 trolleybuses.'],
 ['077', 'Towards Václavské náměstí the bus by Metal and Jezero Milada leaves Severní Terasa at :06 and the straight one at :36. The real 15:05 and 16:05 go straight, the 15:35 and 16:37 by Jezero Milada.',
  'The other way round, 4 buses instead of 3.'],
 ['078', 'Every 60 minutes, 1 bus. The 14:15, 14:45, 15:15 and 15:45 are exact, the other real ones up to 29 minutes off. After them only the bus of 86 going home runs, here every hour.', 'The nine real trips, every 480 minutes, 2 buses.'],
 ['079', 'In turn to Kojetice and to Nové krematorium. The real 14:51 goes to Kojetice too, so 79 has two buses there between 15:00 and 17:00 instead of three; 453 goes there every hour too.', 'One more line for that trip, every 480 minutes, 1 bus more.'],
 ['081', '9 buses, with two departures 2 minutes early. Přestanov has a bus every hour each way, really three an afternoon.', 'The exact minutes (Přestanov :26, shopping centre :13), 11 buses.'],
 ['085', 'Dolní Zálezly has four buses each way between 12:00 and 20:00, really one.', '85 every 30 minutes and one more line, every 480 minutes, for the one real trip each way, 5 buses instead of 4.'],
 ['086', 'Every 60 minutes, 1 bus: eight departures each way between 12:00 and 20:00, really four, the last from Strážky at 16:12.', 'The real times, every 480 minutes, 1 bus.'],
 ['089', 'Every bus from Ryjice goes by Metal and Jezero Milada, 9 minutes longer than straight; really two of the ten buses to Václavské náměstí do.', 'Straight, the same buses; then no line goes from the centre to Metal.'],
 ['092', '2 buses on the real minutes; at Pod Vyhlídkou each waits 53 minutes.', 'From Nové krematorium at :40 instead of :50 (Offset 39), 1 bus.']]
c['network_state'] = [
 ['in', 'Timetables valid from 2 January 2027', 'Every line runs its regular timetable.'],
 ['in', 'Ústí nad Labem until the end of May 2027 at the latest', 'The Beneš bridge is closed and all lines cross the Elbe on the Mariánský bridge. 73, 79, 80, 81, 83 and 92 are typed as they run now; new timetables may come when the bridge opens.'],
 ['out', 'Skibus 595010 Divadlo – Zadní Telnice', 'Saturdays, Sundays and holidays only, until 7 March 2027.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))
