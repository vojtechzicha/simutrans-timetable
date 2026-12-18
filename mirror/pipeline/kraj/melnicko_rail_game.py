"""The sections a per-kraj page of the PID okresy (Mělnicko, Mladoboleslavsko, Nymbursko) adds of its own, 17 Dec 2026:
    python3 kraj/melnicko_rail_game.py melnicko|mladoboleslavsko|nymbursko   -> data/<id>_sections.json (read by kraj/<id>_spec.py)
- "In the game: new train cards": each new train card (data/<id>_rail.json, local-rail/jr27_<id>.py) against the save of 2 Dec 2026
  (local-rail build_trains.save_check, the same check as the three JR2027 sheets): the lines the owner built by hand and no sheet had a card for.
- "Trains: to check" and "Trains not modelled" (the part's own list); "plan" (where each line and train of the plan is) stays in the JSON for the report, not on the page.
The texts that are choices or facts per sheet are in PER below."""
import html, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PIPE, 'local-rail')); os.environ.setdefault('RAIL_YEAR', '2027')
import build_trains as bt  # noqa: E402  (read only: the save export and its check)
E = lambda s: html.escape(str(s), quote=False)
U = lambda items: '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

PER = {
    'melnicko': dict(
        save={'s3': [68]},
        checks=[
            '<b>S3 at Praha hl. n.:</b> the train stands 23 min there (the real turn), as in your save (every 60, Praha :44).',
            '<b>S3 at Malý Újezd towards Praha hl. n.:</b> your Os070/1 stops there, and the page keeps it (nothing to type). The card types Mělník :11, as the trains in odd hours, which pass Malý Újezd; the :10 in even hours (12:10, 14:10, 16:10, 18:10, 20:10) stop there. The stop costs about 1 min, which the 6 min wait at Neratovice takes up. The other way: remove Malý Újezd towards Praha hl. n.; your Os072/1 (S32 / U32) still stops there every 2 h.',
            '<b>Vehicles of S3</b> are the ones in your save (ČD 847, two units); the 2027 train compositions were not read.',
        ],
        sub='S5 + S45, S40 and S40 Louny (from Kralupy nad Vltavou) are on <a href="/sheet/kladensko" target="_top">Kladensko</a>, S23 (Neratovice – Čelákovice) on Praha-východ, S32 (Lysá nad Labem – Mělník – Ústí) on Litoměřicko, R43 (Praha – Všetaty – Mladá Boleslav) on <a href="/sheet/mladoboleslavsko" target="_top">Mladoboleslavsko</a>.',
        lead={'s3': 'R43 (Mladoboleslavsko) runs on the same track Praha hl. n. – Všetaty every 2 h.'},
        plan=[
            ('343 Kralupy – Praha – Lvov – Ivano-Frankivsk (coach, 000343)', 'designed here: coach card 343 (Kralupy nad Vltavou – Praha, ÚAN Florenc – Brno, ÚAN Zvonařka, every 480, 2 coaches; no coach recorded).'),
            ('856 Kralupy nad Vltavou – Velvary (220856, 221856)', 'on Kladensko, card 856 (PID Kladensko).'),
            ('470 Mělník – Chlumín – Kralupy nad Vltavou (250470)', 'left out, on this page under Not modelled: a sparse line whose afternoon stops are all on 369, 372, 473, 476 and the Kralupy lines.'),
            ('467 Mladá Boleslav – Mělník – Roudnice nad Labem (261467, 260467)', 'on Mladoboleslavsko, card 467 (the plan has it here; the PID sheet and the page index put it on Mladoboleslavsko).'),
            ('Train 1003 S3 Praha – Mělník', 'designed here: S3 (the save\'s Os070/1).'),
            ('Train 1004 S4, 1043 S43, 1044 S44, Kralupy – Neratovice without number', 'Trains PID cards S4, S4 Ústí, S4 Ústí 2nd unit, S43, S44 on this page.'),
            ('Train Horní Beřkovice – Vraňany (U22)', 'Trains PID card Os Vraňany – Straškov on this page (the plan puts the other U22 trains, key 4022, on Litoměřicko: one card, one page).'),
        ]),
    'mladoboleslavsko': dict(
        save={'s35': [1739], 'r43': [1815]},
        checks=[
            '<b>S30 Všetaty – Mladá Boleslav (your Os070/2, 1 train, every 120):</b> S30 has no regular afternoon pattern (towards Mladá Boleslav: Všetaty 12:43, 14:24, 16:16; towards Všetaty: Mladá Boleslav hl. n. 12:36, 13:33, 14:39, 18:37, three of them trains through from Mladějov v Čechách and Sobotka on the 064 track, Os 8521, 8523, 8537, which the 064 card does not model), so there is no card. Your Os070/2 is the only line in the game that stops at Krnsko towards Všetaty: R43 stops there only towards Mladá Boleslav (16:21, 18:21), and the real trains that stop there towards Všetaty (12:40, and the 064 trains 13:38, 14:43, 18:41) have no card. Keep Os070/2 as it is (the page does), or delete it and Krnsko has no train towards Všetaty.',
            '<b>R43 back from Mladá Boleslav město:</b> only the 16:02 is a real train; 14:02 and 18:02 have none. The other way: every 4 h (Praha 14:21, 18:21, back 16:02), 1 unit instead of 2, every slot a real train, but only every 4 h out of Praha.',
            '<b>S35 at Bakov:</b> the real trains cross at Bakov nad Jizerou (the train to Mladá Boleslav in :52, out :58); your Os070/4 times that train at Bakov nad Jizerou město (offset 58). If your passing track is at Bakov nad Jizerou, move the timetable there (the change list); if it is at Bakov nad Jizerou město, keep your entry there and skip that change.',
            '<b>S35 at Mladá Boleslav-Debř towards Turnov:</b> the card keeps your stop and leaves Mladá Boleslav hl. n. at L:44, as the 13:44 (Os 9572; 5 of the 10 workday trains towards Turnov stop at Debř, among them 11:44 and 13:44). The 15:48 and 17:47 do not stop there and leave 4 and 3 min later. The other way: remove Debř towards Turnov and type offset 48 at Mladá Boleslav hl. n. (as the 15:48), and Debř has no train towards Turnov (Os070/4 is the only line there). Keeping Debř and offset 48 instead makes the train reach Bakov nad Jizerou about 3 min after its :57, and the train from Turnov waiting there to cross leaves late too.',
            '<b>Vehicles of S35</b> are the ones in your save (ČD 814 + 914, two sets); R43 has none in the save. The 2027 train compositions were not read.',
        ],
        sub='S3 (Praha – Neratovice – Všetaty – Mělník) is on <a href="/sheet/melnicko" target="_top">Mělnicko</a>; 062 and 064N run on to Nymburk (Nymbursko). The Mladá Boleslav town buses have their own page.',
        lead={'r43': 'S3 (Mělnicko) runs on the same track Praha hl. n. – Všetaty every hour.'},
        plan=[
            ('727 Mnichovo Hradiště – Dolní Krupá – Rokytá (260727)', 'left out, on this page under Not modelled: one afternoon trip and no stop of its own.'),
            ('769 Mladá Boleslav – Doubravička – Chotětov (260769)', 'on card 699: its afternoon trips are how the 699 buses come back (one Simutrans line).'),
            ('Train 1031 (062), 1036 (064)', 'Trains PID cards 062, 064, 064N on this page.'),
            ('Train 1035 S35 Mladá Boleslav – Turnov', 'designed here: S35 (the save\'s Os070/4).'),
            ('Train 1143 R43 Praha – Mladá Boleslav', 'designed here: R43 (the save\'s Sp070/1).'),
            ('Train 1030 S30 Všetaty – Mladá Boleslav', 'not modelled: no regular train in 2027 (To check: your Os070/2).'),
            ('Town lines of Mladá Boleslav (2651xx)', 'on the Mladá Boleslav page, not here.'),
        ]),
    'nymbursko': dict(
        save={'s12': [437], 's21': [1822, 2085]},
        sub='S2 Kolín is on Kolínsko and S9 Milovice (Lysá nad Labem – Milovice) on Benešovsko; 062 and 064N (Nymburk – Mladá Boleslav) on <a href="/sheet/mladoboleslavsko" target="_top">Mladoboleslavsko</a>, S32 (Lysá nad Labem – Ústí) on Litoměřicko.',
        lead={},
        checks=[
            '<b>Vehicles of S12 and S21</b> are the ones in your save (ČD 814 + 914 Regionova); the 2027 train compositions were not read.',
            '<b>S21 as your two lines:</b> keep Os061/1 and Os061/2 as two lines (4 units; only the Staré Místo u Jičína stop to add on Os061/1), and each unit stands 80 min at Nymburk hl. n. between its trains. The card is one line with 3 units, as the real units run.',
        ],
        plan=[
            ('Train 1002 S2', 'Trains PID card S2 Nymburk on this page (S2 Kolín on Kolínsko).'),
            ('Train 1012 S12 Nymburk – Poříčany', 'designed here: S12 (the save\'s Os060).'),
            ('Train 1021 S21 Nymburk – Jičín / Rožďalovice', 'designed here: S21, one circuit line (the save\'s Os061/1 and Os061/2 merged).'),
            ('Train Lysá nad Labem – Milovice (one train without number)', 'Lysá nad Labem – Milovice is S9 Milovice (Trains PID, on Benešovsko); the single train is on its Not modelled list.'),
        ]),
}

# change-list items the save check cannot write: (card, list of items) -> list of items
def _s35(items):
    out = [i for i in items if not i.startswith('Bakov nad Jizerou (towards Mladá Boleslav') and not i.startswith('Bakov nad Jizerou město: remove')]
    out.append('Bakov nad Jizerou město (towards Mladá Boleslav hl. n.): remove the timetable (every 120, offset 58) and set it at Bakov nad Jizerou (towards Mladá Boleslav hl. n.): every 120, offset 58, where the real trains cross; skip this if your passing track is at Bakov nad Jizerou město (Trains: to check)')
    return out


def _s21(items):
    # save_check compares stop sets, not directions: Os061/1 lacks Staré Místo on its way back (entries 15 - 28), Os 15616 (S:40) stops there
    return ['Staré Místo u Jičína (Os061/1, towards Nymburk hl. n.): add the stop between Jičín and Nemyčeves (the Jičín S:40 trains stop there on request, 14:44 and 16:44)',
            'Merge your two lines into one: copy all 29 stops of Os061/2 (Nymburk hl. n. at S:04 to Jičín, then Jičín at L:40 back to Veleliby) to the end of Os061/1, after its last stop (Veleliby), with their timetables as they are (offsets 64, 89, 108, 40, 66, 85); Nymburk hl. n. and Jičín stay Terminal. Then delete Os061/2 and move one of its two units to Os061/1 (3 units); the other is spare']\
        + [i for i in items if not i.startswith('vehicles in the save')]


def _r43(items):
    return [('Krnsko (towards Mladá Boleslav město): add the stop between Chotětov and Mladá Boleslav hl. n. (the 16:21 and 18:21 stop there on request)'
             if i == 'stops on the card that the save line lacks: Krnsko' else i) for i in items]


FIX = {'s35': _s35, 's21': _s21, 'r43': _r43}


def main(sid):
    part = json.load(open(os.path.join(HERE, 'data', f'{sid}_rail.json'), encoding='utf-8'))
    P = PER[sid]
    cards = bt.cards(part['areas_html'])
    game = []; lead = {}
    for cid, ids in P['save'].items():
        names, items, notes = bt.save_check(cards[cid], ids, None)
        if cid in FIX: items = FIX[cid](items)
        lead[cid] = (f'<b>In your save</b> as {E(names)}: '
                     + (f'{len(items)} change{"s" if len(items) > 1 else ""} to type, listed under <a href="#rail-game">In the game: train lines you built</a>.' if items else 'nothing to type.')
                     + ((' ' + P['lead'][cid]) if cid in P.get('lead', {}) else ''))
        txt = (f'<a href="#t-{cid}"><b>{E(cards[cid]["name"])}</b></a> (in the save as {E(names)}):'
               + ('<ul>' + ''.join(f'<li>{E(i)}</li>' for i in items) + '</ul>' if items else ' nothing to type.')
               + (f' <small>({E("; ".join(notes))})</small>' if notes else ''))
        game.append(txt)
    top = [dict(id='rail-game', nav='Trains you built by hand', place='top',
                html='<h2 id="rail-game">In the game: train lines you built that now have a card</h2>'
                     '<p class="sub">Compared with the save of 2 Dec 2026, stop by stop. The cards have the full values.</p>' + U(game)),
           dict(id='rail-checks', nav='Trains: to check', place='top', html='<h2 id="rail-checks">Trains: to check</h2>' + U(P['checks']))]
    bottom = [dict(id='rail-notmodelled', nav='Trains not modelled', html='<h2 id="rail-notmodelled">Trains not modelled (new cards)</h2>'
                   + '<ul class="sub" style="padding-left:20px">' + part['not_modelled_html'] + '</ul>'),
              ]
    out = dict(top=top, bottom=bottom, lead=lead, rail_sub=P.get('sub', ''), plan=P['plan'])   # plan: for the coordinator's report, not on the page
    json.dump(out, open(os.path.join(HERE, 'data', f'{sid}_sections.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for g in game: print(' ', g[:400])

if __name__ == '__main__':
    for s in sys.argv[1:]: main(s)
