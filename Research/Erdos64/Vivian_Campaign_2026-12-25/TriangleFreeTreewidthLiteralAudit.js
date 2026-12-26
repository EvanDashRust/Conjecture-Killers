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
const fs=require("node:fs"),d=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),report=x=>console.error(JSON.stringify(x));
if(!d.complete||d.n!==6||!d.statesData)throw Error("need completed six-slot generator output");
console.log(JSON.stringify({closure:treeAudit(d.statesData,6,report),rootedBudget:rootedBudget(treeAudit(d.statesData,6,report,true),6,4)},null,2));
