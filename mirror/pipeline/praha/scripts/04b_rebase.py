"""Change state: carry the base state's trams over to the new network -> data/derived/<state>/courses.json

Used instead of 04_courses.py when the state has a "changes" block (user, 13 Oct: "be smart with the changes,
I'll be redoing it in game, so reduce the workload"). The trams are the ones already in the game (the base
state's courses.json); nothing is re-rostered from new records. Only the state's lists change them:

  group_map   old line group -> new group (9 -> 9/10 circle, 10 -> 10/9 circle): same trams, new schedule
  moves       {from: old course, to: new course}: the tram changes Simutrans line
  withdraw    {from: old course, why}: the tram goes back to the depot (uncertain = 'withdrawn', not counted)
  cancelled   whole line groups that disappear; each of their trams must be in moves or withdraw
  restore     {from: base course, why}: a tram the base state sent to the depot comes back to its line (change 'in',
              moved_from 'depot'). A base withdrawal that is not restored stays in the depot and leaves the sheet ('gone').
  added       {course, set, types, depot, note, designed}: a tram of a new line (35, 1 Jan 2027); it must not run on any other line
  notes_from  a state whose course notes the moved trams get back (the 2026-12-22 state moves the 27 Sep trams back to
              their 27 Sep courses, so their 27 Sep notes apply again)
  compare_with + compare_lines + compare_except: proof printed (and asserted) that those lines now hold the same
              {course: tram} as that state, apart from the listed courses

Each course gets change = None (stays), 'in' (moved here, with moved_from), or 'withdrawn'. The list
"leaving" holds every tram that leaves a group, so the old line's card can say where it went.

Usage: python 04b_rebase.py --state 2026-10-12
"""
import argparse, copy, os
from common import state, load, save, DER

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--state', required=True)
    s = state(ap.parse_args().state); ch = s['changes']
    base = load(os.path.join(DER, ch['base'], 'courses.json'))
    CO = base['courses']; by_id = {c['id']: c for c in CO}
    gmap = ch.get('group_map', {})
    moves = {m['from']: m for m in ch.get('moves', [])}
    wd = {w['from']: w for w in ch.get('withdraw', [])}
    rs = {r['from']: r for r in ch.get('restore', [])}
    for k in rs:
        assert k in by_id and by_id[k]['uncertain'] == 'withdrawn', f'{k} is not a withdrawn base course'
    hist = {c['id']: c for c in load(os.path.join(DER, ch['notes_from'], 'courses.json'))['courses']} if ch.get('notes_from') else {}
    for k in list(moves) + list(wd):
        assert k in by_id, f'unknown course {k}'
        assert by_id[k]['uncertain'] not in ('spare', 'am'), f'{k} is not in the game (not needed / not counted)'
    cancelled = set(ch.get('cancelled', {}))
    for c in CO:     # every counted tram of a cancelled line must be placed
        if c['group'] in cancelled and c['uncertain'] not in ('spare', 'am'):
            assert c['id'] in moves or c['id'] in wd, f'{c["id"]} of cancelled line {c["group"]} has no move or withdrawal'

    out, leaving = [], []
    for c in CO:
        n = copy.deepcopy(c); n['change'] = None
        old_group = c['group']
        n['group'] = gmap.get(old_group, old_group)
        if c['uncertain'] == 'withdrawn' and c['id'] not in rs:     # in the depot since the base state: off the sheet
            n['change'] = 'gone'; out.append(n); continue
        if c['id'] in rs:
            h = hist.get(c['id'])
            n.update(change='in', moved_from='depot', uncertain='', note=(h['note'] if h and h['final'] == c['final'] else rs[c['id']].get('why', '')))
            leaving.append(dict(id=c['id'], group='depot', to=c['id'], set=c['final'], why=rs[c['id']].get('why', ''), from_depot=True))
            out.append(n); continue
        if c['id'] in moves:
            to = moves[c['id']]['to']; L, k = to.split('/')
            leaving.append(dict(id=c['id'], group=n['group'], to=to, set=c['final'], why=moves[c['id']].get('why', '')))
            # the new group: line L itself, or the pool recorded under L (10 -> the 10/9 circle)
            grp = next((g for g in s['line_order'] if g == L or s.get('pools', {}).get(g, {}).get('recorded_as') == L), L)
            n.update(id=to, line=L, course=int(k), pm_line=L, group=grp, change='in', moved_from=c['id'], transfer=None,
                     split=False, swap=False, uncertain='', chain=[c['final']], veh=[v for v in c['veh'] if v['set'] == c['final']],
                     note=moves[c['id']].get('why', ''))
            h = hist.get(to)
            if h and h['final'] == c['final'] and not n['note']: n['note'] = h['note']
        elif c['id'] in wd:
            leaving.append(dict(id=c['id'], group=n['group'], to=None, set=c['final'], why=wd[c['id']]['why']))
            n.update(change='withdrawn', uncertain='withdrawn', note=wd[c['id']]['why'])
        if n['group'] in cancelled and n['change'] is None:      # not needed / not counted cars of a cancelled line
            n['change'] = 'gone'
        out.append(n)
    busy = {x: c['id'] for c in out if c['uncertain'] not in ('spare', 'am', 'withdrawn') and c['change'] not in ('gone', 'withdrawn') for x in c['final'].split('+')}
    for a in ch.get('added', []):
        cars = a['set'].split('+'); L, k = a['course'].split('/')
        for x in cars: assert x not in busy, f'{x} for {a["course"]} already runs as {busy[x]}'; busy[x] = a['course']
        for c in out:        # a car that stood as 'not needed' on another card leaves that card's spares only if the state says so
            if c['uncertain'] == 'spare' and set(cars) & set(c['final'].split('+')): print(f'  {a["course"]}: {a["set"]} is also listed as not needed on {c["id"]}')
        out.append(dict(id=a['course'], line=L, course=int(k), pm_line=L, group=L, chain=[a['set']], am=[], split=False, swap=False, transfer=None, raw_notes=[],
                        veh=[dict(set=a['set'], cars=cars, types=a['types'], depots=[a['depot']] * len(cars), depot=a['depot'])], source=a.get('source', ''),
                        uncertain='designed' if a.get('designed') else '', note=a['note'], final=a['set'], change=None))
    ids = [c['id'] for c in out if c['change'] != 'withdrawn']
    dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, f'course ids used twice: {dup}'
    if ch.get('compare_with'):     # proof: the lines named hold the same trams on the same courses as that state
        ref = load(os.path.join(DER, ch['compare_with'], 'courses.json'))['courses']
        live = lambda c: c['uncertain'] not in ('spare', 'am', 'withdrawn') and c.get('change') not in ('gone', 'withdrawn')
        for L in ch['compare_lines']:
            a = {c['id']: c['final'] for c in ref if c['group'] == L and live(c)}
            b = {c['id']: c['final'] for c in out if c['group'] == L and live(c)}
            diff = sorted(set(a.items()) ^ set(b.items()))
            exp = set(ch.get('compare_except', {}).get(L, []))
            assert {d[0] for d in diff} == exp, (L, diff, exp)
            print(f'  line {L}: {len(b)} trams, same courses as {ch["compare_with"]}' + (f' except {sorted(exp)}' if exp else ''))
    save(dict(courses=out, shared_sets=base.get('shared_sets', {}), leaving=leaving, base=ch['base']),
         os.path.join(DER, s['name'], 'courses.json'))
    cnt = lambda g: sum(1 for c in out if c['group'] == g and c['uncertain'] not in ('spare', 'am', 'withdrawn') and c['change'] != 'gone')
    print('moves', len(moves), 'withdrawn', len(wd), 'restored', len(rs), '| counted per group:', {g: cnt(g) for g in s['line_order']})

if __name__ == '__main__':
    main()
