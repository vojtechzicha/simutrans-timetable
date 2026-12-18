"""authoring/licence_ic.json: the operator (IČ, Linky.txt field 3) of every licence of scope.json, read from the export.
Run:  python3 -I -X utf8 authoring/read_ic.py      (-I: the export is untrusted data)"""
import csv, io, json, os, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8')); want = {l for x in sc['lines'] for l in x['lic']}
o = zipfile.ZipFile(os.path.join(os.path.dirname(ROOT), 'cr-plan', 'data', 'raw', 'jdf', '2026-12-11', 'JDF_bus.zip')); ic = {}
for n in o.namelist():
    try: i = zipfile.ZipFile(io.BytesIO(o.read(n)))
    except zipfile.BadZipFile: continue
    ln = [x for x in i.namelist() if x.lower().startswith('linky')]
    for r in csv.reader(io.StringIO(i.read(ln[0]).decode('cp1250').replace(';\r\n', '\n').replace(';\n', '\n'))) if ln else []:
        if r and r[0] in want:
            assert ic.get(r[0], r[2]) == r[2], r[:3]; ic[r[0]] = r[2]
assert set(ic) == want, want - set(ic)
json.dump(dict(sorted(ic.items())), open(os.path.join(ROOT, 'authoring', 'licence_ic.json'), 'w', encoding='utf-8'), indent=1)
print(len(ic), 'licences')
