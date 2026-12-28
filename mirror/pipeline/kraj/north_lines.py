"""data/<id>_lines.json for melnicko_spec.py, mladoboleslavsko_spec.py and nymbursko_spec.py: the pages' own sections (18 Dec 2026),
in the form the other regional pages use (Kladensko, Benešovsko):
- lines_html "Every line of the okres": the cards on the page, the lines typed on another card, the plan's lines whose cards are on other pages,
  the lines left out, and the trains that run through the okres with their cards elsewhere. A line counts as on a card only by the card's own name.
- partners_html "Buses that run on as another line": the through and switching buses of the page's lines on Tue 15 Dec 2026 (PID timetable
  block_id and the PID live poll of that day), which are one Simutrans line and which are named only.
Run: python3 kraj/north_lines.py melnicko mladoboleslavsko nymbursko (before the <id>_spec.py scripts)."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path.insert(0, HERE)
import build as b
E = lambda s: html.escape(str(s), quote=False)
LI = lambda items: '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
A = lambda slug, name: f'<a href="/sheet/{slug}" target="_top">{E(name)}</a>'
K = json.load(open(os.path.join(b.REPO, 'data', 'kraje.json'), encoding='utf-8'))
OKR = {'melnicko': '25', 'mladoboleslavsko': '26', 'nymbursko': '27'}

def num_key(x): return (int(re.sub(r'\D', '', x) or 0), x)

def also_here(sid, me):
    """the cards the PID sheet puts here by its own rule that the plan's line list does not have, grouped by that rule"""
    ST = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets'][sid]
    plan = {l['no'] for l in ST['lines']}
    lic = {}
    for s, c in me['cards']:
        if not s.startswith('pid-'): continue
        lab = b.src(s).lines[c]['label']
        m = re.search(r'licence ([\d, ]+)', b.text_of(b.src(s).article(c)))
        lic[lab] = [x.strip() for x in m.group(1).strip(' ,').split(',')] if m else []
    extra = sorted((n for n in lic if n not in plan), key=num_key)
    pra = [n for n in extra if lic[n] and all(x[:2] == '10' for x in lic[n])]
    own = [n for n in extra if n not in pra and lic[n] and all(x[:2] == OKR[sid] for x in lic[n])]
    oth = [n for n in extra if n not in pra and n not in own]
    parts = []
    if pra: parts.append(f'{", ".join(pra)}: Prague lines, by their outer end')
    if oth: parts.append(f'{", ".join(oth)}: lines of other kraje or okresy, by where their stops in Středočeský kraj lie')
    if own: parts.append(f'{", ".join(own)}: by their licence')
    return '<b>Also here, as on the PID sheets:</b> ' + '; '.join(parts) + '.' if parts else ''

PER = {
 'melnicko': dict(
  carried=['<b>480</b> (250480): on card 747, Simutrans line 747 (the 480 buses go on at Všetaty as 747 to Mělník, and the 747 buses come back to Kostelec).',
           '<b>692</b> (250692, 251692): card 692; its Kokořín – Šemanovice shuttle 16:00 and the 16:15 back are on card 694, Simutrans line 694.',
           '<b>693</b> (250693): its afternoon trips run on the buses of 695, 696 and 697: on card 696, Simutrans line 693 + 695 + 696, and on card 697, '
           'Simutrans lines 697 + 693 and 697 + 693 Libovice.'],
  other=['<b>On the ' + A('kladensko', 'Kladensko') + ' page:</b> 856 Kralupy nad Vltavou – Velvary (220856, 221856), card 856.',
         '<b>On the ' + A('mladoboleslavsko', 'Mladoboleslavsko') + ' page:</b> 467 Mladá Boleslav – Mělník – Roudnice nad Labem (260467, 261467), card 467 '
         '(the PID sheets put it there by its licence).'],
  left=['<b>470</b> Mělník – Chlumín – Kralupy nad Vltavou (250470): a sparse line whose afternoon stops are all on modelled lines (Not modelled).'],
  trains=['<b>Cards here:</b> S3, S4, S4 Ústí, S4 Ústí 2nd unit, S43, S44 and Os Vraňany – Straškov (U22).',
          '<b>Elsewhere:</b> S5 + S45, S40 and S40 Louny on ' + A('kladensko', 'Kladensko') + '; R43 on ' + A('mladoboleslavsko', 'Mladoboleslavsko')
          + '; S23 on Praha-východ; S32 on ' + A('litomericko', 'Litoměřicko') + '. Long-distance: R21 Praha – Neratovice – Mladá Boleslav – Tanvald on ' + A('jablonecko', 'Jablonecko') + ' '
          'and R23 Kolín – Nymburk – Všetaty – Mělník – Ústí nad Labem (card R23 on ' + A('litomericko', 'Litoměřicko') + ').'],
  partners=[
   '<b>480 → 747</b> at Všetaty, železniční stanice: every 480 bus from Kostelec nad Labem in the afternoon goes on to Mělník as 747 (14:59 → 15:15, 15:59 → 16:15, '
   '16:59 → 17:15, 18:14 → 18:15), and the 747 buses that reach Všetaty at :53 run on empty to Kostelec for the next :45: one Simutrans line, 747 (card 747).',
   '<b>466 → 464</b> at Spomyšl: the 466 trips from Kralupy that end there at odd hours go on as 464 to Mělník (14:44 → 14:45, 16:44 → 16:45): on the way back of '
   'the Simutrans line 466 (card 466).',
   '<b>464 → 466</b> at Spomyšl 16:43 → 16:48 (from Horní Beřkovice, on to Mělník): one Simutrans line, 464 + 466 (card 466). <b>464 → 466 → 646</b>: the 464 '
   'from Mělník 13:35 (Spomyšl 14:07) goes on as 466 14:13 to Nová Ves, u dálnice and as 646 14:32 to Kralupy: Simutrans line 466 + 646 (card 646), from '
   'Spomyšl, because the 13:35 is a slot of 464.',
   '<b>691 ⇄ 692</b> at Mělník, Pšovka and Liběchov: the buses take turns on the two lines all day (691 from Vidim in at Pšovka 14:20, 16:10, out as 692 at '
   '14:24, 16:24; 692 from Kokořín in at Liběchov 15:52, out as 691 at once; 691 → 692 at Liběchov 12:05 and 18:05). The 15:52 is typed that way: Simutrans line 692 runs on as 691 to Mělník (card 692). '
   'At Pšovka everyone gets off, and one line would need 2 buses, as many as apart: 691 is its own line (card 691).',
   '<b>694 ⇄ 692</b> at Kokořín: one bus runs 694 and the 692 Šemanovice shuttles in turn (692 in 14:30, out as 694 14:43; 694 in 15:58, out as 692 16:00): '
   'one Simutrans line, 694, with the 16:00 shuttle (card 694; apart the shuttle would need a bus of its own).',
   '<b>349 ⇄ 369</b> at Praha, Ládví, Mělník, Podolí and Mělník, Mlazice: 369\'s afternoon stream (Ládví :45, Podolí :12) runs on 349 buses, which change line '
   'at both ends (349 → 369 at Ládví 15:25 → 15:45 and at Mlazice 15:37 → 16:08; 369 → 349 at Ládví 15:04 → 15:40 and at Podolí 16:34 → 16:44; all six '
   'stream trips on 349 buses). Everyone gets off where the number changes, and with the :55 and :45 trips run on to Mlazice they need 11 buses '
   'joined or apart (8 + 3): 349 runs apart as two lines, 349 and 349 Mlazice (card 349), and the stream is 369 :45 (card 369); the changes are named.',
   '<b>480 → 482</b> (Praha-východ) at Kostelec nad Labem, náměstí: the Neratovice round (13:10, back 13:46) goes on at once as 482 14:10 to Brandýs nad Labem, '
   'nádraží: one Simutrans line, 480 + 482 (card 480).',
   '<b>At Mšeno</b> the buses of 693, 695, 696, 697, 668 and 690 run on from line to line: one Simutrans line per bus, every 480: 693 + 695 + 696 (Okna round, '
   'Kokořín loop, 696 round to Mělník; card 696), 697 + 693 (Dubá round, then the Katusice trip; card 697), 697 + 693 Libovice (the second Dubá round, then the '
   'Libovice round; card 697) and 668 + 690 (the Řepín school shuttle, then the Kadlín round 14:29; card 668).',
   '<b>857 → 856</b> (' + A('kladensko', 'Kladensko') + ') at Kralupy nad Vltavou, železniční stanice 13:54 → 13:55 (the 13:42 from Minice, on to '
   'Nelahozeves, Lešany): one Simutrans line, 857 + 856 (card 856 on the Kladensko page). Named only (seen on 15 Dec, not in PID\'s vehicle blocks): 857 → 856 '
   'at Synthos 18:10 → 18:11 (to Zeměchy) and 856 → 857 there 18:40 → 18:41 (to Zákolany).',
   '<b>620</b> (' + A('kladensko', 'Kladensko') + ') <b>⇄ 857</b> at Kralupy nad Vltavou: two 620 buses from Kladno ran three rounds of 857 in their wait '
   'there: in as 620 at železniční stanice 13:29, out as 857 from obchodní centrum 13:43 to Dolany nad Vltavou, Debrno, back as 620 at 14:25 (1394); in '
   '15:29, out 15:43 to Minice, back 16:25; in 19:29, out 19:30 from železniční stanice to obchodní centrum, back 20:25 (both 7332). Not in PID\'s vehicle '
   'blocks: named only.',
   '<b>Named only</b> (not at a repeating minute, or a layover of 14–46 min at a bus station): 464 → 475 at Mělník (13:36 → 13:50, 15:21 → 15:50, 18:16 → 18:55); '
   '646 → 466 at Kralupy 14:49 → 15:25; 747 → 476 at Mělník 17:01 → 17:15; 663 → 470 at Kralupy 15:04 → 15:25, 15:40 → 15:55; 473 → 663 at Kralupy 13:50 → 14:36 and 15:42 → 16:26 (layovers of 44–46 min); '
   'none of these is in PID\'s vehicle blocks.'],
 ),
 'mladoboleslavsko': dict(
  carried=['<b>769</b> (260769): on card 699, Simutrans line 699 (its afternoon trips are how the 699 buses come back from Chotětov).',
           '<b>Two 412 short trips</b>, Mladá Boleslav 14:30 → Praha and Praha 15:45 → Mladá Boleslav: on card 737, Simutrans line 737 + 412 (a 737 bus runs them '
           'between its trips). 412 itself is on card 412.',
           '<b>One 315 short trip</b>, Mladá Boleslav 13:35 → Mnichovo Hradiště: on card 738, Simutrans line 315 + 738 (its bus goes on as 738 to Dolní '
           'Bukovina). 315 itself is on card 315, unchanged.'],
  other=['<b>The Mladá Boleslav town lines</b> (2651xx): on the ' + A('mlada-boleslav', 'Mladá Boleslav') + ' page.'],
  left=['<b>727</b> Mnichovo Hradiště – Dolní Krupá – Rokytá (260727): one afternoon trip and no stop of its own (Not modelled).'],
  trains=['<b>Cards here:</b> 062, 064, 064N, S35 and R43. S30 Všetaty – Mladá Boleslav has no card (no regular train in 2027; Trains: to check).',
          '<b>Elsewhere:</b> S3 on ' + A('melnicko', 'Mělnicko') + '. Long-distance and through trains: R21 Praha – Mladá Boleslav – Turnov – '
          'Tanvald on ' + A('jablonecko', 'Jablonecko') + '; R22 Kolín – Nymburk – Mladá Boleslav – Česká Lípa – Rumburk and L4, the trains Mladá Boleslav '
          'město – Česká Lípa – Rumburk, on ' + A('ceskolipsko', 'Českolipsko') + '.'],
  partners=[
   '<b>717 ⇄ 733</b> at Turnov, Na Lukách: each 717 bus from Mnichovo Hradiště runs 733\'s Vlastibořice round and goes back as 717 (13:27 → 13:35, 14:31 → 14:37; '
   '15:27 → 15:35, 16:31 → 16:32): one Simutrans line, 717 (card 717), every 480 on these two rounds (733 runs to Vlastibořice only at 13:35 and 15:35); '
   'the other 717 trips (Turnov 12:32, Mnichovo Hradiště 16:50) are line 717 16:50 on the same card, so 717 runs every 2 hours; '
   '733 keeps its own line Mnichovo Hradiště – Turnov.',
   '<b>737 ⇄ 412</b> at Mladá Boleslav, autobusové stanoviště: one bus comes in from Bělá at 14:25, runs 412 14:30 to Praha and back 15:45 → 16:27, and goes on as 737 '
   '16:30 to Bělá and back at 17:25: from Mladá Boleslav 14:30 one Simutrans line, 737 + 412 (card 737). The 14:45 from Praha also goes on as 737 at 15:30 (named).',
   '<b>734 → 733</b> at Sezemice (13:07 → 13:08, 15:32 → 15:36, 18:07 → 18:08): one Simutrans line, 734 (card 734); the 12:45 bus also goes on at Mnichovo '
   'Hradiště, náměstí as 345 (13:42 → 13:43) to Mladá Boleslav and back: Simutrans line 734 + 733 + 345 (card 734).',
   '<b>699 → 769</b> at Chotětov (13:07 → 13:10, 15:07 → 15:10): one Simutrans line, 699 (card 699).',
   '<b>One Simutrans line each</b>, every 480, as PID\'s vehicle blocks of 15 Dec have them: 315 → 738 at Mnichovo Hradiště, dopravní terminál 14:05 '
   '(315 + 738, card 738); 733 → 345 at Mnichovo Hradiště, náměstí 13:52 → 13:53 (733 + 345, card 733); 712 → 732 at Březovice 13:14 → 13:15 '
   '(712 + 732, card 712); 731 → 712 there 18:27 → 18:39 (731 + 712, card 731; at Mladá Boleslav the bus goes on as 731 19:45 to Bezdědice, named: that round is on line 731); 732 ⇄ 737 at Čistá, hřiště 12:53 → 12:57 and 14:43 → 14:44 (732 + 737, card 732); '
   '726 ⇄ 766 at Březno 12:42 → 12:43 and 13:01 → 13:02 (726 + 766, card 726); 714 → 736 at Kněžmost 14:58 → 15:00 (714 Sobotka + 736, card 714); 736 → 714 '
   'there 14:03 → 14:05 (736 + 714) and 14:30 → 14:40 (736 + 714 Dolní Bousov), both card 736; 739 → 714 there 13:17 → 13:35 (739 + 714) and 739 → 736 '
   '18:17 → 18:35 (739 + 736), both card 739; 735 → 585 (' + A('nymbursko', 'Nymbursko') + ') at Kopidlno 12:50 → 13:02 (735 + 585, card 735).',
   '<b>In PID\'s blocks but named only:</b> 718 → 715 at Mnichovo Hradiště, náměstí 12:50 → 12:53 (the 718 trip is a slot of the hourly 718); 345 → 630 at '
   'Liberec 19:25 → 19:30 (630 Liberec – Frýdlant is named on ' + A('liberecko-frydlantsko', 'Liberecko · Frýdlantsko') + ').',
   '<b>Named only</b> (not in PID\'s vehicle blocks): 736 → 714 at Dobšín 16:49 → 17:10 (bus 1814; both slots of their lines); 731 → 712 at Mladá Boleslav '
   '14:15 → 14:35 and 18:15 → 18:35 (two buses, 20 min each); 412 ⇄ 713 at Mladá Boleslav, one round of one bus (412 from Praha in 14:12, out as 713 14:25 to '
   'Sobotka, back 15:48, out as 412 16:30 to Praha); 345 → 315 at Mladá Boleslav 13:27 → 13:35 and 14:12 → 14:35; the other changes in the Mladá Boleslav and '
   'Bělá pool of 712, 731, 732, 737, 763, 775, 713, 724, 725, 726 and 728 (waits of 4–45 min, each once or at different minutes); 721 ⇄ 722, 715 → 727 → 716, '
   '716 → 717 / 733, 717 → 738 and 427 → 718 at Mnichovo Hradiště, once each; 723 → 735 at Kopidlno 15:40 → 16:10.'],
 ),
 'nymbursko': dict(
  carried=['<b>538</b> (270538): on card 599, Simutrans line 599 (from 17:49 the 599 bus runs 538).',
           '<b>675\'s Cerhenice trips</b> (Kolín :03 at even hours; 675 is on ' + A('kolinsko', 'Kolínsko') + '): run by the 679 buses from Poděbrady; their own line on card 675, 675 Cerhenice.'],
  other=[],
  left=[],
  trains=['<b>Cards here:</b> S2 Nymburk, S12 and S21.',
          '<b>Elsewhere:</b> S2 Kolín on ' + A('kolinsko', 'Kolínsko') + '; S9 Milovice on ' + A('benesovsko', 'Benešovsko') + '; 062 and 064N on '
          + A('mladoboleslavsko', 'Mladoboleslavsko') + '; S32 on ' + A('litomericko', 'Litoměřicko') + '. Long-distance and through trains: R23 Kolín – Nymburk – Mělník – Ústí nad Labem '
          '(card R23 on ' + A('litomericko', 'Litoměřicko') + '); R10 Praha – Hradec Králové – Trutnov (cards R10 Trutnov, R10 Hradec and R10 Hradec coaches) '
          'on ' + A('trutnovsko', 'Trutnovsko') + '; V41 Kolín – Chlumec nad Cidlinou – Trutnov (card V41 (040)) on ' + A('hradecko-jicinsko', 'Hradecko · Jičínsko') + '; '
          'R22 Kolín – Nymburk – Mladá Boleslav – Česká Lípa on ' + A('ceskolipsko', 'Českolipsko') + '.'],
  partners=[
   '<b>443 → 493</b> at Nymburk, hl.nádraží: 443 buses in at :55 go on as 493 to Poděbrady (14:55 → 15:04, 16:55 → 17:04, 17:55 → 18:04: 3 of the 7 afternoon 493 '
   'rounds; 13:04 and 14:04 were a bus on 493 alone, 16:04 a bus off 436, 19:04 the 18:04 bus again); both lines are hourly. '
   'Everyone gets off at Nymburk, and one line would need 4 buses, as many as apart (3 + 1): 443 and 493 are each their own line, hourly (cards 443 and 493); the changes are named.',
   '<b>599 → 538</b> at Městec Králové, náměstí: from 17:39 the 599 bus goes on as 538 to Křinec (17:39 → 17:49, 19:39 → 19:49): one Simutrans line, 599 (card 599).',
   '<b>679 → 675</b> (' + A('kolinsko', 'Kolínsko') + ') at Kolín, nádraží: every 679 bus from Poděbrady goes on as 675 to Cerhenice (13:58 → 14:03, 16:03, 17:58 → 18:03; Kolín is timed at :03) '
   'and gets back to Kolín empty. Everyone gets off at Kolín, and one line would need 2 buses, as many as apart: 679 runs alone (card 679) and the Cerhenice trips are line 675 Cerhenice (card 675); the changes are named. '
   'Back the other way only at 17:59 → 18:00 and 18:59 → 19:00 (named).',
   '<b>354</b> (Praha-východ) <b>⇄ 398</b> at Praha, Černý Most: 354 → 398 13:41 → 14:15, 15:11 → 15:45; 398 → 354 17:41 → 18:15 (layovers of 34 min).',
   '<b>463 → 541</b> at Městec Králové, náměstí 16:04 → 16:15: the 463 bus from Mladá Boleslav runs the 541 town loop and goes back as 463 17:16: one Simutrans '
   'line, 463 + 541 (card 463).',
   '<b>497 → 897</b> at Kostomlaty nad Labem, železniční stanice: 12:46 → 12:49 (from Milovice; the bus then runs 897 all afternoon and goes home as 430 17:20 to '
   'Milovice): Simutrans line 497 + 897 (card 897); 15:38 → 15:49 (the Kamenné Zboží bus from Nymburk): Simutrans line 497 Kamenné Zboží + 897 (card 497).',
   '<b>735</b> (' + A('mladoboleslavsko', 'Mladoboleslavsko') + ') <b>→ 585</b> at Kopidlno 12:50 → 13:02: Simutrans line 735 + 585 (card 735 on the '
   'Mladoboleslavsko page).',
   '<b>In PID\'s blocks but named only</b> (slots of hourly lines on both sides): 430 ⇄ 436 at Lipník, 430 → 436 18:12 → 18:22 and 436 → 430 18:54 → 19:06; '
   '433 → 434 at Nymburk 14:19 → 14:23 (how bus 8570 starts its 434 afternoon).',
   '<b>Named only</b> (not in PID\'s vehicle blocks): 833 → 433 at Nymburk 12:52 → 13:04 and 15:19 → 15:34; 493 → 434 at Nymburk 14:55 → 15:23 and '
   '15:55 → 16:23; 436 → 497 at Nymburk 12:47 → 13:42 and 15:28 → 16:00 (layovers); 430 → 436 at Lipník 14:01 → 14:22; '
   '539 ⇄ 543 at Poděbrady; the other Nymburk changes of 433, 434, 436, 497, 673, 674 and 676, once each.'],
 ),
}

def main(sid):
    me = next(s for k in K['kraje'] for s in k['sheets'] if s['id'] == sid)
    labs = sorted((b.src(s).lines[c]['label'] for s, c in me['cards'] if s.startswith('pid-')), key=num_key)
    P = PER[sid]
    items = [f'<b>Cards on this page:</b> {", ".join(labs)}.']
    ah = also_here(sid, me)
    if ah: items.append(ah)
    items += P['carried'] + P['other'] + P['left'] + ['<b>Trains:</b><ul>' + ''.join(f'<li>{x}</li>' for x in P['trains']) + '</ul>']
    lines_html = '<h2 id="lines">Every line of the okres</h2>' + LI(items)
    partners_html = ('<h2 id="partners">Buses that run on as another line</h2><p class="sub">The same bus runs both lines, as seen on Tuesday 15 Dec 2026 '
                     '(PID timetable and live map; the live map has gaps 11:30–12:11, 16:34–17:22 and 19:37–19:52).</p>' + LI(P['partners']))
    json.dump(dict(lines_html=lines_html, partners_html=partners_html), open(os.path.join(HERE, 'data', f'{sid}_lines.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print(sid, 'cards', len(labs), '|', ah[:200])

if __name__ == '__main__':
    for s in sys.argv[1:]: main(s)
