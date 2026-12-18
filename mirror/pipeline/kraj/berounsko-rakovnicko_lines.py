"""data/berounsko-rakovnicko_extra.json for berounsko-rakovnicko_spec.py: the page's own sections (17 Dec 2026; run-ons 18 Dec 2026).
- lines_html: every line and train the plan gives the page (cr-plan structure.json) and where it is. Only a card's own name counts.
- partners_html: buses that run on as another line (PID GTFS block_id pairs of the 3 Dec export, transfer_plan_2026-12-03/through_pairs.json).
- checks_html: the train choice found while moving the cards (S76 Liteňka).
Run: python3 kraj/berounsko-rakovnicko_lines.py (before berounsko-rakovnicko_spec.py)."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path.insert(0, HERE)
import build as b
SID = 'berounsko-rakovnicko'
ST = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets'][SID]
K = json.load(open(os.path.join(b.REPO, 'data', 'kraje.json'), encoding='utf-8'))
ME = next(s for k in K['kraje'] for s in k['sheets'] if s['id'] == SID)
card_lab = {b.src(s).lines[c]['label'] for s, c in ME['cards'] if s.startswith('pid-')}
ON_OTHER = {'649': '631 (Simutrans line 631 u lípy: the 631 bus runs every afternoon round to Žloukovice as 649)'}
LEFT = {'570': 'Rakovník – Čistá – Kralovice, at no repeating minute (Rakovník 14:15 → Kralovice, Čistá 18:27 → Rakovník and the 12:40 from Kralovice); its '
               'Kralovice 15:10 → Čistá goes on as 573 and is the first leg of 570 + 573 on card 573. Every stop it serves 13:00 – 19:00 is on 404, 562 Lubná, '
               '581 Senomaty or 711 (Rakovník, Prokopova and železniční zastávka západ: 711 only).'}
here, other, left = [], [], []
for l in ST['lines']:
    n = l['no']
    if n in card_lab: here.append(n)
    elif n in ON_OTHER: other.append(f'<b>{n}</b> ({"+".join(l["lic"])}): on the card of {ON_OTHER[n]}.')
    elif n in LEFT: left.append(f'<b>{n}</b> ({l["lic"][0]}): {LEFT[n]}')
    else: raise SystemExit(f'line {n} {l["lic"]} is nowhere')
extra_cards = sorted(card_lab - {l['no'] for l in ST['lines']}, key=lambda x: (int(re.sub(r'\D', '', x) or 0), x))
TR = {'1007': 'S7 and S7 Řevnice', '1075': 'S75', '1050': 'S50', '1057': 'S57', '1006': 'S6', '24': 'R24', '1076': 'S76 Liteňka'}
tr_li = []
for t in ST['trains']:
    if t['key'] in TR: tr_li.append(f'{html.escape(t["key"])} ({t["n"]} trains a workday): card {TR[t["key"]]}')
    else: tr_li.append(f'{html.escape(t["key"])} ({t["n"]} trains): the Liteň – Zadní Třebaň trains of S76 with no number in the timetable data; '
                       'listed with the S76 short trips (Trains not modelled, To check).')
tr_li.append('S70 and Os Hořovice – Rokycany: cards here.')

PLAN_ALL = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']
SHEET_NAME = {k['id']: k.get('name', k['id']) for kk in K['kraje'] for k in kk['sheets']}
def extra_li():
    """the cards the PID sheets put here that the plan's line list does not, with the reason their own cards give (PID oblast rule: licence prefix;
    Prague lines by their outer end; other kraje's lines by where their Středočeský stops lie). Where the plan's line list gives one to another sheet,
    that is a plan question for the coordinator (PLAN_CONFLICTS, printed), not page text."""
    lic = {b.src(s).lines[c]['label']: [x.strip() for x in re.search(r'licence ([\d, ]+)', b.text_of(b.src(s).article(c))).group(1).strip(' ,').split(',')] for s, c in ME['cards'] if s.startswith('pid-')}
    where = {k: sid for sid, v in PLAN_ALL.items() for l in v.get('lines', []) for k in l['lic']}
    OKR = {'kladensko': '22', 'berounsko-rakovnicko': ('21', '31')}[SID]
    pra = [n for n in extra_cards if all(x[:2] in ('10',) for x in lic[n])]
    own = [n for n in extra_cards if n not in pra and all(x[:2] in OKR for x in lic[n])]
    oth = [n for n in extra_cards if n not in pra and n not in own]
    for n in extra_cards:
        sh = sorted({where[x] for x in lic[n] if x in where} - {SID})
        if sh: PLAN_CONFLICTS.append((n, lic[n], sh))
    out = '<li><b>Also here, as on the PID sheets:</b> '
    parts = []
    if pra: parts.append(f'{", ".join(pra)}: Prague lines, by their outer end')
    if oth: parts.append(f'{", ".join(oth)}: lines of other kraje, by where their stops in Středočeský kraj lie')
    if own: parts.append(f'{", ".join(own)}: by their licence')
    return out + '; '.join(parts) + '.</li>'
PLAN_CONFLICTS = []
lines_html = ('<h2 id="lines">Every line of the two okresy</h2><ul class="sub" style="padding-left:20px">'
              f'<li><b>Cards on this page:</b> {", ".join(here)}.</li>' + extra_li()
              + ''.join(f'<li>{x}</li>' for x in other) + ''.join(f'<li>{x}</li>' for x in left)
              + '<li><b>Trains:</b><ul>' + ''.join(f'<li>{x}</li>' for x in tr_li) + '</ul></li></ul>')
partners = [
 '<b>631 ⇄ 649</b> at Nižbor, u lípy: one Simutrans line, 631 u lípy (card 631).',
 '<b>581 → 561</b> at Senomaty: 12:03 > 12:04 at Senomaty, Hostokryje and 17:32 > 17:33 are one Simutrans line, 581 Senomaty (card 581), every 480; '
 '15:10 > 15:13 (the 14:07 from Pecínov, on through Rakovník) is on 581 Nové Strašecí. Named only: 561 → 581 13:17 > 13:18.',
 '<b>641 → 640</b> at Zdice, škola: Beroun 14:07, 16:07, 18:07 end at Zdice, škola (:28) and go on as 640 (14:43, 16:28, 18:28) to Jince or Hostomice; '
 'their buses come from Hořovice as 641 (12:50, 14:20, 16:20). One Simutrans line per bus, every 480 on the real minutes (card 640): 640 Beroun + 526 (back from Jince '
 '15:31 to Zdice and on as 526 round Knížkovice, 16:12 > 16:15), 640 Beroun (back from Jince 17:31) and 640 Beroun Hostomice (18:28 to Hostomice); each ends with an '
 'empty run to Hořovice. 641 itself every 120 at odd hours.',
 '<b>304, 305 and 404 at Praha, Zličín</b> (PID\'s vehicle blocks; live map of Tue 15 Dec 2026): each bus that changes line there is one Simutrans line, every 480 on '
 'the real minutes: 304 + 404 (Rakovník 11:00 and 14:10, Kukulova 12:45 and 15:45 → Zličín, out as 404 13:10 and 16:10) and 304 + 404 Kralovice (Rakovník 16:00, '
 'Kukulova 17:18 → Zličín 17:34 > 17:40 to Kralovice, back 19:40) on card 304; 404 + 304 (Rakovník 11:30 as 404, Zličín 12:13 > 12:17 on as 304, back from Kukulova '
 '12:55) on card 304; 304 + 305 (Kukulova 11:40 → Zličín 11:56 > 12:05 out to Karlovy Vary, back 14:30), 304 + 305 Rakovník (Rakovník 12:10 by Vypich, '
 'Kukulova 13:40 → Zličín 13:56 > 14:05, back 17:30, then empty to Rakovník) and '
 '576 + 575 + 577 + 304 + 305 (Rakovník 13:30 → Slabce 13:53 > 13:53 → Rakovník, 577 14:45 → Stochov 15:17 > 15:18 on as 304, 15:45 > 16:05 out, back 19:30, '
 'then empty to Rakovník; apart these pieces would need 3 buses, as one line 2) on card 305. 304 is typed on its other real minutes (304 and 304 B, every 480), '
 '305 on Zličín 13:05, 15:05, 18:05 and Karlovy Vary 15:30, 16:30, 18:30, 404 on its Kralovice trips. Where everyone gets off and one line would save no bus, '
 'the change is named: 14:44 > 15:05 (the 304 from Rakovník 13:50 on as 305); 19:49 > 20:00, 20:47 > 21:40, 21:47 > 22:40 (305 buses home as 404). '
 'Named only also: 11:13 > 13:05 and 17:13 > 18:05 (404 buses from Kralovice on as 305); 12:49 > 14:40, 14:49 > 16:40, 16:49 > 17:10, '
 '18:49 > 19:10 (305 buses home as 404); 16:13 > 16:30 (404 on as 304); 20:30 > 20:45 (the 304 from Rakovník 19:35 on as 305).',
 '<b>One Simutrans line per block run-on</b> (PID\'s vehicle blocks of Tue 15 Dec 2026, the second line leaving 12:00 – 20:00), every 480 on the real minutes, '
 'everyone off at the end and an empty run back where the real bus goes on as another line\'s slot: 560 + 304 (Hořovičky 18:00, Rakovník 18:26 > 18:35; card 304), '
 '304 + 577 (Zličín 16:30, Stochov, Slovanka II 16:55 > 16:56; card 577), 561 + 560 (Šamotka 14:10, Kolešovice 15:26 > 15:30; card 561), 562 + 561 (Lubná, závod '
 '12:22, Rakovník, střelnice 13:00 > 13:00, back 13:48; card 562), 570 + 573 (Kralovice 15:10, Čistá 15:27 > 15:30; card 573), 576 + 574 (Rakovník 16:30, Skryje '
 '17:18 > 17:20; card 576), 417 + 628 (Zličín 12:20, Mšec 13:28 > 13:29; card 417); 633 + 637 (Liteň 14:44 > 14:57; card 633), 638 + 637 (Roztoky, Placanda '
 '12:16 > 12:20, 17:36 > 17:36; card 637), 639 + 640 (Lochovice 12:11 > 12:11) and 642 + 640 (Lochovice 12:54 > 13:00) on card 640, 634 + 640 + 642 (Hostomice '
 '13:20 > 13:23, Lochovice 13:36 > 13:38) and 634 + 640 (Hostomice 18:00 > 18:10) on card 634, 642 + 639 (Lochovice 18:46 > 18:46; card 639), 643 + 527 '
 '(Cerhovice 13:44 > 13:44; card 527), 394 + 384 (Zdice, náměstí 15:54 > 15:54, 17:59 > 17:59; card 394), 641 + 526 (Zdice, náměstí 12:30 > 12:30, 12:40 > 12:42) and '
 '526 + 641 (14:25 > 14:32) on card 641.',
 '<b>In the blocks, not one line</b>: 384 → 394 at Zdice, náměstí 14:00 > 14:00 (the bus goes on as 394\'s every-30 pattern trips 14:00, 15:00, 16:03; '
 'named on card 394); 548 → 642 at Praskolesy 18:38 > 18:38 (548\'s trip stays on 548 Praskolesy; the bus goes on as 642 + 639); 561 → 562 at Rakovník, '
 'autobusové stanoviště 17:45 > 17:45 (562 into the garage) and 562 → 561 at Rakovník, střelnice 15:15 > 15:16 (the bus out of the garage to 571): depot runs.',
 '<b>Twice in the afternoon</b> (named only, the live map only): 639 → 546 at Hořovice, náměstí B. Němcové 11:54 > 12:09, 13:54 > 14:09; 560 → 304 at Rakovník 14:34 > 15:00.',
 '<b>Once</b> (named only): 404 → 576 at Rakovník 18:25 > 18:30; 304 → 584 at Rakovník 12:11 > 12:15; 304 → 760 at Rakovník 22:10 > 22:35, in the evening; '
 '640 → 641 at Zdice, náměstí 13:57 > 13:57.',
 '<b>The same bus after a stand, no repeating minute</b> (named only): the 526 bus runs the 641 Zdice shorts at other times too (17:31 > 17:52; 14:27 > 14:30, 18:47 > 18:47); '
 '394 → 384 at Zdice, náměstí after 29 min (13:19 > 13:48, 14:19 > 14:48) and 384 → 394 14:34 > 15:03; at Beroun, autobusové nádraží 638 → 631 (13:29 > 14:00, 14:59 > 15:28, 16:11 > 16:28, '
 '18:03 > 18:04), 631 → 638 (13:58 > 13:59, 14:36 > 14:57, 16:31 > 17:01) and 631 → 637 (13:36 > 14:05, 17:25 > 18:00), a pool of the three lines on no '
 'repeating minute; 544 ⇄ 545 at Zaječov and Hořovice.',
 '<b>A constant wait, but a connection, not the same bus</b> (on the live map of Tue 15 Dec 2026 no bus went from one line to the other there in the afternoon; '
 'the timetable data does not link these trips): 546 → 384 at Hořovice, náměstí B. Němcové (5 at 6 min), 394 → 526 at Zdice, náměstí (3 at 6 min), '
 '560 → 575 at Rakovník, autobusová stanice (3 at 6 min), 304 → 576, 581, 584 and 760 at Rakovník, autobusová stanice (4 min; the 304 buses ran 584 or 760 only '
 'hours later). The other way, 584 → 304, the same bus runs on only outside the afternoon: 6:40 > 6:50 and 19:10 > 19:35.',
 '<b>Not the same bus:</b> Karlovarsko\'s local lines (VV autobusy, 420401 – 420414) have timed connections to 305 at Bochov, Vrbice and Verušičky; another operator.']
partners_html = '<h2 id="partners">Buses that run on as another line</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in partners) + '</ul>'
checks_html = ('<h3 class="okres" style="margin:14px 0 4px">Trains</h3><p class="sub"><b>S76 Liteňka:</b> the short trains Zadní Třebaň – Liteň also run in the '
               'afternoon (Zadní Třebaň 15:33, 17:33, Liteň 16:11, 18:11, Monday to Thursday; Zadní Třebaň 19:33 every workday), in the 73-minute turn the S76 units have at Zadní Třebaň; with them, Zadní Třebaň – Liteň '
               'has a train every hour. The card has only the Lochovice trains. The other way: one line Zadní Třebaň – Lochovice – Zadní Třebaň – Liteň – Zadní Třebaň, '
               'every 120 per entry, with the same 2 units (a change to the built S76 on Trains: PID).</p>')
print('plan conflicts (for the coordinator):', PLAN_CONFLICTS)
json.dump(dict(lines_html=lines_html, partners_html=partners_html, checks_html=checks_html),
          open(os.path.join(HERE, 'data', SID + '_extra.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('here', len(here), 'other', len(other), 'left', len(left), 'extra cards', len(extra_cards), 'trains', len(tr_li))
