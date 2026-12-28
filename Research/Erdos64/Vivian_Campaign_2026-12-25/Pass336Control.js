/* Pass 336 exact signed-cycle and locally colored forest controls. */
"use strict";
let seed=3360615;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
const assert=(x,m)=>{if(!x)throw Error(m||"assert")};
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
function cycleList(n,E){
 let adj=Array.from({length:n},()=>[]);E.forEach((e,i)=>{adj[e.x].push([e.y,i]);adj[e.y].push([e.x,i])});
 let C=new Map();for(let a=0;a<n;a++){function dfs(x,S,em,V,L){for(let [y,i] of adj[x]){if(em>>i&1)continue;if(y===a){if(em){let mask=em|1<<i;if(!C.has(mask))C.set(mask,{mask,V,edges:L.concat(i)})}}else if(y>a&&!(S>>y&1))dfs(y,S|1<<y,em|1<<i,V.concat(y),L.concat(i))}}dfs(a,1<<a,0,[a],[])}
 return [...C.values()]
}
function DSU(n){let p=Array.from({length:n},(_,i)=>i);function find(x){while(p[x]!==x)x=p[x];return x}return {find,merge(x,y){x=find(x);y=find(y);if(x===y)return false;p[y]=x;return true}}}
function audit(n,E,C){
 let F=DSU(n),g=Array.from({length:n},()=>[]),w=0;
 for(let e of E){if(e.a>0){assert(F.merge(e.x,e.y),"heavy cycle");w+=e.a+1}g[e.x].push([e.y,e.a>0?e.a:1]);g[e.y].push([e.x,e.a>0?e.a:1])}
 let roots=[...new Set(Array.from({length:n},(_,i)=>F.find(i)))],id=new Map(roots.map((x,i)=>[x,i])),groups=roots.map(x=>Array.from({length:n},(_,i)=>i).filter(i=>F.find(i)===x));
 let Q=[];for(let e of E)if(e.a<0){let x=id.get(F.find(e.x)),y=id.get(F.find(e.y));assert(x!==y,"light edge inside F component");Q.push({x,y,cx:e.x,cy:e.y})}
 assert(groups.length>1);
 let paths=0,contacts=0,par=0;let minA=Math.min(...E.filter(e=>e.a>0).map(e=>e.a));if(!Number.isFinite(minA))minA=1;
 for(let i=0;i<n;i++){
  let D=Array(n).fill(Infinity),cnt=Array(n).fill(0),done=new Set();D[i]=0;cnt[i]=1;
  for(let t=0;t<n;t++){let j=-1;for(let k=0;k<n;k++)if(!done.has(k)&&(j<0||D[k]<D[j]))j=k;if(j<0||!Number.isFinite(D[j]))break;done.add(j);for(let [k,c] of g[j]){let z=D[j]+c;if(z<D[k]){D[k]=z;cnt[k]=cnt[j]}else if(z===D[k])cnt[k]+=cnt[j]}}
  function heavy(x,seen,len){if(x!==i){assert(D[x]===len&&cnt[x]===1,"unique weighted geodesic");paths++}for(let e of E)if(e.a>0){let y=e.x===x?e.y:e.y===x?e.x:-1;if(y>=0&&!seen.has(y)){seen.add(y);heavy(y,seen,len+e.a);seen.delete(y)}}}
  heavy(i,new Set([i]),0)
  for(let T of groups)if(!T.includes(i)){let foot=E.filter(e=>e.a<0&&((e.x===i&&T.includes(e.y))||(e.y===i&&T.includes(e.x)))).map(e=>e.x===i?e.y:e.x);
    assert(foot.length<=2);if(foot.length===2)assert(E.some(e=>e.a===1&&((e.x===foot[0]&&e.y===foot[1])||(e.y===foot[0]&&e.x===foot[1]))));contacts++}
 }
 for(let i=0;i<groups.length;i++)for(let j=i+1;j<groups.length;j++){let pairs=Q.filter(e=>e.x===i&&e.y===j||e.x===j&&e.y===i);assert(pairs.length<=2);if(pairs.length===2){let p=pairs.map(e=>e.x===i?[e.cx,e.cy]:[e.cy,e.cx]);assert(p[0][0]===p[1][0]||p[0][1]===p[1][1]);par++}}
 let QC=cycleList(groups.length,Q),pc=0,blocks=DSU(Q.length);
 let split=[];
 function color(e,v){return e.x===v?e.cx:e.cy}
 function cusps(c,modified=false){let bad=0;for(let j=0;j<c.V.length;j++){let v=c.V[j],e=c.edges[j],f=c.edges[(j+c.edges.length-1)%c.edges.length];if(color(Q[e],v)===color(Q[f],v)&&!(modified&&groups[v].length===1))bad++}return bad}
 for(let c of QC){assert(cusps(c)>0,"locally proper cycle forbidden");for(let i=1;i<c.edges.length;i++)blocks.merge(c.edges[0],c.edges[i]);if(cusps(c,true)===0){pc++;let z=c.V.filter(v=>groups[v].length===1).length;assert(minA*(c.V.length-z)<c.V.length,"cusp price budget")}}
 let bmap=new Map();Q.forEach((e,i)=>{let b=blocks.find(i),arr=bmap.get(b)||[];arr.push(i);bmap.set(b,arr)});
 let bcount=0,weightedTests=0;
 for(let [_,I] of bmap){let S=new Set(I),V=[...new Set(I.flatMap(i=>[Q[i].x,Q[i].y]))],z=V.filter(v=>groups[v].length===1).length,cycles=QC.filter(c=>c.edges.every(i=>S.has(i)));
  assert(cycles.length>0,"quotient no bridge");
  for(let v of V)if(groups[v].length>1){let colors=new Set(I.filter(i=>Q[i].x===v||Q[i].y===v).map(i=>color(Q[i],v)));assert(colors.size>=2,"nontrivial tree not monochromatic in block")}
  assert(z>=1,"bare singleton in every block");
  let proper=cycles.filter(c=>cusps(c,true)===0);assert(proper.length>0,"recolored PC cycle");let girth=Math.min(...cycles.map(c=>c.V.length));
  assert(minA*(girth-z)<girth,"block girth budget");weightedTests++;bcount++
 }
 let z=groups.filter(x=>x.length===1).length;assert(z>=bcount,"singleton non-cut block count");
 let beta=E.length-n+1;assert(w<=E.length-(beta===1?1:2),"strict even-subgraph total");
 return {paths,contacts,par,pc,bcount,weightedTests,z}
}
let tested=0,valid=0,heavyValid=0,result={paths:0,contacts:0,par:0,pc:0,bcount:0,weightedTests:0,z:0},heavy2=0;
for(let i=0;i<6000;i++){let n=4+rnd(7),E=[];for(let j=0;j<n;j++)E.push({x:j,y:(j+1)%n,a:-1});for(let x=0;x<n;x++)for(let y=x+2;y<n;y++)if(!(x===0&&y===n-1)&&rnd(9)===0&&E.length<24)E.push({x,y,a:-1});
 for(let e of E)if(rnd(100)<(i%3===0?14:32))e.a=i%2===0?1+rnd(3):2+rnd(3);
 let C=cycleList(n,E);tested++;
 if(C.some(c=>c.edges.reduce((s,i)=>s+E[i].a,0)>=0))continue;
 valid++;if(E.some(e=>e.a>0)){heavyValid++;if(E.filter(e=>e.a>0).every(e=>e.a>=2))heavy2++}
 let r=audit(n,E,C);for(let k in result)result[k]+=r[k]
}
// Exact first-failure arithmetic: all body singleton intervals independently pass, hence serial word passes.
let sums=0,weightChecks=0;
for(let i=0;i<3000;i++){let den=2+rnd(20),num=1+rnd(den-1),k=1+rnd(9),z=rnd(k+2),W=0,exc=0,width=0;
 for(let j=0;j<k;j++){let m=10+rnd(200),e=1+Math.ceil(num*(m+1)/den);W+=m;exc+=e;width+=e;weightChecks++}
 let p=1+W-z;assert(den*(exc-1+z)>=num*p,"universal word singleton");sums++}
console.log(JSON.stringify({graphs:{tested,valid,heavyValid,heavy2,...result},arithmetic:{sums,weightChecks}},null,2));