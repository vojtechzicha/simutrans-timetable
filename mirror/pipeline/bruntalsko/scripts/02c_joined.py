"""Trips one bus runs straight on, joined into one trip -> data/derived/joined.json {name: [trip]} (read by 05_schedule as config.cross_trips).
Two kinds, both without a wait of their own on the card:
 through  the timetable says "bez přestupu" at the join (JDF Navaznosti.txt, type M): passengers stay on. Checked against the export here;
 run      the next trip of the same line leaves the stop the trip ends at within 10 min, same bus on 20 Oct 2026 (a trip split at a mid-way stop).
Each part keeps its licence and trip number ("parts") and the stop where the line number changes ("change").
Run with -I (the export is untrusted data):  python3 -I -X utf8 scripts/02c_joined.py"""
import csv, io, json, os, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib
T = lib.load('trips.json'); V = lib.load('versions.json')
NM = lambda s: lib.AL(lib.nm(s)); hm = lib.hm
J = {   # name: (kind, [(line, trip), ...]) in running order
 '833o': ('through', [('833', 13), ('833', 37), ('831', 16)]),      # Krnov 12:35 – Jindřichov – Osoblaha, on as 831 to Bohušov, Dolní Povelice
 '832h': ('through', [('832', 7), ('833', 18), ('833', 11)]),       # Krnov 10:30 – Osoblaha, on as 833 by Hlinka to Slezské Pavlovice (then 831 12:17 to Krnov)
 '832d': ('through', [('832', 11), ('832', 19)]),                   # Krnov 13:35 – Dolní Povelice – Osoblaha
 '833h': ('through', [('833', 36), ('833', 35)]),                   # Osoblaha 18:14 – Hlinka – Slezské Pavlovice
 '833i': ('through', [('833', 18), ('833', 11)]),                   # Osoblaha 11:56 – Hlinka – Slezské Pavlovice
 '902o': ('through', [('902', 18), ('833', 19)]),                   # Jindřichov, škola 15:33, on as 833 to Osoblaha
 '865a': ('run', [('865', 7), ('865', 8), ('866', 13), ('866', 16), ('866', 15)]),   # Andělská Hora 13:10 – Dětřichovice, on as 866 round by Podlesí to Andělská Hora
 '865b': ('through', [('865', 10), ('866', 9), ('866', 14)]),       # Andělská Hora 14:15 – Světlá Hora, on as 866 by Podlesí to Bruntál
 '874b': ('run', [('874', 23), ('874', 24)]),                      # Bruntál 17:13 – Svobodné Heřmanice, back to Horní Benešov
 '814z': ('run', [('814', 15), ('814', 20)]),                       # Krnov 15:00 – Zátor, točna – Zátor, škola
}
z = zipfile.ZipFile(lib.rel(lib.CONFIG['jdf']['zip'])); LINK = {}
for lic in sorted({t['lic'] for _, ps in J.values() for l, n in ps for t in T[l] if t['sp'] == n} | {'852833'}):
    iz = zipfile.ZipFile(io.BytesIO(z.read(V['chosen'][lic]['inner'])))
    for n in iz.namelist():
        if n.lower().startswith('navaz'):
            for r in csv.reader(io.StringIO(iz.read(n).decode('cp1250'))):
                if len(r) > 10 and r[0] == 'M' and 'bez přestupu' in r[10]: LINK[(lic, int(r[2]))] = r[10]
out = {}
for name, (kind, parts) in J.items():
    ts = [next(t for t in T[l] if t['sp'] == n) for l, n in parts]; st, tm, ch = [], [], []
    for i, t in enumerate(ts):
        if i:
            p = ts[i - 1]; w = t['times'][0] - p['times'][-1]; txt = LINK.get((p['lic'], p['sp']), '')
            linked = f"spoj {t['sp']} linky {t['lic']}" in txt
            assert NM(p['stops'][-1]) == NM(t['stops'][0]) and 0 <= w <= 10, (name, parts[i])
            assert linked or kind == 'run', (name, parts[i], 'no "bez přestupu" row')
            if not linked: assert parts[i][0] == parts[i - 1][0], (name, parts[i], 'the number changes with no link')
            print(f"{name}: {parts[i-1][0]}/{p['sp']} {hm(p['times'][-1])} -> {parts[i][0]}/{t['sp']} {hm(t['times'][0])} at {NM(t['stops'][0])}: {'bez přestupu' if linked else 'next trip of the line'}")
            if parts[i][0] != parts[i - 1][0]: ch.append([len(st) - 1, parts[i][0]])
            # the stop is passed once; the bus stands there until the next trip leaves
            tm[-1] = t['times'][0]; st += t['stops'][1:]; tm += t['times'][1:]
        else: st += list(t['stops']); tm += list(t['times'])
    out[name] = [dict(ts[0], stops=st, times=tm, to=ts[-1]['to'], parts=[[t['lic'], t['sp']] for t in ts], lines=[p[0] for p in parts], change=ch)]
lib.save('joined.json', out); print(len(out), 'joined runs')
