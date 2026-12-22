"""Version history off the pages (kb/rules/sheet-wording.md: a sheet says what to build, not what it was before).  from history import clean_config; clean_config(c) before config.json is written.
"Simplified: ..." stays; "before 22 Dec this was ..." and "(2 before)" go. The old design is in _snapshots and the method checks."""
import re
D = r'(?:22|18|19) Dec(?:ember)?(?: 2026)?'
def drop(t):
    if not t: return t
    t = re.sub(r'Approximate \((?:named|stated)\):', 'Approximate:', t); t = re.sub(r'\b([Aa]pproximate) \((?:named|stated)\)', r'\1', t); t = re.sub(r' \((?:named|stated)\)(?=[.,;])', '', t); t = re.sub(r'\bTyped for (\d+:\d\d)-(\d+:\d\d)', r'It fits the real buses \1–\2', t)
    if not re.search(D + r'|\bbefore\)|as before', t): return t
    t = re.sub(r'Simplified (?:on|since) ' + D + r':', 'Simplified:', t)
    t = re.sub(r'\bas before ' + D + r',\s*', '', t); t = re.sub(r'\bas (?:typed )?before ' + D + r'\b:?\s*', '', t)
    t = re.sub(r'\s*\((?:[^()]*\s)?before ' + D + r'[^()]*\)', '', t)
    t = re.sub(r'Simplified:\s*before ' + D + r'[^.]*\.\s*', '', t)
    t = re.sub(r'[;,]\s*before ' + D + r'[^.;]*(?=[.;])', '', t)
    t = re.sub(r';\s*before, [^.]*(?=\.)', '', t); t = re.sub(r'\s+since ' + D + r'(?=[,.;])', '', t); t = re.sub(r'\s*\(\d+ buses in all before\)', '', t)
    t = re.sub(r'(?:(?<=\. )|^)Before ' + D + r'[^.]*\.\s*', '', t)
    t = re.sub(r'\bsince ' + D + r' ', '', t); t = re.sub(r'\bSince ' + D + r' (\w)', lambda m: m.group(1).upper(), t)
    t = re.sub(r'\s*\(\d+(?: buses| bus)? before\)', '', t); t = re.sub(r',\s*\d+(?: buses| bus)? before\)', ')', t)
    t = re.sub(r'(\d+ bus(?:es)?),? as before\b', r'\1', t); t = re.sub(r'\ba 2nd\b', 'a second', t)
    return re.sub(r'\s+([.,;])', r'\1', re.sub(r'  +', ' ', t)).strip()
def clean_config(c):
    for x in c['lines'].values():
        x['note'] = drop(x.get('note', ''))
        for y in x['sim']: y['why'] = drop(y.get('why', ''))
    c['owner_checks'] = [[o[0], drop(o[1]), drop(o[2])] + list(o[3:]) for o in c.get('owner_checks', [])]
    for k in ('unmodelled', 'coverage_exceptions'): c[k] = {a: drop(b) for a, b in c.get(k, {}).items()}
