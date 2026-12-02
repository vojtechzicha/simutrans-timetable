"""Does every modelled line run real trains as they really run?  (2 Dec 2026, after the owner's "I WANT REAL TRAINs")

python pipeline/local-rail/jr27_audit.py jr27_s5   (one part per run)

For each line of the part (built as build_trains.py builds it, RAIL_YEAR=2027, with the part's own load()):
- SPLIT  a leg is only part of its real train and the cut is not at a game track end or a foreign end: the real train runs
         on (or comes from further), so the model breaks a through train.
- JOIN   consecutive legs are different real trains: the line assumes a unit runs on from one to the next. Prints the
         turn; the circuit may be right (a real unit working) or invented.
- THIN   fewer than 2 real workday trains each way in 13:00 – 20:00 on the line's legs: the pattern may not be real.
- RUNON  real workday trains of the same line number that use the leg's start and end but run further than the leg
         (13:00 – 20:00), i.e. through running the model leaves out.
Synthetic legs (depot runs, replacement buses, foreign extensions) are listed as such.
"""
import importlib
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# where the owner's game track ends, and the foreign first stations the long-distance lines end at
TRACK_ENDS = {'Rokycany', 'Blatná', 'Čimelice', 'Veselí nad Lužnicí', 'Blatno u Jesenice', 'Most', 'Ústí nad Labem hl. n.',
              'Čadca', 'Chałupki', 'Zebrzydowice', 'Púchov', 'Kúty', 'Hohenau', 'Valšov', 'Nové Heřminovy', 'Chomutov',
              'Jirkov zastávka', 'Bad Schandau', 'Děčín hl. n.'}


def main():
    mod = importlib.import_module(sys.argv[1])
    base = sys.modules['build_012_014_235']
    by_num, wd = base.load()
    for L in mod.LINES:
        try:
            x = base.build_line(L, by_num, wd)
        except Exception as ex:  # noqa: BLE001
            print(f'{L["id"]:10} {L["name"]}: cannot build: {ex!r}')
            continue
        flags = []
        spec = L.get('legs') or [L['rep_out'], L['rep_in']]
        for k, (sp, t) in enumerate(zip(spec, x['legs'])):
            o, d = t['stops'][0]['name'], t['stops'][-1]['name']
            num = str(t['num']).split()[0]
            real = by_num.get(num)
            if t.get('depot') or real is None or not num[:1].isdigit():
                flags.append(f'synthetic leg {t["num"]}')
                continue
            ro, rd = real['stops'][0]['name'], real['stops'][-1]['name']
            if (o, d) != (ro, rd):
                cut = [p for p, q in ((o, ro), (d, rd)) if p != q]
                bad = [p for p in cut if p not in TRACK_ENDS and p not in set(L.get('cut_at', []))]
                if bad or not set(cut) <= TRACK_ENDS:
                    flags.append(f'SPLIT leg {num}: real {ro} – {rd}, leg {o} – {d}' + (f' (cut_at {L.get("cut_at")})' if L.get('cut_at') else ''))
            if k + 1 < len(x['legs']):
                n2 = x['legs'][k + 1]
                if not n2.get('depot') and str(n2['num']).split()[0] != num:
                    arr = t['stops'][-1]['arr'] + x['shifts'][k]
                    dep = n2['stops'][0]['dep'] + x['shifts'][k + 1]
                    flags.append(f'JOIN {num} → {str(n2["num"]).split()[0]} at {d}, turn {int(dep) - int(arr)} min')
        # real trains on the legs in the afternoon, each direction
        for o, de, rs in x['real']:
            n = sum(1 for r in rs if 780 <= (r['stops'][0]['dep'] or 0) % 1440 <= 1200)
            if n < 2:
                flags.append(f'THIN {o} – {de}: {n} real train(s) 13–20 h')
        # real trains of the line's number that pass both leg ends and run further
        svcs = set(L['svc'] if isinstance(L['svc'], list) else [L['svc']])
        for t in x['legs']:
            if t.get('depot'):
                continue
            o, d = t['stops'][0]['name'], t['stops'][-1]['name']
            further = set()
            for r in wd:
                if r['svc'] not in svcs:
                    continue
                nm = [s['name'] for s in r['stops']]
                if o in nm and d in nm and nm.index(o) < nm.index(d) and (nm[0] != o or nm[-1] != d):
                    t0 = r['stops'][nm.index(o)]['dep']
                    if t0 is not None and 780 <= t0 % 1440 <= 1200:
                        beyond = [e for e, p in ((nm[0], o), (nm[-1], d)) if e != p and p not in TRACK_ENDS and p not in set(L.get('cut_at', []))]
                        if beyond:
                            further.add(f'{r["num"]} {nm[0]} – {nm[-1]} ({base.hm(t0)} at {o})')
            if further:
                flags.append(f'RUNON {o} – {d}: ' + '; '.join(sorted(further)[:6]) + (f' (+{len(further) - 6})' if len(further) > 6 else ''))
        head = f'{L["id"]:10} {L["name"][:24]:24} {x["A"]} – {x["B"]}, every {L["every"]}, {x["vehicles"]} veh'
        print(head + ('' if flags else '   ok'))
        for f in dict.fromkeys(flags):
            print('           ' + f)


if __name__ == '__main__':
    main()
