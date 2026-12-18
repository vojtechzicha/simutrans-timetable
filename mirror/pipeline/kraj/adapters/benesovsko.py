"""Cards of the Benešovsko page (sheets/benesovsko.json, spec slug "%benesovsko") that build.py cannot draw as they are.

Only train cards of Trains: PID whose line is split across two per-kraj pages: the card is the Trains: PID card as build.py draws any moved
train card (build.rail_card), with a lead naming where the rest of the line is (owner, 16 Dec 2026: say it on the card itself). build.py passes
no lead for moved train cards, hence this adapter. data-src / data-hash are the Trains: PID card's, so the built mark reads exactly as on that
sheet, and the card's own change list goes in as build.py does for moved cards. Used by adapters/pribramsko.py too.
opt: {"lead": html, "from": source slug (default trains-pid)}."""
import os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import build as b


def card(cid, opt, spec, group):
    slug = opt.get('from', 'trains-pid'); s = b.src(slug)
    assert cid in s.lines, (slug, cid)
    data = f'data-src="{b.E(slug)}#{b.E(cid)}" data-hash="{b.E(s.lines[cid]["hash"])}"'
    h = b.rail_card(slug, cid, data, lead=opt['lead'])
    ch = b.change_items(slug).get(cid)
    if ch: h = h.replace('</header>', f'</header><!--chg--><div class="chgbox"><p>Changed since you built it. To type:</p>{ch}</div><!--/chg-->', 1)
    return h
