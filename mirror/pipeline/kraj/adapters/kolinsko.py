"""Moved PID cards of Kolínsko, Kutnohorsko and Praha-východ whose text this page corrects (17 Dec 2026, after the review): spec slug
"%kolinsko", opt {"from": <source sheet>, "edits": [[old, new], ...]}.

The card is the source card as build.py draws it (bus_card), with each edit applied once (each old text must be in the card exactly once).
The edits are text only: stop lists and notes, never a typed value or a bus (kolinsko_check.py proves it). The card keeps its register
place: data-src = the source card, data-hash = its published hash, so built / changed / not built read as on the source sheet."""
import re
import build as b


def card(cid, opt, spec, group):
    slug = opt['from']; s = b.src(slug); info = s.lines.get(cid) or {'hash': b.thash(s.article(cid))}
    data = f'data-src="{b.E(slug)}#{b.E(cid)}" data-hash="{b.E(info["hash"])}"'
    h = b.bus_card(s.article(cid), group['mode'], data)
    for old, new in opt['edits']:
        assert h.count(old) == 1, (slug, cid, old[:80], h.count(old))
        h = h.replace(old, new)
    ch = b._CHG.setdefault(slug, b.change_items(slug)).get(cid)
    if ch: h = h.replace('</header>', f'</header><!--chg--><div class="chgbox"><p>Changed since you built it. To type:</p>{ch}</div><!--/chg-->', 1)
    return h
