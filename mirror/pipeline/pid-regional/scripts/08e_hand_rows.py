"""Hand fixes of Transfer stops entries after 08c --merge / hub_refresh (18 Dec 2026, integrator). python3 -I scripts/08e_hand_rows.py <pid-regional dir>   (after every 08c --merge / hub_refresh, then run_oblast --final, 06, 07)
- Neveklov (benesovsko, pribramsko): 08c's fresh entry lists "755 → Neveklov" (no times) on stand A1: that is 755's Benešov → Neveklov leg, which
  ends there ("755 ends here" is already on A1); 755 leaves Neveklov for Benešov from B2 (its row is there). Removed. (The stored entry before had
  "755 → Benešov 13:15 …" on A1, a duplicate of B2's row.)
- Beroun, autobusové nádraží (berounsko, kladensko), stand 2: 640 Beroun leaves there at :07 in even hours (its 641 trips to Zdice, škola, then on as 640);
  08c cannot see the line (its trips are 641's, on card 640), so the row is added by hand (west cross edit)."""
import json, os, sys
H = sys.argv[1]
def save(p, d):
    raw = open(p, encoding='utf-8').read(); open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
for o in ('benesovsko', 'pribramsko'):
    p = os.path.join(H, 'oblasti', o, 'lines.json'); d = json.load(open(p, encoding='utf-8')); n = 0
    for st in d.get('stations', []):
        if st.get('name') != 'Neveklov': continue
        for r in st['rows']:
            for s in r['stands']:
                if s['stand'] == 'A1' and '755 → Neveklov' in s['lines']: s['lines'].remove('755 → Neveklov'); n += 1
    if n: save(p, d)
    print(o, 'Neveklov 755 rows removed:', n)
# Beroun, autobusové nádraží stand 2 (640 Beroun): in FIX below, so every oblast whose Transfer stops hold the hub gets it (berounsko and
# kladensko; 18 Dec 2026, west review: Kladensko's copy had no row)

# Mochov (kolinsko, nymbursko, praha-vychod): hub_refresh's fresh entry types 354 → Praha at :13 (the Kounice start of the leg, not the minute
# at Mochov, :31), keeps "662 → Kounice" on C2 (that round is 354's now: :27) and "354 ends here" (no 354 ends at Mochov now); B2 "662 ends here"
# goes too (east review, 18 Dec 2026: the 662 trips from Kounice run on as 354 at :31 from B3)
for o in ('kolinsko', 'nymbursko', 'praha-vychod'):
    p = os.path.join(H, 'oblasti', o, 'lines.json'); d = json.load(open(p, encoding='utf-8')); n = 0
    for st in d.get('stations', []):
        if st.get('name') != 'Mochov': continue
        for r in st['rows']:
            for s in r['stands']:
                new = []
                for x in s['lines']:
                    y = {'354 → Praha :13': '354 → Praha :31', '662 → Kounice': '354 → Kounice :27'}.get(x, x)
                    if x == '354 ends here' and s['stand'] in ('A', 'C1'): y = None
                    if x == '662 ends here' and s['stand'] == 'B2': y = None      # the Kounice -> Mochov trips are 354's (on at once, B3 :31): no modelled 662 ends here
                    if y != x: n += 1
                    if y: new.append(y)
                s['lines'] = sorted(new) if new != s['lines'] else s['lines']
    if n: save(p, d)
    print(o, 'Mochov rows fixed:', n)

# Hubs where the joint lines changed the rows but 08c --merge kept the stored entry (no stand key changed). Rows written from the cards' timing
# rows (real minutes); the rest of each entry, with its earlier hand edits, stays. (integrator, 18 Dec 2026)
FIX = {
    ('Benešov, Terminál', '2'): dict(add=['337 Nespeky → Nespeky 13:29, 15:29, 17:29, 19:29']),
    # 332 Neveklov ends its way back at Jílové u Prahy (18 Dec 2026, south fixer)
    ('Neveklov', 'A1'): dict(rm=['332 Neveklov → Praha 12:46, 14:46, 16:46, 18:46, 13:51, 15:51, 17:51, 19:51'],
                             add=['332 Neveklov → Jílové u Prahy 12:46, 14:46, 16:46, 18:46, 13:51, 15:51, 17:51, 19:51']),
    # 360 on its real minutes (18 Dec 2026, south fixer): the rows the integrator wrote first are removed too
    ('Štěchovice', 'A'): dict(rm=['360 → Sedlčany 12:20, 14:20, 16:20, 18:20, 13:20, 15:20, 17:20, 19:20',
                                  '360 → Sedlčany 12:20, 13:20, 14:20, 15:20, 16:20, 18:20, 19:20',
                                  '360 → Sedlčany 13:20, 14:20, 15:20, 16:20, 18:20, 19:30, 20:25',
                                  '437 → Nový Knín 12:00, 14:00, 16:00, 18:00'],
                              add=['360 → Sedlčany 13:20, 14:50, 15:50, 16:50, 18:20, 19:30, 20:25', '360 Milevsko → Sedlčany 17:20',
                                   '360 + 450 → Sedlčany 14:20', '360 + 549 → Sedlčany 15:20', '360 + 450 Petrovice → Sedlčany 16:20',
                                   '338 + 437 → Nový Knín 14:00']),  # south3 (18 Dec 2026): 360 takes the :15 departures; the :45 run-ons
    ('Štěchovice', 'B1'): dict(rm=['390 ends here', '440 ends here', '440 → Štěchovice, Masečín :12'],
                               add=['390 Masečín ends here', '390 Masečín → Štěchovice, Masečín 12:12, 14:12, 16:12, 18:12',
                                    '390 Štěchovice → Štěchovice, Masečín 13:12, 15:12, 17:12, 19:12']),
    ('Štěchovice', 'B2'): dict(rm=['360 → Praha 12:05, 14:05, 16:05, 18:05, 13:10, 15:10, 17:10, 19:10',
                                   '360 → Praha 12:05, 13:10, 14:05, 16:05, 17:10, 18:05, 19:10',
                                   '360 → Praha 13:35, 14:25, 16:10, 17:10, 18:05, 19:05, 20:55', '360 Milevsko → Praha 15:10',
                                   '437 ends here'],
                               add=['390 Štěchovice → Praha 13:35, 15:35, 17:35, 19:35', '437 + 390 → Praha 13:55']),
    # # south3 (18 Dec 2026): 360 → Praha met 390 at B2 (13:35, 14:25): it leaves from a bay of its own, B3 (stands of card 360)
    ('Štěchovice', 'B3'): dict(rm=['360 → Praha :05', '360 Milevsko → Praha :10'],
                               add=['360 → Praha 13:35, 14:25, 16:10, 17:10, 18:05, 19:05, 20:55', '360 Milevsko → Praha 15:10']),
    ('Sedlčany, autobusové stanoviště', '1'): dict(rm=['360 → Praha 12:20, 14:20, 16:20, 18:20, 13:15, 15:15, 17:15, 19:15',
                                                       '360 → Praha 12:20, 13:15, 15:15, 16:20, 17:15, 18:20, 19:15'],
                                                   add=['360 → Praha 12:45, 13:35, 15:20, 16:20, 17:15, 18:15, 20:05', '360 Milevsko → Praha 14:20']),
    ('Sedlčany, autobusové stanoviště', '2a'): dict(rm=['450 Milevsko → Milevsko 18:15'], add=['360 Milevsko → Milevsko 18:15']),
    ('Žehušice, škola', 'A2'): dict(rm=['783 → Čáslav 13:10, 15:10, 17:10, 19:10'],
                                    add=['783 → Čáslav 12:10, 14:10, 16:10, 18:10', '783 → Čáslav 13:10, 15:10, 17:10, 19:10']),
}
for p in sorted(os.listdir(os.path.join(H, 'oblasti'))):
    lp = os.path.join(H, 'oblasti', p, 'lines.json')
    if not os.path.exists(lp): continue
    d = json.load(open(lp, encoding='utf-8')); n = 0
    for st in d.get('stations', []):
        if st.get('hand'): continue
        for r in st['rows']:
            for s in r['stands']:
                f = FIX.get((st.get('name'), s['stand']))
                if not f: continue
                new = [x for x in s['lines'] if x not in f.get('rm', [])]
                new += [x for x in f.get('add', []) if x not in new]
                new.sort()
                if new != s['lines']: s['lines'] = new; n += 1
    if n: save(lp, d); print(p, 'hub rows fixed:', n)


# south3 (18 Dec 2026): Transfer stops rows of the south joint lines, written from the cards (schedule.json, lines.json stands), because
# 08c cannot see legs whose trips are another card's line. For the names below, every row on the south hubs is dropped and rewritten:
# a departure row per leg that starts at the hub, a timing-point row where the hub is one of the card's timed stops, "ends here" where
# a leg ends there and the line goes on empty or turns. Stand from the card's stands (a stand the entry lacks is added to the row of the
# same direction as the line's other stand there, or the first row).
SOUTH3_NAMES = set(["309", "314 + 748", "326", "326 + 327 + 331", "327", "331", "335 + 339", "336", "338 + 437", "347", "347 + 336 + 358", "358", "360", "360 + 450", "360 + 450 Petrovice", "360 + 549", "360 Milevsko", "361 + 525", "393 Rožmitál", "393 Věšín", "407 + 471", "419 + 309", "419 + 664", "419 Mokropsy", "420 + 450", "420 + 520", "437", "437 + 390", "444 + 335 + 339", "446 + 688", "447", "447 + 449", "447 + 449 16:46", "449", "449 + 447", "450", "450 Milevsko", "450 Obděnice", "453", "454", "455", "455 + 453", "457 + 454", "471 + 549", "472", "472 Strakonice", "478 + 495 + 472", "478 + 511", "478 Chraštice", "485", "488 + 485", "488 + 485 + 755", "495", "495 + 478", "495 + 496 + 472", "495 + 511 + 524", "495 + 521", "495 Mirovice", "495 Nepomuk", "495 Pňovice", "496", "496 + 524", "496 Koupě", "500 + 510", "500 + 510 17:50", "501 + 508", "504", "504 + 512", "504 + 512 + 509", "504 + 512 14:01", "504 + 512 18:01", "504 Hluboš", "505 + 503", "508 + 501", "509", "511", "511 + 472 + 478", "511 + 472 + 496 + 524 + 478 + 495", "511 Hořejany", "512", "516", "520 Kamýk", "521", "521 + 495 Nepomuk", "521 + 495 Pňovice", "522", "524", "524 + 472 + 511 + 495", "525", "549 + 450", "551 + 552", "552 + 551", "553", "567", "567 + 472 + 522", "567 + 522 + 495", "568", "568 + 459", "664", "752 + 485", "752 + 485 + 488", "752 Týnec", "753", "753 + 752", "753 Netvořice", "753 Týnec", "754 + 516", "754 Sestrouň", "756", "756 + 755", "756 + 759 + 757", "842 + 843", "843", "843 + 851", "844 + 846", "846", "846 + 847", "847"])
SOUTH3_OB = ('benesovsko', 'pribramsko', 'praha-zapad')
# the rows of other lines on these hubs as they were before south3 (hand edits included): 08c --merge / hub_refresh regenerate the entries,
# so they are put back here, and only the south3 lines' rows are written anew
SOUTH3_KEEP = json.loads('{"benesovsko": {"Benešov, Terminál": {"1": ["408 → Praha", "426 ends here", "426 → Praha :20"], "2": ["337 Nespeky → Nespeky 13:29, 15:29, 17:29, 19:29", "337 → Praha :50"], "3a": ["MHD Benešov 2 Mariánovice → Benešov, Mariánovice :41", "MHD Benešov 3 + 1 Terminál ends here", "MHD Benešov 4 ends here", "MHD Benešov 2 Mariánovice → Benešov, MŠ Úsměv :20", "MHD Benešov 2 + 4 → Benešov, MŠ Úsměv :00/:40"], "3b": ["MHD Benešov 1 → Benešov, Albert :40", "MHD Benešov 3 + 1 Terminál ends here", "MHD Benešov 3 + 1 Terminál → Benešov, Albert :20", "MHD Benešov 3 + 1 Terminál → Benešov, Vidlákova Lhota :40"], "4a": ["MHD Benešov 2 + 4 → Benešov, Konopiště, informační centrum 12:21, 14:21, 16:21, 18:21", "MHD Benešov 2 Mariánovice → Benešov, Mariánovice :41", "MHD Benešov 3 + 1 Terminál ends here", "MHD Benešov 4 ends here", "MHD Benešov 1 → Benešov, U Náhonu :21"], "4b": ["MHD Benešov 3 + 1 Terminál ends here"], "4c": ["MHD 2 ends here"], "6a": ["752 → Jílové u Prahy :00"], "6b": [], "7": ["558 → Votice", "564 → Votice :30", "757 → Bystřice 13:20, 17:20"], "8": ["750 → Louňovice pod Blaníkem 12:35, 14:35, 16:35, 18:35", "791 → Uhlířské Janovice 13:45, 15:45, 17:45, 19:45", "798 → Sázava 12:15, 14:15, 16:15, 18:15", "791 Čejkovice → Český Šternberk 12:45, 14:45, 16:45, 18:45"], "9a": ["488 → Štěchovice 12:05, 14:05, 16:05, 18:05, 12:50, 14:50, 16:50, 18:50", "754 → Příbram :35", "755 Měřín → Rabyně 13:05, 15:05, 17:05, 19:05", "755 → Neveklov 12:20, 14:20, 16:20, 18:20", "759 → Neveklov 12:04, 14:04, 16:04, 18:04, 13:04, 15:04, 17:04, 19:04"], "9b": ["488 → Štěchovice 12:05, 14:05, 16:05, 18:05, 12:50, 14:50, 16:50, 18:50"], "10": ["770 → Uhlířské Janovice 12:28, 14:28, 16:28, 18:28", "796 → Pyšely :35", "770 Ostředek → Ostředek 13:28, 15:28, 17:28, 19:28"], "11": ["758 → Postupice 14:50, 17:50", "799 → Vlašim :49"], "15a": ["337 ends here", "488 ends here", "558 ends here", "564 ends here", "750 ends here", "752 ends here", "754 ends here", "755 ends here", "757 ends here", "758 ends here", "759 ends here", "770 ends here", "798 ends here"], "15b": ["791 ends here", "796 ends here", "799 ends here"], "15c": ["MHD 2 ends here"], "16a": ["426 → Vlašim :40"], "16b": ["408 → Olbramovice", "408 → Tábor"]}, "Loket, u dálnice": {"A1": ["844 ends here", "844 → Vlašim :35", "845 → Dolní Kralovice", "845 → Křelovice"], "A2": ["845 → Zruč n.Sáz.", "851 ends here"], "A3": ["401 → Pelhřimov :30"], "A4": ["401 ends here", "401 → Praha :30"]}, "Neveklov": {"A1": ["332 Neveklov → Jílové u Prahy 12:46, 14:46, 16:46, 18:46, 13:51, 15:51, 17:51, 19:51", "754 → Příbram :57", "755 Měřín → Rabyně 13:25, 15:25, 17:25, 19:25", "755 ends here", "759 ends here"], "A2": [], "B1": ["332 ends here", "754 → Benešov :45", "759 Strážovice → Křečovice 12:47, 16:47", "759 → Benešov 12:02, 14:02, 16:02, 18:02, 12:57, 14:57, 16:57, 18:57"], "B2": ["755 Měřín → Benešov 12:30, 14:30, 16:30, 18:30", "755 → Benešov 13:15, 15:15, 17:15, 19:15"]}, "Štěchovice": {"A": ["361 → Dobříš", "361 → Nový Knín", "390 → Štěchovice, Třebenice :02", "488 ends here"], "B1": ["338 ends here", "338 → Hradištko", "338 → Praha", "361 → Praha", "390 Masečín ends here", "390 Masečín → Štěchovice, Masečín 12:12, 14:12, 16:12, 18:12", "390 Štěchovice → Štěchovice, Masečín 13:12, 15:12, 17:12, 19:12", "488 → Benešov 12:15, 14:15, 16:15, 18:15, 13:15, 15:15, 17:15, 19:15"], "B2": ["390 Štěchovice → Praha 13:35, 15:35, 17:35, 19:35", "390 → Praha :25"]}}, "kutnohorsko": {"Benešov, Terminál": {"1": ["408 → Praha", "426 ends here", "426 → Praha :20"], "2": ["337 Nespeky → Nespeky 13:29, 15:29, 17:29, 19:29", "337 → Praha :50"], "3a": ["MHD Benešov 2 Mariánovice → Benešov, Mariánovice :41", "MHD Benešov 3 + 1 Terminál ends here", "MHD Benešov 4 ends here", "MHD Benešov 2 Mariánovice → Benešov, MŠ Úsměv :20", "MHD Benešov 2 + 4 → Benešov, MŠ Úsměv :00/:40"], "3b": ["MHD Benešov 1 → Benešov, Albert :40", "MHD Benešov 3 + 1 Terminál ends here", "MHD Benešov 3 + 1 Terminál → Benešov, Albert :20", "MHD Benešov 3 + 1 Terminál → Benešov, Vidlákova Lhota :40"], "4a": ["MHD Benešov 2 + 4 → Benešov, Konopiště, informační centrum 12:21, 14:21, 16:21, 18:21", "MHD Benešov 2 Mariánovice → Benešov, Mariánovice :41", "MHD Benešov 3 + 1 Terminál ends here", "MHD Benešov 4 ends here", "MHD Benešov 1 → Benešov, U Náhonu :21"], "4b": ["MHD Benešov 3 + 1 Terminál ends here"], "4c": ["MHD 2 ends here"], "6a": ["752 → Jílové u Prahy :00"], "6b": [], "7": ["558 → Votice", "564 → Votice :30", "757 → Bystřice 13:20, 17:20"], "8": ["750 → Louňovice pod Blaníkem 12:35, 14:35, 16:35, 18:35", "791 → Uhlířské Janovice 13:45, 15:45, 17:45, 19:45", "798 → Sázava 12:15, 14:15, 16:15, 18:15", "791 Čejkovice → Český Šternberk 12:45, 14:45, 16:45, 18:45"], "9a": ["488 → Štěchovice 12:05, 14:05, 16:05, 18:05, 12:50, 14:50, 16:50, 18:50", "754 → Příbram :35", "755 Měřín → Rabyně 13:05, 15:05, 17:05, 19:05", "755 → Neveklov 12:20, 14:20, 16:20, 18:20", "759 → Neveklov 12:04, 14:04, 16:04, 18:04, 13:04, 15:04, 17:04, 19:04"], "9b": ["488 → Štěchovice 12:05, 14:05, 16:05, 18:05, 12:50, 14:50, 16:50, 18:50"], "10": ["770 → Uhlířské Janovice 12:28, 14:28, 16:28, 18:28", "796 → Pyšely :35", "770 Ostředek → Ostředek 13:28, 15:28, 17:28, 19:28"], "11": ["758 → Postupice 14:50, 17:50", "799 → Vlašim :49"], "15a": ["337 ends here", "488 ends here", "558 ends here", "564 ends here", "750 ends here", "752 ends here", "754 ends here", "755 ends here", "757 ends here", "758 ends here", "759 ends here", "770 ends here", "798 ends here"], "15b": ["791 ends here", "796 ends here", "799 ends here"], "15c": ["MHD 2 ends here"], "16a": ["426 → Vlašim :40"], "16b": ["408 → Olbramovice", "408 → Tábor"]}, "Loket, u dálnice": {"A1": ["844 ends here", "844 → Vlašim :35", "845 → Dolní Kralovice", "845 → Křelovice"], "A2": ["845 → Zruč n.Sáz.", "851 ends here"], "A3": ["401 → Pelhřimov :30"], "A4": ["401 ends here", "401 → Praha :30"]}}, "praha-zapad": {"Nový Knín": {"A1": ["361 → Dobříš :12", "439 ends here", "688 → Dobříš"], "A2": ["688 ends here"], "B1": ["361 ends here", "361 → Praha :25", "439 → Chotilsko 12:35, 14:35, 16:35, 18:35"], "B2": [], "B3": ["688 → Mníšek pod Brdy 12:30, 14:30, 16:30, 18:30, 12:55, 14:55, 16:55, 18:55, 13:26, 15:26, 17:26, 19:26, 13:55, 15:55, 17:55, 19:55"]}, "Štěchovice": {"A": ["361 → Dobříš", "361 → Nový Knín", "390 → Štěchovice, Třebenice :02", "488 ends here"], "B1": ["338 ends here", "338 → Hradištko", "338 → Praha", "361 → Praha", "390 Masečín ends here", "390 Masečín → Štěchovice, Masečín 12:12, 14:12, 16:12, 18:12", "390 Štěchovice → Štěchovice, Masečín 13:12, 15:12, 17:12, 19:12", "488 → Benešov 12:15, 14:15, 16:15, 18:15, 13:15, 15:15, 17:15, 19:15"], "B2": ["390 Štěchovice → Praha 13:35, 15:35, 17:35, 19:35", "390 → Praha :25"]}}, "pribramsko": {"Benešov, Terminál": {"1": ["408 → Praha", "426 ends here", "426 → Praha :20"], "2": ["337 Nespeky → Nespeky 13:29, 15:29, 17:29, 19:29", "337 → Praha :50"], "3a": ["MHD Benešov 2 Mariánovice → Benešov, Mariánovice :41", "MHD Benešov 3 + 1 Terminál ends here", "MHD Benešov 4 ends here", "MHD Benešov 2 Mariánovice → Benešov, MŠ Úsměv :20", "MHD Benešov 2 + 4 → Benešov, MŠ Úsměv :00/:40"], "3b": ["MHD Benešov 1 → Benešov, Albert :40", "MHD Benešov 3 + 1 Terminál ends here", "MHD Benešov 3 + 1 Terminál → Benešov, Albert :20", "MHD Benešov 3 + 1 Terminál → Benešov, Vidlákova Lhota :40"], "4a": ["MHD Benešov 2 + 4 → Benešov, Konopiště, informační centrum 12:21, 14:21, 16:21, 18:21", "MHD Benešov 2 Mariánovice → Benešov, Mariánovice :41", "MHD Benešov 3 + 1 Terminál ends here", "MHD Benešov 4 ends here", "MHD Benešov 1 → Benešov, U Náhonu :21"], "4b": ["MHD Benešov 3 + 1 Terminál ends here"], "4c": ["MHD 2 ends here"], "6a": ["752 → Jílové u Prahy :00"], "6b": [], "7": ["558 → Votice", "564 → Votice :30", "757 → Bystřice 13:20, 17:20"], "8": ["750 → Louňovice pod Blaníkem 12:35, 14:35, 16:35, 18:35", "791 → Uhlířské Janovice 13:45, 15:45, 17:45, 19:45", "798 → Sázava 12:15, 14:15, 16:15, 18:15", "791 Čejkovice → Český Šternberk 12:45, 14:45, 16:45, 18:45"], "9a": ["488 → Štěchovice 12:05, 14:05, 16:05, 18:05, 12:50, 14:50, 16:50, 18:50", "754 → Příbram :35", "755 Měřín → Rabyně 13:05, 15:05, 17:05, 19:05", "755 → Neveklov 12:20, 14:20, 16:20, 18:20", "759 → Neveklov 12:04, 14:04, 16:04, 18:04, 13:04, 15:04, 17:04, 19:04"], "9b": ["488 → Štěchovice 12:05, 14:05, 16:05, 18:05, 12:50, 14:50, 16:50, 18:50"], "10": ["770 → Uhlířské Janovice 12:28, 14:28, 16:28, 18:28", "796 → Pyšely :35", "770 Ostředek → Ostředek 13:28, 15:28, 17:28, 19:28"], "11": ["758 → Postupice 14:50, 17:50", "799 → Vlašim :49"], "15a": ["337 ends here", "488 ends here", "558 ends here", "564 ends here", "750 ends here", "752 ends here", "754 ends here", "755 ends here", "757 ends here", "758 ends here", "759 ends here", "770 ends here", "798 ends here"], "15b": ["791 ends here", "796 ends here", "799 ends here"], "15c": ["MHD 2 ends here"], "16a": ["426 → Vlašim :40"], "16b": ["408 → Olbramovice", "408 → Tábor"]}, "Neveklov": {"A1": ["332 Neveklov → Jílové u Prahy 12:46, 14:46, 16:46, 18:46, 13:51, 15:51, 17:51, 19:51", "754 → Příbram :57", "755 Měřín → Rabyně 13:25, 15:25, 17:25, 19:25", "755 ends here", "759 ends here"], "A2": [], "B1": ["332 ends here", "754 → Benešov :45", "759 Strážovice → Křečovice 12:47, 16:47", "759 → Benešov 12:02, 14:02, 16:02, 18:02, 12:57, 14:57, 16:57, 18:57"], "B2": ["755 Měřín → Benešov 12:30, 14:30, 16:30, 18:30", "755 → Benešov 13:15, 15:15, 17:15, 19:15"]}, "Nový Knín": {"A1": ["361 → Dobříš :12", "439 ends here", "688 → Dobříš"], "A2": ["688 ends here"], "B1": ["361 ends here", "361 → Praha :25", "439 → Chotilsko 12:35, 14:35, 16:35, 18:35"], "B2": [], "B3": ["688 → Mníšek pod Brdy 12:30, 14:30, 16:30, 18:30, 12:55, 14:55, 16:55, 18:55, 13:26, 15:26, 17:26, 19:26, 13:55, 15:55, 17:55, 19:55"]}, "Sedlčany, autobusové stanoviště": {"1": ["486 → Osečany 13:15"], "2a": [], "2b": ["559 → Sedlec-Prčice 15:15"], "2c": ["754 → Benešov :15"], "3a": [], "3b": ["754 ends here", "754 → Příbram :30"], "4": ["518 → Křečovice 12:15, 13:45, 15:15, 16:45, 18:15, 19:45", "519 → Votice :15", "556 → Sedlec-Prčice 13:10, 15:10, 17:10, 19:10"], "5": ["454 Sedlec-Prčice → Sedlec-Prčice 13:15, 15:15, 17:15, 19:15", "513 → Sedlec-Prčice"], "6a": ["549 → Klučenice 12:15, 15:15, 18:15", "551 → Krásná Hora nad Vltavou 13:15, 15:15, 17:15, 19:15"], "6b": ["552 → Kamýk nad Vltavou 13:15, 15:15, 17:15, 19:15"], "V1": ["518 ends here", "519 ends here", "549 ends here", "551 ends here", "556 ends here", "559 ends here", "754 ends here"], "V2": ["552 ends here"]}, "Štěchovice": {"A": ["361 → Dobříš", "361 → Nový Knín", "390 → Štěchovice, Třebenice :02", "488 ends here"], "B1": ["338 ends here", "338 → Hradištko", "338 → Praha", "361 → Praha", "390 Masečín ends here", "390 Masečín → Štěchovice, Masečín 12:12, 14:12, 16:12, 18:12", "390 Štěchovice → Štěchovice, Masečín 13:12, 15:12, 17:12, 19:12", "488 → Benešov 12:15, 14:15, 16:15, 18:15, 13:15, 15:15, 17:15, 19:15"], "B2": ["390 Štěchovice → Praha 13:35, 15:35, 17:35, 19:35", "390 → Praha :25"]}}}')
def south3_rows():
    import re as _re
    # 360 → Praha leaves Štěchovice from bay B3 (it met 390 at B2 at 13:35 and 14:25); 08c --merge puts the PID stand B2 back each time
    p360 = os.path.join(H, 'oblasti', 'pribramsko', 'lines.json'); d360 = json.load(open(p360, encoding='utf-8'))
    x360 = d360['lines']['360']; st360 = x360.setdefault('stands', {}).setdefault('Štěchovice', {})
    if st360.get('Praha, Smíchovské nádraží') != 'B3':
        st360['Praha, Smíchovské nádraží'] = 'B3'
        nw = x360.get('stands_new', {}).get('Štěchovice', [])
        if 'Praha, Smíchovské nádraží' in nw: nw.remove('Praha, Smíchovské nádraží')
        if 'stands_new' in x360 and not x360['stands_new'].get('Štěchovice'): x360['stands_new'].pop('Štěchovice', None)
        if 'stands_new' in x360 and not x360['stands_new']: x360.pop('stands_new')
        save(p360, d360); print('pribramsko 360: Štěchovice → Praha on B3')
    def hmc(m): m = int(m) % 1440; return '%d:%02d' % (m // 60, m % 60)
    def label(x):
        for sep in (' → ', ' ends here', ' in from '):
            if sep in x: return x.split(sep)[0]
        return x
    rows = {}   # hub -> stand -> [row]
    for o in SOUTH3_OB:
        L_ = json.load(open(os.path.join(H, 'oblasti', o, 'lines.json'), encoding='utf-8'))
        S_ = json.load(open(os.path.join(H, 'oblasti', o, 'data', 'derived', 'schedule.json'), encoding='utf-8'))
        hubs = {st['name'] for st in L_.get('stations', [])}
        for card, v in S_.items():
            if not isinstance(v, dict): continue
            spec = L_['lines'].get(card, {}); stands = spec.get('stands') or {}; timed = spec.get('timed_stops') or []
            for sm in v.get('sim', []):
                if sm['name'] not in SOUTH3_NAMES: continue
                P = sm['every']; legs = sm['legs']; lspec = next((x for x in spec.get('sim', []) if x['name'] == sm['name']), {}).get('legs', [])
                thr = {i for i, x in enumerate(lspec) if x.get('through')}
                def times(real, add=0):
                    if P <= 60: return ', '.join(':%02d' % ((r + add) % 60) for r in sorted(real))
                    ts = sorted({t + add for t in range(720, 1200) if t % P in real})
                    return ', '.join(hmc(t) for t in ts)
                for i, g in enumerate(legs):
                    if g.get('untimed'): continue
                    dest = g['to'].split(', ')[0]
                    if g['fr'] in hubs:
                        hub = g['fr']; town = hub.split(', ')[0]; d = g['to'] if dest == town else dest
                        st = (stands.get(hub) or {}).get(g['to']) or (stands.get(hub) or {}).get('*')
                        if st: rows.setdefault(hub, {}).setdefault(st, []).append(f"{sm['name']} → {d} {times(g['real'])}")
                    for k in g.get('knots', []):
                        hub = k['stop']
                        if hub in hubs and hub in timed and hub != g['fr'] and hub != g['to']:
                            town = hub.split(', ')[0]; d = g['to'] if dest == town else dest
                            st = (stands.get(hub) or {}).get(g['to']) or (stands.get(hub) or {}).get('*')
                            if st: rows.setdefault(hub, {}).setdefault(st, []).append(f"{sm['name']} → {d} {times(g['real'], k['rt'])}")
                    if g['to'] in hubs:
                        nxt = legs[i + 1] if i + 1 < len(legs) else legs[0]
                        if nxt.get('empty') or nxt.get('untimed') or (i not in thr and nxt['fr'] == g['to'] and nxt['to'] != g['to']):
                            a = ((stands.get(g['to']) or {}).get('arrive') or '')
                            m = _re.search(r'stand (\S+)$', a)
                            if m: rows.setdefault(g['to'], {}).setdefault(m.group(1), []).append(f"{sm['name']} ends here")
    for p in sorted(os.listdir(os.path.join(H, 'oblasti'))):
        lp = os.path.join(H, 'oblasti', p, 'lines.json')
        if not os.path.exists(lp): continue
        d = json.load(open(lp, encoding='utf-8')); n = 0
        for st in d.get('stations', []):
            if st.get('hand') or st.get('name') not in rows and not any(label(x) in SOUTH3_NAMES for r in st['rows'] for s in r['stands'] for x in s['lines']): continue
            want = rows.get(st['name'], {})
            keep = SOUTH3_KEEP.get(p, {}).get(st['name'])
            have = {s['stand'] for r in st['rows'] for s in r['stands']}
            if keep is not None:
                for stn, lst in keep.items():
                    if stn not in have and lst: want = dict(want, **{stn: want.get(stn, [])})
            for r in st['rows']:
                for s in r['stands']:
                    other = keep.get(s['stand'], []) if keep is not None else [x for x in s['lines'] if label(x) not in SOUTH3_NAMES]
                    new = list(other) + want.get(s['stand'], [])
                    new = sorted(set(new))
                    if new != s['lines']: s['lines'] = new; n += 1
            for stn, lst in want.items():
                if stn in have: continue
                lst = list(lst) + (keep.get(stn, []) if keep is not None else [])
                base = _re.match(r'([A-Z]*)', stn).group(1)
                tgt = next((r for r in st['rows'] if any(_re.match(r'([A-Z]*)', s['stand']).group(1) == base and base for s in r['stands'])), st['rows'][0])
                tgt['stands'].append({'stand': stn, 'note': 'a bay of its own behind ' + base + '2 (not a PID stand)' if stn == base + '3' else '', 'lines': sorted(set(lst))}); n += 1
        if n: save(lp, d); print(p, 'south3 hub rows:', n)
south3_rows()


# north (18 Dec 2026): Transfer stops rows of the north run-on lines whose legs run another card's trips (08c does not see them), written from
# the cards' rows (real minutes, the cards' stands). Run after every 08c --merge / hub_refresh of Kněžmost, Mnichovo Hradiště, Bakov,
# Milovice and Kralupy.
NORTH = {
    ('Kněžmost, náměstí', 'A1'): ['736 + 714 → Mladá Boleslav 14:05', '736 + 714 Dolní Bousov → Mladá Boleslav 14:40, 15:40', '739 + 714 → Mladá Boleslav 13:35',
                                  '739 + 736 → Mladá Boleslav 18:35'],
    ('Kněžmost, náměstí', 'A2'): ['736 + 714 Dolní Bousov → Dolní Bousov 12:35', '739 + 714 → Bělá pod Bezdězem 14:43'],
    ('Kněžmost, náměstí', 'A3'): ['714 Sobotka + 736 → Mladá Boleslav 15:00'],
    ('Mnichovo Hradiště, náměstí', 'A1'): ['733 + 345 → Mladá Boleslav 13:53', '734 + 733 + 345 → Mladá Boleslav 13:43'],
    ('Mnichovo Hradiště, náměstí', 'A3'): ['734 + 733 + 345 → Sezemice 12:50'],
    ('Mnichovo Hradiště, náměstí', 'B2'): ['315 + 738 → Mnichovo Hradiště, dopravní terminál 14:03, 14:33', '734 + 733 + 345 ends here'],
    ('Bakov nad Jizerou, železniční zastávka', 'A1'): ['315 + 738 → Mnichovo Hradiště 13:52'],
    ('Bakov nad Jizerou, železniční zastávka', 'A2'): ['739 + 714 → Kněžmost 13:03', '739 + 736 → Kněžmost 18:03'],
    ('Bakov nad Jizerou, železniční zastávka', 'B2'): ['739 + 714 → Bělá pod Bezdězem 14:57'],
    ('Milovice, železniční stanice', 'B1'): ['497 + 897 → Kostomlaty nad Labem 12:27'],
    ('Milovice, železniční stanice', 'A1'): ['497 + 897 ends here'],
    ('Kralupy nad Vltavou, železniční stanice', '2'): ['466 + 646 ends here'],
}
NORTH_RM = {('Mnichovo Hradiště, náměstí', 'B2'): ['315 + 738 → Mnichovo Hradiště, dopravní terminál 14:33'],
            ('Mnichovo Hradiště, náměstí', 'A2'): ['733 + 345 ends here', '734 + 733 + 345 ends here'],
            ('Kněžmost, náměstí', 'A1'): ['736 + 714 ends here', '736 + 714 Dolní Bousov ends here', '739 + 714 ends here', '739 + 736 ends here',
                                          '714 Sobotka + 736 ends here']}
for p in sorted(os.listdir(os.path.join(H, 'oblasti'))):
    lp = os.path.join(H, 'oblasti', p, 'lines.json')
    if not os.path.exists(lp): continue
    d = json.load(open(lp, encoding='utf-8')); n = 0
    for st in d.get('stations', []):
        if st.get('hand'): continue
        for r in st['rows']:
            for s in r['stands']:
                k = (st.get('name'), s['stand'])
                if k not in NORTH and k not in NORTH_RM: continue
                new = [x for x in s['lines'] if x not in NORTH_RM.get(k, [])]
                new += [x for x in NORTH.get(k, []) if x not in new]
                new.sort()
                if new != s['lines']: s['lines'] = new; n += 1
    if n: save(lp, d); print(p, 'north hub rows:', n)
# west (18 Dec 2026): Transfer stops rows of the west joint lines (every Simutrans line of berounsko, rakovnicko and kladensko whose name has
# " + " or starts "640 Beroun"), written from the cards as south3_rows does, because 08c cannot see legs whose trips are another card's line.
# Bays (stand-bay rule, 10-min hold): Beroun, autobusové nádraží 2b (641 :02 met 631 :00 on stand 2) and Rakovník 18b (577 16:35 met 304 B
# 16:40 on stand 18) are bays of their own beside the PID stand; the cards' stands name them.
def west_rows():
    import re as _re
    OBW = ('berounsko', 'rakovnicko', 'kladensko')
    # the cards' stands at the two bays (08c --merge puts the PID stand back each time)
    BAYS = {('berounsko', '641', 'Beroun, autobusové nádraží'): {'Hořovice, nemocnice': '2b', 'Zdice, náměstí': '2b'},
            ('berounsko', '640', 'Beroun, autobusové nádraží'): {'Zdice, škola': '2b'},
            ('rakovnicko', '577', 'Rakovník, autobusové stanoviště'): {'Stochov, Slovanka II': '18b'},
            ('rakovnicko', '305', 'Rakovník, autobusové stanoviště'): {'Stochov, Slovanka II': '18b'}}
    for o in OBW:
        lp = os.path.join(H, 'oblasti', o, 'lines.json'); d = json.load(open(lp, encoding='utf-8')); n = 0
        for (o2, card, stop), m in BAYS.items():
            if o2 != o or card not in d['lines']: continue
            x = d['lines'][card]; cur = x.setdefault('stands', {}).setdefault(stop, {})
            for to, b in m.items():
                if cur.get(to) != b: cur[to] = b; n += 1
                nw = x.get('stands_new', {}).get(stop, [])
                if to in nw: nw.remove(to)
            if 'stands_new' in x:
                x['stands_new'] = {k: v for k, v in x['stands_new'].items() if v}
                if not x['stands_new']: x.pop('stands_new')
        if n: save(lp, d); print(o, 'west bay stands:', n)
    names = set()
    for o in OBW:
        for v in json.load(open(os.path.join(H, 'oblasti', o, 'lines.json'), encoding='utf-8'))['lines'].values():
            for sm in v.get('sim', []):
                if ' + ' in sm['name'] or sm['name'].startswith('640 Beroun'): names.add(sm['name'])
    def hmc(m): m = int(m) % 1440; return '%d:%02d' % (m // 60, m % 60)
    def label(x):
        for sep in (' → ', ' ends here', ' in from '):
            if sep in x: return x.split(sep)[0]
        return x
    rows = {}
    BAYNOTE = {'2b': 'a bay of its own beside 2 (not a PID stand)', '18b': 'a bay of its own beside 18 (not a PID stand)'}
    for o in OBW:
        L_ = json.load(open(os.path.join(H, 'oblasti', o, 'lines.json'), encoding='utf-8'))
        S_ = json.load(open(os.path.join(H, 'oblasti', o, 'data', 'derived', 'schedule.json'), encoding='utf-8'))
        hubs = {st['name'] for st in L_.get('stations', [])}
        for card, v in S_.items():
            if not isinstance(v, dict): continue
            spec = L_['lines'].get(card, {}); stands = spec.get('stands') or {}
            for sm in v.get('sim', []):
                if sm['name'] not in names: continue
                P = sm['every']; legs = sm['legs']; lspec = next((x for x in spec.get('sim', []) if x['name'] == sm['name']), {}).get('legs', [])
                thr = {i for i, x in enumerate(lspec) if x.get('through')}
                def times(real):
                    return ', '.join(hmc(t) for t in sorted({t for t in range(720, 1200) if t % P in real})) or ', '.join(hmc(r) for r in sorted(real))
                for i, g in enumerate(legs):
                    if g.get('untimed'): continue
                    dest = g['to'].split(', ')[0]
                    if g['fr'] in hubs and (i == 0 or i - 1 not in thr):
                        hub = g['fr']; town = hub.split(', ')[0]; dd = g['to'] if dest == town else dest
                        st = (stands.get(hub) or {}).get(g['to']) or (stands.get(hub) or {}).get('*')
                        if st: rows.setdefault(o, {}).setdefault(hub, {}).setdefault(st, []).append(f"{sm['name']} → {dd} {times(g['real'])}")
                    for k in g.get('knots', []):
                        hub = k['stop']
                        if hub in hubs and hub in (spec.get('timed_stops') or []) and hub not in (g['fr'], g['to']):
                            town = hub.split(', ')[0]; dd = g['to'] if dest == town else dest
                            st = (stands.get(hub) or {}).get(g['to']) or (stands.get(hub) or {}).get('*')
                            if st: rows.setdefault(o, {}).setdefault(hub, {}).setdefault(st, []).append(f"{sm['name']} → {dd} {times({(r + k['rt']) % P for r in g['real']})}")
                    if g['to'] in hubs and i not in thr:
                        nxt = legs[i + 1] if i + 1 < len(legs) else legs[0]
                        if nxt.get('empty') or nxt.get('untimed') or nxt['fr'] != g['to']:
                            a = ((stands.get(g['to']) or {}).get('arrive') or '')
                            m = _re.search(r'stand (\S+)$', a)
                            if m: rows.setdefault(o, {}).setdefault(g['to'], {}).setdefault(m.group(1), []).append(f"{sm['name']} ends here")
    for p in sorted(os.listdir(os.path.join(H, 'oblasti'))):
        lp = os.path.join(H, 'oblasti', p, 'lines.json')
        if not os.path.exists(lp): continue
        d = json.load(open(lp, encoding='utf-8')); n = 0
        allrows = {}
        for o in OBW:
            for hub, x in rows.get(o, {}).items():
                for stn, lst in x.items(): allrows.setdefault(hub, {}).setdefault(stn, []).extend(lst)
        for st in d.get('stations', []):
            if st.get('hand'): continue
            if st['name'] not in allrows and not any(label(x) in names for r in st['rows'] for s in r['stands'] for x in s['lines']): continue
            want = allrows.get(st['name'], {})
            have = {s['stand'] for r in st['rows'] for s in r['stands']}
            for r in st['rows']:
                for s in r['stands']:
                    new = sorted(set([x for x in s['lines'] if label(x) not in names] + want.get(s['stand'], [])))
                    if new != s['lines']: s['lines'] = new; n += 1
            for stn, lst in want.items():
                if stn in have: continue
                base = _re.match(r'(\w*?)([a-z]?)$', stn).group(1)
                tgt = next((r for r in st['rows'] if any(s['stand'] in (base, base + 'a') for s in r['stands'])), st['rows'][0])
                tgt['stands'].append({'stand': stn, 'note': BAYNOTE.get(stn, ''), 'lines': sorted(set(lst))}); n += 1
        if n: save(lp, d); print(p, 'west hub rows:', n)
    # lines that moved to a bay: their plain rows (written by 08c from the card) follow the bay
    for p in sorted(os.listdir(os.path.join(H, 'oblasti'))):
        lp = os.path.join(H, 'oblasti', p, 'lines.json')
        if not os.path.exists(lp): continue
        d = json.load(open(lp, encoding='utf-8')); n = 0
        for st in d.get('stations', []):
            mv = {'Beroun, autobusové nádraží': ('2', '2b', ('641 →',)), 'Rakovník, autobusové stanoviště': ('18', '18b', ('577 →',))}.get(st['name'])
            if not mv: continue
            src = next((s for r in st['rows'] for s in r['stands'] if s['stand'] == mv[0]), None)
            dst = next((s for r in st['rows'] for s in r['stands'] if s['stand'] == mv[1]), None)
            if src is None: continue
            if dst is None:
                r0 = next(r for r in st['rows'] if src in r['stands']); dst = {'stand': mv[1], 'note': BAYNOTE[mv[1]], 'lines': []}; r0['stands'].append(dst); n += 1
            go = [x for x in src['lines'] if x.startswith(mv[2])]
            if go: src['lines'] = [x for x in src['lines'] if x not in go]; dst['lines'] = sorted(set(dst['lines'] + go)); n += 1
        if n: save(lp, d); print(p, 'west bays:', n)
west_rows()
