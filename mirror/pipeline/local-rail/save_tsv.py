"""full_export.json of a save -> rail_lines.tsv and rail_line_entries.tsv beside it, as build_trains.py reads them (28 Dec 2026).
python3 save_tsv.py 2026-12-28      then set SAVE_DIR in build_trains.py to that day and run build_trains.py: the change lists compare with that save."""
import collections, csv, json, os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'raw', 'save', sys.argv[1])
STOP = {0: 'regular', 1: 'terminal', 2: 'all_off', 3: 'only_load', 4: 'only_unload', 5: 'hold'}
d = json.load(open(os.path.join(D, 'full_export.json'), encoding='utf-8'))
halt = {s['id']: s for s in d['stops']}; n = collections.Counter(c['line_id'] for c in d['convoys']); L, E = [], []
plat = {s['id']: [(q['number'], {(z['x'], z['y']) for z in q['tiles']}) for q in s['platforms'] if q['kind'] == 'track'] for s in d['stops']}
for l in d['lines']:
    if l['type'] != 'rail': continue
    es = l['schedule']['entries']
    L.append(dict(line_id=l['id'], name=l['name'], owner_id=l['owner_id'], state=l['state'], convoy_count=n[l['id']], units=' | '.join(' + '.join(v['name'] for v in c['vehicles']) for c in d['convoys'] if c['line_id'] == l['id']), entries=len(es), timed_entries=sum(bool(e['departure_interval']) for e in es)))
    for i, e in enumerate(es):
        x, y = e['pos']['x'], e['pos']['y']; h = halt.get(e['halt_id']); iv = e['departure_interval']
        E.append(dict(line_id=l['id'], line_name=l['name'], entry=i, stop=h['name'] if h else f'[waypoint {x},{y}]', halt_id=e['halt_id'] or '', x=x, y=y, platform=next((p for p, xy in plat.get(e['halt_id'], []) if (x, y) in xy), '') or '',
                      stop_type=STOP[e['stop_type']], every_min=iv or '', offset_min=e['departure_offset'] if iv else '', also_at_min=','.join(str(o) for o in e['departure_offsets'] if o != e['departure_offset']) if iv else '',
                      couple_line_id=e['couple_line_id'] or '', board_line_mode=(e.get('board') or {}).get('line_mode') or '', board_line=(e.get('board') or {}).get('line') or ''))
for name, rows in (('rail_lines', L), ('rail_line_entries', E)):
    with open(os.path.join(D, name + '.tsv'), 'w', encoding='utf-8', newline='') as f: w = csv.DictWriter(f, rows[0], delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(len(L), 'rail lines,', len(E), 'entries')
