import json,os,time,urllib.request as u,urllib.parse as q
src=open('/home/claude/travail/lieu/note.py').read().split("S=requests.Session();F=")[0]
Q=[('roseliere','Phragmites australis','a wide view of a reed bed beside water'),('dune','Ammophila arenaria,Calamagrostis arenaria','a wide view of sand dunes with grass by the sea'),('plage','Cakile maritima,Eryngium maritimum','a wide view of a sandy beach'),('garrigue','Quercus coccifera,Cistus albidus,Salvia rosmarinus','a wide view of dry mediterranean scrubland on limestone'),('lande','Calluna vulgaris,Ulex europaeus,Erica vagans','a wide view of heathland with purple heather and gorse'),('tourbiere','Eriophorum angustifolium,Sphagnum','a wide view of a peat bog'),('marais','Typha latifolia,Juncus effusus,Schoenoplectus lacustris','a wide view of a marsh with water and plants'),('mare','Nymphaea alba,Ranunculus aquatilis','a wide view of a pond'),('grotte','Rhinolophus,Rhaphidophoridae,Proteus anguinus','the inside of a cave'),('champ','Papaver rhoeas,Triticum aestivum,Cyanus segetum','a wide view of a crop field with flowers'),('boismort','Fomes fomentarius,Trametes versicolor,Fomitopsis pinicola','a fallen dead tree trunk in a forest'),('mur','Cymbalaria muralis,Asplenium ruta-muraria,Asplenium trichomanes','an old stone wall with small plants'),('falaise','Gyps fulvus,Ptyonoprogne rupestris,Falco peregrinus','a wide view of a high rocky cliff'),('eboulis','Linaria alpina,Oxyria digyna,Rupicapra','a wide view of a scree slope with rocks in the mountains'),('estran','Fucus vesiculosus,Fucus serratus,Mytilus','a wide view of a rocky seashore at low tide with seaweed'),('fond','Posidonia oceanica,Zostera marina','an underwater view of a seagrass meadow'),('recif','Acropora,Porites','an underwater view of a colourful coral reef'),('mangrove','Rhizophora mangle,Rhizophora stylosa,Avicennia marina','a wide view of a mangrove forest with roots in the water'),('savane','Vachellia tortilis,Adansonia digitata,Themeda triandra','a wide view of the african savanna with trees'),('desert','Carnegiea gigantea,Welwitschia mirabilis,Larrea tridentata','a wide view of a desert landscape'),('toundra','Cassiope tetragona,Betula nana,Eriophorum vaginatum','a wide view of arctic tundra'),('tropicale','Cecropia,Heliconia,Cyatheales','a wide view of the inside of a tropical rainforest'),('haie','Crataegus monogyna,Prunus spinosa,Sambucus nigra','a wide view of a hedgerow between green fields'),('prairie','Leucanthemum vulgare,Rhinanthus,Trifolium pratense','a wide view of a flowering meadow'),('jardin','Buddleja davidii,Lavandula,Hydrangea','a garden with flowers and a house'),('ville','Columba livia,Tilia,Platanus','a city park or street with trees'),('litiere','Fagus sylvatica,Quercus robur','a forest floor covered with dead leaves'),('steppe','Stipa,Artemisia tridentata','a wide view of a grassy steppe'),('glace','Phocidae,Ursus maritimus','a wide view of sea ice'),('sousecorce','Pinus sylvestris,Quercus petraea','a close view of tree bark'),('souspierres','Porcellio,Forficula','a pile of stones on the ground')]
exec(src.replace("P=['a bird nest","P0=['a bird nest").replace("for s in P+N:","P=[x[2] for x in Q]\nfor s in P+N:"))
N2=len(P);LIC='cc-by,cc-by-nc,cc0,cc-by-sa,cc-by-nc-sa';S=requests.Session()
def api(p,**k):
    for e in range(5):
        try:time.sleep(1.1);return json.load(u.urlopen(u.Request('https://api.inaturalist.org/v1/'+p+'?'+q.urlencode(k),headers={'User-Agent':'Aelivenn/1.0'}),timeout=60))
        except Exception:time.sleep(5)
def g(p):
    try:
        r=S.get(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{p[0]}/small.{p[1]}',timeout=30);return p,Image.open(io.BytesIO(r.content)).convert('RGB') if r.ok else None
    except Exception:return p,None
W=T(6);D=json.load(open('../lieu/mi.json')) if os.path.exists('../lieu/mi.json') else {}
for j,(n,tx,_) in enumerate(Q):
    if n in D:continue
    o=[]
    for t in tx.split(','):
        ph=[]
        for ob in api('observations',taxon_name=t,photo_license=LIC,per_page=120,order_by='votes',**({} if n in('recif','mangrove','savane','desert','toundra','tropicale','steppe','glace','grotte','fond') else {'place_id':97391}))['results']:
            for p in ob['photos'][:3]:
                if p.get('license_code'):ph.append([p['id'],p['url'].rsplit('.',1)[-1].split('?')[0],p['attribution'],p['license_code'],ob['id'],ob.get('place_guess')])
        for p,a in W.map(g,ph[:120]):
            if a is None:continue
            s=100*E@vis(a);z=np.exp(s-s.max());z/=z.sum();w=float(z[:N2].sum());o.append([w,float(s[j]+3*min(z[j],.3)),p]);
            if w>.7:a.thumbnail((240,240));a.save(f'../lieu/mi/{p[0]}.jpg',quality=80)
    o.sort(key=lambda x:-x[0]);o=[x for x in o if x[0]>.7];o.sort(key=lambda x:-x[1]);D[n]=[x[2] for x in o[:16]];json.dump(D,open('../lieu/mi.json','w'),ensure_ascii=False);print(n,len(o),flush=True)
print('fini')
