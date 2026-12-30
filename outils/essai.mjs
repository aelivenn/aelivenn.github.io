import {fiche,grille} from '../app/moteur.js';
const f=await fiche(+process.argv[2]); const p=f.photos||[];
console.log(f.l,'|',f.f,'|',f.lignee.map(a=>a.f||a.l).join(' > ')); console.log('photos',p.length,p.map(x=>x.c+(x.s?'/'+x.s:'')).join(', '));
console.log('sons',f.sons?.total,f.sons?.liste.length,f.sons?.liste.slice(0,3).map(s=>s.t+' '+s.n)); console.log('texte',f.texte&&[f.texte.titre,f.texte.intro.length,Object.fromEntries(Object.entries(f.texte.p).map(([k,v])=>[k,v.length]))]);
console.log('gbif',JSON.stringify(f.gbif)); console.log('statuts',JSON.stringify(f.statuts).slice(0,600)); console.log('chaine',JSON.stringify(f.chaine)?.slice(0,400)); console.log('manque',f.manque);
const c=await grille(f.gbif.k,4); console.log('grille',Object.keys(c).length,Object.entries(c).sort((a,b)=>b[1]-a[1]).slice(0,4).map(([k,n])=>[`lon ${(k%128)*2.8125-180} lat ${90-Math.floor(k/128)*2.8125}`,n]));
