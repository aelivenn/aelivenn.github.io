# Carrousel : lacs, rivières, mer, mammifères, insectes, et de rares coraux. Écrit outils/paysages-choix.json et accueil-betes.json, puis lancer outils/paysages.py
import json,re
R='/home/claude/aelivenn.github.io/';C=json.load(open(R+'donnees/catalogue.json'));W=json.load(open(R+'donnees/monde.json'));P=json.load(open(R+'outils/paysages-choix.json'));B=json.load(open(R+'outils/accueil-betes.json'))
S=json.load(open('eaux/choix.json'));Q=json.load(open('beau/cb.json'));X={}
NOM={'416196298':'Lac de haute montagne, Capcir','416196362':'Lac de haute montagne, Capcir','417599899':'Lac à Formiguères, Pyrénées catalanes','752380457':'Étang à Le Port, Ariège','299700861':'Mare en Côtes-d’Armor','184343473':'Lac à Orto, Corse','116716917':'Nénuphars à Orto, Corse','550845827':'Lac à Rochesson, Vosges','564951051':'Nénuphars au Teich, bassin d’Arcachon','404986717':'Nénuphars à Bellefontaine, Jura','457853089':'Étang à Philippsbourg, Vosges du Nord','8594567':'Étang de la Brenne','8594564':'Étang de la Brenne','8594466':'Étang de la Brenne','287575676':'Nénuphars à Rennes','582140286':'Étang de la Somme à Éclusier-Vaux','215927942':'Étang en Haute-Saône','334330726':'La Rance au Lyvet','768260987':'Soir sur l’étang de Gruissan','654691351':'Lac du Mont-Cenis','483880797':'La Rance à Saint-Hélen','756677434':'L’Aube à Bar-sur-Aube','167583895':'Torrent à Allos','617279322':'Gave d’Aspe à Accous','402123681':'Rivière en Provence','366432151':'Cascade à Monnetier-Mornex','753754239':'Rivière au Faouët, Bretagne','610709111':'Cascade à Montdardier, Cévennes','217898635':'Rivière à Corte, Corse','708970083':'Gave de Pau à Boô-Silhen','5368669':'Torrent à Ogliastro, Corse'}
def lieu_ok(k):return NOM[k]
RIV={'334330726','483880797','756677434','167583895','617279322','402123681','366432151','753754239','610709111','217898635','708970083','5368669'}
for k,x in S.items():X[k]=x[:9];P[k]=['hpea',50,50,NOM[k],'r' if k in RIV else 'l']
O={}
for l in open('pays/obs.jsonl'):
    try:x=json.loads(l);O[x[0]]=x
    except:pass
for n,c in ((2,'o'),(5,'o'),(17,'o'),(41,'o'),(42,'o'),(104,'o'),(122,'o'),(134,'l'),(139,'l'),(140,'l'),(155,'l'),(166,'l'),(215,'r'),(217,'r'),(195,'r')):P[str(Q[n-1][0])]=['hpea',50,50,None,c]
json.dump(list(X.values()),open(R+'outils/paysages-eau.json','w'),ensure_ascii=False)
K={}
import glob
for p in glob.glob(R+'donnees/fiches/[0-9]*.json'):
    for x in json.load(open(p))['photos']:K[x['i']]=(x['e'],x['q'],x['k'])
for r in C['e']:
    if r[9]:K[r[9][0]]=(r[9][1],r[9][2],C['k'][r[9][3]])
A=json.load(open('beau/ca.json'));INS=[1,2,3,4,5,6,9,11,13,14,15,16,19,21,22,27,29,31,33,35,36,37,42,43,46,47,49,50,52,56,57,58,59,62,65,66,67,71,72,76,87,89,92,95,101,106,111,113,119,126,127,128];MAM=[141,142,143,144,145,146,147,148,149,150,152,153,157,159,160,161,164,165,166,167,168,170,171,172,173,174,175,177,178,180,181,183,184,185,186,187,190,191,194,195,196,200,201,209,212,213,214,220,229,230,235,238,245,246,250,257]
for n in INS+MAM:
    a=A[n-1];e,q,k=K[a[0]];B[str(a[0])]=['h' if n in(145,148,235,257) else 'hpea',a[3],e,q,k]
m={r[1]:r for r in W['e']}
for n in('Corynactis viridis','Parazoanthus axinellae','Corallium rubrum','Paramuricea clavata','Actinia fragacea','Anthopleura sola','Eunicella cavolini','Cerianthus membranaceus','Cylista elegans','Gorgonia ventalina','Acropora palmata','Entacmaea quadricolor'):
    r=m.get(n)
    if r and r[7]:B[str(r[7][0])]=['hpea',r[0],r[7][1],r[7][2],C['k'][r[7][3]] if r[7][3]<len(C['k']) else 'cc-by-nc','x']
json.dump(P,open(R+'outils/paysages-choix.json','w'),ensure_ascii=False);json.dump(B,open(R+'outils/accueil-betes.json','w'),ensure_ascii=False);print(len(P),len(B),C['k'])
