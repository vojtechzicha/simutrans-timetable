"""Bruntálsko (pipeline/bruntalsko): the ODIS Bruntálsko / Krnovsko / Rýmařovsko cards on the 15 Dec 2026 timetable.
Spec card ["%bruntalsko", "l-<line>", {"label": ...}]. The card is drawn by pipeline/bruntalsko/scripts/render.py from that folder's
derived data; data-src keeps the old sheet's card (odis-bruntalsko-krnovsko-rymarovsko#l-<line>) so the register mark carries,
lines new on the sheet get bruntalsko#l-<line> and data-new."""
import importlib.util, os
_P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'bruntalsko', 'scripts', 'render.py')
_R = None
def R():
    global _R
    if _R is None:
        spec = importlib.util.spec_from_file_location('bruntalsko_render', _P); _R = importlib.util.module_from_spec(spec); spec.loader.exec_module(_R)
    return _R
def card(cid, opt, spec, group):
    import build
    lab, title, sub, n, body, data = R().card(cid[2:], opt.get('label'))
    return build.article(cid, group['mode'], lab, title, sub, n, 'buses needed', body, data)
