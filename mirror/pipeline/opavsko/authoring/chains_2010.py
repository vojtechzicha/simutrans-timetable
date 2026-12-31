import json, collections
P='/Users/vojtechzicha/Documents/personal/transport fun/Simutrans-Timetable/pipeline/odis-regional-opavsko/data/derived/'
C=json.load(open(P+'chains.json'))
hm=lambda t:'%d:%02d'%(t//60%24,t%60)
cnt=collections.defaultdict(list)
for pl,c in C.items():
    s=[x for x in c['seen'] if x['dep'] is not None]
    for a,b in zip(s,s[1:]):
        if a['line']==b['line']: continue
        if a['to'] and b['fr'] and a['to'].split(',')[0]==b['fr'].split(',')[0] and 0<=b['dep']-a['arr']<=20 and 720<=b['dep']<1200:
            cnt[(a['line'],b['line'],a['to'],b['fr'])].append((c['num'] or pl, hm(a['arr']), hm(b['dep'])))
for k,v in sorted(cnt.items(), key=lambda x:-len(x[1])):
    print(len(v), k[0],'->',k[1],'at',k[2][:35],'/',k[3][:35], v[:6])
