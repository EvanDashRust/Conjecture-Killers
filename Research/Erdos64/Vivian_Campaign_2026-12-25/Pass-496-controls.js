// Pass 496 arithmetic and exact series/parallel geometry controls.
const assert=(ok,m)=>{if(!ok)throw Error(m)};
let seed=496;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let metrics=0, cases=[0,0,0],mixed=0;
for(let q=0;q<6500;q++){
 const m=2+rnd(65), adj=Array.from({length:m},()=>[]);
 function edge(a,b){if(a!==b&&!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}}
 for(let i=1;i<m;i++)edge(i,rnd(i));
 for(let k=0;k<rnd(m);k++)edge(rnd(m),rnd(m));
 const D=adj.map((_,i)=>{const d=Array(m).fill(-1),v=[i];d[i]=0;for(let k=0;k<v.length;k++)for(let z of adj[v[k]])if(d[z]<0){d[z]=d[v[k]]+1;v.push(z)}return d});
 const C=2+rnd(15), div=1+rnd(5); // delta=1/div
 let good=[],bad=[];
 for(let i=0;i<m;i++){
  if(rnd(3)===0)continue;
  if(rnd(3)===0){bad.push({i,p:1+rnd(50)});continue}
  const e=rnd(2*C+24)-C+1;
  if(good.every(x=>e+x.e<=D[i][x.i]-3)){
   const p=1+rnd((e+C)*div);good.push({i,e,p});}
 }
 // Mixed inequalities: enlarge bad price if necessary; hypothetical metric ledger only.
 for(let v of bad)for(let x of good)v.p=Math.max(v.p,x.e-D[x.i][v.i]+3);
 if(good.length+bad.length<2)continue;
 let P=bad.reduce((s,x)=>s+x.p,0), positive=good.filter(x=>x.e>=0);
 cases[Math.min(2,positive.length)]++;
 const S=positive.reduce((s,x)=>s+x.e,0);
 assert(S<=m+C+P,"positive surplus ledger");
 if(positive.length>=2){let taken=new Set();for(let x of positive){
  const ball=D[x.i].map((d,i)=>d<=x.e?i:-1).filter(i=>i>=0);
  assert(ball.length>=x.e+1,"geodesic size");
  for(let i of ball){assert(!taken.has(i),"metric overlap");taken.add(i)}
 }assert(S+positive.length<=m,"metric sum")}
 if(positive.length===1&&good.length===1&&bad.length){const x=positive[0],j=bad[0];assert(x.e<=D[x.i][j.i]+j.p-3,"mixed singleton");mixed++}
 const goodP=good.reduce((s,x)=>s+x.p,0);
 assert(goodP<=(C*good.length+m+C+P)*div,"good price bill");
 let armTotal=2*m+2*(goodP+P);
 assert(armTotal<=(2+2*(C+1)*div)*m+2*C*div+2*(1+div)*P,"arm ledger");metrics++;
}
// Exact binary SP fixtures with actual unit edges; no claim of dyadic exclusion.
let fixtures=0,paths=0,maxOrder=0,maxLongest=0;
for(let q=0;q<1100;q++){
 const d=1+rnd(13),adj=[[],[]];const node=()=>{adj.push([]);return adj.length-1};
 function edge(a,b){assert(!adj[a].includes(b),"duplicate");adj[a].push(b);adj[b].push(a)}
 function make(a,b,len,depth){
  if(len===1){edge(a,b);return}
  if(len>=3&&depth<3&&rnd(3)===0){
   for(let z=0;z<2;z++){const x=node(),y=node();edge(a,x);make(x,y,len-2,depth+1);edge(y,b)}
  }else{let k=1+rnd(len-1),x=node();make(a,x,k,depth);make(x,b,len-k,depth)}
 }
 make(0,1,d,0);
 let visits=0,longest=0,term=0,complete=true;
 let used=Array(adj.length).fill(false);used[0]=true;
 function dfs(a,l){
  if(++visits>200000){complete=false;return}
  assert(l<=d*d,"quadratic rooted length");longest=Math.max(longest,l);
  if(a===1){assert(l===d,"exact terminal length");term++}
  for(let b of adj[a])if(!used[b]&&complete){used[b]=true;dfs(b,l+1);used[b]=false}
 }
 dfs(0,0);
 if(complete){assert(term>0,"missing terminal");fixtures++;paths+=visits;maxOrder=Math.max(maxOrder,adj.length);maxLongest=Math.max(maxLongest,longest)}
}
console.log("Metric/price ledgers: "+metrics+"; positive-mark counts 0/1/at least 2: "+cases.join("/"));
console.log("Mixed singleton ledgers: "+mixed);
console.log("Exact series/parallel fixtures complete: "+fixtures+"; rooted paths/prefixes "+paths+"; max order "+maxOrder+"; max rooted length "+maxLongest);
console.log("All controls passed. These are finite arithmetic/geometry fixtures, not graph-level Lean or inherited theorem verification.");
