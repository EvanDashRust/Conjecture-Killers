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
const fs=require("node:fs");const data=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));if(!data.samples)throw Error("generate with --audit-all");const report=x=>console.error(JSON.stringify(x));console.log(JSON.stringify(independentClosure(data.n,data.limit,data.triangleFree,data.samples,report),null,2));
