/* Pass 334: template catalogue, witness compression and independent controls.\n   Run node Pass334Control.js or node Pass334Control.js --basis */
"use strict";

const assert=(x,m)=>{if(!x)throw Error(m||"assert")};
const pow=x=>x>=4&&Number.isInteger(Math.log2(x));
const uniq=a=>[...new Set(a)].sort((a,b)=>a-b);
const add=(a,b)=>uniq(a.flatMap(x=>b.map(y=>x+y)));
function topologyCycles(n,E){
 let g=Array.from({length:n},()=>[]);E.forEach((e,i)=>{g[e.a].push([e.b,i]);g[e.b].push([e.a,i])});
 let v=new Set();
 for(let a=0;a<n;a++){
  function dfs(x,seen,mask){for(let [y,j] of g[x]){if(mask>>j&1)continue;if(y===a){if(mask)v.add(mask|1<<j)}else if(y>a&&!(seen>>y&1))dfs(y,seen|1<<y,mask|1<<j)}}
  dfs(a,1<<a,0)
 }
 return [...v].sort((a,b)=>a-b)
}
function catalogue(maxA,maxH){
 let out=new Map(),stats={bases:0,eligible:0,subdivided:0,pureReject:0,dupSigs:0,unique:0,byA:{}};
 for(let a=2;a<=maxA;a++){
  let pairs=[];for(let x=0;x<a;x++)for(let y=x+1;y<a;y++)pairs.push([x,y]);
  let types=[];pairs.forEach(([x,y],p)=>{for(let l=0;l<=1;l++)for(let r=0;r<=1;r++)types.push({a:x,b:y,p,l,r,c:l+r})});
  let masks=1<<pairs.length;
  for(let h=1;h<=maxH;h++){
   function finish(T){
    let deg0=Array(a).fill(0),adj0=Array(a).fill(0),byPair=Array(pairs.length).fill(0);
    T.forEach((t,i)=>{deg0[t.a]+=2-t.l;deg0[t.b]+=2-t.r;adj0[t.a]|=1<<t.b;adj0[t.b]|=1<<t.a;if(t.c===0)byPair[t.p]|=1<<i});
    for(let mask=0;mask<masks;mask++){
     stats.bases++;
     let deg=deg0.slice(),adj=adj0.slice(),E=T.map((t,i)=>({...t,body:i}));
     for(let p=0;p<pairs.length;p++)if(mask>>p&1){let [x,y]=pairs[p];deg[x]++;deg[y]++;adj[x]|=1<<y;adj[y]|=1<<x;E.push({a:x,b:y,p,c:1,body:-1})}
     if(deg.some(d=>d<2)||deg.filter(d=>d===2).length>1)continue;
     let seen=1,before=0;while(seen!==before){before=seen;for(let j=0;j<a;j++)if(seen>>j&1)seen|=adj[j]}
     if(seen!==(1<<a)-1)continue;
     stats.eligible++;
     let cycles=topologyCycles(a,E);
     let cy=cycles.map(em=>{let bm=0,c=0;for(let j=0;j<E.length;j++)if(em>>j&1){if(j<h)bm|=1<<j;c+=E[j].c;}return {em,bm,c}});
     let pairBad=[];for(let m of byPair)if(m)for(let j=0;j<h;j++)if(m>>j&1)for(let k=j+1;k<h;k++)if(m>>k&1)pairBad.push((1<<j)|(1<<k));
     let mods=[-1];if(deg.every(d=>d>=3))for(let j=0;j<E.length;j++)if(E[j].c>0)mods.push(j);
     for(let mod of mods){
      if(mod>=0)stats.subdivided++;
      let bareBad=0;for(let j=h;j<E.length;j++)if(j!==mod)bareBad|=byPair[E[j].p]; // zero-cost body with an undivided bare edge
      let terms=uniq(cy.map(x=>x.bm*32+x.c+(mod>=0 && (x.em>>mod&1)?1:0)));
      if(terms.some(v=>v<32&&pow(v))){stats.pureReject++;continue}
      let key=[h,bareBad,pairBad.join(","),terms.join(",")].join("/");
      let witness={h,a,T:T.map(t=>[t.a,t.b,t.l,t.r]),bare:E.slice(h).map(e=>[e.a,e.b]),mod,terms,bareBad,pairBad};
      let prior=out.get(key);
      const cost=w=>w.a+w.T.reduce((s,x)=>s+x[2]+x[3],0)+(w.mod>=0?1:0);
      if(prior){stats.dupSigs++;if(cost(witness)>=cost(prior))continue}
      out.set(key,witness);
     }
    }
   }
   function rec(T,j){if(T.length===h){finish(T);return}for(let i=j;i<types.length;i++)rec([...T,types[i]],i)}
   rec([],0)
  }
  stats.byA[a]=out.size;
 }
 stats.unique=out.size;
 return {templates:[...out.values()],stats}
}
function menuSum(M,bm){let S=[0];for(let i=0;i<M.length;i++)if(bm>>i&1)S=add(S,M[i]);return S}
function testTemplate(t,M){
 let um=0;M.forEach((L,i)=>{if(L.includes(1))um|=1<<i});
 if(t.bareBad&um||t.pairBad.some(p=>(p&um)===p))return false;
 let sums=new Map();
 for(let v of t.terms){let bm=v>>5,c=v&31;if(!sums.has(bm))sums.set(bm,menuSum(M,bm));if(sums.get(bm).some(x=>pow(x+c)))return false}
 return true
}

function popcount(v){let n=0;while(v){n+=v&1;v>>=1}return n}
function injections(h,k){let out=[];function rec(x,used){if(x.length===h){out.push(x);return}for(let i=0;i<k;i++)if(!(used>>i&1))rec(x.concat(i),used|1<<i)}rec([],0);return out}
function mapMask(m,p){let x=0;for(let j=0;j<p.length;j++)if(m>>j&1)x|=1<<p[j];return x}
function translate(t,p){
 return {h:t.h,terms:uniq(t.terms.map(v=>32*mapMask(v>>5,p)+(v&31))),bareBad:mapMask(t.bareBad,p),pairBad:uniq(t.pairBad.map(m=>mapMask(m,p)))}
}
function signature(t){return [t.h,t.bareBad,t.pairBad.join(","),t.terms.join(",")].join("/")}
function overhead(t){return t.a+t.T.reduce((s,e)=>s+e[2]+e[3],0)+(t.mod>=0?1:0)}
function canonical(t){let best=null,key=null;for(let p of injections(t.h,t.h)){let x=translate(t,p),k=signature(x);if(key===null||k<key){key=k;best={...x,original:t,map:p,overhead:overhead(t),key:k}}}return best}
function dominates(X,Y){ // any X valid if Y valid; every cycle term in X is in Y
 return !(X.bareBad&~Y.bareBad)&&X.pairBad.every(m=>(m&Y.bareBad)||Y.pairBad.includes(m))&&X.terms.every(v=>Y.terms.includes(v))
}
function reduceCatalogue(T){
 let d=new Map();for(let t of T){let x=canonical(t),prior=d.get(x.key);if(!prior||x.overhead<prior.overhead)d.set(x.key,x)}
 let pool=[...d.values()].sort((x,y)=>x.h-y.h||x.terms.length-y.terms.length||x.overhead-y.overhead||popcount(x.bareBad)-popcount(y.bareBad)||x.pairBad.length-y.pairBad.length||x.key.localeCompare(y.key));
 let keep=[],removed=[],orient=Object.create(null);
 for(let x of pool){
   let witness=null;
   for(let y of keep){if(y.h>x.h||y.overhead>x.overhead||y.terms.length>x.terms.length)continue;
     let cache=orient[y.key+"/"+x.h];
     if(!cache){cache=injections(y.h,x.h).map(p=>({p,t:translate(y,p)}));orient[y.key+"/"+x.h]=cache}
     for(let item of cache)if(dominates(item.t,x)){witness={by:y.key,map:item.p};break}
     if(witness)break
   }
   if(witness)removed.push({key:x.key,...witness});else keep.push(x)
 }
 return {pool,keep,removed}
}

function findHomWitness(L,maxA,K){
 let sums=[[0]];for(let h=1;h<=K;h++)sums.push(add(sums.at(-1),L));
 let bad=Array.from({length:K+1},(_,r)=>Array.from({length:3*maxA+6},(_,c)=>sums[r].some(x=>pow(x+c))));
 let stats={bareCandidates:0,bodyNodes:0,prunedCycle:0,states:0};
 for(let a=2;a<=maxA;a++){
  let pairs=[];for(let x=0;x<a;x++)for(let y=x+1;y<a;y++)pairs.push([x,y]);
  const g=Array.from({length:a},()=>[]),deg=Array(a).fill(0),E=[];
  function push(e){E.push(e);g[e.x].push(e);g[e.y].push(e);deg[e.x]+=e.dx;deg[e.y]+=e.dy}
  function pop(){let e=E.pop();g[e.x].pop();g[e.y].pop();deg[e.x]-=e.dx;deg[e.y]-=e.dy}
  function newCycle(e){let found=false;
   function dfs(x,seen,r,c){if(found)return;if(x===e.y){if(bad[r+e.r]?.[c+e.c])found=true;return}
    for(let f of g[x]){let y=f.x===x?f.y:f.x;if(!(seen>>y&1))dfs(y,seen|1<<y,r+f.r,c+f.c)}}
   dfs(e.x,1<<e.x,0,0);return found
  }
  function dup(e){return (e.r?L.includes(1)&&e.c===0:e.c===1)&&g[e.x].some(f=>(f.x===e.y||f.y===e.y)&&(f.r?L.includes(1)&&f.c===0:f.c===1))}
  let result=null;
  function body(left,sub,def){
   stats.bodyNodes++;
   let deficits=deg.map((d,j)=>Math.max(0,(j===def?2:3)-d));
   let total=deficits.reduce((x,y)=>x+y,0);
   if(total===0){result={a,E:E.map(x=>({...x})),def,sub};return true}
   if(!left||total>4*left||deficits.some(d=>d>2*left))return false;
   let x=deficits.indexOf(Math.max(...deficits));
   // Fill one of the still-deficient anchors. Any qualifying extension contains an incident edge.
   for(let y=0;y<a;y++)if(y!==x)for(let l=0;l<=1;l++)for(let r=0;r<=1;r++){
    for(let extra=0;extra<=(!sub&&def<0&&l+r>0?1:0);extra++){
     let e={x:Math.min(x,y),y:Math.max(x,y),r:1,c:l+r+extra,dx:x<y?2-l:2-r,dy:x<y?2-r:2-l,sub:extra===1};
     if(dup(e)||newCycle(e)){stats.prunedCycle++;continue}
     push(e);if(body(left-1,sub||extra===1,def))return true;pop();
    }
   }
   return false;
  }
  function bare(j,sub){
   if(j===pairs.length){
    stats.bareCandidates++;
    let total=deg.reduce((s,d)=>s+Math.max(0,3-d),0);if(total>4*K+(sub?0:1))return false;
    // With a subdivision, no anchor deficiency is allowed. Otherwise allow any named bivalent or none.
    if(body(K,sub,-1))return true;
    if(!sub)for(let d=0;d<a;d++)if(body(K,sub,d))return true;
    return false
   }
   // No bare link, one ordinary link, or the sole subdivided link.
   if(bare(j+1,sub))return true;
   let [x,y]=pairs[j];
   for(let c=1;c<=(!sub?2:1);c++){let e={x,y,r:0,c,dx:1,dy:1,sub:c===2};if(newCycle(e)){stats.prunedCycle++;continue}push(e);if(bare(j+1,sub||c===2))return true;pop()}
   return false
  }
  if(bare(0,false))return {result,stats};
 }
 return {result:null,stats}
}

let seed=3340545;const rnd=n=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
function graph(n,E){let g=Array.from({length:n},()=>[]);for(let [x,y] of E){assert(x!==y&&!g[x].includes(y),"physical simple");g[x].push(y);g[y].push(x)}return g}
function pathMenu(g,a,b){let out=[];function dfs(x,m,len){if(x===b){out.push(len);return}for(let y of g[x])if(!(m>>y&1))dfs(y,m|1<<y,len+1)}dfs(a,1<<a,0);return uniq(out)}
function cycleMenu(g){let out=[];for(let a=0;a<g.length;a++){function dfs(x,m,len,first){for(let y of g[x])if(y===a){if(len>=2&&first<x)out.push(len+1)}else if(y>a&&!(m>>y&1))dfs(y,m|1<<y,len+1,first<0?y:first)}dfs(a,1<<a,0,-1)}return {set:uniq(out),n:out.length}}
function randomPole(){let n=3+rnd(4),E=[];for(let i=0;i<n;i++)E.push([i,(i+1)%n]);let a=rnd(n),b=rnd(n-1);if(b>=a)b++;
for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(!(i===0&&j===n-1)&&![a,b].includes(i)&&![a,b].includes(j)&&rnd(4)===0)E.push([i,j]);
let g=graph(n,E);assert(g[a].length===2&&g[b].length===2);return {n,E,a,b,L:pathMenu(g,a,b),cyc:cycleMenu(g).set,g}
}
function physicallyCheck(t,P){
 let M=P.map(p=>p.L),unit=0;M.forEach((L,i)=>{if(L.includes(1))unit|=1<<i});
 if(t.bareBad&unit||t.pairBad.some(m=>(m&unit)===m))return null;
 let E=[],N=t.a,off=[];
 for(let p of P){off.push(N);N+=p.n}
 let par=Array.from({length:N+1},(_,i)=>i),extra=0,adeg=Array(t.a).fill(0);
 function find(i){while(par[i]!==i)i=par[i];return i}
 function merge(x,y){x=find(x);y=find(y);assert(x!==y);par[y]=x}
 for(let i=0;i<t.h;i++){
  let p=P[i],o=off[i];for(let [x,y] of p.E)E.push([o+x,o+y]);
  let [a,b,l,r]=t.T[i],placed=false;
  for(let [x,y,c] of [[a,o+p.a,l],[b,o+p.b,r]]){
   adeg[x]+=2-c;
   if(!c)merge(x,y);
   else if(t.mod===i&&!placed){E.push([x,N],[N,y]);extra=1;placed=true}
   else E.push([x,y]);
  }
  if(t.mod===i)assert(placed,"subdivide actual lead");
 }
 t.bare.forEach(([a,b],j)=>{adeg[a]++;adeg[b]++;if(t.mod===t.h+j){E.push([a,N],[N,b]);extra=1}else E.push([a,b])});
 assert(extra===(t.mod>=0?1:0));
 let roots=uniq(Array.from({length:N+extra},(_,i)=>find(i))),id=new Map(roots.map((v,i)=>[v,i]));
 let g=graph(roots.length,E.map(([x,y])=>[id.get(find(x)),id.get(find(y))]));
 assert(g.length===P.reduce((s,p)=>s+p.n-2,0)+overhead(t),"order");
 for(let a=0;a<t.a;a++)assert(g[id.get(find(a))].length===adeg[a]&&adeg[a]>=2,"physical anchor degree");
 assert(adeg.filter(d=>d===2).length+extra<=1);
 for(let j=0;j<t.h;j++)for(let x=0;x<P[j].n;x++)if(x!==P[j].a&&x!==P[j].b)assert(g[id.get(find(off[j]+x))].length===P[j].g[x].length,"private nonport star");
 let expected=uniq(P.flatMap(p=>p.cyc).concat(t.terms.flatMap(v=>menuSum(M,v>>5).map(x=>x+(v&31)))));
 let actual=cycleMenu(g);assert(eq(expected,actual.set),"cycle spectrum");
 return actual.n;
}
function makeHitTable(M){let S=Array.from({length:1<<M.length},(_,m)=>menuSum(M,m));return S.map(s=>Array.from({length:32},(_,c)=>s.some(x=>pow(x+c))))}
function misses(t,p,H,unit){
 let u=mapMask(t.bareBad,p);if(u&unit||t.pairBad.some(m=>{let mm=mapMask(m,p);return (mm&unit)===mm}))return false;
 for(let v of t.terms)if(H[mapMask(v>>5,p)][v&31])return false;
 return true
}
function failure(T,M){
 let H=makeHitTable(M),unit=0;M.forEach((L,i)=>{if(L.includes(1))unit|=1<<i});
 for(let t of T)if(t.h<=M.length)for(let p of injections(t.h,M.length))if(misses(t,p,H,unit))return {t,p};
 return null
}
function allRings(L){
 let S=L,rows=[];for(let h=2;h<=30;h++){S=add(S,L);
 for(let c=0;c<=h+1;c++)if(!(h===2&&c===0&&L.includes(1)))assert(S.some(x=>pow(x+c)),"ring check");
 rows.push({h,lo:S[0],hi:S.at(-1),count:S.length});
 if(S.length===S.at(-1)-S[0]+1&&h*(L.at(-1)-2*L[0])>=h+1){
 assert(S.at(-1)-S[0]>=L.at(-1)-L[0]);return rows
 }}
 throw Error("ring tail not certified");
}
function excess(s){let lo=s[0],e=-Infinity;for(let i=0;i<s.length;i++){if(i&&s[i]!==s[i-1]+1)lo=s[i];e=Math.max(e,s[i]-2*lo)}return e}
function originalFailure(t,M) {const H=makeHitTable(M);let u=0;M.forEach((L,i)=>{if(L.includes(1))u|=1<<i});return misses(t,Array.from({length:t.h},(_,i)=>i),H,u)}
const cat=catalogue(4,3),red=reduceCatalogue(cat.templates);
let map=new Map(red.pool.map(t=>[t.key,t])),ret=new Map(red.keep.map(t=>[t.key,t]));
for(let r of red.removed){let x=map.get(r.key),y=ret.get(r.by);assert(y.overhead<=x.overhead&&dominates(translate(y,r.map),x),"dominance receipt")}
let nphys=0,ncycle=0,nskip=0;
for(let i=0;i<650;i++){let t=cat.templates[rnd(cat.templates.length)],P=Array.from({length:t.h},randomPole);let n=physicallyCheck(t,P);if(n===null)nskip++;else{nphys++;ncycle+=n}}
let ncomp=0,nfail=0;
for(let i=0;i<240;i++){let q=1+rnd(3),M=Array.from({length:q},()=>{let d=1+rnd(16),b=2*d+2+rnd(12);return uniq([d,d+1,b,...Array.from({length:4+rnd(7)},()=>d+rnd(b-d+1))])});
 let X=!!failure(cat.templates,M),Y=!!failure(red.keep,M);assert(X===Y,"full/reduced template outcome");ncomp++;nfail+=X;
}
const first=[6,7,8,14,15,16],second=[14,15,19,20,28,32,33,34,35],third=[15,16,21,25,28,30,38,46,49,50,52,56,57],residual=[8,9,12,13,18,19,22,30,31];
function bodyTest(L){return L.at(-1)>=2*L[0]+2&&L.some((x,i)=>i>0&&x===L[i-1]+1)&&(L.includes(1)||L.some(x=>pow(x+1)))&&L.some(x=>pow(x+2))&&(L.includes(2)||L.some(x=>pow(x)))}
function example(L,h,t){
 assert(bodyTest(L));let S=add(L,L),J=L.at(-1)+2;assert(S.at(-1)>J&&excess(S)*10<S.at(-1));
 const rings=allRings(L),M=Array.from({length:h},()=>L);
 const T=failure(red.keep,M);
 assert(T&&originalFailure(t,M),"explicit comparison failure");
 return {L,J,delta:"1/10",badTwoCopyMax:S.at(-1),bestExcess:excess(S),ringRows:rings,comparison:t,overhead:overhead(t),triangleCap:L.some(x=>pow(x+3)||pow(x+4))};
}
const cap={h:1,a:3,T:[[0,1,1,1]],bare:[[0,1],[0,2],[1,2]],mod:-1,terms:[3,35,36],bareBad:0,pairBad:[]};
const star={h:3,a:4,T:[[0,1,1,1],[0,2,1,1],[0,3,1,1]],bare:[[1,2],[1,3],[2,3]],mod:-1,terms:[3,101,102,165,166,197,198],bareBad:0,pairBad:[]};
const pent={h:2,a:4,T:[[0,1,1,1],[2,3,1,1]],bare:[[0,1],[0,3],[1,2],[2,3]],mod:3,terms:[5,35,38,67,70,103],bareBad:0,pairBad:[]};
for(let t of [cap,star,pent])assert(cat.templates.some(x=>signature(x)===signature(t)),"explicit template in catalogue");
let examples=[example(first,1,cap),example(second,3,star),example(third,2,pent)];
assert(!examples[0].triangleCap&&examples[1].triangleCap&&examples[2].triangleCap);
let remaining={L:residual,ringRows:allRings(residual),J:residual.at(-1)+2,badTwoCopyMax:add(residual,residual).at(-1),bestExcess:excess(add(residual,residual))};
assert(!failure(red.keep,[residual,residual,residual]),"residual basis");
let larger=findHomWitness(residual,5,4);assert(!larger.result,"larger residual census");
remaining.largerSearch=larger;

function packBadSlots(K,n,patterns,conflicts){
 const legal=x=>!conflicts.some(q=>q.every((v,j)=>v<=x[j]));
 let start=Array(n).fill(0),dist=new Map([[start.join(","),0]]),buckets=Array.from({length:K*n+1},()=>[]);
 buckets[0].push(start);let best=0,arcs=0,reachable=1;
 for(let j=0;j<buckets.length;j++)for(let x of buckets[j]){
  let d=dist.get(x.join(","));
  for(let v of patterns){let y=x.map((a,i)=>Math.min(K,a+v[i]));if(!legal(y))continue;arcs++;
   let k=y.join(","),total=y.reduce((a,b)=>a+b,0);
   if(total===j)return {bound:null,loop:x,pattern:v,reachable,arcs};
   if(!dist.has(k)){buckets[total].push(y);reachable++}
   dist.set(k,Math.max(dist.get(k)??0,d+1));best=Math.max(best,d+1)
  }
 }
 return {bound:best,reachable,arcs};
}
function singletonPacking(L,J,K){
 let S=[0],types=new Set(),conflicts=[],rows=[];
 for(let h=1;h<=K;h++)if(failure(red.keep,Array.from({length:h},()=>L)))conflicts.push([h]);
 for(let h=1;h<=100;h++){S=add(S,L);let p=S.at(-1)+h+1,e=excess(S)-h-1;
  if(p>J&&10*e<p)types.add(Math.min(h,K));
  rows.push({h,p,e,full:S.length===S.at(-1)-S[0]+1});
  if(S.length===S.at(-1)-S[0]+1&&10*e>=p&&10*(L.at(-1)-2*L[0]-1)>=L.at(-1)+1)break;
  if(h===100)throw Error("packing tail not evaluated");
 }
 let patterns=[...types].sort((a,b)=>a-b).map(h=>[h]);return {conflicts,patterns,rows,...packBadSlots(K,1,patterns,conflicts)};
}
const starOnly=[6,7,8,10,15,22,28,33,34,38,39,40,41];
assert(!failure(red.keep,[starOnly,starOnly])&&failure(red.keep,[starOnly,starOnly,starOnly]));
examples.push(example(starOnly,3,star));
let packing=examples.map(e=>({L:e.L,...singletonPacking(e.L,e.J,3)}));packing.push({L:residual,...singletonPacking(residual,remaining.J,3)});
assert(packing[0].bound===0&&packing[1].bound===0&&packing[2].bound===0&&packing[3].bound===1&&packing[4].bound===null);

let receipt={packing,catalogue:cat.stats,reduction:{canonical:red.pool.length,kept:red.keep.length,removed:red.removed.length,byH:[1,2,3].map(h=>({h,canonical:red.pool.filter(x=>x.h===h).length,kept:red.keep.filter(x=>x.h===h).length})),maxOverhead:Math.max(...red.keep.map(x=>x.overhead))},physical:{fixtures:650,checked:nphys,cycles:ncycle,duplicateSkipped:nskip},comparison:{catalogues:ncomp,forbidden:nfail},examples,remaining};
const basis=red.keep.map(t=>({h:t.h,terms:t.terms.map(v=>({bodyMask:v>>5,cost:v&31})),bareBad:t.bareBad,pairBad:t.pairBad,overhead:t.overhead,original:t.original,oldToCanonical:t.map}));
if(typeof process!=="undefined"&&process.argv.includes("--basis"))console.log(JSON.stringify(basis,null,2));else console.log(JSON.stringify(receipt,null,2));
if(typeof returnResult!=="undefined")returnResult({receipt,basis});
