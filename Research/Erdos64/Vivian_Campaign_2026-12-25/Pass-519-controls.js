// Pass 519 synthetic physical-incidence and targeted-cut checks.
let seed=51930;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,s){if(!x)throw Error(s)}
let total={fixtures:0,paths:0,cycles:0,branchRuns:0,strings:0,separate:0,zeroPort:0,offPathAttachments:0,pricedEdges:0,charged:0,externalNeighbors:0};
for(let t=0;t<1000;t++){
 let n=0,adj=[],E=[],eid=new Map(),key=(a,b)=>a<b?a+","+b:b+","+a;
 let nv=()=>{adj.push([]);return n++};
 function add(a,b){if(a===b||eid.has(key(a,b)))return;let i=E.length;E.push([a,b]);eid.set(key(a,b),i);adj[a].push([b,i]);adj[b].push([a,i])}
 function tri(){let a=nv(),b=nv(),c=nv();add(a,b);add(b,c);add(c,a);return [a,b,c]}
 let rings=[];for(let j=0,d=2+R(4);j<d;j++){
  let r=Array.from({length:5+R(5)},tri);
  for(let i=0;i<r.length;i++)add(r[i][1],r[(i+1)%r.length][0]);
  if(j&&R(4)!==0){let a=r[R(r.length)][2],pr=rings[j-1],b=pr[R(pr.length)][2];
   if(R(2))add(a,b);else{let x=nv(),u=nv(),v=nv();add(a,x);add(a,u);add(x,u);add(x,b);add(x,v);add(b,v)}}
  rings.push(r)
 }
 if(R(2)){let a=tri();for(let x of a){let u=x;for(let i=0;i<5;i++){let v=nv();add(u,v);u=v}add(u,x)}}
 for(let j=0,d=6+R(10);j<d;j++){let a=R(n),b=nv();add(a,b);if(R(2)){let c=nv();add(a,c);add(b,c)}}
 let H=new Set();for(let j=0,d=1+R(4);j<d;j++){let a=nv();H.add(a);for(let i=0,m=2+R(5);i<m;i++)add(a,R(a))}
 for(let j=0,d=R(5);j<d;j++)H.add(R(n));
 let h=H.size,par=E.map((_,i)=>i),live=E.map(([a,b])=>!H.has(a)&&!H.has(b));
 function root(x){while(x!==par[x]){par[x]=par[par[x]];x=par[x]}return x}
 function un(a,b){par[root(a)]=root(b)}
 for(let a=0;a<n;a++)if(!H.has(a))for(let [b,e]of adj[a])if(a<b&&live[e])for(let [c,f]of adj[b])if(b<c&&live[f]){let g=eid.get(key(a,c));if(g!==undefined&&live[g]){un(e,f);un(f,g)}}
 let C=[],map=new Map(),ec=E.map(()=>-1);
 for(let i=0;i<E.length;i++)if(live[i]){let r=root(i);if(!map.has(r)){map.set(r,C.length);C.push({vs:new Set(),es:[]})}let c=ec[i]=map.get(r);C[c].es.push(i);for(let a of E[i])C[c].vs.add(a)}
 ok(C.every(c=>c.es.length===1||c.es.length===3&&c.vs.size===3),"bad synthetic class");
 let I=Array.from({length:n+C.length},()=>[]);for(let i=0;i<C.length;i++)for(let a of C[i].vs){I[n+i].push(a);I[a].push(n+i)}
 let deg=I.map(x=>x.length),dead=deg.map(x=>x<2),todo=[];for(let i=0;i<dead.length;i++)if(dead[i])todo.push(i);
 for(let at=0;at<todo.length;at++){let v=todo[at];for(let w of I[v])if(!dead[w]&&--deg[w]<2){dead[w]=true;todo.push(w)}}
 I=I.map((x,i)=>dead[i]?[]:x.filter(y=>!dead[y]));
 let Y=new Set(),YE=new Set();for(let i=0;i<C.length;i++)if(I[n+i].length){for(let a of C[i].vs)Y.add(a);for(let e of C[i].es)YE.add(e)}
 let seen=new Set(),QI=new Map(),CI=new Map(),where=new Map(),ends=[],cp=[];
 function walk(a,b,cycle){let w=[a,b];seen.add(key(a,b));while(cycle?w.at(-1)!==a:I[w.at(-1)].length===2){let x=w.at(-1),y=I[x].find(v=>v!==w.at(-2));seen.add(key(x,y));w.push(y)}return w}
 for(let a=0;a<I.length;a++)if(I[a].length>=3)for(let b of I[a])if(!seen.has(key(a,b))){
  let w=walk(a,b,false),q=ends.length;ends.push([w[0]<n?w[0]:w[1],w.at(-1)<n?w.at(-1):w.at(-2)]);
  for(let i=1;i<w.length;i++)QI.set(key(w[i-1],w[i]),q);
  for(let i=1;i<w.length-1;i++)if(w[i]>=n)where.set(w[i],["q",q])
 }
 for(let a=0;a<I.length;a++)if(I[a].length===2&&I[a].some(b=>!seen.has(key(a,b)))){
  let w=walk(a,I[a][0],true),c=cp.length;cp.push(w.find(x=>x<n));
  for(let i=1;i<w.length;i++)CI.set(key(w[i-1],w[i]),c);for(let x of w)if(x>=n)where.set(x,["c",c])
 }
 let family=[],used=new Set();
 // Include some original mixed cycles when they remain disjoint in G.
 for(let r of rings)if(R(3)===0){let p=r.flatMap(a=>[a[0],a[1]]);if(p.every(x=>!used.has(x))){family.push({p,cyc:true});for(let x of p)used.add(x)}}
 for(let i=0;i<12;i++){let a=R(n);if(used.has(a))continue;let p=[a],s=new Set(p),cyc=false;
  for(let j=0,d=4+R(25);j<d;j++){let opts=adj[p.at(-1)].filter(([x])=>!used.has(x)&&(!s.has(x)||x===a&&p.length>=4));if(!opts.length)break;let [b]=opts[R(opts.length)];if(b===a){cyc=true;break}p.push(b);s.add(b)}
  if(p.length>1){family.push({p,cyc});for(let x of p)used.add(x)}
 }
 let kp=family.filter(x=>!x.cyc).length,kc=family.length-kp,q=new Set(),c=new Set(),rb=0,F=[],outside=new Set(),SV=new Set();
 function touch(a,b){let k=key(a,b);if(QI.has(k))q.add(QI.get(k));else{ok(CI.has(k),"transition outside I");c.add(CI.get(k))}}
 for(let {p,cyc}of family){
  let ee=[];for(let i=0;i<p.length-(cyc?0:1);i++){let e=eid.get(key(p[i],p[(i+1)%p.length]));ok(e!==undefined,"source edge");ee.push(e);F.push(e)}
  if(cyc&&p.every(v=>!H.has(v)))ok(ee.every(e=>YE.has(e)),"long cycle outside Y");
  for(let a of p)if(!H.has(a)){SV.add(a);if(!Y.has(a))outside.add(a)}
  for(let i=0;i<ee.length;i++)if(YE.has(ee[i])){
   let a=n+ec[ee[i]],w=where.get(a);if(w)(w[0]==="q"?q:c).add(w[1]);
   let prev=i?ee[i-1]:cyc?ee.at(-1):-1,next=i+1<ee.length?ee[i+1]:cyc?ee[0]:-1;
   if(I[a].length>=3&&(prev===-1||ec[prev]!==ec[ee[i]]))rb++;
   if(next!==-1&&YE.has(next)&&ec[next]!==ec[ee[i]]){let v=p[(i+1)%p.length];touch(a,v);touch(v,n+ec[next])}
  }
 }
 let Z=new Set(),visited=new Set();
 for(let a of outside)if(!visited.has(a)){let s=[a],z=new Set();visited.add(a);
  for(let i=0;i<s.length;i++)for(let [b]of adj[s[i]])if(!H.has(b)){if(Y.has(b))z.add(b);else if(!visited.has(b)){visited.add(b);s.push(b)}}
  ok(z.size<=1,"hanging component has >1 attachment");for(let b of z){Z.add(b);if(!SV.has(b))total.offPathAttachments++}
 }
 ok(Z.size<=2*(h+kp),"private attachment bill");ok(rb<=q.size+3*(h+kp),"branch run bill");ok(kc<=h+q.size+c.size,"cycles bill");
 let H2=new Set([...H,...Z]);for(let a of q)for(let b of ends[a])H2.add(b);for(let a of c)H2.add(cp[a]);
 ok(H2.size<=3*h+2*kp+2*q.size+c.size,"targeted cut bill");
 let comp=Array(n).fill(-1),vs=[];for(let a=0;a<n;a++)if(!H2.has(a)&&comp[a]===-1){let ci=vs.length,s=[a];comp[a]=ci;for(let i=0;i<s.length;i++)for(let [b]of adj[s[i]])if(!H2.has(b)&&comp[b]===-1){comp[b]=ci;s.push(b)}vs.push(s)}
 // Tarjan biconnected blocks: >=4 vertices iff the block has a cycle >=4.
 function short(ci){let tin=Array(n).fill(-1),low=Array(n),stack=[],tick=0,valid=true;
  function dfs(a,parent){tin[a]=low[a]=tick++;
   for(let [b,e]of adj[a])if(comp[b]===ci&&e!==parent){
    if(tin[b]===-1){stack.push(e);dfs(b,e);low[a]=Math.min(low[a],low[b]);if(low[b]>=tin[a]){let w=new Set(),f;do{f=stack.pop();for(let x of E[f])w.add(x)}while(f!==e);if(w.size>=4)valid=false}}
    else if(tin[b]<tin[a]){stack.push(e);low[a]=Math.min(low[a],tin[b])}
   }
  }dfs(vs[ci][0],-1);return valid
 }
 let fixed=0,marked=new Set(),B=new Set();
 for(let e of F){let [a,b]=E[e];if(H2.has(a)||H2.has(b)){fixed++;continue}let branch=ec[e]>=0&&I[n+ec[e]].length>=3;
  ok(comp[a]===comp[b]&&comp[a]>=0,"source components");if(branch){fixed++;B.add(comp[a])}else{marked.add(comp[a]);total.pricedEdges++}
 }
 for(let a of marked){ok(short(a),"long cycle in priced component");ok(!B.has(a),"fixed branch overlaps priced component")}
 ok(fixed<=16*rb+2*H2.size,"fixed length");
 total.fixtures++;total.paths+=kp;total.cycles+=kc;total.branchRuns+=rb;total.strings+=q.size;total.separate+=c.size;total.zeroPort+=[...q].filter(x=>ends[x][0]===ends[x][1]).length;total.charged+=H2.size;total.externalNeighbors+=new Set([...H].flatMap(a=>adj[a].map(x=>x[0]).filter(b=>!H.has(b)))).size;
}
console.log(JSON.stringify(total));console.log("All synthetic incidence and targeted physical-cut checks passed. No dyadic-free or full local-price verification asserted.");