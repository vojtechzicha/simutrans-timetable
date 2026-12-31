"""424 (31 Dec 2026), after 05b_game.py praha-zapad and before 06_render.py praha-zapad: python3 -X utf8 oblasti/praha-zapad/hand_424.py
05b_game matches save lines by their number; the save's "100424 Kolín-ždánice" is another line, not PID 424."""
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'derived', 'game.json'); G = json.load(open(p, encoding='utf-8'))
g = G.get('424', {}); n = len(g.get('game', [])); g['game'] = [r for r in g.get('game', []) if not r['name'].startswith('100424 Kol')]
json.dump(G, open(p + '.tmp', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(p + '.tmp', p); print('424: save lines left out', n - len(g['game']))
