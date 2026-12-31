import sys, os, json, re, collections
PIPE='/Users/vojtechzicha/Documents/personal/transport fun/Simutrans-Timetable/pipeline'
sys.path.insert(0, PIPE+'/odis-regional-hko/scripts'); os.environ['ODIS_BASE']=PIPE+'/opavsko'
import lib
J=PIPE+'/cr-plan/data/raw/jdf/2026-12-11/'
Z=[lib.jdf_open(J+'JDF_bus.zip'), lib.jdf_open(J+'JDF_mestske.zip')]
hm=lambda t:'%d:%02d'%(t//60%24,t%60)
days=['2026-12-14','2026-12-15','2026-12-16','2026-12-17','2026-12-18','2027-01-12']
for b in ('opavsko','opava'):
    V=json.load(open(f'{PIPE}/{b}/data/derived/versions.json'))['chosen']
    for lic,v in sorted(V.items()):
        tb=lib.jdf_tables(Z[v.get('zip',0)],v['inner'])
        bad=[r for r in tb['Caskody'] if len(r)<7 or not re.fullmatch(r'\d{8}',r[5])]
        if bad: tb['Caskody']=[r for r in tb['Caskody'] if r not in bad]
        S={}
        for d in days: S[d]={t['sp']:t for t in lib.jdf_trips(tb,lib.day(d))}
        tue=S['2026-12-15']
        odd=[]
        for sp,t in tue.items():
            miss=[d[5:] for d in ('2026-12-14','2026-12-16','2026-12-17','2027-01-12') if sp not in S[d]]
            if miss: odd.append(f"Tue-only? {hm(t['dep'])} {t['fr'][:20]}>{t['to'][:20]} missing {miss}")
        for d in ('2026-12-14','2026-12-16','2026-12-17'):
            for sp,t in S[d].items():
                if sp not in tue and all(sp in S[x] for x in ('2026-12-14','2026-12-16','2026-12-17')):
                    odd.append(f"not on Tue: {hm(t['dep'])} {t['fr'][:20]}>{t['to'][:20]}"); 
        odd=sorted(set(odd))
        if odd: print(lic, len(tue), odd[:8])
