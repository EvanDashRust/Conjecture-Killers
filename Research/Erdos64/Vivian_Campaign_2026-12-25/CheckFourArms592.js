// Actual-path classification controls. Synthetic graphs may contain squares
// and octagons; when a projection collides, verify the real forbidden cycle.
let seed=5921909;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}function ck(x,m){if(!x)throw Error(m);}
let total=0,extensions=0,untouched=0,classes=[0,0,0],alternative=0,collisions=0,loops=0,simpleProj=0,boundChecks=0;
function run(H,A,bank){
 function edge(u,v){return A[u].has(v);}
 function path(p){ck(new Set(p).size===p.length,"repeat path");for(let i=1;i<p.length;i++)ck(edge(p[i-1],p[i]),"nonphysical edge");}
 for(let {h,u,v} of bank){ck(H.has(h)&&!H.has(u)&&!H.has(v)&&A[u].size===3,"bank premise");path([h,u,v]);}
 let Z=new Set(),packed=[];
 for(let {h,u,v} of bank){
  if(Z.has(u)||Z.has(v))continue;
  let chosen;
  for(let w of A[v]){if(H.has(w)||Z.has(w)||w===u)continue;
   for(let x of A[w])if(!H.has(x)&&!Z.has(x)&&![u,v,w].includes(x)){chosen=[h,u,v,w,x];break;}
   if(chosen)break;
  }
  if(chosen){path(chosen);packed.push(chosen);for(let x of chosen.slice(1))Z.add(x);}
 }
 let H2=new Set([...H,...Z]),R=bank.filter(({u,v})=>!H2.has(u)&&!H2.has(v)),U=new Set(R.map(x=>x.u)),V=new Set(R.map(x=>x.v));
 let groups=[[],[],[]],triangleFailures=0;
 function square(p){path(p.slice(0,-1));ck(p[0]===p.at(-1)&&p.length===5&&edge(p[3],p[0]),"square");loops++;}
 for(let {h,u,v} of R){
  ck(A[v].size>=3,"degree");for(let w of A[v])if(!H2.has(w)&&w!==u)for(let x of A[w])ck(H2.has(x)||[v,u,w].includes(x),"not maximal");
  let hubs=[...A[v]].filter(x=>H2.has(x));
  if(hubs.length>=2){groups[0].push([hubs[0],v,hubs[1]]);continue;}
  let w=[...A[v]].find(x=>!H2.has(x)&&x!==u);ck(w!==undefined,"no next neighbor");
  function checkOutside(w){ck(!U.has(w)&&!V.has(w)&&!H2.has(w),"w intersects untouched arm");ck(A[w].size>=3,"outside degree");}
  checkOutside(w);let wh=[...A[w]].filter(x=>H2.has(x));
  if(wh.length>=2){groups[1].push([wh[0],w,wh[1]]);continue;}
  ck(edge(w,u)&&wh.length===1,"not triangle");
  let ww=[...A[v]].find(x=>!H2.has(x)&&x!==u&&x!==w);
  if(ww!==undefined){checkOutside(ww);let hh=[...A[ww]].filter(x=>H2.has(x));ck(hh.length>=2,"second low neighbor");groups[1].push([hh[0],ww,hh[1]]);alternative++;continue;}
  ck(hubs.length===1,"no third incidence");
  let b=hubs[0],c=wh[0];
  if(h===b){square([h,u,w,v,h]);triangleFailures++;continue;}
  if(h===c){square([h,u,v,w,h]);triangleFailures++;continue;}
  if(b===c){square([b,v,u,w,b]);triangleFailures++;continue;}
  groups[2].push([h,u,v,w,c]);
 }
 let allInterior=new Set(),sum=0,good=true;
 for(let i=0;i<groups.length;i++){
  let pairs=new Map();
  for(let p of groups[i]){
   path(p);ck(H2.has(p[0])&&H2.has(p.at(-1))&&p[0]!==p.at(-1),"terminal class");
   for(let x of p.slice(1,-1)){ck(!H2.has(x)&&!allInterior.has(x),"link conflict");allInterior.add(x);}
   let key=[p[0],p.at(-1)].sort((a,b)=>a-b).join(","),other=pairs.get(key);
   if(other){if(other[0]!==p[0])other=other.slice().reverse();let cycle=[...p,...other.slice(1,-1).reverse()];path(cycle);ck(edge(cycle.at(-1),cycle[0])&&cycle.length===2*(p.length-1),"collision cycle");collisions++;good=false;}else pairs.set(key,p);
  }
  if(pairs.size===groups[i].length)simpleProj++;
  if(groups[i].length>2*H2.size)good=false;
  classes[i]+=groups[i].length;sum+=groups[i].length;
 }
 ck(sum+triangleFailures===R.length,"partition");ck(bank.length-R.length<=Z.size,"lost bank");
 if(good&&!triangleFailures){ck(bank.length<=28*packed.length+6*H.size,"linear extension");boundChecks++;}
 total++;extensions+=packed.length;untouched+=R.length;
}
function graph(n){return Array.from({length:n},()=>new Set());}
function add(A,u,v){if(u!==v){A[u].add(v);A[v].add(u);}}
for(let trial=0;trial<1000;trial++){
 let h=3+rnd(5),f=10+rnd(25),n=h+3*f+8,A=graph(n),H=new Set(Array.from({length:h},(_,i)=>i)),bank=[];
 for(let i=0;i<f;i++){let u=h+3*i,v=u+1,w=u+2,hub=rnd(h);bank.push({h:hub,u,v});add(A,hub,u);add(A,u,v);add(A,u,w);}
 const Us=new Set(bank.map(x=>x.u));
 for(let i=0;i<n;i++)if(!H.has(i)&&!Us.has(i))while(A[i].size<3){let j=rnd(n);if(j!==i&&!Us.has(j))add(A,i,j);}
 run(H,A,bank);
}
for(let trial=0;trial<500;trial++){
 let h=3+rnd(4),f=6+rnd(18),n=h+4*f,A=graph(n),H=new Set(Array.from({length:h},(_,i)=>i)),bank=[];
 for(let i=0;i<f;i++){
  let u=h+4*i,v=u+1,w=u+2,x=u+3,j=rnd(h),a=(j+1)%h,b=(j+2)%h;
  bank.push({h:j,u,v});add(A,j,u);add(A,u,v);let mode=rnd(4);
  if(mode===0){add(A,u,w);add(A,v,a);add(A,v,b);add(A,w,x);add(A,w,a);add(A,x,j);add(A,x,b);}
  if(mode===1){add(A,u,x);add(A,v,w);add(A,v,a);add(A,w,j);add(A,w,b);add(A,x,a);add(A,x,b);}
  if(mode===2){add(A,u,w);add(A,v,w);add(A,v,a);add(A,w,b);add(A,x,j);add(A,x,a);add(A,x,b);}
  if(mode===3){add(A,u,w);add(A,v,w);add(A,v,x);add(A,w,b);add(A,x,j);add(A,x,a);}
 }
 run(H,A,bank);
}
console.log(JSON.stringify({total,extensions,untouched,classes,alternative,collisions,loops,simpleProj,boundChecks}));