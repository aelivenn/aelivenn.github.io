import sys,json,re,time,urllib.request,urllib.parse
LIB='cc0,cc-by,cc-by-sa,cc-by-nc,cc-by-nc-sa';KO=re.compile(r'\b(dead|mort[es]?|muert\w*|aquarium|acuario|tank|museum|specimen|bleach\w*|strand\w*|washed|disease\w*)\b',re.I)
def api(u):
    time.sleep(1)
    for k in range(4):
        try:return json.load(urllib.request.urlopen(urllib.request.Request('https://api.inaturalist.org/v1/'+u,headers={'User-Agent':'Aelivenn/1.0'}),timeout=40))
        except Exception:time.sleep(5)
G={}
for n in('Actiniaria','Scleractinia','Octocorallia','Corallimorpharia','Zoantharia','Ceriantharia','Antipatharia'):
    r=[t for t in api('taxa?'+urllib.parse.urlencode(dict(q=n,per_page=10)))['results'] if t['name']==n];G[n]=r[0]['id'] if r else None
print(G,flush=True);S={}
W={'Actiniaria':45,'Scleractinia':60,'Octocorallia':45,'Corallimorpharia':8,'Zoantharia':12,'Ceriantharia':8,'Antipatharia':6}
for n,i in G.items():
    if not i:continue
    for q,k in((dict(lat=43.32,lng=-0.76,radius=110),'ici'),(dict(place_id=6753),'fr'),({},'m')):
        for x in api('observations/species_counts?'+urllib.parse.urlencode(dict(taxon_id=i,quality_grade='research',per_page=W[n] if k=='m' else 200,**q)))['results']:
            t=x['taxon']
            if t['rank']!='species' or k=='fr' and x['count']<3:continue
            S.setdefault(t['id'],{'i':t['id'],'o':n})[k]=x['count']
print(len(S),sum('ici' in s for s in S.values()),sum('fr' in s for s in S.values()),flush=True)
I=list(S);T={}
for k in range(0,len(I),30):
    for t in api('taxa/'+','.join(map(str,I[k:k+30]))+'?locale=fr')['results']:T[t['id']]=t
R=[]
for i in I:
    t=T[i];L=[]
    for o in api('observations?'+urllib.parse.urlencode(dict(taxon_id=i,quality_grade='research',photo_license=LIB,order_by='votes',per_page=30)))['results']:
        if KO.search((o.get('description') or '')+' '+' '.join(o.get('tags') or [])):continue
        p=o['photos'][0]
        if p.get('license_code') not in LIB.split(',') or 'open-data' not in p['url']:continue
        q=re.match(r'\(c\)\s*(.+?),\s',p.get('attribution') or '');L.append([p['id'],p['url'].split('.')[-1].split('?')[0],(q[1] if q else None) or o['user'].get('name') or o['user']['login'],LIB.split(',').index(p['license_code']),o['id'],o['faves_count']])
    R.append({**S[i],'la':t['name'],'nfr':t.get('preferred_common_name'),'an':[[a['id'],a['rank'],a['name'],a.get('preferred_common_name')] for a in t.get('ancestors',[])],'obs':t.get('observations_count'),'c':L[:10]});print(len(R),t['name'],t.get('preferred_common_name'),len(L),flush=True)
json.dump(R,open('coraux.json','w'),ensure_ascii=False);print('fini')
