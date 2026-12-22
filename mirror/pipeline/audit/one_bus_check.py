"""One bus, one line in the whole republic:  python3 -X utf8 audit/one_bus_check.py   (22 Dec 2026)
Reads the published pages of the repo (SIMU_REPO=<clone>, else the main checkout; git pull first) and lists every number plate that stands on the cards of two pages. Pages that name their vehicles by fleet
number only (most city and Moravskoslezsky pages) are not covered. The kraj rosters look only inside their own kraj, so run it after publishing, or put the plates of the other kraje into the roster's taken list."""
import collections, html, json, os, re
P = os.path.join(os.environ.get('SIMU_REPO') or os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-timetable'), ''); S=json.load(open(P+'data/sheets.json'))['sheets']; W=collections.defaultdict(set); per={}
for x in S:
    s=x['slug']
    if x.get('status') not in(None,'active'): continue
    try: t=open(P+f'public/sheets/{s}.html',encoding='utf-8').read()
    except FileNotFoundError: continue
    c=0
    for m in re.finditer(r'<article class="card(?! depot)[^>]*>.*?</article>',t,re.S):
        i=re.search(r'\bid="([^"]+)"',m[0]); i=i[1] if i else '?'
        for v in set(re.findall(r'data-v="([^"]+)"',m[0]))|set(re.findall(r'<b>([0-9][A-Z0-9]{2} [0-9A-Z]{4})</b>',m[0])):
            v=html.unescape(v).replace(' ','')
            if re.fullmatch(r'[0-9][A-Z0-9]{2}[0-9A-Z]{4}',v) and re.search('[A-Z]',v): W[v].add((x.get('region') or '',s,i)); c+=1
    if c: per[s]=c
print(len(per),'pages:',per); D={k:v for k,v in W.items() if len({q[1] for q in v})>1}; print(len(W),'plates; on two pages:',len(D),'; of two kraje:',sum(len({q[0] for q in v})>1 for v in D.values()))
for k,v in sorted(D.items(),key=lambda x:sorted(q[1] for q in x[1])): print('  ',k,sorted((q[1],q[2]) for q in v))
