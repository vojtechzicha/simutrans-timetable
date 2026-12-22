"""states/2026-09-29.json -> states/2026-12-15.json: the DPMO timetable valid from 22 Nov 2026, read on Tue 15 Dec (11 Dec 2026)."""
import json
s=json.load(open('states/2026-09-29.json',encoding='utf-8'))
s['network_date']='2026-12-15'; s['gtfs'].update(raw='2026-12-11',service_date='20261215')
CG='Na Vlčinci CZECH-GEN'
out=[]
for x in s['simutrans_lines']:
    i=x['id']
    if i=='17': x['entries']=[['17',CG,'Nemilany'],['17','Nemilany',CG]]; x['name']=x['name'].replace('Farmak',CG)
    if i=='20':
        x['entries']=[['20',CG,'Chomoutov, škola'],['20','Chomoutov, škola',CG]]; x['name']=x['name'].replace('Farmak',CG)
        x['text']='Three peak trips run Chomoutov – Tržnice only (15:20, 16:00, 16:20); they are folded into the Chomoutov row, where the Simutrans line takes two of the three departures an hour.'
    if i=='18': x['entries']=[['18','Tržnice','Skrbeň'],['18','Skrbeň','Tržnice']]; x['name']='18 Tržnice – Skrbeň'
    if i=='27':
        x['entries']=[['27','Tržnice','Globus']]; x['name']='27 Tržnice – Globus – Tržnice'
        x['text']='27 runs from Tržnice to Globus and straight back, every 45 min in the afternoon, with one bus. One timed entry, at Tržnice; Globus needs no time (45 divides 1440).'
    if i=='11R':
        x['text']='Line 11 runs from Hlavní nádraží to three ends: Radíkov, Svatý Kopeček, ZOO and Lošov, Svolinského. Also at cannot change the route, so each end is its own Simutrans line. The record of 29 Sep does not say which end the logged bus ran; it is put on 11 Radíkov, a choice.'
    if i=='11L':
        out.append(dict(id='11Z',records='11',name='11 Hlavní nádraží – Svatý Kopeček, ZOO',entries=[['11','Hlavní nádraží','Svatý Kopeček, ZOO'],['11','Svatý Kopeček, ZOO','Hlavní nádraží']],chip='split, a choice',text='The trips of line 11 that end at Svatý Kopeček, ZOO as their own Simutrans line (see 11 Radíkov). Its buses are designed.'))
    out.append(x)
s['simutrans_lines']=out
s['fit']['overrides']['21|Aquapark'].update(R=[22],first=982,last=1012,_why='16:22 and 16:52, when a bus that left at :12 or :42 is there (14:50, 15:20 and 15:50 are 2 min earlier); the 16:52 really runs to the garage (Ladova)')
ov=s['fit']['overrides']
for x in s['simutrans_lines']:
    if x['id']=='31':
        x['entries']=[['31','Hlavní nádraží','Sigma'],['31','Hlavní nádraží','Týneček']]; x['name']='31 Hlavní nádraží – Sigma / Týneček'; x['rate']=1; x['need']=[1,60]
        x['text']='31 has two ends, Sigma and Týneček, three trips each way to both in the afternoon, and one bus that runs them in turn (14:34 Sigma, 14:56 Týneček). The Simutrans line does the same: Hlavní nádraží – Sigma – Hlavní nádraží – Týneček – Hlavní nádraží, every hour. Only the two departures from Hlavní nádraží are timed; the bus turns straight back at Sigma and Týneček (no timetable there).'
    if x['id']=='25':
        x['entries']=[['25','Kaufland','Nový Dvůr'],['25','Nový Dvůr','Kaufland']]; x['name']='25 Kaufland – Nový Dvůr'; x['need']=[2,120]
        x['text']='25 is an hourly, irregular line: Kaufland – Hlavní nádraží – Hamerská – Nový Dvůr. Most buses in the afternoon start and end at Kaufland, two stops before Hlavní nádraží, which no other line serves. The short trips (to Hamerská, Holice and Kaufland, sklad) are left out. The real buses turn in no time at both ends; the Simutrans line has 2 buses, so each can wait.'
s['simutrans_lines'].append(dict(id='42',records='42',name='42 Nová Ulice – Fakultní nemocnice – Nová Ulice',entries=[['42','Nová Ulice','Nová Ulice']],chip='circular',need=[1,36],text='The hospital shuttle: a loop from Nová Ulice round Fakultní nemocnice, about every 35 min until 15:44 (every 36 here, which divides the day). Four stops are only on it.'))
s['lines']=s['lines']; s['not_peak'].pop('42',None)
s['alias']['25']={'Hlavní nádraží':'Kaufland'}
s['turn']=s.get('turn',[])+['31|Hlavní nádraží']
ov['31|Hlavní nádraží|Sigma']={'I':60,'R':[34],'first':874,'last':874,'_why':'14:34 (15:38 is 4 min later)'}
ov['31|Hlavní nádraží|Týneček']={'I':60,'R':[55],'first':1015,'last':1015,'_why':'16:55 (14:56 is 1 min later)'}
ov['25|Kaufland']={'I':60,'R':[22],'first':982,'last':982,'_why':'16:22 (15:20 is 2 min earlier)'}
ov['25|Nový Dvůr']={'I':60,'R':[50],'first':950,'last':1010,'_why':'15:50 and 16:50 (14:51 is 1 min later)'}
ov['42|Nová Ulice']={'I':36,'R':[9],'first':874,'last':944,'_why':'14:34, 15:09 and 15:44 within 1 min'}
ov['18|Tržnice']={'I':60,'R':[33],'first':873,'last':933,'_why':'14:33 and 15:33; the 16:38 is 5 min later'}
ov['18|Skrbeň']={'I':60,'R':[56],'first':956,'last':956,'_why':'15:56 (14:58 and 17:01 are 2 and 5 min later)'}
ov['20|'+CG]={'I':60,'R':[25,50],'first':985,'last':1010,'_why':'16:25 and 16:50; from 15:10 to 15:55 the buses run every 22 or 23 min'}
ov['20|Chomoutov, škola']={'I':60,'R':[0,40],'first':900,'last':1000,'_why':'two of the three real departures an hour (every 20 min, 14:20 to 16:40), as many as leave the other end: the ones that really run on past Tržnice at :40, and at :00 (15:00; the 16:00 ends at Tržnice)'}
ov['15|Hlavní nádraží']={'I':30,'R':[19],'first':890,'last':979,'_why':'14:50, 15:19, 15:49 and 16:19 within 1 min (the 14:24 and 15:19 come through from Černovír)'}
for x in s['simutrans_lines']:
    if x['id']=='15': x['text']='Two or three trips in the early afternoon come from Černovír or run on there; that is too few for a branch.'
    if x['id']=='21': x['text']='21 runs Hlavní nádraží – Aquapark every 30 min until 16:12; after that some trips turn at Tabulový vrch or run to the garage. Those are folded into the rows.'
    if x['id']=='20': x['entries'][1].append({'merge':[['20','Chomoutov, škola','Tržnice']]}); x['rate']=2
    if x['id']=='18': x['rate']=1
# 12 and 19 hand their buses to each other all afternoon: out to Průmyslová as 19, back as 12 (owner, 11 Dec 2026: "arrive by 19, leave as 12
# is just the fun thing I'd love the sheets to consider"). One circuit, 9 buses, as many as the two lines apart (5 + 4).
new=[]
for x in s['simutrans_lines']:
    if x['id']=='19': continue
    if x['id']=='12':
        x=dict(id='12+19',records='12',pool=['19'],name='12+19 Řepčín – Holice – Tabulový vrch – Průmyslová – Řepčín',rate=3,need=[9,180],chip='one circuit',
               entries=[['12','Řepčín, železárny','Holice',{'merge':[['12','Řepčín, železárny','Průmyslová']]}],['19','Holice','Tabulový vrch'],['19','Tabulový vrch','Průmyslová',{'merge':[['19','Tabulový vrch','Holice']]}],['12','Průmyslová','Řepčín, železárny']],
               text='12 and 19 are one line in the game, as the real buses run them: a bus comes to Holice as 12 and leaves as 19, comes to Průmyslová as 19 and leaves as 12. Every stop of both lines is on it, at the real minutes, with 9 buses, as many as the two lines apart.')
    new.append(x)
s['simutrans_lines']=new
for k in ('12|Řepčín, železárny','12|Holice'): ov.pop(k,None)
s['alias'].pop('12',None); s['alias'].pop('19',None)
s['turn']+=['12+19|'+z for z in ('Řepčín, železárny','Holice','Tabulový vrch','Průmyslová')]
ov['12+19|Řepčín, železárny']={'I':20,'R':[7],'first':827,'last':987,'_why':'every 20 from 13:47 to 16:27'}
ov['12+19|Holice']={'I':20,'R':[17],'first':877,'last':1037,'_why':'every 20 from 14:37 to 17:17'}
ov['12+19|Tabulový vrch']={'I':20,'R':[0],'first':780,'last':1020,'_why':'every 20 from 13:00 to 17:00; half of them end at Holice'}
ov['12+19|Průmyslová']={'I':20,'R':[3],'first':863,'last':983,'_why':'14:23, 14:43, 15:03, 16:03 and 16:23; the others start at Holice, at the same minutes there'}
R=[('Timetable of Tue 29 Sep 2026; buses logged that day','Timetable of Tue 15 Dec 2026; buses logged on Tue 29 Sep 2026'),('The bus timetable of Tue 29 Sep 2026','The bus timetable of Tue 15 Dec 2026')]
def walk(v):
    if isinstance(v,str):
        for a,b in R: v=v.replace(a,b)
        return v
    if isinstance(v,list): return [walk(x) for x in v]
    if isinstance(v,dict): return {k:walk(x) for k,x in v.items()}
    return v
s['texts']=walk(s['texts'])
# ---- 22 Dec 2026: read again against the January 2027 timetable (the same trips) and the real buses' courses (the number in the feed's trip ids).
# 11, 20, 25 and 42 ran less often than the real lines; line 61 (ARRIVA, licence 895061) is new in the CIS JR export of 22 Dec.
by={x['id']:x for x in s['simutrans_lines']}
r11,z11,l11=by['11R'],by['11Z'],by['11L']
r11.update(id='11R+Z',name='11 Hlavní nádraží – Radíkov / Svatý Kopeček, ZOO',rate=1,need=[3,120],chip='one circuit',entries=r11['entries']+z11['entries'],
    text='The Radíkov and ZOO trips of 11 as one line: a bus runs to Radíkov and back, then to the ZOO and back. As two lines they would need 4 buses. Together with 11L a bus leaves Hlavní nádraží every 10 min, as in the timetable between 14:10 and 16:20. The way back from the ZOO goes through Droždín, dol. konec: only three trips a day stop there in the afternoon (from Lošov at 12:57, 13:45 and 14:05), and no other line does.')
l11.update(rate=3,need=[3,60],chip='own line',text='The Lošov end of 11. In reality the buses of 11 change between the three ends; in the game Lošov is a line of its own.')
s['simutrans_lines']=[x for x in s['simutrans_lines'] if x['id']!='11Z']
for x in s['simutrans_lines']: x.setdefault('need',{'13':[2,60],'14':[3,90],'15':[2,60],'16':[5,150],'17':[3,90],'18':[1,60],'20':[5,100],'21':[3,90],'22':[3,90],'25':[3,90],'26':[1,60],'27':[1,45],'28':[1,60]}.get(x['id']))
by['20'].update(rate=3,chip='every 20',text='From Chomoutov exactly the real minutes, 14:20 to 16:40. From Na Vlčinci within 3 min until 15:55; the real buses leave there every 17 to 23 min, and less often after 16:00. Three real trips end at Tržnice (15:20, 16:00 and 16:20); here every bus runs the whole way.')
by['25'].update(need=[3,90],rate=2,chip='simplified',text='The real 25 has many ends: Nový Dvůr, Kaufland, sklad, Hamerská and Holice. On the common road between Hlavní nádraží and Hamerská that makes a bus about every 30 min, so here every bus runs Kaufland – Nový Dvůr every 30 min. The end is Kaufland, two stops before Hlavní nádraží; no other line stops there. Some real trips go by U Mlýna and Holice (named under the stop list; also the 14:30 from Hlavní nádraží); both stops are on 12+19.')
by['42'].update(need=[1,18],text='The hospital shuttle, one bus round Fakultní nemocnice until 15:44. The real bus makes ten rounds between 12:45 and 15:44, most of them 11 to 16 min apart; here it leaves every 18 min. Four stops are only on this line.')
by['12+19']['text']='12 and 19 are one line in the game, as the real buses run them: a bus comes to Holice as 12 and leaves as 19, comes to Průmyslová as 19 and leaves as 12. Every stop of both lines is on it, at the real minutes, with 9 buses, the real number. As two lines, 12 turning at Holice and 19 at Průmyslová, they would need 9 too.'
by['14']['text']='Many afternoon trips of 14 run only part of the way: Ahold to Hlavní nádraží, Hlavní nádraží to Panelárna. Some turn at Čistička, one stop before Ahold: Panelárna 14:01 and Civilní obrana 15:40 end there, the 14:50 to Civilní obrana and the 16:19 to Hlavní nádraží start there. Here every bus runs the whole way, as many an hour as the real ones have together. Until 14:35 the real Panelárna end is busier, with a bus every 14 to 25 min.'
by['15']['text']='Early in the afternoon a few trips run on to Černovír (from Bukovany at 13:21 and 14:24, back at 13:30, 14:10 and 15:05). They are over before the peak; all their stops are on 20, 21 and 22.'
by['16']['text']='The timetable cuts 16 in two at Nové Sady, but the same buses run on at once. One line does both halves; Nové Sady comes twice and keeps the real minute.'
by['21']['text']='Until 16:12 every trip runs the whole way, every 30 min. Later some turn at Tabulový vrch or go to the garage; here all of them run the whole way.'
by['27']['text']='From Tržnice to Globus and straight back, every 45 min with one bus. Only Tržnice has a time.'
by['28']['text']='On the way back 28 ends at Tržnice, plocha, next to Tržnice: everyone gets off there and the bus moves over. Every hour, one bus.'
by['31']['text']='One bus runs to Sigma and to Týneček in turn, as the real one does (14:34 Sigma, 14:56 Týneček). Only the two departures from Hlavní nádraží have a time; the bus turns straight back at Sigma and Týneček.'
by['26']['note']='Hlavní nádraží 14:55 and 15:55 are real; the next real bus leaves at 17:00, 5 min after its slot.'
s['simutrans_lines'].append(dict(id='61',records='61',name='61 Tržnice, plocha – Velký Týnec, Olympia',rate=0.5,need=[1,120],chip='ARRIVA',entries=[['61','Tržnice, plocha','Velký Týnec, Vsisko, Olympia'],['61','Velký Týnec, Vsisko, Olympia','Tržnice, plocha']],
    text='The bus of ARRIVA autobusy to the Olympia shopping centre, every 2 hours with one bus; IDSOK tickets are not valid on it. In the city it only takes people on on the way out and only lets them off on the way back.'))
s['lines'].append('61')
s['jdf_lines']={'61':dict(licence='895061',export='2026-12-22',zip='JDF_bus.zip',names={'Olomouc,Tržnice plocha':'Tržnice, plocha','Olomouc,Kosmonautů':'Kosmonautů','Olomouc,aut.nádr.podchod':'Aut.nádraží podchod','Olomouc,U Mlýna':'U Mlýna','Olomouc,Holice':'Holice'})}
# buses that are not DPMO's (coordinator, 22 Dec 2026): ARRIVA Olomouc has one bus in the centre's own paint (CVR Olympia, lososova; built 2013, in service); no record of it on the line; its object is in the pak (VZ-IDSOK-bus)
s['late_records']='registers/OLK/2026-12-22/dpmo_records.tsv'      # 23 Nov - 21 Dec 2026, workdays only; the vehicle day stays 29 Sep
s['fixed_buses']={'61':[dict(car='9T2 8711',type='SOR CN 12',m=12,operator='ARRIVA autobusy',object='VZ-IDSOK-SOR_CN_12-olympia-SOR_CN_12',len=8,note="Designed, not recorded: the centre's own bus, in the centre's own pink paint (2013, in service).")]}
s['alias'].pop('25',None)
s['alias'].pop('14',None)      # it read the trips from Čistička as departures of Ahold (review, 22 Dec 2026)
by['14'].update(rate=2,entries=[['14','Panelárna','Ahold',{'merge':[['14','Panelárna','Čistička']]}],['14','Ahold','Panelárna',{'merge':[['14','Ahold','Hlavní nádraží']]}]])
for k in ('25|Kaufland','25|Nový Dvůr','20|'+CG,'20|Chomoutov, škola','42|Nová Ulice'): ov.pop(k)
def F(I,R,first,last,why,show=''): return dict(I=I,R=R,first=first,last=last,_why=why,**({'show':show} if show else {}))
ov['14|Ahold']=F(30,[17],1007,1038,'16:47 and 17:18; 2 min after the buses come in, the real turn','real 14:00–18:00: 14:15, 15:22, 15:52, 16:47, 17:18, 17:58; from Čistička 14:50 and 16:19')
ov['11R+Z|Hlavní nádraží|Radíkov']=F(40,[20],900,940,'15:00 and 15:40')
ov['11R+Z|Radíkov']=F(40,[10],930,970,'15:30 and 16:10')
ov['11R+Z|Hlavní nádraží|Svatý Kopeček, ZOO']=F(40,[0],920,960,'15:20 and 16:00')
ov['11R+Z|Svatý Kopeček, ZOO']=F(40,[33],953,993,'15:53 and 16:33','real 14:00–18:00, trips that start here: 14:23, 15:23, 15:53, 16:33, 16:53, 17:38')
ov['11L|Hlavní nádraží']=F(20,[10],910,970,'15:10, 15:30, 15:50, 16:10, 16:50')
ov['11L|Lošov, Svolinského']=F(20,[17],937,997,'15:37, 15:57, 16:17, 16:37, 17:17')
ov['20|'+CG]=F(20,[13],855,955,'14:15 to 15:55 every 17 to 23 min, each within 3 min of a slot')
ov['20|Chomoutov, škola']=F(20,[0],860,1000,'every 20 from 14:20 to 16:40')
ov['25|Kaufland']=F(30,[22],982,982,'16:22, 14:25, 15:20 and 15:55 within 3 min','real buses from Hlavní nádraží towards Hamerská, 4 min after the slot: 14:30, 15:24, 15:30, 15:59, 16:26, 17:15, 17:36, 17:53')
ov['25|Nový Dvůr']=F(30,[22],950,1010,'14:51, 15:50 and 16:50, 2 min later for the turn','real 14:51, 15:50 and 16:50; more buses join at Kaufland, sklad (14:15, 16:16), Hamerská (15:40) and Holice (17:35)')
ov['42|Nová Ulice']=F(18,[9],874,944,'14:34, 15:09 and 15:44 within 1 min; ten rounds 12:45-15:44')
ov['61|Tržnice, plocha']=F(120,[50],890,1010,'14:50 and 16:50')
ov['61|Velký Týnec, Vsisko, Olympia']=F(120,[75],915,1035,'15:15 and 17:15')
s['turn']=[x for x in s['turn']]+['11R+Z|'+z for z in ('Hlavní nádraží','Radíkov','Svatý Kopeček, ZOO')]
s['not_peak'].update({'10':'last departures 15:07, 15:20 and 15:55','24':'last departure 15:20','29':'morning only'})
s['texts'].update(schedule='Type these at the stop entries named for each Simutrans line. Where the bus turns, each value is 1 min early, with the real minute under it; through stops keep the real minute. Offsets count from 01:00. Leave up to stays automatic.',
    lede='Olomouc city buses (DPMO, one garage) and ARRIVA line 61 in the afternoon peak. Timetable of Tue 15 Dec 2026, the same in January 2027; buses logged on Tue 29 Sep 2026, and other real buses of the line where none were logged.',
    depot='DPMO keeps every bus at one garage, Dolní Hejčínská. Line 61 is not DPMO: its ARRIVA bus is not counted here.')
json.dump(s,open('states/2026-12-15.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
