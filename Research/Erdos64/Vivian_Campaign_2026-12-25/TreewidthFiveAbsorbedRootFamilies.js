// Literal physical path-system and cycle audit; no shape transition reuse.
function materialize(n,steps){
 let bag=Array(n).fill(-1),G=[];
 function ensure(i){if(bag[i]<0){bag[i]=G.length;G.push([])}return bag[i]}
 for(let t of steps){let a=ensure(t.x);for(let v of t.ns){let b=ensure(v);if(a===b||G[a].includes(b))throw Error("duplicate physical edge");G[a].push(b);G[b].push(a)}for(let u=0;u<n;u++)if(t.gone>>u&1)bag[u]=-1;if(t.order)bag=t.order.map(u=>bag[u])}
 return {G,bag};
}
function pc(x){let k=0;for(;x;x&=x-1)k++;return k}
function literalProfile(G,bag,n=7,limit=16){
 if(G.length>30)throw Error("literal mask size");
 let paths=[],site=new Int8Array(G.length).fill(-1),P=new Map,byPair=new Map;
 for(let i=0;i<n;i++)if(bag[i]>=0)site[bag[i]]=i;
 for(let a=0;a<n;a++)if(bag[a]>=0){
  let sets=Array.from({length:n},()=>new Set);
  function dfs(v,mask,len){let b=site[v];if(b>a)sets[b].add(mask);if(len>=limit-1)return;for(let w of G[v])if(!(mask>>w&1))dfs(w,mask|1<<w,len+1)}
  dfs(bag[a],1<<bag[a],0);
  for(let b=a+1;b<n;b++)if(sets[b].size){let p=a*n+b,A=[];for(let mask of sets[b]){let im=0;for(let u=0;u<n;u++)if(u!==a&&u!==b&&bag[u]>=0&&(mask>>bag[u]&1))im|=1<<u;A.push({mask,im,len:pc(mask)-1})}byPair.set(p,A);paths.push({p,A})}
 }
 function rec(k,used,im,l,p){for(let j=k;j<paths.length;j++){let {p:q,A}=paths[j];for(let w of A){if((used&w.mask)||l+w.len>=limit)continue;let ps=[...p,q],I=im|w.im,L=l+w.len,key=ps.join(",")+":"+I;P.set(key,(P.get(key)||0)|(1<<L));rec(j+1,used|w.mask,I,L,ps)}}}
 rec(0,0,0,0,[]);
 return {P,byPair,ds:bag.map(v=>v<0?0:Math.min(3,G[v].length))};
}
function forbiddenCycle(G,targets){let max=Math.max(...targets),T=new Set(targets);for(let s=0;s<G.length;s++){function dfs(v,mask,len){for(let w of G[v]){if(w===s){if(len>=2&&T.has(len+1))return true;continue}if(w<s||(mask>>w&1)||len>=max-1)continue;if(dfs(w,mask|1<<w,len+1))return true}return false}if(dfs(s,1<<s,0))return true}return false}
function stateMap(s){return new Map(s.fs.map(e=>[e.p.join(",")+":"+e.im,e.m>>>0]))}
function same(A,B){if(A.size!==B.size)return false;for(let [k,v] of A)if(B.get(k)!==v>>>0)return false;return true}
function shapeRecords(P){return [...P].map(([k,m])=>{let [p,im]=k.split(":");return {p:p.split(",").map(Number),im:Number(im),m:m>>>0}})}
function invariant(ds,P){let t=shapeRecords(P).map(e=>e.p.length+":"+pc(e.im)+":"+e.m).sort();return ds.slice().sort((a,b)=>a-b).join("")+"|"+t.join(",")}
function labelEquivalent(dsA,PA,dsB,PB,n=7){
 if(PA.size!==PB.size)return false;let a=shapeRecords(PA),b=shapeRecords(PB),p=Array(n).fill(-1);
 function roles(ds,fs){let r=Array.from({length:n},(_,i)=>[ds[i],0,0,0,0]),pair=Array.from({length:n},()=>new Uint16Array(n));for(let e of fs){let em=0;for(let x of e.p){let u=(x/n)|0,v=x%n;em|=1<<u|1<<v;if(e.p.length===1)pair[u][v]=pair[v][u]=pair[u][v]|e.m}for(let u=0;u<n;u++){if(em>>u&1){r[u][1]++;r[u][2]+=pc(e.m)}if(e.im>>u&1){r[u][3]++;r[u][4]+=pc(e.m)}}}return {r:r.map(x=>x.join(":")),pair}}
 let A=roles(dsA,a),B=roles(dsB,b),opts=A.r.map(x=>B.r.flatMap((y,j)=>x===y?[j]:[])),order=Array.from({length:n},(_,i)=>i).sort((i,j)=>opts[i].length-opts[j].length);
 function go(k,used){if(k===n){for(let e of a){let pairs=e.p.map(x=>{let u=p[(x/n)|0],v=p[x%n];return Math.min(u,v)*n+Math.max(u,v)}).sort((a,b)=>a-b),im=0;for(let u=0;u<n;u++)if(e.im>>u&1)im|=1<<p[u];if(PB.get(pairs.join(",")+":"+im)!==e.m)return false}return true}
  let u=order[k];for(let v of opts[u])if(!(used>>v&1)){let ok=true;for(let h=0;h<k;h++){let q=order[h];if(A.pair[u][q]!==B.pair[v][p[q]]){ok=false;break}}if(ok){p[u]=v;if(go(k+1,used|1<<v))return true;p[u]=-1}}return false}
 return go(0,0)
}
function independentClosure(n,limit,triangleFree,samples,report=()=>{}){
 let targets=[4,8,16,32].filter(x=>x<=limit);if(triangleFree)targets.unshift(3);let states=[],bank=new Map,records=0,candidates=0,accepted=0;
 for(let s of samples){let a=materialize(n,s.steps),p=literalProfile(a.G,a.bag,n,limit),P=stateMap(s);if(!same(p.P,P)||p.ds.join("")!==s.ds.join(""))throw Error("profile mismatch "+s.id);if(forbiddenCycle(a.G,targets))throw Error("representative contains target "+s.id);records+=P.size;let k=invariant(s.ds,P),A=bank.get(k)||[];A.push({ds:s.ds,P});bank.set(k,A);states.push({...a,p,id:s.id})}
 for(let {G,bag,p,id} of states){
  let ds=p.ds,xs=ds.flatMap((d,i)=>d?[i]:[]),empty=ds.indexOf(0);if(empty>=0)xs.push(empty);
  for(let x of xs){
   let active=[],z=[];for(let u=0;u<n;u++)if(u!==x)(ds[u]?active:z).push(u);
   for(let m=0;m<(1<<active.length);m++)for(let k=0;k<=z.length;k++){let ns=active.filter((_,i)=>m>>i&1).concat(z.slice(0,k));if(ns.length+ds[x]<3)continue;candidates++;let reject=false;
    for(let i=0;i<ns.length&&!reject;i++){let u=ns[i],p1=Math.min(u,x)*n+Math.max(u,x);for(let q of p.byPair.get(p1)||[])if(targets.includes(q.len+1)){reject=true;break}for(let j=0;j<i&&!reject;j++){let v=ns[j],p2=Math.min(u,v)*n+Math.max(u,v);for(let q of p.byPair.get(p2)||[])if(!(q.im>>x&1)&&targets.includes(q.len+2)){reject=true;break}}}if(reject)continue;
    accepted++;let H=G.map(a=>a.slice()),B=bag.slice();let ensure=i=>{if(B[i]<0){B[i]=H.length;H.push([])}return B[i]};let a=ensure(x);for(let u of ns){let b=ensure(u);H[a].push(b);H[b].push(a)}B[x]=-1;
    let q=literalProfile(H,B,n,limit);if(q.ds.every(d=>d===0||d===3))throw Error("completed graph");let A=bank.get(invariant(q.ds,q.P))||[];if(!A.some(s=>labelEquivalent(q.ds,q.P,s.ds,s.P,n)))throw Error("missing successor "+id);
   }
  }
  if(id%100===0)report({id,candidates,accepted});
 }
 return {states:states.length,records,bank:bank.size,candidates,accepted,complete:true};
}
function treeAudit(data,n=6,report=()=>{},representativesOnly=false){
 let reps=[],bank=new Map,records=0,maxOrder=0;
 function glue(a,b,p){let G=[],bag=Array(n).fill(-1),mapA=Array(a.G.length).fill(-1),mapB=Array(b.G.length).fill(-1);
  function root(i){if(bag[i]<0){bag[i]=G.length;G.push([])}return bag[i]}
  for(let u=0;u<n;u++)if(a.bag[u]>=0)mapA[a.bag[u]]=root(p[u]);for(let v=0;v<n;v++)if(b.bag[v]>=0)mapB[b.bag[v]]=root(v);
  for(let [r,map] of [[a,mapA],[b,mapB]]){for(let u=0;u<r.G.length;u++)if(map[u]<0){map[u]=G.length;G.push([])}for(let u=0;u<r.G.length;u++)for(let v of r.G[u])if(v>u){let x=map[u],y=map[v];if(G[x].includes(y))throw Error("physical join duplicate");G[x].push(y);G[y].push(x)}}
  return {G,bag}
 }
 for(let s of data){let t=s.parent,r;if(!t)r={G:[],bag:Array(n).fill(-1)};else if(t.join){r=glue(reps[t.join[0]],reps[t.join[1]],t.p);r.bag=t.order.map(u=>r.bag[u])}else{let a=reps[t.i],G=a.G.map(x=>x.slice()),bag=a.bag.slice();let ensure=u=>{if(bag[u]<0){bag[u]=G.length;G.push([])}return bag[u]};let x=ensure(t.x);for(let u of t.ns){let y=ensure(u);G[x].push(y);G[y].push(x)}for(let u=0;u<n;u++)if(t.gone>>u&1)bag[u]=-1;r={G,bag:t.order.map(u=>bag[u])}}
  r.p=literalProfile(r.G,r.bag,n,16);let P=stateMap(s);if(!same(r.p.P,P)||r.p.ds.join("")!==s.ds.join(""))throw Error("tree representative profile mismatch "+s.id);if(forbiddenCycle(r.G,[3,4,8,16]))throw Error("tree representative target");records+=P.size;maxOrder=Math.max(maxOrder,r.G.length);let k=invariant(s.ds,P),A=bank.get(k)||[];A.push({ds:s.ds,P});bank.set(k,A);reps.push(r);
 }
 if(representativesOnly)return reps;
 function member(r){let q=literalProfile(r.G,r.bag,n,16);if(q.ds.every(d=>d===0||d===3))throw Error("complete graph in literal tree audit");let A=bank.get(invariant(q.ds,q.P))||[];if(!A.some(s=>labelEquivalent(q.ds,q.P,s.ds,s.P,n)))throw Error("tree successor missing");return q.P.size}
 let starCandidates=0,starAccepted=0,joinPairs=0,weakJoins=0,strongJoins=0,joinRecords=0,maxJoinOrder=0;
 for(let i=0;i<reps.length;i++){let a=reps[i],ds=a.p.ds,xs=ds.flatMap((d,u)=>d?[u]:[]),z=ds.indexOf(0);if(z>=0)xs.push(z);
  for(let x of xs){let A=[],Z=[];for(let u=0;u<n;u++)if(u!==x)(ds[u]?A:Z).push(u);for(let m=0;m<(1<<A.length);m++)for(let k=0;k<=Z.length;k++){let ns=A.filter((_,j)=>m>>j&1).concat(Z.slice(0,k));if(ds[x]+ns.length<3)continue;starCandidates++;
   let bad=false;for(let j=0;j<ns.length&&!bad;j++){let u=ns[j],p=Math.min(u,x)*n+Math.max(u,x);if((a.p.byPair.get(p)||[]).some(w=>[3,4,8,16].includes(w.len+1))){bad=true;break}for(let h=0;h<j;h++){let v=ns[h],q=Math.min(u,v)*n+Math.max(u,v);if((a.p.byPair.get(q)||[]).some(w=>!(w.im>>x&1)&&[3,4,8,16].includes(w.len+2))){bad=true;break}}}if(bad)continue;starAccepted++;
   let G=a.G.map(x=>x.slice()),bag=a.bag.slice(),ensure=u=>{if(bag[u]<0){bag[u]=G.length;G.push([])}return bag[u]};let v=ensure(x);for(let u of ns){let w=ensure(u);G[v].push(w);G[w].push(v)}bag[x]=-1;member({G,bag});
  }}
  if(i>0)for(let j=1;j<=i;j++){joinPairs++;let b=reps[j],order=Array.from({length:n},(_,u)=>u).sort((u,v)=>Number(!!ds[v])-Number(!!ds[u])),p=Array(n).fill(-1);
   function weak(u,v,w,z){let A=a.p.byPair.get(Math.min(u,v)*n+Math.max(u,v))||[],B=b.p.byPair.get(Math.min(w,z)*n+Math.max(w,z))||[];for(let x of A)if(!x.im)for(let y of B)if(!y.im&&[4,8,16].includes(x.len+y.len))return false;return true}
   function go(k,used,lastZero=-1){if(k===n){weakJoins++;let r=glue(a,b,p);if(r.G.length>30)throw Error("literal join mask capacity");if(forbiddenCycle(r.G,[3,4,8,16]))return;strongJoins++;maxJoinOrder=Math.max(maxJoinOrder,r.G.length);joinRecords+=member(r);return}let u=order[k],empty=false;for(let v=0;v<n;v++){if(used>>v&1)continue;if(!ds[u]&&v<=lastZero)continue;if(!b.p.ds[v]){if(empty)continue;empty=true}let ok=true;for(let h=0;h<k;h++)if(!weak(u,order[h],v,p[order[h]])){ok=false;break}if(ok){p[u]=v;go(k+1,used|1<<v,ds[u]?lastZero:v);p[u]=-1}}}
   go(0,0)
  }
  if(i%10===0)report({i,starCandidates,starAccepted,joinPairs,weakJoins,strongJoins})
 }
 return{states:reps.length,records,maxOrder,bank:bank.size,starCandidates,starAccepted,joinPairs,weakJoins,strongJoins,joinRecords,maxJoinOrder,complete:true};
}
function rootedBudget(reps,n=6,budget=4){
 let edge=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)edge.push([u,v]);let T=new Set([2,3,7,15]),cases=0,calls=0,attempts=0,winner=null;
 function close(G,u,v){function dfs(a,mask,len){if(a===v)return T.has(len);if(len>=15)return false;for(let b of G[a])if(!(mask>>b&1)&&dfs(b,mask|1<<b,len+1))return true;return false}return dfs(u,1<<u,0)}
 outer:for(let [id,R] of reps.entries()){let G=Array.from({length:n},()=>[]),map=Array(R.G.length).fill(-1),interior=0;for(let u=0;u<n;u++)if(R.bag[u]>=0)map[R.bag[u]]=u;for(let u=0;u<map.length;u++)if(map[u]<0){map[u]=G.length;G.push([]);interior++}for(let u=0;u<R.G.length;u++)for(let v of R.G[u])if(u<v){let a=map[u],b=map[v];G[a].push(b);G[b].push(a)}
  let ds=Array.from({length:n},(_,u)=>Math.min(3,G[u].length)),active=0,Z=[];for(let u=0;u<n;u++)if(ds[u])active|=1<<u;else Z.push(u);
  for(let z=0;z<=Z.length;z++){let actual=active;for(let k=0;k<z;k++)actual|=1<<Z[k];if(interior+pc(actual)<3)continue;cases++;let seen=new Set;
   function go(deg,mask,frozen,spent){calls++;let key=mask*(1<<n)+frozen;if(seen.has(key))return null;seen.add(key);let total=0,min1=true;for(let u=0;u<n;u++)if(actual>>u&1){total+=3-deg[u];if(!deg[u])min1=false}if(total<=budget&&min1)return{mask,frozen,deg,total};let opts=Array.from({length:n},()=>[]),low=spent,chosen=-1;
    for(let j=0;j<edge.length;j++){let [u,v]=edge[j];if(mask>>j&1||!(actual>>u&1)||!(actual>>v&1)||frozen>>u&1||frozen>>v&1||(deg[u]===3&&deg[v]===3))continue;if(!close(G,u,v)){opts[u].push(j);opts[v].push(j)}}
    for(let u=0;u<n;u++)if(actual>>u&1&&!(frozen>>u&1)&&deg[u]<3){if(!deg[u]&&!opts[u].length)return null;low+=Math.max(0,3-deg[u]-opts[u].length);if(chosen<0)chosen=u}
    if(low>budget||chosen<0)return null;
    if(deg[chosen]&&spent+3-deg[chosen]<=budget){let r=go(deg,mask,frozen|1<<chosen,spent+3-deg[chosen]);if(r)return r}
    for(let j of opts[chosen]){let [u,v]=edge[j],D=deg.slice();D[u]=Math.min(3,D[u]+1);D[v]=Math.min(3,D[v]+1);G[u].push(v);G[v].push(u);attempts++;let r=go(D,mask|1<<j,frozen,spent);G[u].pop();G[v].pop();if(r)return r}return null
   }
   let r=go(ds,0,0,0);if(r){winner={id,actual,interior,...r,edges:edge.flatMap((e,j)=>r.mask>>j&1?[e]:[])};break outer}
  }
 }
 return {states:reps.length,cases,calls,attempts,winner,complete:!winner};
}
function rootedFinalTypes(reps,n=6){
 const edges=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)edges.push([u,v]);
 const forbidden=new Set([2,3,7,15]),types=new Map;let visits=0,eligible=0,rootSets=0,added=0;
 function close(G,u,v){function dfs(x,used,len){if(x===v)return forbidden.has(len);if(len>=15)return false;for(let y of G[x])if(!(used>>y&1)&&dfs(y,used|1<<y,len+1))return true;return false}return dfs(u,1<<u,0)}
 function canon(c,P){let a=c.flatMap((x,i)=>x===1?[i]:[]),b=c.flatMap((x,i)=>x===2?[i]:[]),best=null,order=null;function perm(A,p,f){if(!A.length){f(p);return}for(let i=0;i<A.length;i++)perm(A.filter((_,j)=>j!==i),[...p,A[i]],f)}
  perm(a,[],A=>perm(b,[],B=>{let O=[...A,...B],m=[];for(let i=0;i<O.length;i++)for(let j=i+1;j<O.length;j++)m.push(P[O[i]][O[j]]);let k="1".repeat(a.length)+"2".repeat(b.length)+"|"+m.join(",");if(best===null||k<best){best=k;order=O}}));return {key:best,order}}
 for(let [id,R] of reps.entries()){let G=Array.from({length:n},()=>[]),map=Array(R.G.length).fill(-1);for(let u=0;u<n;u++)if(R.bag[u]>=0)map[R.bag[u]]=u;for(let u=0;u<map.length;u++)if(map[u]<0){map[u]=G.length;G.push([])}for(let u=0;u<R.G.length;u++)for(let v of R.G[u])if(u<v){let a=map[u],b=map[v];G[a].push(b);G[b].push(a)}
  let active=0,Z=[];for(let u=0;u<n;u++)if(G[u].length)active|=1<<u;else Z.push(u);
  for(let z=0;z<=Z.length;z++){let actual=active;for(let i=0;i<z;i++)actual|=1<<Z[i];rootSets++;
   function scan(start,mask){visits++;let roots=[],c=[],ok=true;for(let u=0;u<n;u++)if(actual>>u&1){let d=G[u].length;if(!d){ok=false;break}if(d<3){roots.push(u);c.push(3-d)}}
    if(ok&&(roots.length===6||c.filter(x=>x===1).length>=4)){eligible++;let P=Array.from({length:roots.length},()=>new Uint16Array(roots.length));for(let i=0;i<roots.length;i++)for(let j=i+1;j<roots.length;j++){let m=0;function dfs(v,used,len){if(v===roots[j]){m|=1<<len;return}if(len>=15)return;for(let w of G[v])if(!(used>>w&1))dfs(w,used|1<<w,len+1)}dfs(roots[i],1<<roots[i],0);P[i][j]=P[j][i]=m}
     let q=canon(c,P);if(!types.has(q.key)){let O=q.order;types.set(q.key,{id,rootEdges:edges.flatMap((e,j)=>mask>>j&1?[e]:[]),actual,rootLabels:O.map(i=>roots[i]),caps:O.map(i=>c[i]),P:O.map(i=>O.map(j=>P[i][j])),menus:O.flatMap((u,i)=>O.slice(i+1).map(v=>P[u][v])),order:G.length-n+Array.from({length:n},(_,i)=>actual>>i&1).reduce((a,b)=>a+b,0),origins:0})}types.get(q.key).origins++;
    }
    for(let j=start;j<edges.length;j++){let [u,v]=edges[j];if(!(actual>>u&1)||!(actual>>v&1)||close(G,u,v))continue;G[u].push(v);G[v].push(u);added++;scan(j+1,mask|1<<j);G[u].pop();G[v].pop()}
   }
   scan(0,0);
  }
 }
 return {rootSets,visits,eligible,added,types:[...types.values()].map((s,i)=>({...s,type:i}))};
}
function lengthList(m){let a=[];for(let i=0;i<16;i++)if(m>>i&1)a.push(i);return a}
function contact(a,b){
 const A=a.P.map((r,i)=>r.map((m,j)=>i===j?[0]:lengthList(m))),B=b.P.map((r,i)=>r.map((m,j)=>i===j?[0]:lengthList(m))),D=new Set([4,8,16,32]);
 for(let u=0;u<a.caps.length;u++)for(let x=u+1;x<a.caps.length;x++)for(let v=0;v<b.caps.length;v++)for(let y=0;y<b.caps.length;y++)if(v!==y&&!A[u][x].some(l=>B[v][y].some(m=>D.has(l+m+2))))return false;
 return true;
}
function quartet(U){
 let sums=new Map;
 for(let i=0;i<U.length;i++)for(let j=i;j<U.length;j++){let m=0n;for(let x of lengthList(U[i]))for(let y of lengthList(U[j]))m|=1n<<BigInt(x+y+2);sums.set(m.toString(),m)}
 let A=[...sums.values()],rev=A.map(m=>{let z=0n;for(let k=0;k<=32;k++)if(m>>BigInt(k)&1n)z|=1n<<BigInt(32-k);return z});
 for(let i=0;i<A.length;i++)for(let j=i;j<A.length;j++)if(!(A[i]&rev[j]))return {ok:false,masks:U.length,pairs:A.length};
 return {ok:true,masks:U.length,pairs:A.length,checks:A.length*(A.length+1)/2};
}
function classify(T,filter){let C=T.filter(filter),self=C.filter(a=>contact(a,a)&&quartet([...new Set(a.menus)]).ok);let fam=[],U=new Set;self.sort((a,b)=>b.order-a.order||a.type-b.type);for(let a of self){if(!fam.every(b=>contact(a,b)))continue;let V=new Set([...U,...a.menus]);if(quartet([...V]).ok){fam.push(a);U=V}}return {eligible:C.length,self:self.length,fam:fam.map(a=>a.type),q:quartet([...U]),caps:Object.fromEntries([...new Set(fam.map(t=>t.caps.join("")))].map(k=>[k,fam.filter(t=>t.caps.join("")===k).length]))}}
function countContacts(T,ids){
 const A=ids.map(i=>T[i]),D=new Set([4,8,16,32]);let pairs=0,contacts=0,bad=0;
 for(let i=0;i<A.length;i++)for(let j=i;j<A.length;j++){let a=A[i],b=A[j],uN=a.caps.length,vN=b.caps.length,AP=a.P.map((r,i)=>r.map((m,j)=>i===j?[0]:lengthList(m))),BP=b.P.map((r,i)=>r.map((m,j)=>i===j?[0]:lengthList(m)));pairs++;for(let k=0;k<uN*vN;k++)for(let l=k+1;l<uN*vN;l++){let u=k/vN|0,v=k%vN,x=l/vN|0,y=l%vN;if((u===x&&a.caps[u]!==2)||(v===y&&b.caps[v]!==2))continue;if(AP[u][x].some(p=>BP[v][y].some(q=>D.has(p+q+2))))continue;contacts++;if(u!==x&&v!==y)bad++}}
 return {types:A.length,pairs,contacts,bad};
}
const fs=require("node:fs"),data=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));if(!data.complete||data.n!==6||data.statesData.length!==98)throw Error("need exact six-slot treewidth-five closure");const reps=treeAudit(data.statesData,6,()=>{},true),cat=rootedFinalTypes(reps),six=classify(cat.types,a=>a.caps.length===6),single=classify(cat.types,a=>a.caps.filter(x=>x===1).length>=4);console.log(JSON.stringify({catalogue:cat,families:{six,single},counts:{six:countContacts(cat.types,six.fam),single:countContacts(cat.types,single.fam)}},null,2));
