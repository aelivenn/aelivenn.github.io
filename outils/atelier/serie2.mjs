import {readFileSync} from 'fs';
const src=readFileSync('/home/claude/aelivenn.github.io/app/serie.js','utf8');
const R=JSON.parse(readFileSync('serie.json')),C=JSON.parse(readFileSync('/home/claude/aelivenn.github.io/donnees/catalogue.json')),E=new Map(C.e.map(r=>[r[0],r])),rang=e=>e[4].find(a=>C.a[a]?.[0]==='o')||e[4].at(-1);
const X=R.map(r=>r.i.map(i=>({v:i.v,l:i.l.map(([p,t])=>[p,E.get(t)]).filter(x=>x[1])})));let n=0;
for(const om of [.7,.55,.45])for(const cc of [.72,.76,.8])for(const br of [-.35,-.2,-.08]){
 const s=src.replace('a.om > .7 && b.om > .7',`a.om > ${om} && b.om > ${om}`).replace('c < .72',`c < ${cc}`).replace('m < -.35',`m < ${br}`);const {range}=await import('data:text/javascript,'+encodeURIComponent(s+'//'+n++));
 let coupe=0;X.forEach(x=>{if(Math.max(...range(x,rang))>0)coupe++});let q=7;const h=()=>(q=(q*16807)%2147483647)/2147483647;let ok=0,uni=0,t=0,pk=0,pt=0;
 for(let k=0;k<900;k++){const a=h()*X.length|0,b=h()*X.length|0;if(R[a].t===R[b].t)continue;const p=rang(E.get(R[a].t)||[0,'',0,0,[0]])===rang(E.get(R[b].t)||[0,'',0,0,[1]]),x=[...X[a].slice(0,2),...X[b].slice(0,2)],g=range(x,rang),v=[0,0,1,1].slice(2-X[a].slice(0,2).length);const y=new Set(g).size===2&&g.every((z,i)=>(z===g[0])===(v[i]===0));if(p){pt++;pk+=y}else{t++;ok+=y;uni+=new Set(g).size===1}}
 console.log(om,cc,br,'coupe à tort',(coupe/X.length*100).toFixed(1)+'%','séparé',(ok/t*100).toFixed(0)+'%','réuni',(uni/t*100).toFixed(0)+'%','proches',pk+'/'+pt)}
