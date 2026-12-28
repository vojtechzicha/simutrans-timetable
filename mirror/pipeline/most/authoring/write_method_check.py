"""method-check-2026-12-22.md: the record of the design in set_lines.py. The tables are counted from data/derived, the reasons are written here. Run after scripts/run.py --audits."""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json'); S = lib.load('schedule.json'); hm = lib.hm; LAB = lib.CONFIG['line_labels']
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
M, LI = 'Most, ', 'Litvínov, '
# per public line the piece of road on which its trips are counted (both ways), and the reason for what is typed
CP = {'001': (M + 'Dopravní podnik', LI + 'nádraží'), '002': (M + 'nádraží', M + 'Dopravní podnik'), '003': (M + 'nádraží', LI + 'nádraží'), '004': (M + 'Dopravní podnik', LI + 'nádraží'), 'NAD': (LI + 'nádraží', LI + 'Citadela'),
      '005': (M + 'nádraží', M + '18. základní škola'), '009': (M + 'Dopravní podnik', M + 'Čepirohy, okály'), '010': (M + 'nádraží', 'Obrnice, sídliště'), '012': (M + 'nádraží', LI + 'Záluží, CHEMOPETROL'),
      '016': (M + 'nádraží', M + 'Městský hřbitov'), '017': (M + 'Dopravní podnik', M + 'Zahražany'), '020': (M + 'nádraží', M + 'Gymnázium'), '022': (M + 'nádraží', M + 'Souš, Matylda'), '025': (M + 'Báňská', M + 'Vtelno, Na Gruntě'),
      '030': (M + 'nádraží', M + 'Nemocnice'), '031': (M + 'nádraží', 'Havraň, JOSEPH II'), '013': (LI + 'nádraží', LI + 'Janov, škola'), '014': (LI + 'nádraží', 'Horní Jiřetín, Mostecká'), '015': (LI + 'nádraží', LI + 'Janov, nákupní centrum'),
      '023': (LI + 'nádraží', 'Meziboří, městský úřad'), '027': (LI + 'nádraží', LI + 'Šumná, konečná'), '028': (LI + 'Záluží, CHEMOPETROL', 'Horní Jiřetín, náměstí 1. máje')}
def first(st, a, b):
    """does the run pass a and later b?"""
    return a in st and b in st[st.index(a) + 1:]
def real(L, a, b, lo, hi): return sum(1 for t in T[L] if first(t['S'], a, b) and lo <= t['times'][t['S'].index(a)] < hi)
def typed(L, a, b, lo, hi):
    n = 0
    for y in S[L]['sim']:
        for g in y['legs']:
            if g['untimed'] or not first(g['stops'], a, b): continue
            o = [t['times'][t['S'].index(a, t['S'].index(g['fr']))] - t['times'][t['S'].index(g['fr'])] for l in g['lines'] for t in T[l] if first(t['S'], g['fr'], a)] if a != g['fr'] else [0]
            o = sorted(o)[len(o) // 2] if o else 0; n += sum(1 for m in range(lo, hi) if (m - o) % y['every'] in g['real'])
    return n
WHY = {
 '001': 'The shift tram. Kept as on the tram sheet of September, where the owner chose one coupled pair every hour on the last minutes of the shift: Dopravní podnik :08 (13:08, 14:08, 15:08 are real), Litvínov, nádraží :35, typed :37 so that the pair has 2 minutes to turn. By its own busiest two hours it would be every 15 minutes with 4 pairs: that is the other way under To check.',
 '002': 'Every trip from 4:35 to 18:50 is on the slots. 1 minute at Velebudická as in the timetable; with 2 it would need a fourth tram.',
 '003': 'No trip after 6:58. Kept with its morning minutes, as on the tram sheet (rule for lines without an afternoon). From Litvínov +2 minutes: 3 trams instead of 4.',
 '004': 'All trips on the slots. From Litvínov, nádraží +2 minutes, because the cut line would come and leave in the same minute: 4 trams instead of 5.',
 'NAD': 'The bus of the tram trips, nádraží – Citadela. Two lines, one for tram 4 (every 15) and one for tram 1 (every 60), each 2 minutes after its tram; on the way back on the trams\' minutes. The bus sheet of September had one line for tram 4 only, from the Chempark. Really 9 trips each way belong to tram 1; 8 are typed.',
 '005': 'Exact. Two ends, two lines, each every 30. Left off: 13:42 from 18. základní škola, the evening, the end Vtelno, Na Gruntě (19:22, 20:11, back 20:00; 25 serves it).',
 '009': 'Nine irregular rounds. Every 45 is the plainest interval that gives at least nine and stands on four of the real minutes; every 60 would give eight.',
 '010': 'Own busiest two hours 13:15–15:15: six each way, in four variants. Two lines, as the save has two for the two roads: by České Zlatníky every 60, by Rudolice, náměstí every 30, together three an hour (:11, :26, :41 from Most, on the minute of 12 of the 16 real ones). 24 typed each way for 16 real ones. One bus more than with both every 60, which gave four for six. Left off: the piece Velebudice, škola – nádraží of the school trip 13:30.',
 '012': 'Works line. Own busiest two hours 13:55–15:55: four from the Chempark, 25 to 30 minutes apart. Every 30 on the real 14:51, 15:21 and 15:51, 3 buses as really. All by Obránců míru and DUK, the road of the real 6:00 (40 minutes out and 39 back, the straight one 28): towards Most DUK has no other bus in the afternoon (565 stops there only towards Radonice). Left off: Dopravní podnik – nádraží (four trips one way, road of 17 and 30), the five trips that end or start in Komořany.',
 '016': 'Exact until 16:31. Two rounds, one bus each.', '017': 'Exact. Left off: the school trip 13:40 from Československé armády.', '020': 'Exact from 13:45 to 17:45. Left off: 13:35 from Československé armády (school), the evening ends.', '022': 'Exact from 13:00 to 18:00.',
 '025': 'Exact.', '030': 'Exact. Two departures in 15 minutes (7 and 8 apart), 7 buses with 2 or 3 minutes at nádraží.',
 '031': 'Regional method: four trips each way, every 120 with one bus. The four real roads (straight, by Saběnice, by ALTAMEX, by DOMES) are one here: out by ALTAMEX and Saběnice (36 minutes instead of 28), back by DOMES and ALTAMEX (34 instead of 28), so every stop with an afternoon bus keeps it in that direction. No real trip has all of them; the running times are the straight ones plus the real detours.',
 '013': 'Every 15 on the trunk, really and here. Three lines by the end beyond Loučná: Osek :13 and :43 (own busiest two hours 13:13–14:43: every 30), Lom, Československé armády :28 (exact all day), Loučná :58. The bus of the last one comes to Janov at :28 and leaves at :58, and really goes to Křížatky in between; here every hour. Osek, Kolonie leaves 1 minute early, so there is 1 minute at Janov, otočka.',
 '014': 'Exact from 13:01 to 17:01. The bus of :01 comes back by Černice, the bus of :31 goes there by Černice: two lines, one bus each. As one line of four rows it would need three.',
 '015': 'Exact while it runs (13:35–16:05).', '023': 'Exact, 25 minutes round, 5 minutes at nádraží. Version of 4 January – 26 September 2027.', '027': 'Four trips each way, two of them an hour apart. Every 60 on :52 and :02, the one bus has the time.',
 '028': 'Three trips with one bus, exact, every 480: shift trips. Four rows, the last one the empty way back.'}
rows = []; tot = collections.Counter()
for L in CP:
    a, b = CP[L]
    for y in S[L]['sim']:
        gs = [g for g in y['legs'] if not g['untimed']]; tot['lines'] += 1; tot['rows'] += len(gs); tot['values'] += sum(len(g['set']) for g in gs); tot['veh'] += y['need']; tot['480'] += y['every'] == 480; tot['tram'] += y['need'] * (lib.CONFIG['modes'][L] == 'tram')
        for i, g in enumerate(gs):
            P = y['every']; m = ' '.join(':%02d' % q for q in sorted({q % 60 for r in g['real'] for q in range(r, r + 60, P)})) if 60 % P == 0 else ' '.join(hm(q) for q in range(720, 1200) if q % P in g['real'])
            rows.append(f"| {y['name'] if not i else ''} | {P if not i else ''} | {g['fr'].removeprefix(M)} → {g['to'].removeprefix(M)} | {m} | {', '.join(map(str, sorted(g['set'])))} | {g['rt']} | {y['need'] if not i else ''} |")
o = ['# Method check, Most · Litvínov (city page), 28 Dec 2026', '',
 'The record of the design in `authoring/set_lines.py`. Timetable: CIS JŘ exports of 22 Dec 2026, one version per licence (13 Dec 2026 – 11 Dec 2027), only 576023 from the bus export of 25 Dec 2026 (6585.zip, 4 Jan – 26 Sep 2027); trips of Tue 12 Jan 2027; every trip runs Monday to Friday. 29 licences of DPmML, 1,298 trips, all in `scope.json`, none missing and none gone.',
 'City rules (`kb/rules/city-fleet-sheets.md`): each line at its own busiest two hours of 13:00–18:00; 9 and 31 over 12:00–20:00 by the regional method; every terminus a loop (typed = real − 61, mod the interval).', '',
 '## Totals', '', f"{tot['lines']} Simutrans lines on {len(CP)} cards, {tot['rows']} timed rows, {tot['values']} typed values, {tot['veh']} vehicles ({tot['tram']} trams and {tot['veh'] - tot['tram']} buses), {tot['480']} line every 480.", '',
 '## What the export does not know', '',
 '- **Trams end at Litvínov, nádraží** until summer 2027. `scripts/02_timetable.py` cuts every trip of 1, 3, 4 and 40 there and keeps the rest of 1, 3 and 4 as the line NAD (172 trips), at the trams\' minutes. The stop 9. května becomes náměstí Míru: the operator\'s notice of 1 March 2026 puts the replacement stop there (`most-litvinov-bus/data/raw/operator/2026-09-29/zvd2026001.html`, stop "obchodní dům").',
 '', '**Bus 23** to Litvínov, nádraží is in the export of 25 December: by 9. května, 4 minutes from nádraží to poliklinika and 3 back, one road for the whole validity. The minutes at poliklinika are the same as before 4 January (:04 :19 :34 :49).', '',
 '## Every row', '', '| Simutrans line | Every | Entry → end | Real minutes of the slots | Typed (Offset, Also at) | Minutes | Vehicles |', '|---|---|---|---|---|---|---|'] + rows + ['',
 '## Every public line', '', 'Trips counted on the piece of road named, there / back; a round passes it once.', '', '| Line | Road | 12:00–20:00 real | typed | Busiest two hours | real | typed | What was decided |', '|---|---|---|---|---|---|---|---|']
for L, (a, b) in CP.items():
    w = lib.tmin(S[L]['sim'][0]['legs'][0].get('win', [None])[0] or S[L]['sim'][0]['window'][0]); w = max(range(780, 961, 5), key=lambda q: (sum(q <= t['dep'] < q + 120 for t in T[L]), -abs(q - 900))) if L != '003' else 300
    f = lambda fn, lo, hi: f'{fn(L, a, b, lo, hi)} / {fn(L, b, a, lo, hi)}'
    o.append(f"| {LAB[L]} | {a.removeprefix(M)} – {b.removeprefix(M)} | {f(real, 720, 1200)} | {f(typed, 720, 1200)} | {hm(w)}–{hm(w + 120)} | {f(real, w, w + 120)} | {f(typed, w, w + 120)} | {WHY[L]} |")
o += ['', '## Left out', ''] + [f'- **{LAB[k]}**: {v}' for k, v in lib.CONFIG['unmodelled'].items()] + ['', '## Stops of 13:00–19:00 on no line', ''] + [f'- **{k}**: {v}' for k, v in lib.CONFIG['coverage_exceptions'].items()]
o += ['', '## Run-ons', '', 'None typed. The export has no `Navaznosti.txt` and no "pokračuje na lince" for DPmML, and the live map showed no vehicle. `through-links.tsv` lists the two pairs that fit by the minutes alone (1 → 4 at Dopravní podnik, 1 → 2 at Velebudická) and why they stay apart.',
 '', '## Stop names', '', 'Names of the save of 22 Dec 2026 where the stop is on the owner\'s map (97 stops), the timetable\'s names in full for the others. Four tram stops have a newer name in the timetable; they are matched by their place in the line, not by a source: Zahradní = Severografia, Železničářů = sídliště ČD, Záluží, doprava = Důl Julius IV, '
 'Záluží, čerpací stanice = zdravotní středisko. Záluží, Chempark = CHEMOPETROL is certain (the operator\'s notice uses the old name).', '',
 'The regional pages write some of these stops as the timetable does: Čepirohy, ZK and Hrabák (save: Most, Čepihory, …), Velebudice, rozcestí 0.5 (save: Most, Velebudice, …), Komořany … (save: Most, Komořany …), Litvínov, Záluží, Chempark (save: CHEMOPETROL), Most, 14. ZŠ (save: 14. základní škola), Třebušice, MUS-DTS Vrbenský (save: Most, Třebušice, …).']
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n'); print(dict(tot))
