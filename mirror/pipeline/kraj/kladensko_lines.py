"""data/kladensko_extra.json for kladensko_spec.py: the page's own sections (17 Dec 2026).
- lines_html: every line and train the plan gives the page (cr-plan structure.json) and where it is: a card here, a Simutrans line on another
  card here, or left out with the reason. A line counts as on a card only by the card's own name (badge), never by a mention in text.
- partners_html: buses that run on as another line, at the termini of the page's lines and across to the neighbouring sheets (block run-ons 18 Dec 2026).
- town_sub, town_ops_html: the Kladno town buses (pipeline/kladensko): how many buses each Simutrans line needs, and the operator.
Run: python3 kraj/kladensko_lines.py (before kladensko_spec.py)."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path.insert(0, HERE)
import build as b
E = lambda s: html.escape(str(s), quote=False)
SID = 'kladensko'
ST = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets'][SID]
K = json.load(open(os.path.join(b.REPO, 'data', 'kraje.json'), encoding='utf-8'))
ME = next(s for k in K['kraje'] for s in k['sheets'] if s['id'] == SID)
S = json.load(open(os.path.join(PIPE, SID, 'data', 'derived', 'schedule.json'), encoding='utf-8')); S.pop('_coverage')
CF = json.load(open(os.path.join(PIPE, SID, 'config.json'), encoding='utf-8'))
card_lab = {b.src(s).lines[c]['label'] for s, c in ME['cards'] if s.startswith('pid-')}
town = {L[-3:] for L, x in S.items() if x['sim']}
ON_OTHER = {'589': '389 (Simutrans line 389 Hořešovice: the buses run on at Hořešovice, 8 of 9 a day)'}
LEFT = {k[-3:]: v for k, v in CF['unmodelled'].items()}
here, other, left = [], [], []
for l in ST['lines']:
    n = l['no']
    if n in card_lab: here.append(n)
    elif n in town: here.append(f'MHD Kladno {n}')
    elif l['lic'] == ['000183']: here.append('coach 183')
    elif n in ON_OTHER: other.append(f'<b>{n}</b> ({"+".join(l["lic"])}): on the card of {ON_OTHER[n]}.')
    elif n in LEFT: left.append(f'<b>MHD Kladno {n}</b> ({l["lic"][0]}): {E(LEFT[n])}')
    else: raise SystemExit(f'line {n} {l["lic"]} is nowhere')
for k in ('607', '611'): left.append(f'<b>MHD Kladno {k}</b> (225{k}): {E(LEFT[k])} Not in the plan.')
extra_cards = sorted(card_lab - {l['no'] for l in ST['lines']}, key=lambda x: (int(re.sub(r'\D', '', x) or 0), x))
TR = {'1005': 'S5 + S45', '1045': 'S45 Kladno-Ostrovec (and the S45 part of S5 + S45)', '1145': 'R45', '1040': 'S40', '4040': 'S40 Louny',
      '1144': None}
KRALUPY = ('Praha – Kralupy nad Vltavou 2492 (Praha hl. n. 6:50 → Kralupy 7:28), 2493 (Kralupy 8:05 → Praha-Holešovice) and 2496 (Praha-Bubny 17:29 → Kralupy 17:52): '
           'single trains one way, run Monday to Friday; not modelled')
tr_li = []
for t in ST['trains']:
    if TR.get(t['key']): tr_li.append(f'{E(t["key"])} ({t["n"]} trains a workday): card {E(TR[t["key"]])}')
    else: tr_li.append(f'{E(t["key"])} ({t["n"]} trains): no card. Slaný – Praha-Vršovice 2495 (Slaný 6:26) and back 2494 (Praha-Vršovice 15:40), via Praha-Holešovice: '
                       'listed as not modelled with S40 (Trains: PID calls them Sp 1494 / 1495). ' + KRALUPY + ' (listed under Trains not modelled here; no other sheet names them).')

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
lines_html = ('<h2 id="lines">Every line of the okres</h2><ul class="sub" style="padding-left:20px">'
              f'<li><b>Cards on this page:</b> {", ".join(here)}.</li>' + extra_li()
              + ''.join(f'<li>{x}</li>' for x in other) + ''.join(f'<li>{x}</li>' for x in left)
              + '<li><b>Trains:</b><ul>' + ''.join(f'<li>{x}</li>' for x in tr_li) + '</ul></li></ul>')

partners = [
 '<b>389 ⇄ 589</b> at Hořešovice: one Simutrans line, 389 Hořešovice (card 389).',
 '<b>586 → 590 → 591 → 590 → 586</b> at Nové Strašecí, Palackého and Vraný: 586 in 15:03, 16:07, 18:03 (and 14:07 from Drnek, a 587 bus going on), out as 590 at :09; at Vraný the 590 in at :28 '
 '(14:28, 16:28) runs 591 to Klobuky and back as 590 at :01 (13:01, 15:01, 17:01); 590 in at Nové Strašecí 14:23, 16:23, out as 586 at :54. '
 'Two Simutrans lines on card 590, every 120 each: 590 Klobuky and 590 (the cards 586 and 591 point there).',
 '<b>324 → 627</b> at Smečno: Zličín 12:05, 13:35, 17:05, 18:05 end at Smečno (13:09, 14:42, 18:12, 19:12) and go on at once as 627 to Slaný: one Simutrans line, '
 '324 + 627 (card 324; 324 itself is typed as 324 and 324 :05 around it, 10 buses in all, 7 as one row: To check). Everyone gets off at Slaný and the game bus '
 'runs back to Zličín empty: the real buses go back to Smečno as 627 and on as 300, or wait at Slaný. Slaný, Rabasova 12:40, 14:10 and 15:40 → Zličín are off the pattern.',
 '<b>One Simutrans line per block run-on</b> (PID\'s vehicle blocks of Tue 15 Dec 2026, the second line leaving 12:00 – 20:00), every 480 on the real minutes, '
 'everyone off at the end and an empty run back where the real bus goes on as another line\'s slot: 300 + 627 (Smečno 14:03 > 14:05), 300 + 324 (Smečno 15:03 > 15:04), '
 '324 + 300 (Smečno 14:16 > 14:17, 15:16 > 15:17), 300 + 616 (Kladno, gymnasium 15:22 > 15:24) and 300 + 322 (Hřebeč 18:55 > 18:56) on card 300, which types 300 to '
 'Smečno on its other real minutes; X624 + 324 + 627 (Dřetovice 14:40 back, Kladno, gymnasium 15:11 > 15:12, Smečno 15:30 > 15:31; card X624); 626 + 597 '
 '(Velvary, náměstí 15:24 > 15:25, 15:41 > 15:42; card 626); 626 + 623 (Kladno, autobusové nádraží 14:47 > 14:50; card 623); 594 + 595 (Šlapanice 15:51 > 15:51; '
 'card 594); 417 + 628 (Mšec 13:28 > 13:29; on the Berounsko · Rakovnicko page, card 417). The 587 bus from Slaný 13:15 goes on at Drnek 13:51 > 13:52 as 586 and '
 'as 590: line 590\'s Slaný 13:24 slot on card 590 stands for it.',
 '<b>602 → 601 → 602</b> at Kladno, náměstí Svobody: one bus an hour runs from Ronovka as 602, on to OAZA and back as 601, and on as 602 to Ronovka '
 '(13:04 > 13:05, 13:45 > 13:48; 14:04 > 14:05, 14:45 > 14:46; 15:04 > 15:05, 15:51 > 15:52; also 6:04, 7:04 and 8:04): one Simutrans line, 602 + 601 (card MHD Kladno 602).',
 '<b>857 (Mělnicko) → 856</b> at Kralupy nad Vltavou, železniční stanice 13:54 > 13:55 (the 13:42 from Minice, on to Nelahozeves, Lešany; PID\'s vehicle block): one Simutrans line, 857 + 856 (card 856). Named only (live map of 15 Dec, not in the blocks): 857 → 856 at Synthos 18:10 > 18:11 and 856 → 857 there 18:40 > 18:41.',
 '<b>620 ⇄ 857 (Mělnicko)</b> at Kralupy nad Vltavou: 620 buses from Kladno ran three 857 trips in their wait there on 15 Dec (in 13:29, out 13:43 to Debrno, back 14:25, bus 1394; in 15:29, out 15:43 to Minice, back 16:25; in 19:29, out 19:30, back 20:25, both bus 7332). Not in PID\'s vehicle blocks: named only.',
 '<b>Once a day</b> (named only): MHD Kladno 612 → 601 at náměstí Svobody 15:43 > 15:44; 614 → 612 at náměstí Svobody 17:59 > 18:00 (the 17:43 from Dříň, '
 'the only 614 trip that ends there, and 612 out to Belgická; linked in the timetable, no live data for the town lines); 601 → 604 in the morning, 4:30 > 4:34; '
 '409 → 622 at Velké Přílepy 19:18 > 19:20 '
 '(after 19:00).',
 '<b>Twice in the afternoon</b> (named only, the live map only): 627 → 300 at Smečno 12:55 > 12:57, 19:05 > 19:07. On the live map of Tue 15 Dec 2026, once each: 593 → 595 at Velvary, '
 'železniční stanice 13:45 > 13:50; 389 → 580, 586 → 588 and 587 → 389 at Slaný, autobusové nádraží.',
 '<b>399 ⇄ X399</b> at Praha, Nádraží Veleslavín (live map of Tue 15 Dec 2026): 399 from Sítná 14:55 and 16:55 goes on as X399 at 15:35 and 17:35 (15:25 > 15:35, '
 '17:25 > 17:35) to Kladno, autobusové nádraží, and X399 from Kladno 14:30 and 16:30 comes back as 399 at 15:50 and 17:50 (15:12 > 15:50, 17:12 > 17:50). Everyone gets off, and as one line they would need 8 buses, apart 7: '
 '399 and X399 are each one line, every 30 (cards 399 and X399), and these changes are named only. Also named: 399 → X399 18:25 > 19:05; X399 → 399 18:42 > 19:50; '
 'X399 → 330 17:42 > 17:55; 399 → 330 11:52 > 12:15, 17:55 > 18:40, 18:55 > 19:20; 330 → 399 18:13 > 18:20, 18:43 > 18:55.',
 '<b>The same bus after a stand, no repeating minute</b> (named only): 586 → 587 at Slaný, autobusové nádraží (12:36 > 13:00, 14:31 > 14:50, 15:31 > 15:50); '
 '600 → 618 and 618 → 625 at Kladno, autobusové nádraží (15:01 > 15:20, 16:01 > 16:20; 15:13 > 15:15, 16:13 > 16:15); 628 → 619 at Řevničov; 365 → 618 at Stochov; '
 '593 → 594 at Slaný, autobusové nádraží (13:36 > 14:11, 15:36 > 16:11, 17:36 > 18:25); 596 → 593 at Velvary, železniční stanice (16:15 > 16:55, 18:40 > 18:55); '
 '389 → 388 at Praha, Nádraží Veleslavín (11:47 > 12:40, 13:47 > 14:30).',
 '<b>A constant wait, but a connection, not the same bus</b> (on the live map of Tue 15 Dec 2026 no bus made these changes in the afternoon; the timetable data '
 'does not link these trips):<ul>'
 '<li><b>630 → 618</b> at Kladno, autobusové nádraží (both ARRIVA CITY): 618 leaves 2 minutes after each 630 from Beroun, 8 times (13:18 > 13:20 … 18:48 > 18:50); '
 '617 (0 min) and 650 (1 min) come in for the same 618 departures.</li>'
 '<li><b>389 ⇄ 580</b> at Slaný, autobusové nádraží (both ČSAD Slaný): 389 in 15:12, 16:12, 18:12, 580 out 6 minutes later; 580 in 14:43, 15:43, 16:43, 389 out 7 minutes later.</li>'
 '<li><b>588 → 580</b> at Slaný, autobusové nádraží (both ČSAD Slaný): 13:15 > 13:18, 14:15 > 14:18, 16:15 > 16:18, 17:15 > 17:18; a 588 bus goes on as 580 only in the '
 'morning and at midday (580 out of Slaný 5:08, 8:18, 12:18).</li>'
 '<li><b>593 → 595</b> at Velvary, železniční stanice (both AKV bus): 15:45 > 15:50, 17:45 > 17:50.</li>'
 '<li><b>617 → 620</b> at Kladno and <b>646 (Mělnicko) → 620</b> at Kralupy nad Vltavou, železniční stanice (620 leaves 6 minutes after each 646 from Mělník, '
 '6 times, 13:19 > 13:25 … 18:19 > 18:25; other operators).</li></ul>',
 '<b>Not the same bus:</b> Lounsko · Chomutovsko\'s 562708 and Karlovarsko\'s local lines (420401 – 420414) have timed connections to 589 at Panenský Týnec and to 305 at Bochov; '
 'other operators.']
partners_html = '<h2 id="partners">Buses that run on as another line</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in partners) + '</ul>'

rows = ''.join(f'<tr><td>{E(y["name"])}</td><td class="n">{y["every"]}</td><td class="n">{y["need"]}</td></tr>' for L, x in S.items() for y in x['sim'])
tot = sum(y['need'] for x in S.values() for y in x['sim'])
town_ops_html = (f'<h2 id="depots-town">Kladno town buses: operator</h2><p class="sub">ARRIVA CITY a.s., Kladno: {tot} buses for the town lines, still to be picked '
                 '(no record of the town buses yet). Each Simutrans line and its need:</p><div class="types"><table class="tlist"><thead><tr><th>Simutrans line</th>'
                 f'<th class="n">Every</th><th class="n">Buses</th></tr></thead><tbody>{rows}</tbody></table></div>')
town_sub = ('The Kladno town lines (MHD Kladno, ARRIVA CITY a.s.) are not part of PID: timetables of Tuesday 15 Dec 2026, on the diversion versions in force '
            'then (Sítenský most). Their buses are still to be picked; each card gives how many each Simutrans line needs.')
rail_nm = ['<li><b>Praha – Kralupy nad Vltavou (line 1144 in the timetable data):</b> ' + KRALUPY.split(': ')[0].replace('Praha – Kralupy nad Vltavou ', '') + ': single trains one way, Monday to Friday.</li>']
print('plan conflicts (for the coordinator):', PLAN_CONFLICTS)
json.dump(dict(lines_html=lines_html, partners_html=partners_html, town_ops_html=town_ops_html, town_sub=town_sub, rail_not_modelled=rail_nm),
          open(os.path.join(HERE, 'data', SID + '_extra.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('here', len(here), 'other', len(other), 'left', len(left), 'extra cards', len(extra_cards), 'trains', len(tr_li), 'town buses', tot)
