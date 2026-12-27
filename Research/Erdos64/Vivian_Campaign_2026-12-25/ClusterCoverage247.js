// Pass 247 exact replay: node ClusterCoverage247.js
// Pass 244: raw supports, connected exterior pairing, and Eulerian carrier affine menus.
const pop=x=>{let k=0;for(;x;x&=x-1)k++;return k},par=x=>pop(x)&1;
const check=(x,m="assertion")=>{if(!x)throw Error(m)};
function rank(A,r){let M=new Int32Array(r),k=0;for(let x of A){while(x){let j=31-Math.clz32(x);if(M[j])x^=M[j];else{M[j]=x;k++;break}}}return k}
function matchings(S){
 let L=[];for(let j=0;j<6;j++)if(S>>j&1)L.push(j);
 function rec(V){if(!V.length)return [[]];const a=V[0],R=[];for(let i=1;i<V.length;i++){const b=V[i];for(const T of rec(V.filter((_,j)=>j!==0&&j!==i)))R.push([[a,b],...T]);}return R}
 return rec(L).map(P=>({P,key:P.map(a=>a.join(",")).sort().join(";")}));
}
const linked=(P,Q)=>{const A=Array.from({length:6},()=>[]);for(const [a,b] of [...P,...Q]){A[a].push(b);A[b].push(a)}let R=[P[0][0]],V=new Set(R);for(const a of R)for(const b of A[a])if(!V.has(b)){V.add(b);R.push(b)}return R.length===P.length*2};
const parts=[];for(let S=1;S<64;S++)if(pop(S)%2===0){let Ms=matchings(S),conn=Ms.map(P=>Ms.map(Q=>linked(P.P,Q.P)));parts.push({S,k:pop(S)/2,Ms,conn})}
function build(g){
 const {n,edges:E,stubs}=g,adj=Array.from({length:n},()=>[]),p=Array.from({length:n},(_,i)=>i),extra=[];
 function root(v){while(p[v]!==v)v=p[v];return v}
 for(let i=0;i<E.length;i++){let [u,v]=E[i],a=root(u),b=root(v);if(a===b)extra.push(i);else{p[a]=b;adj[u].push([v,i]);adj[v].push([u,i])}}
 let post=[],seen=new Set();for(let r=0;r<n;r++)if(!seen.has(r)){let Q=[r];seen.add(r);for(let v of Q)for(let [u,e] of adj[v])if(!seen.has(u)){seen.add(u);Q.push(u);post.push([v,u,e])}}
 function solve(d){let D=d.slice(),mask=0;for(let i=post.length-1;i>=0;i--){let [u,v,e]=post[i];if(D[v]){mask|=1<<e;D[u]^=1;D[v]=0}}return D.some(x=>x)?null:mask}
 let basis=[];for(let e of extra){let d=new Uint8Array(n),[u,v]=E[e];d[u]^=1;d[v]^=1;basis.push((1<<e)|solve(d))}
 let codes=[0];for(let x of basis)codes.push(...codes.map(y=>x^y));
 return {solve,codes,basis,par:codes.map(par),w:codes.map(pop)}
}
function supportStats(g,B,part){
 const {n,edges:E,stubs}=g,{S,Ms,k,conn}=part,ds=new Uint8Array(n),d=new Uint8Array(n),stubAt=Array.from({length:n},()=>[]);
 for(let i=0;i<6;i++)if(S>>i&1){d[stubs[i]]^=1;ds[stubs[i]]++;stubAt[stubs[i]].push(i)}
 const base=B.solve(d); if(base===null)return null;
 const idx=new Map(Ms.map((M,j)=>[M.key,j])),path=Ms.map(()=>0),all=Ms.map(()=>0),weight=[],valid=[],cyclic=[];
 for(let z=0;z<B.codes.length;z++){
  let m=base^B.codes[z],len=pop(m);weight.push(len);let D=ds.slice(),A=Array.from({length:n},()=>[]),ok=!D.some(x=>x>2);
  for(let i=0;ok&&i<E.length;i++)if(m>>i&1){let [u,v]=E[i];if(++D[u]>2||++D[v]>2){ok=false;break}A[u].push(v);A[v].push(u)}
  if(!ok||D.some(x=>x===1)){valid.push(-1);cyclic.push(-1);continue}
  let seen=new Uint8Array(n),P=[],c=0;
  for(let s=0;s<n;s++)if(D[s]&&!seen[s]){const Q=[s],L=[];seen[s]=1;for(const u of Q){L.push(...stubAt[u]);for(const v of A[u])if(!seen[v]){Q.push(v);seen[v]=1}}if(!L.length)c++;else{check(L.length===2,"bad path ends");P.push(L.sort((a,b)=>a-b).join(","))}}
  const j=idx.get(P.sort().join(";"));check(j!==undefined,"pairing absent");
  valid.push(j);cyclic.push(c);all[j]|=1<<len;if(!c)path[j]|=1<<len;
 }
 let linkedPath=Ms.map((_,j)=>path.reduce((v,m,i)=>conn[i][j]?v|m:v,0)),universal=path.reduce((v,m)=>v&m,~0),union=path.reduce((v,m)=>v|m,0),adaptive=linkedPath.reduce((v,m)=>v&m,~0);
 let stat={tests:0,bad:0,repaired:0,split:0,joined:0,universal:0,adaptive:0,internal:0,cyclic:0,degreeFail:0};
 for(let z=0;z<weight.length;z++){
  const j=valid[z],w=weight[z],bit=1<<w;
  if(universal&bit)stat.universal++;if(adaptive&bit)stat.adaptive++;
  if(j<0){stat.degreeFail++;continue;}
  if(cyclic[z])stat.cyclic++;
  for(let q=0;q<Ms.length;q++){
   if(conn[j][q]){stat.tests++;if(!(path[j]&bit)){stat.bad++;if(linkedPath[q]&bit)stat.repaired++;}}
   else{stat.split++;if(linkedPath[q]&bit)stat.joined++;}
  }
 }
 return {base,weight,valid,cyclic,path,all,linkedPath,universal,adaptive,union,stat};
}
function subSpaces(B){
 let even=B.codes.map((x,i)=>par(x)?-1:i).filter(i=>i>=0),subs=[{set:[0],basis:[]}],key=new Set(["0"]);
 for(let i=0;i<subs.length;i++)for(const x of even){let S=subs[i];if(S.set.includes(x))continue;let A=[...S.set,...S.set.map(y=>x^y)].sort((a,b)=>a-b),k=A.join(",");if(!key.has(k)){key.add(k);subs.push({set:A,basis:[...S.basis,x]})}}
 let ND=subs.filter(S=>{let G=S.basis.map(x=>S.basis.reduce((m,y,i)=>m|(par(B.codes[x]&B.codes[y])<<i),0));return rank(G,G.length)===G.length}).sort((a,b)=>b.basis.length-a.basis.length);
 // Precompute every affine coset of each nondegenerate even direction space.
 let list=[];
 for(const S of ND){const seen=new Uint8Array(B.codes.length);for(let z=0;z<B.codes.length;z++)if(!seen[z]){let mask=0n;for(const y of S.set){const u=z^y;seen[u]=1;mask|=1n<<BigInt(u)}list.push({dim:S.basis.length,z,basis:S.basis,mask,par:B.par[z]})}}
 return {list,subspaces:subs.length,nondeg:ND.length}
}
function bestCoset(B,L,s,menu){
 if(!menu)return [null,null];let Good=0n,count=[0,0],basePar=par(s.base);
 for(let z=0;z<s.weight.length;z++)if(menu>>s.weight[z]&1){Good|=1n<<BigInt(z);count[basePar^B.par[z]]++}
 const best=[null,null];
 for(const C of L.list){let p=basePar^C.par;if(best[p]||count[p]<2**C.dim)continue;if((Good&C.mask)===C.mask){
   let max=0,min=100,weightMask=0;for(let u=0;u<B.codes.length;u++)if(C.mask>>BigInt(u)&1n){max=Math.max(max,s.weight[u]);min=Math.min(min,s.weight[u]);weightMask|=1<<s.weight[u]}
   best[p]={dim:C.dim,z:C.z,basis:C.basis,edgeBase:s.base^B.codes[C.z],edgeDirections:C.basis.map(y=>B.codes[y]),min,max,weightMask};
   if(best.every(x=>x)||!count[1-p])break;
 }}
 return best;
}
function analyzeBank(graphs){
 let hist={},affHist={},all=[],witnesses=[],mergeExamples=[];
 for(const [id,g] of Object.entries(graphs)){
  const B=build(g),full=Array.from({length:g.n},(_,i)=>g.edges.filter(e=>e.includes(i)).length+g.stubs.filter(v=>v===i).length),cubic=full.every(d=>d===3),group=cubic?"cubic":"higher",nd=cubic?subSpaces(B):null,rows=[];
  for(const part of parts){let s=supportStats(g,B,part);if(!s)continue;let {k,Ms,conn}=part,key=group+":"+k;
   const H=hist[key]??=Object.fromEntries(Object.keys(s.stat).map(x=>[x,0]));for(const [x,v] of Object.entries(s.stat))H[x]+=v;
   if(k>=2&&s.stat.repaired&&witnesses.length<16){outer:for(let z=0;z<B.codes.length;z++){const j=s.valid[z];if(j<0)continue;let w=s.weight[z];if(s.path[j]>>w&1)continue;for(let q=0;q<Ms.length;q++)if(conn[j][q]&&(s.linkedPath[q]>>w&1)){let t=Ms.findIndex((_,i)=>conn[i][q]&&(s.path[i]>>w&1));witnesses.push({id,S:part.S,w,edgeMask:s.base^B.codes[z],P:Ms[j].key,Q:Ms[q].key,newP:Ms[t].key,cycles:s.cyclic[z]});break outer}}}
   if(k>=2&&s.stat.joined&&mergeExamples.length<16){outer:for(let z=0;z<B.codes.length;z++){const j=s.valid[z];if(j<0)continue;let w=s.weight[z];for(let q=0;q<Ms.length;q++)if(!conn[j][q]&&(s.linkedPath[q]>>w&1)){let t=Ms.findIndex((_,i)=>conn[i][q]&&(s.path[i]>>w&1));mergeExamples.push({id,S:part.S,w,edgeMask:s.base^B.codes[z],P:Ms[j].key,Q:Ms[q].key,newP:Ms[t].key,cycles:s.cyclic[z]});break outer}}}
   let row={S:part.S,k,stat:s.stat,Ms:Ms.map((M,j)=>({key:M.key,path:s.path[j],all:s.all[j],linkedPath:s.linkedPath[j]})),universal:s.universal,adaptive:s.adaptive};
   if(cubic){let cache=new Map();function get(m){if(!cache.has(m))cache.set(m,bestCoset(B,nd,s,m));return cache.get(m)}
    let paths=s.path.map(get),linked=s.linkedPath.map(get),uni=get(s.universal),ad=get(s.adaptive),un=get(s.union);
    row.affine={paths,linked,universal:uni,adaptive:ad,union:un};
    let H=affHist[k]??={target:{},exterior:{},universal:{},adaptive:{},union:{},improved:0,total:0};function inc(h,v){let d=Math.max(...v.map(x=>x?.dim??-1));h[d]=(h[d]||0)+1}
    for(let j=0;j<Ms.length;j++){inc(H.target,paths[j]);inc(H.exterior,linked[j]);if(Math.max(...linked[j].map(x=>x?.dim??-1))>Math.max(...paths[j].map(x=>x?.dim??-1)))H.improved++;H.total++}
    inc(H.universal,uni);inc(H.adaptive,ad);inc(H.union,un);
   }rows.push(row);
  }all.push({id,n:g.n,cubic,r:B.basis.length,rows});
 }return {hist,affHist,witnesses,mergeExamples,all};
}
function turnData(r){
 const good=new Map(r.rows.filter(x=>x.k===1).map(x=>{let m=x.Ms[0].path,ok=null;for(let a=0;a<31;a++)if(m>>a&1){let b=a;while(b<30&&(m>>(b+1)&1))b++;if(b+1>=2*(a+1)){ok=[a,b];break}a=b}return [x.Ms[0].key,ok]}));
 const pair=(a,b)=>good.get([a,b].sort((a,b)=>a-b).join(","));
 const safe={};for(const x of r.rows){
  let part=parts.find(p=>p.S===x.S);let P=part.Ms.filter(M=>M.P.every(([a,b])=>pair(a,b)));const ok=[];
  for(const M of P){let bad=false;for(let s=1;s<1<<M.P.length;s++){let p=M.P.filter((_,i)=>s>>i&1);if(p.length<2)continue;let S=p.flat().reduce((v,x)=>v|1<<x,0),ms=parts.find(t=>t.S===S).Ms;if(ms.some(Q=>Q.P.every(([a,b])=>!pair(a,b))&&linked(p,Q.P))){bad=true;break}}if(!bad)ok.push(M)}
  safe[x.S]=ok;
 }
 const omitted=[];for(const M of parts.find(p=>p.S===63).Ms)if(M.P.every(([a,b])=>!safe[63^(1<<a)^(1<<b)].length)){
  if(parts.filter(p=>p.k===2&&!safe[p.S].length).length===3)omitted.push(M.P)
 }
 let four=[];for(const p of parts.filter(p=>p.k===2&&safe[p.S].length)){
  const G=p.Ms.filter(M=>{const [A,B]=M.P;return A.every(a=>B.every(b=>pair(a,b)))});
  if(G.length)four.push({S:p.S,groups:G[0].P});
 }
 return {good,pair,safe,omitted,four};
}
function exactPath(g,a,b,len){
 const adj=Array.from({length:g.n},()=>[]);for(const [u,v] of g.edges){adj[u].push(v);adj[v].push(u)}
 const start=g.stubs[a],end=g.stubs[b],P=[start];let ans=null;
 function dfs(u,seen,k){if(k===len){if(u===end)ans=P.slice();return}if(u===end)return;for(const v of adj[u])if(!(seen>>v&1)){P.push(v);dfs(v,seen|1<<v,k+1);P.pop();if(ans)return}}
 dfs(start,1<<start,0);return ans;
}
function auditMenus(g,row){
 let checks=0;
 for(const r of row.rows.filter(x=>x.k===1)){
  const [a,b]=r.Ms[0].key.split(",").map(Number);let m=0;
  const adj=Array.from({length:g.n},()=>[]);for(const [u,v] of g.edges){adj[u].push(v);adj[v].push(u)}
  function dfs(u,seen,k){if(u===g.stubs[b]){m|=1<<k;return}for(const v of adj[u])if(!(seen>>v&1))dfs(v,seen|1<<v,k+1)}
  dfs(g.stubs[a],1<<g.stubs[a],0);check(m===r.Ms[0].path,"independent DFS mask");checks++;
 }return checks;
}
let rng=1234567;function random(n){rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng%n}
function shuffle(A){A=A.slice();for(let i=A.length-1;i>0;i--){let j=random(i+1);[A[i],A[j]]=[A[j],A[i]]}return A}
function makeExternal(N,mod,inc,third){
 const E=[],U=Array.from({length:N},()=>[]);
 function cycle(V){for(let i=0;i<V.length;i++){const u=V[i],v=V[(i+1)%V.length],e=E.length;E.push({u,v,a:-1,b:-1});U[u].push([e,"a"]);U[v].push([e,"b"])}}
 cycle(shuffle(Array.from({length:N},(_,i)=>i)));cycle(shuffle(Array.from({length:N},(_,i)=>i)));if(third.length)cycle(shuffle(third));
 for(let i=0;i<N;i++){let ports=shuffle(inc[i]);check(ports.length===U[i].length);for(let j=0;j<ports.length;j++)E[U[i][j][0]][U[i][j][1]]=ports[j]}
 return E;
}
function selectFactor(N,mod,E){
 let nodes=0,site=[],aux=[],matches=[];
 function add(u,v,e){const k=aux.length;aux.push({u,v,e});return k}
 for(let i=0;i<N;i++){
  let G=mod[i].groups,ns=G.map(()=>nodes++),ports=new Map();
  for(let j=0;j<G.length;j++)for(const a of G[j])ports.set(a,ns[j]);site.push(ports);
  if(G.length===1){}else if(G.length===2)add(ns[0],ns[1],-1);else{const hub=nodes++;for(const v of ns)add(hub,v,-1)}
 }
 for(let e=0;e<E.length;e++){const {u,v,a,b}=E[e];add(site[u].get(a),site[v].get(b),e)}
 const A=Array.from({length:nodes},()=>[]);for(let i=0;i<aux.length;i++){const {u,v}=aux[i];A[u].push(i);A[v].push(i)}
 check(A.every(a=>a.length===3));let bridge=0;for(let z=0;z<aux.length;z++){let R=[0],seen=new Set(R);for(const u of R)for(const i of A[u])if(i!==z){const e=aux[i],v=e.u===u?e.v:e.u;if(!seen.has(v)){seen.add(v);R.push(v)}}if(seen.size<nodes)bridge++}check(bridge===0,"aux cut");
 const used=new Uint8Array(nodes),M=[];
 function rec(){let u=-1,opts=null;for(let v=0;v<nodes;v++)if(!used[v]){const o=A[v].filter(i=>{const e=aux[i];return !used[e.u]&&!used[e.v]});if(!o.length)return false;if(opts===null||o.length<opts.length){u=v;opts=o;if(o.length===1)break}}
 if(u===-1)return true;for(const i of opts){const e=aux[i];used[e.u]=used[e.v]=1;M.push(i);if(rec())return true;M.pop();used[e.u]=used[e.v]=0}return false}
 check(rec(),"perfect matching");
 const omitted=new Set(M.map(i=>aux[i].e).filter(x=>x>=0));
 check(M.length*2===nodes);return {omitted,nodes,edges:aux.length};
}
function circuits(N,E,active,P){
 const at=Array.from({length:N},()=>new Map());
 for(let i=0;i<E.length;i++)if(active.has(i)){let e=E[i];at[e.u].set(e.a,i);at[e.v].set(e.b,i)}
 const trans=P.map((p,u)=>{const T=new Map();for(const [a,b] of p){T.set(at[u].get(a),at[u].get(b));T.set(at[u].get(b),at[u].get(a))}check(T.size===at[u].size);return T});
 const remain=new Set(active),C=[];
 while(remain.size){const start=remain.values().next().value,from=E[start].u,W=[];let e=start,u=from;
  do{check(remain.has(e));remain.delete(e);const x=E[e],v=x.u===u?x.v:x.u,a=x.u===u?x.a:x.b,b=x.u===u?x.b:x.a;W.push({e,u,v,a,b});e=trans[v].get(e);u=v;}while(e!==start||u!==from);
  C.push(W);
 }return C;
}
function shorten(W,mod){
 let count=0;
 while(true){let seen=new Map();for(let j=0;j<W.length;j++){let v=W[j].u;if(!seen.has(v))seen.set(v,[]);seen.get(v).push(j)}
  let repeat=[...seen].find(([,P])=>P.length>1);if(!repeat)return {W,count};
  const [v,P]=repeat;let part=null;
  for(let j=0;j<P.length;j++){let a=P[j],b=P[(j+1)%P.length],end=(b+W.length-1)%W.length;if(mod[v].data.pair(W[a].a,W[end].b)){part=a<b?W.slice(a,b):[...W.slice(a),...W.slice(0,b)];break}}
  check(part&&part.length<W.length,"unsafe repeat");W=part;count++;
 }
}
function physicalSimple(W,mod,graphs,E){
 let low=0,high=0,turns=[];for(let i=0;i<W.length;i++){const x=W[i],prev=W[(i+W.length-1)%W.length],d=mod[x.u].data.pair(prev.b,x.a);check(d,"bad turn");low+=d[0]+1;high+=d[1]+1;turns.push({u:x.u,a:prev.b,b:x.a,lo:d[0],hi:d[1]})}
 let D=4;while(D<low)D*=2;check(D<=high,"interval no dyadic");let extra=D-low,physical=[];
 for(const t of turns){let q=Math.min(t.hi-t.lo,extra);extra-=q;const P=exactPath(graphs[mod[t.u].id],t.a,t.b,t.lo+q);check(P,"missing path");physical.push(...P.map(p=>t.u*32+p))}
 check(extra===0&&physical.length===D&&new Set(physical).size===D);
 const cross=new Set(E.flatMap(({u,v,a,b})=>{let A=u*32+graphs[mod[u].id].stubs[a],B=v*32+graphs[mod[v].id].stubs[b];return [A+","+B,B+","+A]}));
 for(let i=0;i<D;i++){let a=physical[i],b=physical[(i+1)%D],u=a>>5,v=b>>5;if(u===v)check(graphs[mod[u].id].edges.some(([x,y])=>((a&31)===x&&(b&31)===y)||((a&31)===y&&(b&31)===x)));else check(cross.has(a+","+b))}
 return {D,low,high,modules:W.length};
}
function factorTests(graphs,R){
 let tt=new Map(R.all.map(r=>[r.id,turnData(r)])),six=R.all.filter(r=>r.cubic&&tt.get(r.id).omitted.length),four=R.all.filter(r=>r.cubic&&tt.get(r.id).four.length),checks=six.reduce((v,r)=>v+auditMenus(graphs[r.id],r),0),records=[];
 for(let trial=0;trial<120;trial++){
  const N=5+random(8),mixed=trial%2===1,third=mixed?shuffle(Array.from({length:N},(_,i)=>i)).slice(0,2+random(N-2)):Array.from({length:N},(_,i)=>i),mod=[],inc=[];
  for(let i=0;i<N;i++){if(third.includes(i)){let r=six[random(six.length)],data=tt.get(r.id);mod.push({id:r.id,data,groups:data.omitted[0]});inc.push([0,1,2,3,4,5])}
  else{let r=four[random(four.length)],data=tt.get(r.id),f=data.four[random(data.four.length)];mod.push({id:r.id,data,groups:f.groups});inc.push(f.groups.flat())}}
  const E=makeExternal(N,mod,inc,third),factor=selectFactor(N,mod,E),active=new Set(E.map((_,i)=>i).filter(i=>!factor.omitted.has(i))),M=Array(N).fill(0);
  for(const i of active){const e=E[i];M[e.u]|=1<<e.a;M[e.v]|=1<<e.b}
  const P=M.map((s,i)=>{const opts=mod[i].data.safe[s];check(opts?.length,"unsafe retained quartet");return opts[0].P});
  const C=circuits(N,E,active,P).sort((a,b)=>b.length-a.length),W=C[0],S=shorten(W,mod),lift=physicalSimple(S.W,mod,graphs,E);
  records.push({trial,N,mixed,auxNodes:factor.nodes,auxEdges:factor.edges,initialTrail:W.length,shortenings:S.count,...lift});
 }
 const counts={};for(const r of R.all){const d=tt.get(r.id),k=r.cubic?"cubic":"higher",h=counts[k]??={safe2:0,safe4:0,safe6:0,safe4TwoGroups:0,all6MissingPerfectMatching:0};for(const p of parts)if(d.safe[p.S].length)h["safe"+(2*p.k)]++;h.safe4TwoGroups+=d.four.length;h.all6MissingPerfectMatching+=d.omitted.length>0}
 return {counts,six:six.map(r=>({id:r.id,n:r.n,forbidden:tt.get(r.id).omitted[0]})),checks,records,shortenings:records.reduce((s,r)=>s+r.shortenings,0)};
}
// Pass 245: bridge leaf perfect matchings, local color splits, and physical lifts.
function buildAux(N,mod,E){
 let nodes=0,site=[],V=[],aux=[];
 function add(u,v,e){aux.push({u,v,e})}
 for(let i=0;i<N;i++){
  let G=mod[i].groups,ns=G.map(()=>{V.push({m:i,kind:"group"});return nodes++}),ports=new Map();
  for(let j=0;j<G.length;j++)for(const a of G[j])ports.set(a,ns[j]);site.push(ports);
  if(G.length===1){}else if(G.length===2)add(ns[0],ns[1],-1);else{const hub=nodes++;V.push({m:i,kind:"hub"});for(const v of ns)add(hub,v,-1)}
 }
 for(let e=0;e<E.length;e++){const {u,v,a,b}=E[e];add(site[u].get(a),site[v].get(b),e)}
 return {nodes,site,V,aux};
}
function adjGraph(n,E){let A=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++){A[E[i].u].push(i);A[E[i].v].push(i)}return A}
function other(E,i,u){return E[i].u===u?E[i].v:E[i].u}
function component(A,E,s,ban,removed=new Set()){let P=[s],S=new Set(P);for(const u of P)for(const i of A[u])if(!ban.has(i)){const v=other(E,i,u);if(!removed.has(v)&&!S.has(v)){S.add(v);P.push(v)}}return S}
function bridges(A,E){let B=new Set();for(let i=0;i<E.length;i++)if(!component(A,E,E[i].u,new Set([i])).has(E[i].v))B.add(i);return B}
function matching(A,E,U,extraBan=new Set()){
 const R=new Set(U),M=[];
 function rec(){if(R.size===0)return true;let opts=null;for(const u of R){let q=A[u].filter(i=>!extraBan.has(i)&&R.has(other(E,i,u)));if(q.length===0)return false;if(opts===null||q.length<opts.length){opts=q;if(q.length===1)break}}
 for(const i of opts){let {u,v}=E[i];R.delete(u);R.delete(v);M.push(i);if(rec())return true;M.pop();R.add(u);R.add(v)}return false}
 return rec()?M:null;
}
function exactBridgeCriterion(N,mod,E,X,B){
 const A=adjGraph(N,E),{V,aux,site}=X,qb=bridges(A,E),checked={external:0,internal:0,positives:0};
 for(let i=0;i<aux.length;i++){
  const x=aux[i];if(x.e>=0){check(B.has(i)===qb.has(x.e),"external bridge criterion");checked.external++;continue;}
  const v=V[x.u].m,gids=V[x.u].kind==="hub"?[x.v]:V[x.v].kind==="hub"?[x.u]:[x.u,x.v];
  let pred=false;
  for(const g of gids){
   const L=[...site[v]].filter(([p,u])=>u===g).map(([p])=>p);check(L.length===2);
   // For general connected quotients, an internal edge is a bridge iff some union
   // of components of Q-v accounts for exactly the incidences on that gadget side.
   // When Q is bridgeless each component has >=2 incidences, so it's a single component.
   const seen=new Set([v]);let C=[];
   for(let s=0;s<N;s++)if(!seen.has(s)){let W=component(A,E,s,new Set(),new Set([v]));for(const u of W)seen.add(u);let ports=[];for(const j of A[v]){let e=E[j];if(W.has(other(E,j,v)))ports.push(e.u===v?e.a:e.b)}C.push(ports);}
   if(C.filter(p=>p.some(x=>L.includes(x))).every(p=>p.every(x=>L.includes(x))))pred=true;
  }
  check(B.has(i)===pred,"internal bridge criterion");checked.internal++;checked.positives+=pred;
 }
 return {...checked,quotientBridges:qb.size};
}
function leafSolve(N,mod,E,graphs,desired){
 const X=buildAux(N,mod,E),{nodes,aux,V,site}=X,A=adjGraph(nodes,aux);check(A.every(q=>q.length===3));let B=bridges(A,aux);
 const cert=exactBridgeCriterion(N,mod,E,X,B);
 const comps=[],seen=new Set();for(let u=0;u<nodes;u++)if(!seen.has(u)){let C=component(A,aux,u,B);for(const v of C)seen.add(v);let cut=[...B].filter(i=>C.has(aux[i].u)!==C.has(aux[i].v));comps.push({C,cut})}
 let K,cut,kind,g=null,removed=new Set(),extraOmitted=[],exclude=new Set(),partial=null;
 if(!B.size){K=comps[0].C;kind="bridge-free";cut=[];}else{
  const leaves=comps.filter(c=>c.cut.length===1).map(c=>{let i=c.cut[0],e=aux[i],g=c.C.has(e.u)?e.u:e.v;return {...c,g,kind:e.e>=0?"external":V[g].kind==="hub"?"central":"detached"}});
  let L=leaves.find(c=>c.kind===desired)||leaves[0];check(L,"no leaf");K=L.C;cut=L.cut;kind=L.kind;g=L.g;check(K.size>1&&A[g].filter(i=>!B.has(i)).length===2);
  removed.add(g);
  if(kind==="external"){extraOmitted.push(aux[cut[0]].e);}
  else if(kind==="central"){partial=V[g].m;}
  else{
   exclude.add(V[g].m);const q=A[g].filter(i=>!B.has(i));check(q.length===2);
   const a=other(aux,q[0],g),b=other(aux,q[1],g);check(a!==b,"leaf group has repeated neighbor");removed.add(a);removed.add(b);
   check(q.every(i=>aux[i].e>=0));extraOmitted.push(...q.map(i=>aux[i].e));
  }
 }
 const U=[...K].filter(u=>!removed.has(u));let tutteChecks=0;
 if(cut.length&&U.length<=14){for(let bits=0;bits<1<<U.length;bits++){
   const S=new Set(U.filter((_,j)=>bits>>j&1)),left=new Set(U.filter(u=>!S.has(u)));let odd=0;
   while(left.size){let z=left.values().next().value,Q=[z];left.delete(z);for(const u of Q)for(const i of A[u]){let v=other(aux,i,u);if(left.has(v)){left.delete(v);Q.push(v)}}odd+=Q.length%2}
   check(odd<=S.size,"Tutte leaf capacity");tutteChecks++;
 }}
 const M=matching(A,aux,U);check(M!==null,"Tutte leaf matching");
 const omitted=new Set([...M.map(i=>aux[i].e).filter(i=>i>=0),...extraOmitted]);
 const active=new Set(),mask=Array(N).fill(0);
 for(let i=0;i<aux.length;i++)if(aux[i].e>=0&&K.has(aux[i].u)&&K.has(aux[i].v)&&!omitted.has(aux[i].e)){
  const j=aux[i].e,e=E[j];check(!exclude.has(e.u)&&!exclude.has(e.v));active.add(j);mask[e.u]|=1<<e.a;mask[e.v]|=1<<e.b;
 }
 check(active.size>0);
 const P=mask.map((s,i)=>{if(!s)return [];const L=mod[i].data.safe[s];check(L?.length,"leaf unsafe quartet or pair");return L[0].P});
 let C=circuits(N,E,active,P).sort((a,b)=>b.length-a.length),W=C[0],S=shorten(W,mod),lift=physicalSimple(S.W,mod,graphs,E);
 return {kind,N,aux:nodes,bridgeCount:B.size,leafOrder:K.size,removed:removed.size,partial,tutteChecks,certificate:cert,active:active.size,initialTrail:W.length,shortenings:S.count,...lift};
}
function apexData(graphs,a,allowOneBad=false){
 const id="apex"+a.h;graphs[id]={n:a.n,edges:a.E,stubs:a.ports};const good=new Map(),safe={},pals=[[0,1],[0,2],[1,2]];
 for(let j=0;j<3;j++)if(a.good[j]){let p=pals[j],L=a.menus[j],S=(1<<p[0])|(1<<p[1]);good.set(p.join(","),[L[0],L[L.length-1]]);safe[S]=[{P:[p]}]}
 return {id,data:{pair:(a,b)=>good.get([a,b].sort((a,b)=>a-b).join(",")),safe},groups:[[0,1,2]]};
}
function fixtureLeaf(graphs,R,apex){
 let tt=new Map(R.all.map(r=>[r.id,turnData(r)])),six=R.all.filter(r=>r.cubic&&tt.get(r.id).omitted.length&&new Set(graphs[r.id].stubs).size===6),three=apex.filter(a=>a.good.every(Boolean)).map(a=>apexData(graphs,a)),records=[];
 function sixMod(){const r=six[random(six.length)],data=tt.get(r.id),groups=data.omitted[0];check(groups.every(A=>groups.filter(B=>B!==A).every(B=>A.every(a=>B.every(b=>data.pair(a,b))))),"cross turn missing");return {id:r.id,data,groups}}
 function assign(mod,raw,forced={}){
  const E=raw.map(([u,v])=>({u,v,a:-1,b:-1})),U=Array.from({length:mod.length},()=>[]);
  for(let i=0;i<E.length;i++){const e=E[i];U[e.u].push([i,"a"]);U[e.v].push([i,"b"])}
  for(let i=0;i<mod.length;i++){const ports=forced[i]||shuffle(mod[i].groups.flat());check(ports.length===U[i].length);for(let j=0;j<ports.length;j++)E[U[i][j][0]][U[i][j][1]]=ports[j]}
  return E;
 }
 for(let t=0;t<40;t++){
  // Central degree six with three two-edge lobes; each lobe two vertices
  // joined by five parallel quotient edges. All three groups separate, so
  // central hub is a singleton sink (small-sink-only method cannot apply).
  let mod=Array.from({length:7},()=>sixMod()),raw=[];
  for(let j=0;j<3;j++){const a=1+2*j,b=a+1;raw.push([0,a],[0,b]);for(let k=0;k<5;k++)raw.push([a,b]);}
  const E=assign(mod,raw,{0:mod[0].groups.flat()});let r=leafSolve(7,mod,E,graphs,"detached");check(r.kind==="detached"&&r.bridgeCount>=3);records.push({fixture:"three separating groups",...r});
 }
 for(let t=0;t<20;t++){
  // One separating group central vertex v. Other four incidences go through
  // the same connected side, using a 4-node complete multigraph arrangement.
  // v =0, lobe a,b=1,2 (five parallel); other side c,d=3,4 (four parallel),
  // two links to c and two links to d. Assign one group as detached and
  // intermix remaining groups to avoid any more than one auxiliary bridge.
  let mod=Array.from({length:5},()=>sixMod()),raw=[[0,1],[0,2]];
  for(let k=0;k<5;k++)raw.push([1,2]);raw.push([0,3],[0,4],[0,3],[0,4]);for(let k=0;k<4;k++)raw.push([3,4]);
  const E=assign(mod,raw,{0:mod[0].groups.flat()});
  let r=leafSolve(5,mod,E,graphs,"central");check(r.kind==="central"&&r.bridgeCount===1);records.push({fixture:"central leaf",...r});
 }
 for(let t=0;t<20;t++){
  // External bridge between two subdivided-K4 lobes with all-good three-poles.
  let mod=Array.from({length:10},()=>three[random(three.length)]),raw=[];
  for(let j=0;j<2;j++){let d=5*j;for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)if(a!==0||b!==1)raw.push([d+a,d+b]);raw.push([d,d+4],[d+1,d+4]);}raw.push([4,9]);
  let E=assign(mod,raw),r=leafSolve(10,mod,E,graphs,"external");check(r.kind==="external"&&r.bridgeCount===1);records.push({fixture:"external bridge",...r});
 }
 for(let t=0;t<20;t++){
  // A two-edge quotient cut across two locally 2-connected six-regular blocks:
  // K7 minus edge in each side, cross-connect the two pairs of endpoints.
  let mod=Array.from({length:14},()=>sixMod()),raw=[];
  for(let j=0;j<2;j++){let d=7*j;for(let a=0;a<7;a++)for(let b=a+1;b<7;b++)if(a!==0||b!==1)raw.push([d+a,d+b]);}
  raw.push([0,7],[1,8]);let E=assign(mod,raw),r=leafSolve(14,mod,E,graphs);check(r.kind==="bridge-free"&&r.bridgeCount===0);records.push({fixture:"quotient cut two only",...r});
 }
 const fours=R.all.filter(r=>r.cubic&&tt.get(r.id).four.length&&new Set(graphs[r.id].stubs).size===6);
 function fourMod(){let r=fours[random(fours.length)],data=tt.get(r.id),q=data.four[random(data.four.length)];return {id:r.id,data,groups:q.groups};}
 for(let t=0;t<20;t++){
   let raw=[],mod=t%2===0?[sixMod(),three[random(three.length)],fourMod(),sixMod(),three[random(three.length)],fourMod()]:[fourMod(),three[random(three.length)],sixMod(),fourMod(),three[random(three.length)],sixMod()];
   for(let j=0;j<2;j++){let d=j*3,counts=t%2===0?[2,3,1]:[0,3,3];for(let k=0;k<counts[0];k++)raw.push([d,d+1]);for(let k=0;k<counts[1];k++)raw.push([d,d+2]);for(let k=0;k<counts[2];k++)raw.push([d+1,d+2]);}raw.push([0,3]);
   let E=assign(mod,raw),r=leafSolve(6,mod,E,graphs,"external");check(r.kind==="external"&&r.bridgeCount===1);records.push({fixture:"external bridge at four/six group",...r});
 }
 for(let t=0;t<20;t++){let mod=[fourMod(),sixMod(),sixMod(),sixMod(),sixMod()],raw=[];
   for(let j=0;j<2;j++){let a=1+2*j,b=a+1;raw.push([0,a],[0,b]);for(let k=0;k<5;k++)raw.push([a,b]);}
   let E=assign(mod,raw,{0:mod[0].groups.flat()}),r=leafSolve(5,mod,E,graphs,"detached");check(r.kind==="detached"&&r.bridgeCount===1);records.push({fixture:"four-port group bridge",...r});
 }
 return {records,branches:Object.fromEntries(["detached","central","external","bridge-free"].map(k=>[k,records.filter(x=>x.kind===k).length])),shortenings:records.reduce((a,x)=>a+x.shortenings,0)};
}
function turnGroups(data,S=63){
 const ports=Array.from({length:6},(_,i)=>i).filter(i=>S>>i&1),p=Array.from({length:6},(_,i)=>i);
 const root=x=>{while(p[x]!==x)x=p[x];return x};
 for(let i=0;i<ports.length;i++)for(let j=i+1;j<ports.length;j++)if(!data.pair(ports[i],ports[j]))p[root(ports[i])]=root(ports[j]);
 const D=new Map();for(let i of ports){let j=root(i);if(!D.has(j))D.set(j,[]);D.get(j).push(i)}
 const G=[...D.values()];check(G.every(A=>G.filter(B=>B!==A).every(B=>A.every(a=>B.every(b=>data.pair(a,b))))));
 return G;
}
function pGadget(N,groups,E){
 let n=0,P=[],base=[],aux=[],V=[];
 function add(u,v,e){let i=aux.length;aux.push({u,v,e});return i;}
 for(let v=0;v<N;v++){
  const a=n++,b=n++;V.push({v,t:"hub"},{v,t:"hub"});base.push(add(a,b,-1));let map=new Map();
  for(const G of groups[v]){let x=n++,y=n++;V.push({v,t:"port",G},{v,t:"shadow"});base.push(add(x,y,-1));add(y,a,-1);add(y,b,-1);for(const z of G)map.set(z,x);}
  P.push(map);
 }
 for(let i=0;i<E.length;i++){const {u,v,a,b}=E[i],x=P[u].get(a),y=P[v].get(b);check(x!==undefined&&y!==undefined&&x!==y);add(x,y,i)}
 let A=adjGraph(n,aux);return {n,aux,A,base,V,P};
}
function directGoodCycle(N,groups,E){
 const A=adjGraph(N,E),grp=groups.map(G=>{const M=new Map();G.forEach((L,j)=>L.forEach(x=>M.set(x,j)));return M});
 const lab=(e,v)=>e.u===v?e.a:e.b;function good(u,i,j){return grp[u].get(lab(E[i],u))!==grp[u].get(lab(E[j],u))}
 for(let s=0;s<N;s++){
  let used=new Set([s]),W=[];
  function dfs(u){for(const e of A[u]){let v=other(E,e,u);if(W.length&&e===W.at(-1).e)continue;if(W.length&&!good(u,W.at(-1).e,e))continue;
    if(v===s&&W.length&&good(s,e,W[0].e)){return [...W,{u,v,e,a:lab(E[e],u),b:lab(E[e],v)}]}
    if(v>s&&!used.has(v)){used.add(v);W.push({u,v,e,a:lab(E[e],u),b:lab(E[e],v)});const r=dfs(v);if(r)return r;W.pop();used.delete(v)}
  }return null;}
  let q=dfs(s);if(q)return q;
 }return null;
}
function pGadgetCycle(N,groups,E){
 const H=pGadget(N,groups,E),{A,aux,n,base}=H;let B=bridges(A,aux);
 check(base.length*2===n);
 let M=null,forced=null;for(let i=0;i<aux.length;i++)if(aux[i].e>=0){let {u,v}=aux[i];const W=matching(A,aux,Array.from({length:n},(_,j)=>j).filter(j=>j!==u&&j!==v));if(W){M=[i,...W];forced=i;break}}
 if(!M){check(base.some(i=>B.has(i)),"Kotzig unique matching bridge");return null;}
 check(M.length*2===n&&new Set(M.flatMap(i=>[aux[i].u,aux[i].v])).size===n);
 const active=new Set(M.filter(i=>aux[i].e>=0).map(i=>aux[i].e)),P=Array.from({length:N},()=>[]);
 for(const i of active){let e=E[i];P[e.u].push(e.a);P[e.v].push(e.b)}
 for(let i=0;i<N;i++)if(P[i].length){check(P[i].length===2&&groups[i].every(G=>!(G.includes(P[i][0])&&G.includes(P[i][1]))),"illegal selected colors");}
 const Q=P.map(p=>p.length?[p]:[]),W=circuits(N,E,active,Q)[0];check(W&&new Set(W.map(x=>x.u)).size===W.length);
 return {W,aux:n,matchingEdges:M.length,baseBridges:base.filter(i=>B.has(i)).length};
}
function colorTests(graphs,R,apex){
 let tt=new Map(R.all.map(r=>[r.id,turnData(r)])),classes=R.all.map(r=>({id:r.id,n:r.n,cubic:r.cubic,groups:turnGroups(tt.get(r.id)),data:tt.get(r.id)})),hist={},certs=[];
 for(const C of classes){let s=C.groups.map(x=>x.length).sort((a,b)=>b-a).join(","),k=C.cubic?"cubic":"higher";(hist[k]??={})[s]=((hist[k]??{})[s]||0)+1;}
 const fourHist={},four=[];for(const r of R.all){let d=tt.get(r.id),key=r.cubic?"cubic":"higher",H=fourHist[key]??={cap2:0,multigroup:0,total:0};
   for(const p of parts.filter(p=>p.k===2)){let groups=turnGroups(d,p.S);H.total++;H.cap2+=Math.max(...groups.map(g=>g.length))<=2;H.multigroup+=groups.length>=2;
    if(r.cubic&&Math.max(...groups.map(g=>g.length))<=2&&new Set(groups.flat().map(i=>graphs[r.id].stubs[i])).size===4)four.push({id:r.id,n:r.n,groups,data:d});
   }}
 const c3=classes.filter(C=>C.cubic&&Math.max(...C.groups.map(G=>G.length))<=3&&new Set(graphs[C.id].stubs).size===6),cAll=classes.filter(C=>C.cubic&&C.groups.length>=2&&new Set(graphs[C.id].stubs).size===6),
       high3=classes.filter(C=>!C.cubic&&Math.max(...C.groups.map(G=>G.length))<=3&&new Set(graphs[C.id].stubs).size===6);
 function run(mod,raw,kind,forced={}){
  let E=raw.map(([u,v])=>({u,v,a:-1,b:-1})),N=mod.length,U=Array.from({length:N},()=>[]);
  for(let i=0;i<E.length;i++){let e=E[i];U[e.u].push([i,"a"]);U[e.v].push([i,"b"])}
  for(let i=0;i<N;i++){let p=forced[i]||shuffle(mod[i].groups.flat());check(p.length===U[i].length);for(let j=0;j<p.length;j++)E[U[i][j][0]][U[i][j][1]]=p[j]}
  const P=pGadgetCycle(N,mod.map(x=>x.groups),E);check(P,"color gadget expected good cycle");const W=directGoodCycle(N,mod.map(x=>x.groups),E);check(W,"independent DFS no good cycle");let lift=physicalSimple(P.W,mod,graphs,E);certs.push({kind,N,aux:P.aux,baseBridges:P.baseBridges,...lift});
 }
 for(let trial=0;trial<40;trial++){
  let mod=Array.from({length:7},()=>c3[random(c3.length)]),raw=[];
  for(let j=0;j<3;j++){let a=2*j+1,b=a+1;raw.push([0,a],[0,b]);for(let i=0;i<5;i++)raw.push([a,b])}
  run(mod,raw,"six-port density on cut lobes",{0:mod[0].groups.flat()});
 }
 for(let trial=0;trial<30;trial++){
  let N=5+random(5),V=Array.from({length:N},(_,i)=>i),mod=V.map(()=>cAll[random(cAll.length)]),raw=[];
  for(let r=0;r<3;r++){let W=shuffle(V);for(let j=0;j<N;j++)raw.push([W[j],W[(j+1)%N]])}run(mod,raw,"any nontrivial groups, 2-vertex-connected");
 }
 for(let trial=0;trial<20;trial++){
  let N=5+random(5),V=Array.from({length:N},(_,i)=>i),mod=V.map(()=>high3[random(high3.length)]),raw=[];
  for(let r=0;r<3;r++){let W=shuffle(V);for(let j=0;j<N;j++)raw.push([W[j],W[(j+1)%N]])}run(mod,raw,"higher-degree six-port density");
 }
 // Three-port all-good and one-bad-pair fragments on cubic 3-edge-connected quotients.
 const three=apex.filter(a=>a.good.filter(Boolean).length>=2).map(a=>{let r=apexData(graphs,a,true);const pals=[[0,1],[0,2],[1,2]],bad=pals.filter((_,j)=>!a.good[j]);r.groups=bad.length?[bad[0],[0,1,2].filter(i=>!bad[0].includes(i))]:[[0],[1],[2]];return r});
 for(let trial=0;trial<20;trial++){
  let N=6+2*random(4),V=shuffle(Array.from({length:N},(_,i)=>i)),mod=V.map(()=>three[random(three.length)]),raw=[];
  for(let i=0;i<N;i++)raw.push([V[i],V[(i+1)%N]]);for(let i=0;i<N/2;i++)raw.push([V[i],V[i+N/2]]);run(mod,raw,"three-port one bad turn allowed");
 }
 for(let t=0;t<30;t++){let mod=Array.from({length:5},()=>four[random(four.length)]),raw=[];for(let j=0;j<2;j++){let a=1+2*j,b=a+1;raw.push([0,a],[0,b]);for(let k=0;k<3;k++)raw.push([a,b]);}run(mod,raw,"four-port density on cut lobes",{0:mod[0].groups.flat()});}
 return {hist,fourHist,classes:classes.map(({id,n,cubic,groups})=>({id,n,cubic,groups})),certs};
}
function abstractTests(){
 let no=0,yes=0,dense=0,Kotzig=0,split=0,cases=0;
 for(let t=0;t<400;t++){
  let N=3+random(5),c=1+random(4),raw=[];
  for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)if(random(100)<25+random(65))raw.push([i,j]);
  if(!raw.length)continue;let degree=Array(N).fill(0),E=raw.map(([u,v])=>({u,v,a:degree[u]++,b:degree[v]++}));
  let G=degree.map(d=>{let W=shuffle(Array.from({length:d},(_,i)=>i)),A=[];while(W.length)A.push(W.splice(0,1+random(Math.min(c,W.length))));return A;});
  let cycle=directGoodCycle(N,G,E),p=pGadgetCycle(N,G,E);check(!!cycle===!!p,"direct vs P-gadget cycle");cases++;
  if(cycle)yes++;else{no++;check(E.length<=c*(N-1),"density lemma failure");
    let A=adjGraph(N,E);
    // Verify the local-split obstruction on connected components with no monochrome vertices.
    let C=component(A,E,E[0].u,new Set());if(C.size===N&&G.every(x=>x.length>=2)){
       let H=pGadget(N,G,E),B=bridges(H.A,H.aux);Kotzig+=1;check(H.base.some(i=>B.has(i)));
       let found=false;
       for(let v=0;v<N&&!found;v++)for(const group of G[v]){
        let Q=E.map(e=>({...e}));for(const e of Q){if(e.u===v&&group.includes(e.a))e.u=N;if(e.v===v&&group.includes(e.b))e.v=N;}
        let Z=adjGraph(N+1,Q);if(component(Z,Q,0,new Set()).size<N+1){found=true;break;}
       }check(found,"local split absent");split++;
    }
  }if(E.length>=c*N){dense++;check(cycle,"dense no cycle");}
 }
 return {cases,yes,no,dense,Kotzig,split};
}
function controlDensity(){
 const out=[];
 // Bundled tree edges with c parallel copies per tree edge: no good circuit;
 // every nonroot vertex has a separate local class for each neighboring vertex.
 for(let c=1;c<=4;c++)for(let n=2;n<=8;n++){
  let E=[],G=Array.from({length:n},()=>[]),d=Array(n).fill(0);
  for(let v=1;v<n;v++){const u=random(v),A=[],B=[];for(let j=0;j<c;j++){let a=d[u]++,b=d[v]++;A.push(a);B.push(b);E.push({u,v,a,b})}G[u].push(A);G[v].push(B)}
  check(E.length===c*(n-1)&&!directGoodCycle(n,G,E)&&!pGadgetCycle(n,G,E));out.push({kind:"tight bundled tree",n,c,m:E.length})
 }
 // Two doubled triangles sharing one central vertex; all vertices have >=2 groups,
 // every simple quotient cycle is a digon or one triangle, and each is bad.
 const E=[],d=Array(5).fill(0),G=Array.from({length:5},()=>[]),central=[[],[]];
 for(const [u,v,j] of [[0,1,0],[1,2,0],[2,0,0],[0,3,1],[3,4,1],[4,0,1]]){
  let A=[],B=[];for(let k=0;k<2;k++){let a=d[u]++,b=d[v]++;A.push(a);B.push(b);E.push({u,v,a,b})}
  if(u===0)central[j].push(...A);else G[u].push(A);if(v===0)central[j].push(...B);else G[v].push(B);
 }G[0]=central;
 check(G.every(x=>x.length>=2)&&!directGoodCycle(5,G,E)&&!pGadgetCycle(5,G,E));
 const H=pGadget(5,G,E),Br=bridges(H.A,H.aux);check(H.base.some(i=>Br.has(i)));
 out.push({kind:"color-separating cut, all vertices multicolor",n:5,c:4,m:E.length,matchingBridges:H.base.filter(i=>Br.has(i)).length});
 return out;
}
// Pass 246: gapped-menu seed absorption and principal binary order check.
const skey=A=>A.join(","),isPower=n=>n>=4&&(n&(n-1))===0,slack=A=>A.at(-1)-2*A[0];
function sumi(A,B){return [...new Set(A.flatMap(a=>B.map(b=>a+b)))].sort((a,b)=>a-b)}
function menuBank(graphs){
 const rows=[],cat=new Map();for(const [id,g] of Object.entries(graphs)){
 const degree=Array.from({length:g.n},(_,i)=>g.edges.filter(e=>e.includes(i)).length+g.stubs.filter(v=>v===i).length),cubic=degree.every(d=>d===3),A=Array.from({length:g.n},()=>[]);for(const [u,v]of g.edges){A[u].push(v);A[v].push(u)}let M=[];
 for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){let m=0;function dfs(u,seen,k){if(u===g.stubs[j]){m|=1<<k;return}for(const v of A[u])if(!(seen>>v&1))dfs(v,seen|1<<v,k+1)}dfs(g.stubs[i],1<<g.stubs[i],0);let S=Array.from({length:31},(_,i)=>i+1).filter(i=>m>>(i-1)&1);M.push({i,j,S});cat.set(skey(S),S)}
 rows.push({id,cubic,n:g.n,M});
 }return {rows,all:[...cat.values()]};
}
function seed(A,G){let best=null;for(let i=0;i<A.length;i++){let j=i;while(j+1<A.length&&A[j+1]===A[j]+1)j++;if(A[j]>=2*A[i]&&A[j]-A[i]>=G-1){let L=A[i],U=A[j],loss=2*(L-A[0])+A.at(-1)-U;if(!best||loss<best.loss)best={L,U,loss}}i=j}return best}
function H(A){if(!A.length)return [];if(A.at(-1)===0)return [0];let a=H(A.filter(x=>!(x%2)).map(x=>x>>1)),b=H(A.filter(x=>x%2).map(x=>x>>1)),B=new Set(b);return [...new Set([...a,...b].map(x=>2*x).concat(a.filter(x=>B.has(x)).map(x=>2*x+1)))].sort((a,b)=>a-b)}
function Hlinear(A){const piv=new Map();for(const a of A){let M=0n;for(let b=a;;b=(b-1)&a){M|=1n<<BigInt(b);if(!b)break}while(M){let d=0;while(!(M>>BigInt(d)&1n))d++;if(piv.has(d))M^=piv.get(d);else{piv.set(d,M);break}}}return [...piv.keys()].sort((a,b)=>a-b)}
function binaryCheck(As,total){let J=[0];for(const A of As)J=sumi(J,H(A));const set=new Set(J),L=total[0],U=total.at(-1),forbidden=[];
 for(let D=4;D<=U;D*=2)if(D>=L){let m=-1;for(let x=0;x<=U-L;x++)if(((D-L)&x)===D-L&&!(x&D))m=x;check(m>=0);forbidden.push(m)}
 return forbidden.some(m=>set.has(m));
}
function prefix(wide,G,initial=[0],t=0,triangleMode=false){
 let states=[{ids:[],A:initial}],levels=[],bad=[],loss=0,worst=null,firstSeeds=0,stats={arith:0,actual:0,missed:0,checked:0};
 for(let k=1;k<=20;k++){let N=[];for(const x of states)for(let j=x.ids.at(-1)??0;j<wide.length;j++){let A=sumi(x.A,wide[j]),ids=[...x.ids,j],z=seed(A,G);if(z){firstSeeds++;if(z.loss>loss){loss=z.loss;worst={ids,menus:ids.map(i=>wide[i]),A,...z}}}else N.push({ids,A})}
   states=N;levels.push(N.length);
   if(k>=Math.max(t,triangleMode?1:2))for(const x of states){let actual=x.A.some(isPower),arith=binaryCheck([...(triangleMode?[initial]:[]),...x.ids.map(i=>wide[i])],x.A);stats.checked++;stats.actual+=actual;stats.arith+=arith;stats.missed+=actual&&!arith;check(!arith||actual,"false binary positive");if(!actual)bad.push({k,t,ids:x.ids,menus:x.ids.map(i=>wide[i]),prices:x.A});}
   if(!states.length)break;
 }check(states.length===0,"finite seed search not closed");return {levels,bad,loss,worst,firstSeeds,stats};
}
function groupClass(rows,allowed){
 const result=[],hist={},four={};
 for(const row of rows){const map=new Map(row.M.map(x=>[x.i+","+x.j,allowed.has(skey(x.S))]));
 function group(L){const p=Array.from({length:6},(_,i)=>i),root=x=>{while(p[x]!==x)x=p[x];return x};for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++)if(!map.get(L[i]+","+L[j]))p[root(L[i])]=root(L[j]);let G={};for(let x of L)(G[root(x)]??=[]).push(x);return Object.values(G)}
 const groups=group([0,1,2,3,4,5]),k=row.cubic?"cubic":"higher",sig=groups.map(a=>a.length).sort((a,b)=>b-a).join(",");(hist[k]??={})[sig]=((hist[k]??{})[sig]||0)+1;result.push({id:row.id,cubic:row.cubic,groups});
 const H=four[k]??={cap2:0,multi:0,total:0};for(let S=1;S<64;S++)if(pop(S)===4){let G=group(Array.from({length:6},(_,i)=>i).filter(i=>S>>i&1));H.total++;H.cap2+=Math.max(...G.map(a=>a.length))<=2;H.multi+=G.length>=2;}
 }return {result,hist,four};
}
function liftPrices(W,mod,graphs,E){
 let turns=W.map((x,i)=>{let a=W[(i+W.length-1)%W.length].b,b=x.a,k=[a,b].sort((x,y)=>x-y).join(","),S=mod[x.u].menus.get(k);check(S&&S.length);return {u:x.u,a,b,S}});
 let dp=new Map([[0,[]]]);for(let x of turns){let M=new Map();for(const [p,C] of dp)for(const s of x.S)if(!M.has(p+s))M.set(p+s,[...C,s]);dp=M}
 let D=[...dp.keys()].filter(isPower).sort((a,b)=>a-b)[0];check(D!==undefined,"price theorem failed");const prices=dp.get(D),physical=[];
 for(let i=0;i<turns.length;i++){let x=turns[i];let P=exactPath(graphs[mod[x.u].id],x.a,x.b,prices[i]-1);check(P,"missing gapped physical path");physical.push(...P.map(p=>x.u*32+p));}
 const cross=new Set(E.flatMap(({u,v,a,b})=>{let A=u*32+graphs[mod[u].id].stubs[a],B=v*32+graphs[mod[v].id].stubs[b];return [A+","+B,B+","+A]}));
 check(physical.length===D&&new Set(physical).size===D);
 for(let i=0;i<D;i++){let a=physical[i],b=physical[(i+1)%D],u=a>>5,v=b>>5;if(u===v)check(graphs[mod[u].id].edges.some(([x,y])=>((a&31)===x&&(b&31)===y)||((a&31)===y&&(b&31)===x)));else check(cross.has(a+","+b))}
 return {D,modules:W.length,prices,allIndividualIntervals:turns.every(x=>x.S.some((a,i)=>{let j=i;while(j+1<x.S.length&&x.S[j+1]===x.S[j]+1)j++;return x.S[j]>=2*a})),wide:turns.filter(x=>slack(x.S)>=0).length,triangle:turns.filter(x=>skey(x.S)==="2,3").length};
}
function fixturePrices(graphs,bank,raw,tri){
 const by=new Map(bank.rows.map(r=>[r.id,r])),mk=x=>({...x,menus:new Map(by.get(x.id).M.map(z=>[z.i+","+z.j,z.S]))}),cubic=raw.result.filter(x=>x.cubic&&Math.max(...x.groups.map(z=>z.length))<=3&&new Set(graphs[x.id].stubs).size===6).map(mk),higher=raw.result.filter(x=>!x.cubic&&Math.max(...x.groups.map(z=>z.length))<=3&&new Set(graphs[x.id].stubs).size===6).map(mk),mix=tri.result.filter(x=>x.cubic&&Math.max(...x.groups.map(z=>z.length))<=2&&new Set(graphs[x.id].stubs).size===6).map(mk);
 const triangle={id:"triangle",groups:[[0],[1],[2]],menus:new Map([["0,1",[2,3]],["0,2",[2,3]],["1,2",[2,3]]])};graphs.triangle={n:3,edges:[[0,1],[1,2],[2,0]],stubs:[0,1,2]};
 let out=[];
 function fixture(mod,rawE,kind,forced={}){
   const N=mod.length,E=rawE.map(([u,v])=>({u,v,a:-1,b:-1})),U=Array.from({length:N},()=>[]);
   for(let j=0;j<E.length;j++){let e=E[j];U[e.u].push([j,"a"]);U[e.v].push([j,"b"])}
   for(let j=0;j<N;j++){let port=forced[j]||shuffle(mod[j].groups.flat());check(port.length===U[j].length);for(let k=0;k<port.length;k++)E[U[j][k][0]][U[j][k][1]]=port[k]}
   const P=pGadgetCycle(N,mod.map(x=>x.groups),E);check(P,"no compatible cycle");const direct=directGoodCycle(N,mod.map(x=>x.groups),E);check(direct,"DFS incompatible");let r=liftPrices(P.W,mod,graphs,E);out.push({kind,N,matchingBridges:P.baseBridges,...r});
 }
 for(let t=0;t<30;t++){let mod=Array.from({length:7},()=>cubic[random(cubic.length)]),rawE=[];for(let j=0;j<3;j++){let a=2*j+1,b=a+1;rawE.push([0,a],[0,b]);for(let z=0;z<5;z++)rawE.push([a,b])}fixture(mod,rawE,"cubic wide cut lobes")}
 for(let t=0;t<30;t++){let N=5+random(5),V=Array.from({length:N},(_,i)=>i),mod=V.map(()=>random(2)?cubic[random(cubic.length)]:higher[random(higher.length)]),rawE=[];for(let j=0;j<3;j++){let W=shuffle(V);for(let z=0;z<N;z++)rawE.push([W[z],W[(z+1)%N]])}fixture(mod,rawE,"mixed six-port wide")}
 for(let t=0;t<30;t++){let n=3+random(5),N=3*n,mod=Array.from({length:N},(_,i)=>i<n?mix[random(mix.length)]:triangle),rawE=[];for(let j=0;j<2*n;j++)for(let z=0;z<3;z++)rawE.push([n+j,(j+z)%n]);fixture(mod,rawE,"independent triangles and strict-wide six-poles")}
 // A physical ring of five gapped turns of 35062; none has a wide interval itself.
 const id="35062",mod=Array.from({length:5},()=>({id,menus:new Map([["0,1",[4,5,13,14,15,16]]])})),E=Array.from({length:5},(_,i)=>({u:i,v:(i+1)%5,a:1,b:0})),Q=E.map((e,j)=>({...e,e:j}));let r=liftPrices(Q,mod,graphs,E);check(!r.allIndividualIntervals);out.push({kind:"all five individually bad gapped turns",N:5,...r});
 return out;
}
function main246(graphs){
 const bank=menuBank(graphs),G=Math.max(...bank.all.flatMap(A=>A.slice(1).map((a,i)=>a-A[i]))),wide=bank.all.filter(A=>slack(A)>=0),strict=wide.filter(A=>slack(A)>0);
 for(const A of bank.all)check(skey(H(A))===skey(Hlinear(A)),"H recurrence");
 const base=prefix(wide,G),tri=[];for(let t=1;t<G-1;t++)tri.push(prefix(strict,G,Array.from({length:t+1},(_,i)=>2*t+i),t,true));
 const dropRaw=[[2,5,6,7],[5,6,7,8,9,10],[2,5,6]],raw=new Set(wide.filter(A=>!dropRaw.some(B=>skey(A)===skey(B))).map(skey));
 const dropTri=[[3,4,8,9,11,12],[2,5,6],[4,5,11,12,13,14],[4,5,12,13,14,15,16],[4,5,12,13,14,15],[4,5,13,14,15,16]],mixed=new Set(strict.filter(A=>!dropTri.some(B=>skey(A)===skey(B))).map(skey));
 check(base.bad.every(x=>x.menus.some(A=>!raw.has(skey(A)))));check([...base.bad,...tri.flatMap(x=>x.bad)].every(x=>x.menus.some(A=>!mixed.has(skey(A)))));
 const R=groupClass(bank.rows,raw),T=groupClass(bank.rows,mixed),full=groupClass(bank.rows,new Set(wide.map(skey))),fixtures=fixturePrices(graphs,bank,R,T);
 return {catalog:bank.all,wide,strict,G,base,tri,dropRaw,dropTri,raw:R,mixed:T,full,fixtures};
}
// Explore triangle/pentagon overlap clusters in subcubic dyadic-free graphs.
const assert=(x,m="assertion")=>{if(!x)throw Error(m)};
const pow=new Set([4,8,16,32]);
function adj(n,E){let A=Array.from({length:n},()=>[]);for(let[a,b]of E){A[a].push(b);A[b].push(a)}return A}
function cycles(n,E,targets=[3,4,5,8,16]){const A=adj(n,E),cap=Math.min(n,Math.max(...targets)),want=new Set(targets),C=[];for(let s=0;s<n;s++){let P=[s],V=new Set(P);function dfs(u){if(want.has(P.length)&&A[u].includes(s)&&P[1]<u)C.push(P.slice());if(P.length===cap)return;for(let v of A[u])if(v>s&&!V.has(v)){V.add(v);P.push(v);dfs(v);P.pop();V.delete(v)}}dfs(s)}return C}
function containsDyadic(n,E){const A=adj(n,E),cap=Math.min(n,32);for(let s=0;s<n;s++){let P=[s],V=new Set(P);function dfs(u){if(pow.has(P.length)&&A[u].includes(s)&&P[1]<u)return true;if(P.length===cap)return false;for(let v of A[u])if(v>s&&!V.has(v)){V.add(v);P.push(v);if(dfs(v))return true;P.pop();V.delete(v)}return false}if(dfs(s))return true;}return false}
const keyE=E=>E.map(([a,b])=>a<b?a+","+b:b+","+a).sort().join(";");
function extensions(n,E,L){
 const A=adj(n,E),old=new Set(keyE(E).split(";")),out=new Map(),raw=new Set();
 for(let s=0;s<n;s++){
 let P=[s],used=new Set(P),edges=[],D=A.map(a=>a.length),m=n;
 function add(u,v){const k=u<v?u+","+v:v+","+u;if(old.has(k))return 0;if(D[u]>=3||D[v]>=3)return -1;D[u]++;D[v]++;edges.push([u,v]);return 1}
 function pop(u,v,z){if(z===1){D[u]--;D[v]--;edges.pop()}}
 function rec(u){
  if(P.length===L){if(P[1]>P.at(-1))return;const z=add(u,s);if(z<0)return;
   if(edges.length){const F=[...E,...edges.map(e=>e.slice())],k=keyE(F);if(!raw.has(k)){raw.add(k);if(!containsDyadic(m,F))out.set(k,{n:m,E:F,added:P.slice(),L})}}
   pop(u,s,z);return;
  }
  for(let v=s+1;v<=m;v++)if(!used.has(v)){
   let fresh=v===m;if(fresh){D.push(0);m++}let z=add(u,v);if(z>=0){used.add(v);P.push(v);rec(v);P.pop();used.delete(v);pop(u,v,z)}if(fresh){m--;D.pop()}
  }
 }rec(s);
 }
 return {out:[...out.values()],raw:raw.size};
}
function invariant(n,E){let A=adj(n,E),c=A.map(a=>a.length),C=cycles(n,E,[3,5]);let h=c.map((d,i)=>d+":"+C.filter(p=>p.length===3&&p.includes(i)).length+":"+C.filter(p=>p.length===5&&p.includes(i)).length);for(let k=0;k<n;k++){let z=h.map((x,i)=>x+"("+A[i].map(j=>h[j]).sort().join("|")+")"),keys=[...new Set(z)].sort();let t=z.map(x=>keys.indexOf(x));if(t.every((x,i)=>String(x)===String(h[i])))break;h=t.map(String)}return n+"|"+E.length+"|"+h.slice().sort().join(",")+"|"+C.filter(p=>p.length===3).length+"|"+C.filter(p=>p.length===5).length}
function iso(g,h){if(g.n!==h.n||g.E.length!==h.E.length)return false;let A=adj(g.n,g.E),B=adj(h.n,h.E),D=A.map(x=>x.length),F=B.map(x=>x.length),m=new Int16Array(g.n).fill(-1),used=new Uint8Array(g.n);function rec(i){if(i===g.n)return true;let u=-1,best=null;for(let a=0;a<g.n;a++)if(m[a]<0){let cand=[];for(let b=0;b<g.n;b++)if(!used[b]&&D[a]===F[b]&&A[a].filter(x=>m[x]>=0).every(x=>B[b].includes(m[x]))){let good=true;for(let v=0;v<g.n;v++)if(m[v]>=0&&B[b].includes(m[v])!==A[a].includes(v)){good=false;break}if(good)cand.push(b)}if(!cand.length)return false;if(!best||cand.length<best.length){best=cand;u=a;if(cand.length===1)break}}for(let b of best){m[u]=b;used[b]=1;if(rec(i+1))return true;m[u]=-1;used[b]=0}return false}return rec(0)}
function explore(limit=20){let seeds=[3,5].map(L=>({n:L,E:Array.from({length:L},(_,i)=>[i,(i+1)%L]),path:[L]})),all=[],bins=new Map(),outEdges=[],max=0,front=[];
 function put(g){let k=invariant(g.n,g.E),B=bins.get(k)||[];for(let i of B)if(iso(all[i],g))return i;let i=all.length;all.push({...g,id:i});B.push(i);bins.set(k,B);return i}
 seeds.forEach(put);
 for(let i=0;i<all.length;i++){let g=all[i];if(g.n>limit){front.push(i);continue}let links=[];for(let L of [3,5]){let x=extensions(g.n,g.E,L);for(let q of x.out){let j=put({...q,path:[...g.path,L]});links.push({j,L,added:q.added})}}outEdges.push({i,links});max=Math.max(max,g.n);if(all.length>10000)break}
 return {all,outEdges,front,max};
}
function independentAudit(g,bank){
 let records=[];
 // enumerate every position-injection of existing vertices and fresh symbols,
 // with position zero old; no path-extension pruning or canonical orientation.
 for(const L of [3,5]){
 let n=g.n,E=g.E,old=new Set(E.map(([a,b])=>a<b?a+","+b:b+","+a)),seen=new Set(),valid=new Set(),targets=new Set(),attempt=0;
 for(let mask=1;mask<1<<L;mask++)if(mask&1){
  let P=[],used=new Set();
  function rec(i,f){
   if(i===L){attempt++;let F=E.map(x=>x.slice()),D=adj(n+f,E).map(x=>x.length),K=new Set(old),added=0;
    for(let j=0;j<L;j++){let a=P[j],b=P[(j+1)%L],s=a<b?a+","+b:b+","+a;if(K.has(s))continue;K.add(s);F.push([a,b]);D[a]++;D[b]++;added++}
    if(!added||D.some(d=>d>3))return;
    const key=[...K].sort().join(";");if(seen.has(key))return;seen.add(key);
    // Independent literal traversal instead of first search early-exit.
    if(cycles(n+f,F,[4,8,16,32]).length)return;valid.add(key);
    let h=bank.find(x=>iso({n:n+f,E:F},x));assert(h,"independent missing state");targets.add(h.id);return;
   }
   if(mask>>i&1){for(let u=0;u<n;u++)if(!used.has(u)){used.add(u);P.push(u);rec(i+1,f);P.pop();used.delete(u);}}
   else{P.push(n+f);rec(i+1,f+1);P.pop();}
  }rec(0,0);
 }
 const oldSearch=extensions(n,E,L),oldTypes=new Set(oldSearch.out.map(h=>bank.find(x=>iso(h,x)).id));assert([...oldTypes].every(x=>targets.has(x))&&oldTypes.size===targets.size,"closure mismatch");
 records.push({id:g.id,L,attempt,anchoredLegal:seen.size,dyadicFree:valid.size,targets:[...targets].sort((a,b)=>a-b)});
 }return records;
}
function menus247(g){
 const A=adj(g.n,g.E),ports=Array.from({length:g.n},(_,i)=>i).filter(i=>A[i].length===2),M=[];let maxD=0;
 for(let i=0;i<ports.length;i++){
 let D=new Map([[ports[i],0]]),Q=[ports[i]];for(const u of Q)for(const v of A[u])if(!D.has(v)){D.set(v,D.get(u)+1);Q.push(v)}
 for(let j=i+1;j<ports.length;j++){
 let R=new Map();function dfs(u,V,P){if(u===ports[j]){let len=P.length;if(!R.has(len))R.set(len,P.slice());return}for(const v of A[u])if(!(V>>v&1)){P.push(v);dfs(v,V|1<<v,P);P.pop()}}
 dfs(ports[i],1<<ports[i],[ports[i]]);maxD=Math.max(maxD,D.get(ports[j]));M.push({p:[i,j],sites:[ports[i],ports[j]],A:[...R.keys()].sort((a,b)=>a-b),paths:Object.fromEntries(R)})
 }}
 return {id:g.id,n:g.n,E:g.E,ports,maxD,M,cycles:cycles(g.n,g.E,[3,5])};
}
function arithRich247(){
 // P G, P T, X A/B/C/D, R. Every rich interval fills the max gap of 3.
 const M={G:[2,5],T:[3,4],A:[2,5,6],B:[3,4,6,7],C:[3,5,6],D:[4,5,7],R:[3,4,5,6,7]};
 const sum=(a,b)=>[...new Set(a.flatMap(x=>b.map(y=>x+y)))].sort((a,b)=>a-b),hit=A=>A.some(v=>v>=4&&(v&(v-1))===0);
 const parallels=[];for(const[k,A]of Object.entries(M)){let S=sum(M.R,A);assert(S.includes(8)||S.includes(16),"rich parallel");parallels.push({k,S})}
 let checked=0,miss=[];
 // Count multisets of h turns, at least one R, all old turns G,A,B,R,T,
 // at most one closing pivot C/D or extra T. All r old T spaced >=4.
 for(let h=3;h<=40;h++)for(let r=0;r<=h;r++){
   if(r>=2&&h<4*(r-1)+3)continue;
   for(const pivot of ["G","T","A","B","C","D","R"]){
     // nonterminal pivot consumes one site; terminal allowed G,A,B,R.
     for(const end of ["G","A","B","R"]){
       if(r>h-2)continue;
       let left=h-2-r,t0=r+(pivot==="T"?1:0);
       // For all remaining good types, endpoints contribute slack >=1.
       // Compute extrema for every possible choice of G/A/B/R; the relevant
       // delta only depends on h,t, and C/D presence, but low-price checks literal.
       for(let a=0;a<=left;a++)for(let b=0;b+a<=left;b++)for(let q=0;q+a+b<=left;q++){
         let g=left-a-b-q,nR=q+(end==="R")+(pivot==="R");if(!nR)continue;
         let L=g*2+a*2+b*3+q*3+r*3+M[pivot][0]+M[end][0];
         let U=g*5+a*6+b*7+q*7+r*4+M[pivot].at(-1)+M[end].at(-1);
         checked++;
         let p=4;while(p<L)p*=2;
         if(p>U){assert(h===3&&r===1&&pivot==="T"&&end==="R","unexpected rich good suffix miss");miss.push({h,r,pivot,end,L,U})}
       }
     }
   }
 }
 return {parallels,checked,miss};
}
function sumsets247(){
 const M=[[3,4,5,6],[2,5,6],[3,4,5,6,7],[4,5,6,7,8],[3,4,6,7,8],[2,5,6,7],[3,4,6,7]],G=3;
 const sum=(A,B)=>[...new Set(A.flatMap(x=>B.map(y=>x+y)))].sort((a,b)=>a-b),hit=A=>A.some(v=>v>=4&&(v&(v-1))===0);
 function seed(A){for(let i=0;i<A.length;i++){let j=i;while(j+1<A.length&&A[j+1]===A[j]+1)j++;if(A[j]>=2*A[i]&&A[j]-A[i]>=G-1)return true;i=j}return false}
 let current=[{ids:[],A:[0]}],levels=[],short=[];
 for(let k=1;k<=9;k++){let N=[];for(let x of current)for(let j=x.ids.at(-1)??0;j<M.length;j++){let A=sum(x.A,M[j]);if(!seed(A))N.push({ids:[...x.ids,j],A})}current=N;levels.push(N.length);if(k>=2)for(let x of N){assert(hit(x.A),"nonlifting wide pair");short.push({k,...x})}if(!N.length)break}
 assert(!current.length);
 // A triangle contributes [2,3]. If t>=1 adjacent wide module R4/5 or X on each triangle seam,
 // one such turn is [3,4,6,7] or [3,4,5,6,7] and fills to [5,10].
 for(let j of [2,6])assert(sum([2,3],M[j]).join(",")==="5,6,7,8,9,10");
 return {M,G,levels,short};
}
function fixture247(bank,menus){
 const graphs={},local=[];
 for(let g of menus){let id="cluster"+g.id;graphs[id]={n:g.n,edges:g.E,stubs:g.ports};local[g.id]={id,menus:new Map(g.M.map(x=>[x.p.join(","),x.A])),type:g.id,groups:null};}
 // T: singleton classes; X: central short-arm port 0 versus all four outer;
 // R2 and R4 forbidden narrow pairs; R6 delete 4,5,7,8 turn, R5 all allowed.
 local[0].groups=[[0],[1],[2]];local[2].groups=[[0,2],[1,3]];local[3].groups=[[0],[1,2,3,4]];local[4].groups=[[0,2],[1]];local[5].groups=[[0],[1],[2]];local[6].groups=[[0,1],[2],[3]];
 const menuAt=(mod,e,v)=>e.u===v?e.a:e.b;
 function build(mod,E0){let N=mod.length,E=E0.map(([u,v])=>({u,v,a:-1,b:-1})),U=Array.from({length:N},()=>[]);for(let j=0;j<E.length;j++){let e=E[j];U[e.u].push([j,"a"]);U[e.v].push([j,"b"])}
 for(let i=0;i<N;i++){let p=shuffle(Array.from({length:graphs[mod[i].id].stubs.length},(_,j)=>j));check(p.length===U[i].length);for(let j=0;j<p.length;j++)E[U[i][j][0]][U[i][j][1]]=p[j]}
 return E}
 function exactTurn(mod,E,u,i,j){let a=menuAt(mod,E[i],u),b=menuAt(mod,E[j],u);return mod[u].menus.get([a,b].sort((a,b)=>a-b).join(","))}
 function anyCycle(mod,E){
 const N=mod.length,A=adjGraph(N,E);let out=null;
 for(let s=0;s<N;s++){
 let W=[],S=new Set([s]);function dfs(u){for(let e of A[u]){let v=other(E,e,u);if(W.length&&W.at(-1).e===e)continue;const x=E[e],a=x.u===u?x.a:x.b,b=x.u===u?x.b:x.a;
 if(v===s&&W.length){let P=[...W,{u,v,e,a,b}],DP=[0];for(let i=0;i<P.length;i++){let y=P[i],z=P[(i+P.length-1)%P.length],M=exactTurn(mod,E,y.u,z.e,y.e);DP=sumi(DP,M)}if(DP.some(isPower)){out=P;return true}}
 if(v>s&&!S.has(v)){S.add(v);W.push({u,v,e,a,b});if(dfs(v))return true;W.pop();S.delete(v)}
 }return false}if(dfs(s))break;
 }check(out,"no quotient dyadic");return out;
 }
 function longest(mod,E){
 let N=mod.length,A=adjGraph(N,E),best=null;
 function tag(u,i,j){let M=exactTurn(mod,E,u,i,j),k=M.join(",");if(mod[u].type===1)return k==="3,4"?"T":"G";if(mod[u].type===3)return k==="2,5,6"||k==="3,4,6,7"?"G":"X";return "G"}
 for(let s=0;s<N;s++){const S=new Set([s]),P=[s],F=[],T=[];function dfs(u){
  if(!best||F.length>best.edges.length||F.length===best.edges.length&&T.length<best.T.length)best={sites:P.slice(),edges:F.slice(),T:T.slice()};
  for(let e of A[u]){let v=other(E,e,u);if(S.has(v))continue;let k=F.length?tag(u,F.at(-1),e):"G";if(k==="X")continue;if(k==="T"&&T.length&&P.length-1-T.at(-1)<4)continue;
   if(k==="T")T.push(P.length-1);F.push(e);P.push(v);S.add(v);dfs(v);S.delete(v);P.pop();F.pop();if(k==="T")T.pop();
  }
 }dfs(s);}return best;
 }
 let records=[];
 for(let t=0;t<60;t++){
  // P/pure theta/R (type 5); base cubic Moebius ladder; add cycle to deg5 sites.
  let N=8+2*random(3),V=shuffle(Array.from({length:N},(_,i)=>i)),M=2+random(N-3),Pset=shuffle(V).slice(0,M),mod=Array.from({length:N},(_,i)=>local[Pset.includes(i)?(random(2)?1:3):5]),raw=[];
  for(let i=0;i<N;i++)raw.push([V[i],V[(i+1)%N]]);for(let i=0;i<N/2;i++)raw.push([V[i],V[i+N/2]]);
  let W=shuffle(Pset);for(let i=0;i<W.length;i++)raw.push([W[i],W[(i+1)%W.length]]);
  const E=build(mod,raw),B=longest(mod,E),P0=B.sites,terminal=P0.at(-1),term=mod[terminal].type;
  if(term===5){const A=adjGraph(N,E),i=A[terminal].filter(e=>e!==B.edges.at(-1)).map(e=>({e,p:P0.indexOf(other(E,e,terminal))})).sort((a,b)=>a.p-b.p);
   // Some test quotients already have a parallel dyadic and the longest-path proof assumes no parallel at R.
   if(i.every(x=>x.p>=0)&&i[0].p!==i[1].p&&i[1].p<P0.length-2){
    let j=i[0].p,steps=[];for(let k=j;k<P0.length-1;k++){let e=B.edges[k],u=P0[k],v=P0[k+1],a=menuAt(mod,E[e],u),b=menuAt(mod,E[e],v);steps.push({e,u,v,a,b})}let e=i[0].e;steps.push({e,u:terminal,v:P0[j],a:menuAt(mod,E[e],terminal),b:menuAt(mod,E[e],P0[j])});let l=liftPrices(steps,mod,graphs,E);records.push({kind:"rich terminal longer suffix",N,path:B.edges.length,...l});continue}
  }
  let C=anyCycle(mod,E),l=liftPrices(C,mod,graphs,E);records.push({kind:"P/X/rich mixed",N,path:B.edges.length,...l});
 }
 // Mixed clusters without isolated pentagon; cubic base plus degree increments. All modules have port count3/4/5.
 for(let t=0;t<60;t++){
  let N=8+2*random(3),V=shuffle(Array.from({length:N},(_,i)=>i)),n4=2+2*random(2),n5=2+random(N-n4-2),mod=V.map((_,i)=>local[i<n4?(random(2)?2:6):i<n4+n5?3:random(2)?4:5]),E0=[];
  for(let i=0;i<N;i++)E0.push([V[i],V[(i+1)%N]]);for(let i=0;i<N/2;i++)E0.push([V[i],V[i+N/2]]);
  let Q=shuffle(V.filter(i=>mod[i].type===2||mod[i].type===6));for(let i=0;i<Q.length;i+=2)E0.push([Q[i],Q[i+1]]);
  let W=shuffle(V.filter(i=>mod[i].type===3));for(let i=0;i<W.length;i++)E0.push([W[i],W[(i+1)%W.length]]);
  let E=build(mod,E0),r=pGadgetCycle(N,mod.map(x=>x.groups),E);check(r&&r.baseBridges===0);let l=liftPrices(r.W,mod,graphs,E);records.push({kind:"mixed overlap clusters",N,...l});
 }
 // Independent singleton triangles and permitted neighbors R4/R5/X only.
 for(let t=0;t<30;t++){
 let N=8+2*random(3),mod=Array.from({length:N},(_,i)=>local[i%2===0?0:random(2)?3:random(2)?4:5]),E0=[];
 for(let i=0;i<N;i++)E0.push([i,(i+1)%N]);for(let i=0;i<N/2;i++)E0.push([i,(i+N/2)%N]);
 // ensure complement matching also crosses parity; if N/2 even, pair each even to an odd
 if((N/2)%2===0){E0=E0.slice(0,N);for(let j=0;j<N;j+=2)E0.push([j,(j+3)%N])}
 // if matched only one X, convert to R5; add cycle on X subset.
 let W=Array.from({length:N},(_,i)=>i).filter(i=>mod[i].type===3);if(W.length===1){mod[W[0]]=local[5];W=[]}if(W.length)for(let i=0;i<W.length;i++)E0.push([W[i],W[(i+1)%W.length]]);
 let E=build(mod,E0),r=pGadgetCycle(N,mod.map(x=>x.groups),E);check(r);let l=liftPrices(r.W,mod,graphs,E);records.push({kind:"independent triangles",N,...l});
 }
 return {records,kinds:records.reduce((a,x)=>(a[x.kind]=(a[x.kind]||0)+1,a),{})};
}
// Scaled cap search for the triangle/pentagon overlap cluster bank.
function menu(n,E,ports){
 const k=ports.length,A=Array.from({length:n},()=>[]);for(const[u,v] of E){A[u].push(v);A[v].push(u)}
 const S=Array.from({length:k},()=>Array(k).fill(null));for(let a=0;a<k;a++)for(let b=a+1;b<k;b++){const M=[];function dfs(u,V,len){if(u===ports[b]){M.push({len,V});return}for(const v of A[u])if(!(V>>v&1))dfs(v,V|1<<v,len+1)}dfs(ports[a],1<<ports[a],0);S[a][b]=M}
 let R={};function pairings(L){if(!L.length)return [[]];let [a,...B]=L,out=[];for(let i=0;i<B.length;i++)for(let P of pairings(B.filter((_,j)=>j!==i)))out.push([[a,B[i]],...P]);return out}
 for(let mask=1;mask<1<<k;mask++){let L=Array.from({length:k},(_,i)=>i).filter(i=>mask>>i&1);if(L.length%2)continue;let Ms=pairings(L),out=[];
 for(const P of Ms){let price=0;function rec(i,V,len){if(i===P.length){price|=1<<len;return}const[a,b]=P[i];for(let x of S[a][b])if(!(x.V&V))rec(i+1,V|x.V,len+x.len)}rec(0,0,0);out.push({P,price})}
 function linked(P,Q){let a=P[0][0],V=new Set([a]),a0=[a];for(let u of a0)for(let R of [P,Q]){let p=R.find(t=>t.includes(u)),v=p[0]===u?p[1]:p[0];if(!V.has(v)){V.add(v);a0.push(v)}}return V.size===L.length}
 for(let Q of out)Q.connected=out.reduce((m,P)=>linked(P.P,Q.P)?m|P.price:m,0);R[mask]=out;
 }return R
}
function scaleSearch(old,scale,maxN,opts={}){
 let target=menu(old.n,old.E,old.ports),k=old.ports.length,out=[],stats={assignments:0,nodes:0,degreeComplete:0,dyadic:0,badPrice:0},goal=opts.stopAtOne??true;
 const allPairs=Object.values(target).flatMap(r=>r.map(x=>x.P)).filter(P=>P.length===1);
 function compatible(n,E,P){
 const R=menu(n,E,P);
 for(let [mask,L]of Object.entries(R))for(let q=0;q<L.length;q++){const Q=L[q],oldMenu=target[mask][q].connected,off=(scale-1)*Q.P.length;let bits=Q.connected;for(let l=0;l<31;l++)if(bits>>l&1){let z=scale*l+off;if(z>=31||!(oldMenu>>z&1)){stats.badPrice++;return false}}}
 return true;
 }
 function local(n,E,P,d,def,lower=0){stats.nodes++;if(stats.nodes>2e6)throw Error("cap too many");
 // All path prices are monotone in edges; prune any invalid augmented test immediately.
 if(!compatible(n,E,P))return false;
 let v=-1;for(let i=0;i<n;i++)if(d[i]+def[i]<3){v=i;break}
 if(v<0){stats.degreeComplete++;out.push({n,E:E.map(e=>e.slice()),ports:P.slice()});return goal}
 const A=Array.from({length:n},()=>new Set());for(const [a,b]of E){A[a].add(b);A[b].add(a)}
 // Add missing neighbors to the first deficient vertex, with fresh names allocated in order.
 for(let u=0;u<=n&&u<maxN;u++)if(u!==v&&!A[v].has(u)&&u>=lower){
  let fresh=u===n;let F=[...E,[v,u]],N=n+(fresh?1:0),D=d.slice(),D0=def.slice();if(fresh){D.push(0);D0.push(0)}D[v]++;D[u]++;
  if(containsDyadic(N,F)){stats.dyadic++;continue}
  if(local(N,F,P,D,D0,D[v]+D0[v]<3?u+1:0)&&goal)return true;
 }
 return false
 }
 // Canonical ordered partition of boundary labels into sites, all initial sites have at least one port.
 let P=[];
 function assign(i,n){if(i===k){stats.assignments++;const d=Array(n).fill(0),def=Array(n).fill(0);for(let v of P)def[v]++;return local(n,[],P,d,def)}
  for(let u=0;u<=n&&u<maxN;u++){P.push(u);let ret=assign(i+1,Math.max(n,u+1));P.pop();if(ret&&goal)return true}return false
 }
 assign(0,0);return {stats,out,scale,maxN};
}
function main247(){const r=explore(17);assert(r.front.length===0&&r.all.length===7);const audit=r.all.flatMap(g=>independentAudit(g,r.all)),menus=r.all.map(menus247),rich=arithRich247(),wide=sumsets247();rng=1234567;const fixtures=fixture247(r.all,menus),scales=r.all.map(g=>{let ports=menus[g.id].ports;return {id:g.id,...scaleSearch({...g,ports},2,g.n-1)}});return {closure:r,audit,menus,rich,wide,fixtures,scales};}
console.log(JSON.stringify(main247(),null,2));
