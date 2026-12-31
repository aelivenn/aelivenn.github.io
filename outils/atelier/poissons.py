import sys,json,re,time,collections;sys.path.insert(0,'verif')
import urllib.request,urllib.parse
LIB='cc0,cc-by,cc-by-sa,cc-by-nc,cc-by-nc-sa';KO=re.compile(r'\b(dead|mort[es]?|muert\w*|carcass|cadavre|cadaver|fish(?:ing|ed|erman|ery)|caught|catch|angl\w+|p[êe]ch\w+|pesc\w+|hook\w*|captur\w+|net|filet|market|march[ée]|specimen|museum|échou\w*|strand\w*|washed|taxiderm\w*|electro\w*)\b',re.I)
def api(u):
    time.sleep(1.1)
    for k in range(4):
        try:return json.load(urllib.request.urlopen(urllib.request.Request('https://api.inaturalist.org/v1/'+u,headers={'User-Agent':'Aelivenn/1.0'}),timeout=40))
        except Exception:time.sleep(5)
S=json.load(open('poissons_lieux.json'))['ici'];I=[a for a,n,_ in S];T={}
for k in range(0,len(I),30):
    for t in api('taxa/'+','.join(map(str,I[k:k+30]))+'?locale=fr')['results']:T[t['id']]=t
R=[]
for i,n,_ in S:
    t=T[i];L=[]
    for o in api('observations?'+urllib.parse.urlencode(dict(taxon_id=i,quality_grade='research',photo_license=LIB,order_by='votes',per_page=40)))['results']:
        a={(x['controlled_attribute_id'],x['controlled_value_id']) for x in o.get('annotations',[])}
        if (17,19) in a or KO.search((o.get('description') or '')+' '+' '.join(o.get('tags') or [])):continue
        p=o['photos'][0]
        if p.get('license_code') not in LIB.split(',') or 'open-data' not in p['url']:continue
        q=re.match(r'\(c\)\s*(.+?),\s',p.get('attribution') or '');L.append([p['id'],p['url'].split('.')[-1].split('?')[0],(q[1] if q else None) or o['user'].get('name') or o['user']['login'],LIB.split(',').index(p['license_code']),o['id'],o['taxon']['id']])
    R.append({'i':i,'n':n,'la':t['name'],'rang':t['rank'],'fr':t.get('preferred_common_name'),'an':[[a['id'],a['rank'],a['name'],a.get('preferred_common_name')] for a in t.get('ancestors',[])],'obs':t.get('observations_count'),'c':L[:9]});print(len(R),t['name'],t.get('preferred_common_name'),len(L),flush=True)
json.dump(R,open('poissons_ici.json','w'),ensure_ascii=False)
