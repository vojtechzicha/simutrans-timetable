"""Closures of two weeks or more in 2027 on the lines of the train sheets, from Správa železnic's yearly plan (Roční plán výluk 2027; text: registers/_coordinate/2026-12-28/plan_vyluk_2027.txt, every entry read there on 28 Dec 2026).
block(cards) -> a paragraph and a list for a page with these cards ({card id: (name, href)}), outside the cards, so that no built mark changes. Used by build_trains.py and, for the pages in PAGES, by kraj/build.py (the other kraje have their own works lists)."""
import html
E = lambda s: html.escape(str(s), quote=False)
PAGES = {'benesovsko', 'berounsko-rakovnicko', 'kladensko', 'kolinsko', 'kutnohorsko', 'melnicko', 'mladoboleslavsko', 'nymbursko', 'praha-vychod', 'praha-zapad', 'pribramsko'}
# (cards, closed section, dates, entries of the plan)
WORKS = [
    (['s54'], 'Jeneč – Středokluky', '16 February – 1 March', 'V-020167/22'),
    (['s6'], 'Nučice – Loděnice – Vráž u Berouna', '26 March – 14 May', 'V-017078/25'),
    (['s40', 's40l'], 'Olovnice – Zvoleněves – Podlešín', '5 April – 4 May', 'V-006716/26'),
    (['s23'], 'Čelákovice – Brandýs nad Labem – Neratovice', '19 April – 8 May', 'V-006717/26'),
    (['p126'], 'Domoušice – Louny předměstí', '2 – 27 July', 'V-005921/25'),
    (['s5', 'r45', 'r24', 's65', 's54'], 'Praha-Ruzyně – Hostivice – Jeneč – Kladno, with the tracks from Jeneč to Rudná u Prahy and to Středokluky', '3 – 23 July', 'V-013164/22'),
    (['r9', 'r9-hb'], 'Vlkov u Tišnova – Tišnov', '26 July – 15 August', 'V-011758/26, V-011755/26'),
    (['p126'], 'Břvany – Bečov u Mostu', '28 July – 21 August', 'V-014585/24'),
    (['r18l'], 'Újezdec u Luhačovic – Luhačovice', '2 – 16 August', 'V-003030/26'),
    (['r18l'], 'Staré Město u Uherského Hradiště – Uherské Hradiště', '2 – 31 August', 'V-013839/24'),
    (['r26', 's60'], 'Příbram – Březnice', '24 August – 11 December in steps: the whole section until 8 September, Milín – Březnice until 22 October, Příbram – Milín until 11 December', 'V-006792/26, V-006803/26, V-006823/26'),
    (['r26', 'p200'], 'Mirovice – Čimelice', '24 August – 20 November', 'V-006351/26'),
    (['ld-ex1-warszawa', 'ld-ex4-krakow', 'ld-ex4-warszawa'], 'Bohumín – Chałupki', '3 September – 30 October', 'V-009936/26'),
    (['l064', 'l064n'], 'Mladá Boleslav město – Dolní Bousov', '2 – 26 October', 'V-007871/25'),
]


def block(cards):
    li = ''
    for ids, where, when, _ in WORKS:
        on = [cards[i] for i in ids if i in cards]
        if on:
            li += '<li>' + ', '.join(f'<a href="{h}">{E(n)}</a>' for n, h in on) + f': {E(where)}, {E(when)}</li>'
    return ('<p>Sections closed to all trains for two weeks or more, from the yearly plan of Správa železnic. The dates can still move. '
            'The cards have the annual timetable, so there is nothing to type.</p><ul>' + li + '</ul>') if li else ''
