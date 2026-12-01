"""IDOS departure board of a bus station for whole days, with the stand of every departure (the JDF export has none).

    python -X utf8 scripts/01d_idos.py "Pacov,,aut.nádr." pacov 2026-12-07 2026-12-05 2026-12-06

Writes data/raw/idos/<today>/<name>_<weekday>.json: one record per departure, in the shape of the 29 Nov Pelhřimov files
(line, trip, ids, stand, dest, via, dt, owner). The board page (idos.cz/vlakyautobusy/odjezdy/vysledky/) embeds about 20
departures as JSON; the script pages through the day by asking again from the minute after the last one, 2 s apart.
Plain curl works (1 Dec 2026), no cookie or referer needed.
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
from urllib.parse import urlencode

UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def page(stop, day, hhmm):
    url = 'https://idos.cz/vlakyautobusy/odjezdy/vysledky/?' + urlencode({'f': stop, 'date': f'{day.day}.{day.month}.{day.year}', 'time': hhmm})
    h = subprocess.run(['curl', '-sL', '-A', UA, '-H', 'Accept-Language: cs', url], capture_output=True).stdout.decode('utf-8', 'replace')
    i = h.find('"aoRecords":[')
    if i < 0:
        return [], h
    return json.JSONDecoder().raw_decode(h, i + len('"aoRecords":'))[0], h


def day_records(stop, day):
    out, seen, hhmm = [], set(), '00:00'
    while True:
        recs, h = page(stop, day, hhmm)
        name = re.search(r'"sName":"([^"]*)"', h)
        assert name and name.group(1) == stop, (stop, name and name.group(1))
        new = 0
        for r in recs:
            t = dt.datetime.fromisoformat(r['dtDateTime'])
            if t.date() != day:
                continue
            key = (r['oInfo']['sNum1'], r['oInfo']['sNum2'], r['dtDateTime'])
            if key in seen:
                continue
            seen.add(key)
            new += 1
            out.append({'line': r['oInfo']['sNum1'], 'trip': r['oInfo']['sNum2'], 'ids': r.get('sIDSLine'), 'stand': r.get('sStand'),
                        'dest': r.get('sDestination'), 'via': r.get('asDirection') or [], 'dt': r['dtDateTime'], 'owner': r.get('sOwner')})
        last = max((dt.datetime.fromisoformat(r['dtDateTime']) for r in recs), default=None)
        if not recs or last is None or last.date() != day or not new:
            break
        nxt = last + dt.timedelta(minutes=1)
        if nxt.date() != day:
            break
        hhmm = f'{nxt.hour:02d}:{nxt.minute:02d}'
        time.sleep(2)
    return sorted(out, key=lambda r: r['dt'])


if __name__ == '__main__':
    stop, name, days = sys.argv[1], sys.argv[2], sys.argv[3:]
    folder = os.path.join(HOME, 'data', 'raw', 'idos', dt.date.today().isoformat())
    os.makedirs(folder, exist_ok=True)
    for d in days:
        day = dt.date.fromisoformat(d)
        recs = day_records(stop, day)
        wd = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun'][day.weekday()]
        p = os.path.join(folder, f'{name}_{wd}.json')
        json.dump(recs, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print(p, len(recs), 'departures, stands', sorted({str(r['stand']) for r in recs}))
        time.sleep(2)
