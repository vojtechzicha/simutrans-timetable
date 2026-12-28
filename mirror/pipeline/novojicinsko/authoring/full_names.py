"""Stop names written out for the page, as the neighbouring pages write them. The pipeline keeps the timetable's own names (schedule.json, config.json);
only what is shown goes through full(): kraj/adapters/novojicinsko.py (cards) and page_spec.py (sections). M.Košatka, V.Košatka, and mech.stř. stay."""
import re
ABB = [('aut.nádr.', 'autobusové nádraží'), ('žel.st.', 'železniční stanice'), ('n.Odrou', 'nad Odrou'), ('N.Jičína', 'Nového Jičína'), ('p.Radh.', 'pod Radhoštěm'), ('n.Moravicí', 'nad Moravicí'), ('n.Bečvou', 'nad Bečvou'), ('n.Ost.', 'nad Ostravicí'), ('n.Ondř.', 'nad Ondřejnicí'),
       ('p.Ondřejníkem', 'pod Ondřejníkem'), ('Mor.Ostrava', 'Moravská Ostrava'), ('Hor.Lhota', 'Horní Lhota'), ('hor.konec', 'horní konec'), ('has.zbroj.', 'hasičská zbrojnice'), ('pož.zbroj', 'požární zbrojnice'), ('hl.brána', 'hlavní brána'),
       ('hl.vrát.', 'hlavní vrátnice'), ('zdrav.stř.', 'zdravotní středisko'), ('rehab.centrum', 'rehabilitační centrum'), ('rod.dům', 'rodný dům'), ('Fr.Palackého', 'Františka Palackého'), ('B.Martinů', 'Bohuslava Martinů'), ('B.Němcové', 'Boženy Němcové'),
       ('Tř.Osvobození', 'Třída Osvobození'), ('Tech.služby', 'Technické služby'), ('Vel.Albrechticím', 'Velkým Albrechticím'), ('Čs.armády', 'Československé armády'), ('17.listopadu', '17. listopadu'), ('u žel.mostu', 'u železničního mostu'),
       ('katol.hřbitov', 'katolický hřbitov'), ('Hranice, nem.', 'Hranice, nemocnice'), ('bílovecké nást.', 'bílovecké nástupiště'), ('Ředitel.Vítkovic', 'Ředitelství Vítkovic'), ('Cement záv.', 'Cement závod')]
RX = re.compile('|'.join(r'(?<![\w.])' + re.escape(a) for a, _ in ABB)); OF = dict(ABB)
def full(s): return RX.sub(lambda m: OF[m.group(0)], s)
