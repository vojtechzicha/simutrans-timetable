"""check.py skips adapter cards; this checks the Havířov and Karvinsko pages' own cards:  python3 kraj/hko_check.py havirov karvinsko
- town cards: the typed values are those of the town sheet's 15 Dec state; a card lists a change exactly when its values differ from the sheet of
  20 Oct; every bus of the old card(s) is on the new card (counted, parked or not needed) and no other; buses shown = buses needed;
- regional cards: the typed values are pipeline/karvinsko's; every bus of the old card is on the new one; buses shown = buses needed;
- coaches: coaches shown = coaches needed;
- every card with a Simutrans line lists its stops, fewer than 256 entries a line, and each timed entry's stop is in the list."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as b, check as c0
from adapters import hko_mhd as m, havirov as _h, karvinsko as _k     # the page modules fill m.STUB / m.HAND
bad = 0
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
V = lambda h: set(re.findall(r'data-v="([^"]+)"', h or ''))
def counted(a):
    a = re.sub(r'<details class="nn">[\s\S]*?</details>', '', a)
    a = re.sub(r'<p class="brsub">Not needed now[\s\S]*?</ul>', '', a)
    return len(re.findall(r'<li class="v (?:seen|added|des|designed)', a)) + len(re.findall(r'<li class="v">', a))
for name in sys.argv[1:]:
    sp = json.load(open(os.path.join(b.HERE, 'sheets', name + '.json'), encoding='utf-8'))
    page = open(os.path.join(b.ROOT, sp['output']), encoding='utf-8').read(); C = c0.cards(page); n = 0
    KS = json.load(open(os.path.join(b.PIPE, 'karvinsko', 'data', 'derived', 'schedule.json'), encoding='utf-8')) if name == 'karvinsko' else {}
    for g in sp['groups']:
        for card in g['cards']:
            if not card[0].startswith('%'): continue
            cid = card[1]; opt = card[2] if len(card) > 2 else {}
            if opt.get('coach'): cid_ = cid
            a = C.get(cid)
            if a is None: fail(name, cid, 'card missing'); continue
            need = int(b.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', a).group(1))); n += 1
            if opt.get('coach'):
                if len(re.findall(r'<li class="v added">', a)) != need: fail(cid, 'coaches shown != needed')
                if '<div class="stops">' not in a: fail(cid, 'no stop list')
                continue
            if cid.startswith('l-'):
                L = cid[2:]; old = b.src('odis-regional-havirovsko-karvinsko-orlovsko').article(cid)
                if V(old) - V(a): fail(cid, 'buses lost', V(old) - V(a))
                for y in KS[L]['sim']:
                    for gg in y['legs']:
                        if gg.get('untimed'): continue
                        if str(y['every']) not in b.text_of(a): fail(cid, 'interval missing', y['name'])
                if counted(a) != need: fail(cid, f'{counted(a)} buses shown, {need} needed')
                if a.count('<div class="stops">') < len(KS[L]['sim']): fail(cid, 'stop lists', a.count('<div class="stops">'), len(KS[L]['sim']))
                continue
            # a town card
            if cid in m.STUB:
                if need != 0: fail(cid, 'stub with buses'); continue
                continue
            new = m.new(cid)
            if [r[2:] for r in m.rows(a)] != [r[2:] for r in m.rows(new)]: fail(cid, 'typed values differ from the state')
            ch = m.change(cid); differ = [r[2:] for r in m.rows(m.old(cid))] != [r[2:] for r in m.rows(new)]
            if bool(ch) != (differ or cid in m.HAND): fail(cid, 'change list does not match the values', bool(ch), differ)
            olds = V(m.old(cid)) | {v for x in m.MOVE.get(cid, {}).values() for c, *_ in x for v in V(m.old(c))}
            if olds - V(a): fail(cid, 'buses lost', olds - V(a))
            if V(a) - olds: fail(cid, 'buses not from the old cards', V(a) - olds)
            if counted(a) + a.count('<div class="num">to come</div>') - a.count('<li class="v added"><div class="num">to come') != need and counted(a) != need:
                fail(cid, f'{counted(a)} buses shown, {need} needed')
            sl = re.findall(r'<div class="stops"><h5>Stops to build, in order \((\d+)\)', a)
            if not sl: fail(cid, 'no stop list')
            if any(int(x) >= 256 for x in sl): fail(cid, '256 or more entries')
            st = b.text_of(' '.join(re.findall(r'<div class="stops">[\s\S]*?</div>', a)))
            for r in m.rows(new):
                if r[2] != '0' and r[1].split(' → ')[0].split(' via ')[0] not in st: fail(cid, 'timed entry not in the stop list', r[1])
    print(name, n, 'adapter cards checked')
print('FAILED' if bad else 'all good', bad)
