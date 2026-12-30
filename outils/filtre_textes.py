"""Règles du carnet : pas de légendes, pas de cuisine (ne jamais dire qu'une espèce se mange), pas de chasse racontée.
Les phrases sur la protection, la toxicité et le braconnage comme menace restent."""
import json,glob,re
TIT=re.compile(r"^(Alimentation (humaine|animale)|Articles? connexes?|Consommation|Alimentaire|Artisanat|Chez l'être humain|Cueillette et consommation|Arts|Denrées alimentaires|Légendes?|Représentations?|Propriétés|Cuisine|Gastronomie|Utilisations?.*|Usages?.*|.*(culture|symbole|valeur symboli|la symboli|mythol|folklor|héraldi|philat|Bibliographie|Liens).*)$",re.I)
BON=re.compile(r"toxi|vénéneu|mortel|poison|intoxi|protég|protection|menac|interdi|déclin|non comestible|pas comestible|confon",re.I)
PH=re.compile(r"empaill|taxiderm|comestib|culinai|gastronom|cuisin(e |er|é|ière)|en cuisine|légende|symbole|valeur symboli|la symboli|héraldi|mytholog|folklor|consommé(e|s|es)? (par l'(homme|humain)|crue?s?|cuite?s?|en salade|comme|dans)|se (mange|consomme)|(goût|saveur)[^.]{0,60}(délici|excellent|apprécié|recherché|agréable)|agrémente|délicieuse|chair[^.]{0,60}(repoussante|tendre et|prisée|estimée|recherchée)|gibier|tableaux? de chasse|chassée? pour|est chassé|chasseurs|recette|bon à manger|appréciée? pour (sa|son|ses) (chair|viande|fruits?)",re.I)
co=lambda x:re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ý«])",x)
np=nt=0;ex=[]
for f in glob.glob('donnees/textes/*.json'):
    D=json.load(open(f))
    for k,t in D.items():
        if 'intro' not in t:continue
        for s in['intro']+list(t['p']):
            x=t['intro'] if s=='intro' else t['p'][s];o=[];saute=False
            for l in x.split('\n'):
                if l.startswith('== '):
                    saute=bool(TIT.match(l[3:].strip()));nt+=saute
                    if not saute:o.append(l)
                    continue
                if saute:continue
                g=[]
                for p in co(l):
                    if PH.search(p) and (s=='intro' and re.search(r' est une? | sont ',p[:160]) is None or s!='intro' or 1) and not(BON.search(p)):
                        np+=1;ex.append(p[:170])
                        if s=='intro' and not g and not o: # première phrase : on coupe seulement la fin fautive
                            m=PH.search(p);d=re.split(r"[,;:] (?=[^,;:]*$)",p[:m.start()]);g.append(d[0].rstrip(' ,;:')+'.') if len(d[0])>40 else None
                        continue
                    g.append(p)
                if g:o.append(' '.join(g))
            o=[l for i,l in enumerate(o) if not(l.startswith('== ') and (i+1==len(o) or o[i+1].startswith('== ')))]
            y='\n'.join(o)
            if s=='intro':t['intro']=y
            elif y.strip():t['p'][s]=y
            else:del t['p'][s]
        t['p']={a:b for a,b in t['p'].items() if b}
        if not t['intro']:
            t['intro']=next((v.split('\n')[-1][:600] for v in t['p'].values()),'')
    json.dump({k:t for k,t in D.items() if 'intro' not in t or t['intro']},open(f,'w'),ensure_ascii=False,separators=(',',':'))
print(np,'phrases',nt,'sections');import random;random.seed(4);print(*random.sample(ex,min(22,len(ex))),sep='\n- ')
