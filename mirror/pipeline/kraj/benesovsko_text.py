"""Shared text and section helpers of the Středočeský pages Benešovsko, Příbramsko, Praha-západ (17 Dec 2026), used by their *_spec.py.

- HOW: the header paragraphs (how to type, how to read a card: the legend sheet-wording.md keeps);
- changed / chg_sections: the source sheets' own change lists cut to the page's changed cards;
- carried(slug, id, fixes): a section of the source sheet as html, with owner quotes and method narration cut (sheet-wording.md) and
  the row fixes given (old text -> new text, each must be found);
- rail_notmodelled(picks): the Trains: PID "not modelled" items of the page's trains."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build as b

HOW = ['<b>Typing the buses.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at (at most 7). Offsets count '
       'from 01:00 and every terminal is a loop, so each value is the real departure minus 61 (mod the interval); the real minute is shown '
       'under it. A timing point on the way has no −1: its value is the real time minus 60.',
       '<b>Reading a bus card.</b> Each destination or shift variant is its own Simutrans line; shift lines repeat every 480. Every 0: no '
       'timetable, the bus leaves on arrival (an empty run back). Where the timetable turns a bus in 0 minutes, the row keeps the real minute '
       'and the entry\'s automatic Leave up to lets it go. Orange: a real trip more than 3 min off the pattern. The stop list under a row is '
       'the one its own departures run.',
       '<b>Typing the trains.</b> Offset is the real time minus 60 (mod the interval), odd hours first; stations keep the real minute. Leave up '
       'to: 30 min on lines every 120 or more, automatic on the others. L = odd hours, S = even hours, (x) = request stop.',
       '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it. The game block on a card and the In the game '
       'section compare with the save of 2 Dec 2026; each change list says what it compares with (the save of 2 Dec 2026, or the card as you '
       'built it where you built the line after that save).']

def stats_of(slug):
    """the header totals of the source sheet: buses needed and Simutrans lines (so the page follows a rebuilt source)"""
    h = b.src(slug).html; t = b.text_of(h[:h.find('<article')])
    n = re.search(r'(\d+) buses needed', t); m = re.search(r'(\d+) Simutrans lines', t)
    return [[n.group(1), 'buses needed'], [m.group(1), 'bus lines in Simutrans']]


LI = lambda *x: '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{y}</li>' for y in x) + '</ul>'


def changed(cards_):
    """cards of this page built in the game whose card has changed since (the register against the source card's hash)"""
    out = []
    for c in cards_:
        slug, cid = (c[2].get('from', 'trains-pid'), c[1]) if c[0].startswith('%') else (c[0], c[1])
        # a retired source sheet's marks live in this page's own register since 18 Dec 2026 (kraj/build.py own_register); the page card's
        # text is the source card's word for word, so its hash is the source card's hash
        reg = slug if slug in b.REG else slug.removeprefix('pid-')
        m = ((b.REG.get(reg) or {}).get('lines') or {}).get(cid)
        if m and m['hash'] != b.src(slug).lines[cid]['hash']: out.append((slug, cid))
    return out


def chg_sections(cards_, bus_src):
    """the source sheets' own change lists, cut to this page's changed cards (outside the cards, as on every sheet; a one-line entry
    such as "offset 2 → 1" has no box inside its card). A card the register has as built with the card's own hash has had its entry
    typed already (S65: "changes entered" on 12 Dec 2026), so it is not repeated."""
    ch = changed(cards_); out = []
    bus = [cid for s, cid in ch if s == bus_src]; tr = [cid for s, cid in ch if s == 'trains-pid']
    if bus and '<h2 id="changes"' in b.src(bus_src).html:
        out.append(dict(id='changes', new_id='chg-buses', nav='Changes: buses', place='top', only_cards=bus, title='In the game: buses to change', **{'from': bus_src}))
    if tr: out.append(dict(id='changes', new_id='chg-trains', nav='Changes: trains', place='top', only_cards=tr, rename='t-', title='In the game: trains to change, against the save of 28 Dec 2026', **{'from': 'trains-pid'}))
    return out


CUT = [(r'\s*\(owner, \d+ \w+ 20\d\d(: [^)]*)?\)', ''), (r'Step 8: ', ''), (r'\s*\(Step 8\)', ''), (r'\s*\(Step 5b[^)]*\)', '')]


def carried(slug, sid, nav, fixes=()):
    """a section of the source sheet, word for word except: owner quotes and method-step names cut; each fix (old, new) applied once"""
    h = b.src(slug).h2(sid)
    assert h, (slug, sid)
    for old, new in fixes:
        assert h.count(old) == 1, (slug, sid, old[:60])
        h = h.replace(old, new)
    for pat, rep in CUT: h = re.sub(pat, rep, h)
    return dict(id=sid, nav=nav, html=h)


def rail_notmodelled(picks):
    """picks: [(Trains: PID section, [start of the item's text, ...])] -> a "Trains not modelled" section"""
    out = []
    for sec, keys in picks:
        lis = re.findall(r'<li>[\s\S]*?</li>', b.src('trains-pid').h2(sec))
        for k in keys:
            got = [li for li in lis if b.text_of(li).startswith(k)]
            assert len(got) == 1, (sec, k, len(got)); out += got
    return dict(id='trains-nm', nav='Trains not modelled', html='<h2 id="trains-nm">Trains not modelled</h2><p class="sub">From the train sheet, '
                'for the trains on this page.</p><ul class="sub" style="padding-left:20px">' + ''.join(out) + '</ul>')
