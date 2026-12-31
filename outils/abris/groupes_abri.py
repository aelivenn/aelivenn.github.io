import json
w=lambda n:[f'Wikipédia, {n}',f'https://fr.wikipedia.org/wiki/{n}']
AR=['Faune-PACA, clé des araignées','https://cdnfiles1.biolovision.net/www.faune-paca.org/userfiles/Araignes/dossierBfaunePACAFD2017-05-06.pdf'];DR=['Note biodiversité « araignées », DRAAF Hauts-de-France','https://draaf.hauts-de-france.agriculture.gouv.fr/IMG/pdf/note_biodiversite_araignees.pdf'];EV=['Espace pour la vie, Montréal, les trichoptères','https://espacepourlavie.ca/node/4077'];CL=['Clé de terrain des araignées, Drouard, 2015','https://geb.ffspeleo.fr/IMG/pdf/araignees-cle_de_terrain-drouard_2015.pdf']
G={'Formicidae':('terrier','Fourmilière','Une colonie de quelques dizaines à des millions de fourmis.',w('Formicidae')),
'Myrmeleontidae':('sol','Entonnoir de sable','Chez certaines espèces, la larve creuse un entonnoir et attend sa proie au fond.',w('Myrmeleontidae')),
'Cynipidae':('plante','Une galle','La larve grandit dans une boule que la plante fabrique autour d’elle.',w('Cynipidae')),
'Cecidomyiidae':('plante','Une galle','La larve fait gonfler la plante et vit dedans.',w('Cecidomyiidae')),
'Nepticulidae':('plante','Dans l’épaisseur d’une feuille','La chenille y creuse son chemin. On voit sa trace sur la feuille.',w('Nepticulidae')),
'Sesiidae':('arbre','Galeries dans la plante','La chenille creuse dans les racines, les tiges ou le tronc, pendant un à quatre ans.',w('Sesiidae')),
'Pompilidae':('terrier','Terrier au sol','La femelle y dépose une araignée pour nourrir sa larve.',w('Pompilidae')),
'Ptinidae':('arbre','Galeries dans le bois','C’est la larve qui les creuse.',w('Ptinidae')),
'Coccinellidae':('sol','Cachette pour l’hiver','Sous une pierre, une écorce, dans une vieille souche ou de la mousse.',w('Coccinellidae')),
'Psychidae':('fourreau','Un fourreau qu’elle porte','La chenille le tisse avec de la soie et des débris, et se déplace avec.',w('Psychidae')),
'Cerambycidae':('arbre','Dans le bois','La larve vit dans le bois mort ou mourant, parfois vivant.',w('Cerambycidae')),
'Cicadidae':('terrier','Sous terre, puis dans l’arbre','La larve reste enfouie de 10 mois à plusieurs années.',w('Cicadidae')),
'Geotrupidae':('terrier','Galeries sous terre','Il y descend des crottes pour nourrir ses larves.',w('Geotrupidae')),
'Tortricidae':('plante','Une feuille enroulée','Beaucoup de chenilles roulent une feuille avec leur soie.',w('Tortricidae')),
'Trichoptera':('fourreau','Un fourreau, sous l’eau','Beaucoup de larves se construisent un étui avec ce qu’elles trouvent.',EV),
'Phryganeidae':('fourreau','Un fourreau, sous l’eau','La larve colle des petits morceaux de plantes autour d’elle.',w('Phryganeidae')),
'Araneidae':('toile','Une toile ronde','En forme de roue, avec des rayons et une spirale collante.',CL),'Tetragnathidae':('toile','Une toile ronde','En forme de roue, avec des rayons et une spirale collante.',CL),'Uloboridae':('toile','Une toile ronde','En forme de roue, avec des rayons.',CL),
'Agelenidae':('toile','Une nappe avec un entonnoir','Elle se cache dans un tube de soie, qui descend dans l’herbe, un mur ou une écorce.',AR),
'Linyphiidae':('toile','Une petite nappe','L’araignée se tient dessous.',AR),
'Theridiidae':('toile','Une toile irrégulière','Parfois avec un petit abri au-dessus.',w('Theridiidae')),
'Lycosidae':('aucun','Pas de toile pour chasser','Elle poursuit ses proies au sol ou dans les plantes.',DR),'Salticidae':('aucun','Pas de toile pour chasser','Elle repère sa proie à l’œil, puis elle saute.',DR),'Thomisidae':('aucun','Pas de toile pour chasser','Elle attend sans bouger, souvent sur une fleur.',DR),'Philodromidae':('aucun','Pas de toile pour chasser','Elle attend sans bouger qu’une proie passe.',DR)}
MER=['Delphinidae','Phocoenidae','Balaenopteridae','Balaenidae','Eschrichtiidae','Physeteridae','Ziphiidae','Kogiidae']
for f in MER:G[f]=('eau','Aucun abri','Elle vit, dort et met bas en pleine mer.' if f[0] in'BE' else 'Il vit, dort et met bas en pleine mer.',w('Cetacea'))
D='/home/claude/aelivenn.github.io/donnees/';A={**json.load(open(D+'monde.json'))['a'],**json.load(open(D+'catalogue.json'))['a']};N={v[1]:k for k,v in A.items()}
GA={N[n]:v for n,v in G.items() if n in N}
if __name__=='__main__':print(len(GA),[n for n in G if n not in N])
