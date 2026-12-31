// Pass 618 independent finite controls. Node.js, no packages.
// Synthetic witness selection: no claim that arbitrary data obey the
// physical projection bound. Check the shared-contact progress invariant.
let seed=0x61812345;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let trials=0,stages=0,unsafe=0,sharedHits=0,finalDisjoint=0;
for(let it=0;it<5000;it++){
  let m=5+rand(28), K=new Set([0,1,2]), D=Array.from({length:3+m},(_,i)=>i);
  let W=Array.from({length:m},(_,id)=>{
    let x=id+3, contact=new Set([x,rand(3)]);
    while(contact.size<2+Math.min(4,1+rand(4)))contact.add(D[rand(D.length)]);
    let list=[...contact], active=new Set(list.filter(a=>rand(3)!==0));
    let paths=[];
    for(let j=0;j<20;j++){
      let p=list.slice();for(let k=p.length-1;k>0;k--){let l=rand(k+1);[p[k],p[l]]=[p[l],p[k]]}
      p=p.slice(0,2+rand(p.length-1));if(p.slice(1,-1).every(a=>active.has(a)))paths.push(p);
    }
    return {id,x,active,paths};
  });
  let live=W.slice(), recorded=[];
  function multiplicities(ws){let c=new Map();for(let w of ws)for(let a of w.active)if(!K.has(a))c.set(a,(c.get(a)||0)+1);return c}
  function count(w,c){return [...w.active].filter(a=>a!==w.x&&!K.has(a)&&(c.get(a)||0)>1).length}
  let initial=multiplicities(live), t=Math.max(0,...live.map(w=>count(w,initial)));
  for(let round=0;live.length;round++){
    if(round>t)throw Error("round count");
    let c=multiplicities(live), records=[];
    for(let w of live){
      if(K.has(w.x))throw Error("assigned in K");
      let p=w.paths.find(p=>K.has(p[0])&&K.has(p[p.length-1])&&p.slice(1,-1).every(a=>!K.has(a)));
      if(!p)recorded.push({w,K:new Set(K)});
      else records.push({w,p,open:p.slice(1,-1)});
    }
    unsafe+=records.length;stages++;
    let selected=[], used=new Set;
    for(let q of records)if(q.open.every(a=>!used.has(a))){selected.push(q);for(let a of q.open)used.add(a)}
    let chosen=new Set(selected.map(q=>q.w.id)), added=new Set();
    if(round===t){if(selected.length!==records.length)throw Error("final overlap");finalDisjoint+=records.length;break}
    for(let q of selected)for(let a of q.open)if((c.get(a)||0)>1)added.add(a);
    let prev=new Map(records.map(q=>[q.w.id,count(q.w,c)]));
    for(let a of added)K.add(a);
    live=records.map(q=>q.w).filter(w=>!chosen.has(w.id)&&!K.has(w.x));
    let c2=multiplicities(live);
    for(let w of live){if(count(w,c2)>=prev.get(w.id))throw Error("no decrease");sharedHits++}
  }
  for(let {w,K:save} of recorded)if(w.paths.some(p=>save.has(p[0])&&save.has(p[p.length-1])&&p.slice(1,-1).every(a=>!save.has(a))))throw Error("unsafe recorded");
  trials++;
}
console.log({trials,stages,unsafe,sharedHits,finalDisjoint});
// Exact contractions of leaf pairs. Enumerate every graph on six
// core vertices, add two distinct pendant leaves. Check literal paths
// against every power-cycle or duplicate produced by the contractions.
const N=8,z=0,a=1,b=2,x=6,u=7;
function pop(v){let k=0;while(v){v&=v-1;k++}return k}
function square(g){for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++)if(pop(g[i]&g[j])>=2)return true;return false}
function paths(g,s,t){let mask=0;function visit(v,seen,len){if(v===t){mask|=1<<len;return}for(let k=0;k<g.length;k++)if((g[v]>>k&1)&&!(seen>>k&1))visit(k,seen|1<<k,len+1)}visit(s,1<<s,0);return mask}
function contract(g,s,t,remove){let h=new Array(g.length).fill(0), kept=i=>!remove.includes(i), dup=false;for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++)if(kept(i)&&kept(j)&&(g[i]>>j&1)){let v=i===t?s:i,w=j===t?s:j;if(v===w)continue;if(h[v]>>w&1)dup=true;h[v]|=1<<w;h[w]|=1<<v}return {h,dup}}
let edges=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)edges.push([i,j]);
let graphs=0,tests=0,doubles=0,cycles=0;
let cases=[[x,u,[],x,u,0],[a,u,[x],x,u,1],[x,b,[u],x,u,1],[a,b,[x,u],x,u,2],[x,z,[u],x,z,0],[a,z,[x,u],x,z,1],[u,z,[x],u,z,0],[b,z,[x,u],u,z,1]];
for(let bits=0;bits<1<<edges.length;bits++){
  let g=new Array(N).fill(0);function add(i,j){g[i]|=1<<j;g[j]|=1<<i}for(let i=0;i<edges.length;i++)if(bits>>i&1)add(...edges[i]);add(x,a);add(u,b);
  if(square(g))continue;graphs++;
  for(let [s,t,remove,src,dst,offset] of cases){let {h,dup}=contract(g,s,t,remove);tests++;let p=paths(g,src,dst);if(dup){doubles++;if(!(p>> (2+offset)&1))throw Error("duplicate lift")}if(!dup&&square(h)){cycles++;if(!(p>>(4+offset)&1))throw Error("cycle lift")}}
}
console.log({graphs,tests,doubles,cycles});
// Ordered paired-cell links: test the exact correction count and
// odd-depth formula for strictly descending dyadic powers.
let link=0,oddDepth=0;
for(let e0=3;e0<=10;e0++)for(let e1=2;e1<e0;e1++)for(let e2=1;e2<e1;e2++)for(let e3=0;e3<e2;e3++){
  if(e3<2)continue;
  let P=[e0,e1,e2,e3].map(e=>2**e);
  for(let sign of [-1,1])for(let parity of [0,1]){
    let X=[parity];for(let j=0;j<3;j++){let s=sign*(-1)**j,sigma=(X[j]&1)?-1:1;X.push(X[j]+s*(P[j]-P[j+1])+sigma)}
    for(let q=2;q<=P[0];q*=2){
      let d=Math.abs(X[1]-X[0])+P[1]+q+1,delta=d-P[0]-q;
      if(delta!==0&&delta!==2)throw Error("link");link++;
      let v=Math.abs(X[3]-X[0])+P[3]+q+1,delta2=v-P[0]+2*(P[1]-P[2])-q;
      if(delta2!==0&&delta2!==2)throw Error("depth");oddDepth++;
      if(q===P[1]&&P[1]===2*P[2]&&v!==P[0]&&v!==P[0]+2)throw Error("three-link");
    }
  }
}
console.log({link,oddDepth});