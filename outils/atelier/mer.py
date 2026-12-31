# Paysages d'eau : photos libres d'iNaturalist, triées par CLIP. Lacs, étangs, rivières, cascades, mer, océan.
import json,sys,os,time,re,requests,numpy as np
os.chdir('/home/claude/travail/clip');sys.argv=['x'];sys.path.insert(0,'.')
import c
from concurrent.futures import ThreadPoolExecutor as T
B=['a landscape photo of a mountain lake','a landscape photo of a pond with water lilies and trees','a landscape photo of a river with trees on the banks','a mountain stream flowing between rocks','a waterfall in the forest','a landscape photo of the ocean with waves breaking on rocks','a seascape with cliffs and the sea','a sandy beach and the sea','the open sea under the sky','a rocky shore with tide pools at low tide','a marsh with reeds and open water','an underwater seascape']
N=c.N+['a landscape photo of mountains without water','a forest path','a close-up photo of an animal','a photo of a bird','a boat in a harbour','a close-up photo of seaweed','a close-up of water plants','a photo of a fish','a photo of a dead animal on a beach','a photo of an insect','a frog','a blurry dark photo']
E=[]
for s in B+N:
    v=c.t.run(['text_embeds'],{c.t.get_inputs()[0].name:np.array([c.tok(s)],'i8')})[0][0];E.append(v/np.linalg.norm(v))
E=np.array(E)
def note(a):
    w,h=a.size;m=min(w,h);a=a.crop(((w-m)//2,(h-m)//2,(w+m)//2,(h+m)//2)).resize((224,224),c.Image.BICUBIC);v=c.ses.run(['image_embeds'],{'pixel_values':((np.asarray(a,'f4')/255-c.mu)/c.sd).transpose(2,0,1)[None]})[0][0];v/=np.linalg.norm(v);z=100*E@v;p=np.exp(z-z.max());p/=p.sum();return float(p[5:10].sum()),int(p[:len(B)].argmax())
O='/home/claude/travail/eaux/';os.makedirs(O+'ok',exist_ok=True);S=requests.Session();vu=set()
TX=['Nymphaea alba','Nuphar lutea','Phragmites australis','Typha','Menyanthes trifoliata','Schoenoplectus','Potamogeton','Ranunculus aquatilis','Calotriton asper','Rana temporaria','Cinclus cinclus','Lutra lutra','Alnus glutinosa','Osmunda regalis','Crithmum maritimum','Armeria maritima','Fucus','Laminaria','Ascophyllum','Ammophila arenaria','Eryngium maritimum','Tamarix','Limonium','Salicornia','Patella','Velella velella','Larus','Phalacrocorax','Cetacea','Isoetes','Salmo trutta','Castor fiber','Podiceps cristatus','Cygnus olor','Ardea cinerea','Pinguinus','Myriophyllum','Trapa natans','Hippuris vulgaris','Lobelia dortmanna','Posidonia oceanica','Zostera','Himanthalia elongata','Saccorhiza','Sabellaria alveolata','Phoca vitulina','Halichoerus grypus','Morus bassanus','Fratercula arctica','Eriophorum','Carex','Salix','Hydrocotyle','Osmeriformes','Anax','Pinna nobilis']
f=open(O+'m.jsonl','a')
ZZ={'Biarritz-Bidart':(43.36,43.50,-1.62,-1.53),'Hendaye-Socoa':(43.355,43.40,-1.80,-1.66),'Hondarribia':(43.32,43.40,-1.95,-1.78),'Zumaia':(43.28,43.32,-2.40,-2.20),'Landes':(43.6,44.3,-1.5,-1.24),'Arcachon':(44.5,44.8,-1.3,-1.15),'Oléron-Ré':(45.8,46.27,-1.6,-1.18),'Belle-Île':(47.27,47.41,-3.28,-3.04),'Quiberon':(47.46,47.60,-3.17,-3.08),'Crozon':(48.16,48.36,-4.75,-4.42),'Pointe du Raz':(47.95,48.12,-4.76,-4.5),'Ouessant':(48.42,48.48,-5.15,-5.0),'Granit rose':(48.8,48.87,-3.55,-3.35),'Cap Fréhel':(48.62,48.70,-2.40,-2.25),'Étretat':(49.68,49.75,.1,.3),'Cap Gris-Nez':(50.8,50.95,1.55,1.72),'Calanques':(43.19,43.24,5.35,5.6),'Porquerolles':(42.97,43.03,6.15,6.5),'Estérel':(43.40,43.48,6.82,6.95),'Banyuls':(42.43,42.55,3.05,3.18),'Scandola':(42.2,42.42,8.52,8.72),'Bonifacio':(41.36,41.45,9.1,9.28),'Cap Corse':(42.85,43.03,9.3,9.5)}
TX=[47126,48222,3]
for nz,(a1,a2,o1,o2) in ZZ.items():
  zone=dict(swlat=a1,nelat=a2,swlng=o1,nelng=o2);print(nz,flush=True)
  for t in TX:
    A=[]
    for pg in(1,2,3,4,5) if t==47126 else (1,2):
        try:time.sleep(1);R=S.get('https://api.inaturalist.org/v1/observations',params=dict(taxon_id=t,photos='true',photo_license='cc0,cc-by,cc-by-nc,cc-by-sa,cc-by-nc-sa',per_page=200,page=pg,order_by='votes',**zone),timeout=60).json()['results']
        except Exception:break
        for o in R:
            for p in o['photos'][:8]:
                if p['license_code'] and p['id'] not in vu:vu.add(p['id']);A.append([p['id'],p['url'].rsplit('.',1)[-1].split('?')[0],p['attribution'],p['license_code'],o['id'],o['taxon']['name'],o.get('place_guess') or '',o.get('location') or '0,0',o.get('observed_on'),o.get('faves_count',0),nz])
        if len(R)<200:break
    k=0
    with T(8) as e:
        for x,a in e.map(c.g,A):
            if a is None:continue
            p,b=note(a)
            if p>.3:k+=1;a.save(f'{O}ok/{x[0]}.jpg',quality=85);f.write(json.dumps(x+[round(p,3),b],ensure_ascii=False)+'\n')
    f.flush();print(t,len(A),k,time.strftime('%T'),flush=True)
print('FINI')
