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
    w,h=a.size;m=min(w,h);a=a.crop(((w-m)//2,(h-m)//2,(w+m)//2,(h+m)//2)).resize((224,224),c.Image.BICUBIC);v=c.ses.run(['image_embeds'],{'pixel_values':((np.asarray(a,'f4')/255-c.mu)/c.sd).transpose(2,0,1)[None]})[0][0];v/=np.linalg.norm(v);z=100*E@v;p=np.exp(z-z.max());p/=p.sum();return float(p[:len(B)].sum()),int(p[:len(B)].argmax())
O='/home/claude/travail/eaux/';os.makedirs(O+'ok',exist_ok=True);S=requests.Session();vu=set()
TX=['Nymphaea alba','Nuphar lutea','Phragmites australis','Typha','Menyanthes trifoliata','Schoenoplectus','Potamogeton','Ranunculus aquatilis','Calotriton asper','Rana temporaria','Cinclus cinclus','Lutra lutra','Alnus glutinosa','Osmunda regalis','Crithmum maritimum','Armeria maritima','Fucus','Laminaria','Ascophyllum','Ammophila arenaria','Eryngium maritimum','Tamarix','Limonium','Salicornia','Patella','Velella velella','Larus','Phalacrocorax','Cetacea','Isoetes','Salmo trutta','Castor fiber','Podiceps cristatus','Cygnus olor','Ardea cinerea','Pinguinus','Myriophyllum','Trapa natans','Hippuris vulgaris','Lobelia dortmanna','Posidonia oceanica','Zostera','Himanthalia elongata','Saccorhiza','Sabellaria alveolata','Phoca vitulina','Halichoerus grypus','Morus bassanus','Fratercula arctica','Eriophorum','Carex','Salix','Hydrocotyle','Osmeriformes','Anax','Pinna nobilis']
f=open(O+'c.jsonl','a')
for zone in({'place_id':6753},{'nelat':43.6,'nelng':0.5,'swlat':42.5,'swlng':-2.5}):
  for t in TX:
    A=[]
    for pg in(1,2):
        try:time.sleep(1);R=S.get('https://api.inaturalist.org/v1/observations',params=dict(taxon_name=t,photos='true',photo_license='cc0,cc-by,cc-by-nc,cc-by-sa,cc-by-nc-sa',per_page=200,page=pg,order_by='votes' if pg==1 else 'random',**zone),timeout=60).json()['results']
        except Exception:break
        for o in R:
            for p in o['photos'][:8]:
                if p['license_code'] and p['id'] not in vu:vu.add(p['id']);A.append([p['id'],p['url'].rsplit('.',1)[-1].split('?')[0],p['attribution'],p['license_code'],o['id'],o['taxon']['name'],o.get('place_guess') or '',o.get('location') or '0,0',o.get('observed_on'),o.get('faves_count',0)])
        if len(R)<200:break
    k=0
    with T(8) as e:
        for x,a in e.map(c.g,A):
            if a is None:continue
            p,b=note(a)
            if p>.6:k+=1;a.save(f'{O}ok/{x[0]}.jpg',quality=85);f.write(json.dumps(x+[round(p,3),b],ensure_ascii=False)+'\n')
    f.flush();print(t,len(A),k,time.strftime('%T'),flush=True)
print('FINI')
