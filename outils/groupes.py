"""Range les espèces des Pyrénées-Atlantiques dans des groupes simples (petits oiseaux des jardins, rapaces diurnes…)."""
import json,collections
K=json.load(open('donnees/catalogue.json'));A=K['a']
JARDIN='Paridae Aegithalidae Passeridae Prunellidae Troglodytidae Sittidae Certhiidae Regulidae Sturnidae Fringillidae Turdidae'
G=[('Aves','jardins','Petits oiseaux des jardins',JARDIN,'Erithacus rubecula|Phoenicurus ochruros|Sylvia atricapilla|Leiothrix lutea'),
('Aves','rapaces-jour','Rapaces diurnes','Accipitriformes Falconiformes',''),('Aves','rapaces-nuit','Rapaces nocturnes','Strigiformes',''),
('Aves','pics','Pics, huppe, martin-pêcheur et coucou','Piciformes Bucerotiformes Coraciiformes Cuculiformes',''),
('Aves','hirondelles','Hirondelles, martinets et engoulevents','Hirundinidae Apodidae Caprimulgidae Apodiformes Caprimulgiformes',''),
('Aves','corvides','Corbeaux, pies et geais','Corvidae',''),('Aves','fauvettes','Fauvettes, pouillots et gobemouches','Sylviidae Phylloscopidae Acrocephalidae Locustellidae Cettiidae Scotocercidae Cisticolidae Muscicapidae Leiothrichidae Oriolidae',''),
('Aves','champs','Alouettes, bergeronnettes et bruants','Alaudidae Motacillidae Emberizidae Laniidae Calcariidae',''),
('Aves','herons','Hérons, cigognes et grues','Ardeidae Ciconiidae Threskiornithidae Gruidae',''),('Aves','canards','Canards, cygnes, grèbes et foulques','Anseriformes Podicipediformes Rallidae Gaviiformes',''),
('Aves','mer','Goélands, cormorans et oiseaux du large','Laridae Alcidae Sulidae Phalacrocoracidae Procellariiformes Stercorariidae',''),('Aves','limicoles','Petits échassiers des rivages','Charadriiformes',''),
('Aves','pigeons','Pigeons, perdrix et faisans','Columbiformes Galliformes',''),('Aves','oiseaux-autres','Cincle et autres oiseaux','',''),
('Mammalia','ongules','Cerfs, chevreuils, isards et sangliers','Cervidae Bovidae Suidae',''),('Mammalia','carnivores','Renards, martres, genettes et ours','Carnivora',''),('Mammalia','rongeurs','Écureuils, marmottes et petits rongeurs','Rodentia',''),
('Mammalia','lievres','Lièvres et lapins','Lagomorpha',''),('Mammalia','insectivores','Hérissons, taupes et musaraignes','Eulipotyphla Erinaceidae Talpidae Soricidae',''),('Mammalia','chauves-souris','Chauves-souris','Chiroptera',''),('Mammalia','mammiferes-autres','Dauphins','',''),
('Reptilia','serpents','Serpents','Colubridae Natricidae Viperidae',''),('Reptilia','tortues','Tortues','Testudines',''),('Reptilia','lezards','Lézards, geckos et orvet','',''),
('Amphibia','grenouilles','Grenouilles, crapauds et rainettes','Anura',''),('Amphibia','tritons','Salamandres et tritons','',''),
('Insecta','papillons-jour','Papillons de jour','Papilionidae Pieridae Nymphalidae Lycaenidae Hesperiidae Riodinidae',''),('Insecta','papillons-nuit','Papillons de nuit','Lepidoptera',''),('Insecta','libellules','Libellules et demoiselles','Odonata',''),
('Insecta','coleopteres','Scarabées, coccinelles et longicornes','Coleoptera',''),('Insecta','hymenopteres','Abeilles, guêpes et fourmis','Hymenoptera',''),('Insecta','orthopteres','Criquets, sauterelles et grillons','Orthoptera',''),('Insecta','punaises','Punaises, cigales et pucerons','Hemiptera',''),('Insecta','mouches','Mouches, syrphes et moustiques','Diptera',''),('Insecta','insectes-autres','Mantes, perce-oreilles et autres','',''),
('Arachnida','araignees','Araignées','Araneae',''),('Arachnida','faucheux','Faucheux','Opiliones',''),('Arachnida','acariens','Tiques, acariens et scorpions','',''),
('Plantae','orchidees','Orchidées','Orchidaceae',''),('Plantae','arbres','Arbres et grands arbustes','Fagaceae Betulaceae Pinaceae Cupressaceae Taxaceae Salicaceae Ulmaceae Juglandaceae Platanaceae Moraceae Aquifoliaceae Buxaceae Lauraceae Cornaceae Simaroubaceae Tamaricaceae','Acer|Fraxinus|Tilia|Aesculus|Robinia|Prunus|Malus|Pyrus|Sorbus|Crataegus|Sambucus|Olea|Ligustrum|Arbutus|Gleditsia|Eucalyptus|Magnolia|Liriodendron|Catalpa|Ficus|Rhamnus|Frangula|Euonymus|Viburnum|Amelanchier|Cotoneaster|Pittosporum|Elaeagnus|Liquidambar|Styphnolobium|Cercis|Albizia|Acacia|Torminalis|Aria'),
('Plantae','fougeres','Fougères, prêles et lycopodes','Polypodiopsida Lycopodiopsida Equisetaceae',''),('Plantae','mousses','Mousses et hépatiques','Bryophyta Marchantiophyta Anthocerotophyta',''),('Plantae','graminees','Graminées, joncs et laîches','Poaceae Cyperaceae Juncaceae Typhaceae',''),
('Plantae','composees','Marguerites, chardons et pissenlits','Asteraceae',''),('Plantae','labiees','Menthes, thyms et sauges','Lamiaceae',''),('Plantae','legumineuses','Trèfles, genêts et vesces','Fabaceae',''),('Plantae','montagne-rose','Bruyères, myrtilles et rhododendrons','Ericaceae',''),('Plantae','fleurs','Autres fleurs sauvages','',''),
('Fungi','lichens','Lichens','Lecanoromycetes Arthoniomycetes Candelariomycetes Lichinomycetes Peltigerales',''),('Fungi','chapeaux','Champignons à chapeau','Agaricales Boletales Russulales Gomphidiales',''),('Fungi','polypores','Polypores et champignons du bois','Polyporales Hymenochaetales Gloeophyllales Corticiales Thelephorales',''),('Fungi','coupes','Pézizes, morilles et petites coupes','Pezizomycetes Leotiomycetes Orbiliomycetes',''),('Fungi','champignons-autres','Chanterelles, clavaires et autres','',''),
('Mollusca','mollusques','Escargots et limaces','',''),('Animalia','sol','Mille-pattes, cloportes et vers de terre','',''),('Protozoa','blobs','Myxomycètes, dont les blobs','','')]
OTE={'Capra hircus','Equus caballus','Equus asinus','Ovis aries','Bos taurus','Canis familiaris','Felis catus','Gallus gallus','Anser cygnoides','Pavo cristatus','Numida meleagris','Syrmaticus reevesii','Geopelia cuneata','Melopsittacus undulatus','Zea mays','Cairina moschata','Testudo graeca','Pelomedusa variabilis','Cygnus atratus'}
PLUS={'Athene noctua','Otus scops','Bubo bubo','Aegolius funereus'} # nichent dans le 64, mais iNaturalist cache leurs lieux pour les protéger
E={};n=collections.Counter();ex=collections.defaultdict(list)
for r in K['e']:
    if (not r[6] and r[1] not in PLUS) or r[1] in OTE:continue
    N={A[str(a)][1] for a in r[4]};g=K['g'][r[3]];ge=r[1].split(' ')[0]
    for k,(gg,kid,t,tax,esp) in enumerate(G):
        if gg!=g:continue
        es=esp.split('|') if esp else []
        if (not tax and not esp) or N&set(tax.split()) or r[1] in es or ge in es:E[r[0]]=k;n[k]+=1;ex[k].append(r[2] or r[1]);break
json.dump({'g':[[g,i,t] for g,i,t,_,_ in G],'e':E,'ote':[r[0] for r in K['e'] if r[1] in OTE]},open('donnees/groupes.json','w'),ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':
    for k,x in enumerate(G):print(n[k],x[2],'|',', '.join(ex[k][:5]))
