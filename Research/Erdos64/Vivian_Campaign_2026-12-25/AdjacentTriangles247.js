// Pass 247 adjacent triangles addendum, node AdjacentTriangles247.js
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
// Bounded triangular-run extension of Pass 246.
function boundedTri(bank,r){
 const A=bank.all.filter(x=>slack(x)>=r),G=8,rows=[],bad=[];
 for(let t=0;t<=6;t++){
  let S=[{ids:[],A:Array.from({length:t+1},(_,i)=>2*t+i)}],levels=[],miss=[];
  for(let k=1;k<=16;k++){let N=[];for(const x of S)for(let j=x.ids.at(-1)??0;j<A.length;j++){let w=sumi(x.A,A[j]);if(!seed(w,G))N.push({ids:[...x.ids,j],A:w})}
   S=N;levels.push(N.length);if(t<=r*k&&t+k>=2)for(const x of N)if(!x.A.some(isPower))miss.push({t,k,ids:x.ids,menus:x.ids.map(i=>A[i]),prices:x.A});if(!S.length)break}
  check(!S.length,"closure not reached");rows.push({t,levels,miss});bad.push(...miss);
 }
 const drop=new Set(bad.flatMap(x=>x.menus.map(skey))),allowed=new Set(A.filter(x=>!drop.has(skey(x))).map(skey));
 // r=2 all three bad sequences contain only one distinct menu. r=3 same or t=3 singleton.
 check(bad.every(x=>new Set(x.menus.map(skey)).size===1));
 const C=groupClass(bank.rows,allowed),counts={};for(const x of C.result){const key=x.cubic?"cubic":"higher",H=counts[key]??={cap2:0,multi:0};H.cap2+=Math.max(...x.groups.map(a=>a.length))<=2;H.multi+=x.groups.length>=2}
 return {r,eligible:A.length,rows,drop:[...drop].map(s=>s.split(",").map(Number)),counts,classes:C};
}
function adjacentFixture(graphs,bank,R){
 const by=new Map(bank.rows.map(r=>[r.id,r])),mods=R.classes.result.filter(g=>g.cubic&&Math.max(...g.groups.map(x=>x.length))<=2&&new Set(graphs[g.id].stubs).size===6);
 const T={id:"triangle",groups:[[0],[1],[2]],menus:new Map([["0,1",[2,3]],["0,2",[2,3]],["1,2",[2,3]]])};graphs.triangle={n:3,edges:[[0,1],[1,2],[2,0]],stubs:[0,1,2]};
 const W=Array.from({length:4},(_,i)=>({...mods[i],menus:new Map(by.get(mods[i].id).M.map(z=>[z.i+","+z.j,z.S]))})),mod=[T,T,...W],E=[];
 // Triangles 0,1 adjacent; each has two separate neighbors. The four six-poles
 // have K4 plus a four-cycle to reach degree five internally, one triangle seam each.
 const raw=[[0,1],[0,2],[0,3],[1,4],[1,5]];
 for(let i=2;i<6;i++)for(let j=i+1;j<6;j++)raw.push([i,j]);for(let i=2;i<6;i++)raw.push([i,2+(i-1)%4]);
 let U=Array.from({length:6},()=>[]);for(let [u,v] of raw){let j=E.length;E.push({u,v,a:-1,b:-1});U[u].push([j,"a"]);U[v].push([j,"b"])}
 // Prescribe the actual circuit 0-1-4-2-0 and use cross-class pairs at 4 and 2.
 let cyc=[0,1,4,2],forced=Array.from({length:6},()=>new Map());
 for(let i=0;i<cyc.length;i++){let v=cyc[i],p=cyc[(i+cyc.length-1)%cyc.length],q=cyc[(i+1)%cyc.length],G=mod[v].groups;
  let a=G[0][0],b=G[1][0],j=U[v].find(([k])=>other(E,k,v)===p)[0],l=U[v].find(([k])=>other(E,k,v)===q)[0];forced[v].set(j,a);forced[v].set(l,b);}
 for(let v=0;v<6;v++){let left=mod[v].groups.flat().filter(a=>![...forced[v].values()].includes(a));for(let [j,key]of U[v])E[j][key]=forced[v].has(j)?forced[v].get(j):left.shift();check(left.length===0)}
 const Q=cyc.map((u,i)=>{let v=cyc[(i+1)%cyc.length],e=E.findIndex(x=>x.u===u&&x.v===v||x.u===v&&x.v===u),x=E[e];return {u,v,e,a:x.u===u?x.a:x.b,b:x.u===u?x.b:x.a}});
 const z=liftPrices(Q,mod,graphs,E);check(z.triangle===2);return {cycle:cyc,modules:mod.map(m=>m.id),quotient:E,...z};
}
const graphs={"631":{"n":10,"edges":[[0,2],[1,2],[3,4],[0,3],[2,3],[5,7],[6,7],[8,9],[5,8],[5,9],[4,8],[0,9],[3,7]],"stubs":[8,4,1,1,6,6]},"1355":{"n":9,"edges":[[0,2],[0,3],[1,2],[0,4],[2,4],[5,7],[5,8],[6,7],[1,6],[4,5],[4,7]],"stubs":[1,6,8,8,3,3]},"2237":{"n":13,"edges":[[0,2],[0,3],[1,2],[4,6],[5,6],[1,4],[1,6],[3,6],[7,9],[7,10],[8,9],[11,12],[8,11],[10,12],[7,12],[5,11],[2,11],[0,11]],"stubs":[9,10,8,3,4,5]},"2370":{"n":14,"edges":[[0,2],[0,3],[1,2],[4,6],[5,6],[1,4],[1,6],[0,5],[7,9],[7,10],[8,9],[11,13],[12,13],[8,11],[8,13],[10,11],[6,12],[2,13],[5,12]],"stubs":[4,10,9,7,3,3]},"2512":{"n":12,"edges":[[0,2],[0,3],[1,2],[4,6],[5,6],[1,6],[3,4],[0,4],[7,9],[8,9],[10,11],[7,10],[9,10],[6,8],[5,10],[5,11]],"stubs":[11,7,1,2,3,8]},"3225":{"n":14,"edges":[[0,2],[0,3],[1,2],[4,6],[4,7],[5,6],[1,5],[1,6],[3,5],[8,10],[9,10],[11,13],[12,13],[8,11],[8,13],[4,11],[7,10],[7,9]],"stubs":[9,3,2,0,12,12]},"7876":{"n":14,"edges":[[0,1],[0,2],[1,2],[3,5],[3,6],[4,5],[2,4],[2,6],[7,9],[7,10],[8,9],[11,13],[12,13],[8,11],[7,12],[9,11],[3,10],[4,12],[6,10]],"stubs":[0,1,5,8,13,13]},"8149":{"n":14,"edges":[[0,1],[0,2],[1,2],[3,5],[3,6],[4,5],[2,4],[2,5],[7,8],[7,9],[10,12],[10,13],[11,12],[9,11],[8,10],[8,12],[4,9],[6,7],[6,9]],"stubs":[0,1,11,3,13,13]},"8199":{"n":14,"edges":[[0,1],[0,2],[1,2],[3,5],[3,6],[4,5],[2,3],[2,5],[7,9],[7,10],[8,9],[11,13],[12,13],[8,11],[7,12],[9,12],[4,11],[4,13],[6,13]],"stubs":[0,1,6,8,10,10]},"8321":{"n":14,"edges":[[0,1],[0,2],[1,2],[3,5],[3,6],[4,5],[0,4],[1,3],[7,8],[7,9],[8,9],[10,12],[10,13],[11,12],[9,11],[9,13],[5,11],[6,10],[6,13]],"stubs":[7,8,4,12,2,2]},"8348":{"n":13,"edges":[[0,1],[0,2],[1,2],[3,4],[3,5],[4,5],[0,3],[6,8],[6,9],[7,8],[10,12],[11,12],[7,10],[7,12],[9,10],[2,6],[2,9]],"stubs":[4,5,8,1,11,11]},"8445":{"n":13,"edges":[[0,1],[0,2],[1,2],[3,4],[3,5],[4,5],[2,3],[6,7],[6,8],[7,8],[9,11],[9,12],[10,11],[8,10],[8,12],[4,10],[5,9],[5,12]],"stubs":[6,7,2,0,1,11]},"8468":{"n":13,"edges":[[0,1],[0,2],[1,2],[3,4],[3,5],[4,5],[0,3],[6,7],[6,8],[7,8],[9,11],[9,12],[10,11],[8,10],[8,12],[1,10],[2,9],[2,12]],"stubs":[4,6,7,11,5,5]},"9174":{"n":13,"edges":[[0,1],[0,2],[1,2],[4,6],[5,6],[3,4],[3,6],[0,4],[7,8],[7,9],[8,9],[10,11],[10,12],[11,12],[9,10],[1,11],[2,9]],"stubs":[3,12,7,8,5,5]},"9221":{"n":13,"edges":[[0,1],[0,2],[1,2],[4,6],[5,6],[3,4],[3,6],[0,5],[7,8],[7,9],[8,9],[10,11],[10,12],[11,12],[9,10],[3,11],[5,12]],"stubs":[1,2,9,7,8,4]},"9222":{"n":13,"edges":[[0,1],[0,2],[1,2],[4,6],[5,6],[3,4],[3,6],[0,5],[7,8],[7,9],[8,9],[10,11],[10,12],[11,12],[7,10],[3,11],[5,12]],"stubs":[1,2,8,4,9,9]},"9230":{"n":14,"edges":[[0,1],[0,2],[1,2],[4,6],[5,6],[3,4],[3,6],[0,5],[7,8],[7,9],[8,9],[11,13],[12,13],[10,11],[10,13],[7,11],[3,8],[5,9]],"stubs":[4,1,2,10,12,12]},"17177":{"n":16,"edges":[[0,1],[0,2],[1,2],[1,3],[4,5],[4,6],[4,7],[5,6],[3,7],[3,4],[8,9],[8,10],[8,11],[9,10],[12,13],[12,14],[12,15],[13,14],[11,13],[9,14],[5,12],[2,8],[7,15]],"stubs":[10,6,11,15,0,0]},"17178":{"n":16,"edges":[[0,1],[0,2],[1,2],[1,3],[4,5],[4,6],[4,7],[5,6],[3,7],[3,4],[8,9],[8,10],[8,11],[9,10],[12,13],[12,14],[12,15],[13,14],[11,13],[9,14],[5,12],[2,10],[7,15]],"stubs":[6,8,11,15,0,0]},"18502":{"n":16,"edges":[[0,1],[2,3],[1,2],[1,3],[4,5],[4,6],[4,7],[5,6],[0,5],[2,6],[8,9],[8,10],[9,10],[9,11],[12,13],[12,14],[12,15],[13,14],[11,15],[11,12],[3,10],[4,13],[7,15]],"stubs":[14,7,8,8,0,0]},"22167":{"n":16,"edges":[[0,1],[0,2],[0,3],[1,2],[4,5],[4,6],[4,7],[5,6],[3,5],[0,7],[1,6],[8,10],[8,11],[9,10],[12,14],[12,15],[13,14],[9,13],[9,14],[11,12],[10,15],[0,13],[3,15]],"stubs":[2,7,11,8,4,4]},"22402":{"n":15,"edges":[[0,1],[2,3],[1,2],[1,3],[4,5],[4,6],[5,6],[0,4],[2,5],[7,9],[7,10],[8,9],[11,13],[11,14],[12,13],[8,12],[8,13],[10,12],[3,7],[6,11],[6,14]],"stubs":[10,9,14,0,0,0]},"22410":{"n":15,"edges":[[0,1],[2,3],[1,2],[1,3],[4,5],[4,6],[5,6],[0,4],[2,5],[7,8],[7,9],[7,10],[8,9],[11,13],[11,14],[12,13],[10,11],[10,13],[3,8],[6,12],[6,14]],"stubs":[9,12,14,0,0,0]},"22491":{"n":16,"edges":[[0,1],[2,3],[1,2],[1,3],[4,5],[4,6],[5,6],[0,4],[2,7],[3,5],[8,9],[8,10],[8,11],[9,10],[12,13],[12,14],[12,15],[13,14],[11,15],[9,12],[6,13],[7,11],[7,8]],"stubs":[15,10,14,0,0,0]},"23121":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,7],[5,8],[6,7],[1,6],[1,7],[4,6],[9,10],[9,11],[9,12],[10,11],[13,14],[13,15],[14,15],[14,16],[12,15],[9,16],[10,13],[5,9],[8,13]],"stubs":[8,12,16,4,3,11]},"23126":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,7],[5,8],[6,7],[1,6],[1,7],[4,6],[9,11],[10,11],[9,12],[9,13],[11,12],[14,16],[15,16],[10,16],[13,16],[12,14],[5,15],[8,15]],"stubs":[4,10,13,14,8,3]},"24449":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[6,7],[1,8],[4,8],[3,5],[9,10],[11,12],[10,11],[10,12],[13,15],[13,16],[14,15],[9,13],[11,14],[12,16],[1,14],[4,15]],"stubs":[16,6,7,8,9,9]},"24695":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[5,8],[6,7],[1,8],[4,8],[9,10],[11,12],[10,11],[10,12],[13,15],[13,16],[14,15],[9,13],[11,14],[12,16],[1,14],[4,15]],"stubs":[16,3,6,7,9,9]},"25028":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[5,8],[6,7],[1,8],[1,5],[9,10],[11,12],[10,11],[10,12],[13,14],[13,15],[13,16],[14,15],[9,14],[11,15],[8,16],[6,13],[3,12]],"stubs":[7,16,9,9,4,4]},"25029":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[5,8],[6,7],[1,8],[1,5],[9,10],[11,12],[10,11],[10,12],[13,14],[13,15],[13,16],[14,15],[9,14],[11,15],[8,12],[3,16],[4,13]],"stubs":[4,16,6,7,9,9]},"25076":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[5,8],[6,7],[1,8],[1,5],[9,10],[9,11],[9,12],[10,11],[13,14],[13,15],[14,15],[12,13],[9,16],[10,14],[8,15],[3,16],[4,9]],"stubs":[11,4,16,12,6,7]},"25320":{"n":18,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[5,8],[6,7],[1,8],[4,8],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[10,14],[5,13],[6,12],[3,17]],"stubs":[15,16,7,1,4,13]},"25332":{"n":16,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[5,8],[6,7],[1,8],[4,5],[9,11],[9,12],[10,11],[13,15],[14,15],[10,13],[10,15],[9,14],[1,12],[3,14],[4,12]],"stubs":[13,15,8,6,7,11]},"25334":{"n":16,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[5,8],[6,7],[1,8],[4,5],[9,11],[9,12],[10,11],[13,15],[14,15],[10,13],[9,14],[11,13],[1,12],[3,14],[4,12]],"stubs":[8,10,6,7,15,15]},"25395":{"n":16,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[5,8],[6,7],[1,8],[4,5],[9,10],[9,11],[12,14],[12,15],[13,14],[11,13],[10,12],[9,13],[1,15],[3,10],[4,15]],"stubs":[14,6,7,8,11,11]},"26072":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[5,8],[6,7],[1,5],[3,6],[9,10],[9,11],[9,12],[10,11],[13,15],[13,16],[14,15],[12,14],[12,16],[9,14],[4,9],[8,13],[8,16]],"stubs":[7,4,1,10,11,15]},"26404":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[5,8],[6,7],[1,5],[3,8],[9,10],[9,11],[9,12],[10,11],[13,15],[13,16],[14,15],[12,14],[12,15],[9,16],[6,14],[4,16],[4,13]],"stubs":[7,9,10,11,1,8]},"27018":{"n":18,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[6,7],[6,8],[1,8],[4,8],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[10,14],[13,17],[7,12],[3,13]],"stubs":[15,16,1,4,5,5]},"27019":{"n":18,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[6,7],[6,8],[1,8],[4,8],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[10,14],[13,17],[7,13],[3,12]],"stubs":[15,16,1,4,5,5]},"27178":{"n":16,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[6,7],[6,8],[1,5],[4,5],[9,10],[9,11],[9,12],[10,11],[13,14],[13,15],[14,15],[12,15],[10,13],[7,11],[3,14],[8,9]],"stubs":[12,1,4,8,15,15]},"27193":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[6,7],[6,8],[1,5],[4,5],[9,10],[9,11],[9,12],[10,11],[13,14],[13,15],[13,16],[14,15],[12,13],[10,14],[7,11],[3,15],[8,9]],"stubs":[12,8,1,4,16,16]},"27252":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[6,7],[6,8],[1,5],[4,5],[9,10],[9,11],[9,12],[10,11],[13,14],[13,15],[14,15],[12,16],[12,13],[9,16],[7,14],[3,16],[8,15]],"stubs":[9,8,1,4,10,11]},"27275":{"n":18,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[6,7],[6,8],[1,5],[4,5],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[13,17],[7,15],[3,12],[8,14]],"stubs":[16,1,4,8,10,13]},"27278":{"n":18,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[6,7],[6,8],[1,5],[4,5],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[13,14],[7,10],[3,13],[8,17]],"stubs":[12,8,15,16,1,4]},"27401":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[6,7],[6,8],[1,5],[3,7],[9,10],[9,11],[9,12],[10,11],[13,15],[13,16],[14,15],[12,14],[12,16],[9,14],[4,9],[8,13],[8,16]],"stubs":[5,10,11,1,15,4]},"27991":{"n":18,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,6],[5,7],[5,8],[6,7],[1,8],[1,5],[4,5],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[10,14],[13,14],[6,17],[3,12]],"stubs":[7,13,4,8,15,16]},"28178":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[1,6],[1,9],[10,12],[10,13],[11,12],[14,16],[15,16],[11,14],[11,16],[10,15],[3,14],[8,12],[4,16]],"stubs":[15,4,6,9,13,13]},"28254":{"n":15,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[1,6],[1,9],[10,11],[10,12],[11,12],[13,14],[10,14],[3,11],[8,14],[4,12]],"stubs":[6,9,4,13,13,13]},"28255":{"n":16,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[1,6],[1,9],[10,11],[10,12],[13,15],[14,15],[12,13],[11,14],[11,15],[3,14],[8,10],[4,15]],"stubs":[13,6,9,4,12,12]},"28335":{"n":17,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[1,6],[1,9],[10,11],[10,12],[11,12],[14,16],[15,16],[13,14],[13,16],[10,15],[3,11],[8,15],[4,12]],"stubs":[4,6,9,13,14,16]},"28382":{"n":18,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[1,6],[1,9],[10,11],[10,12],[11,12],[14,15],[14,16],[14,17],[13,15],[10,16],[11,17],[3,13],[8,12],[4,15]],"stubs":[6,9,4,13,16,17]},"28425":{"n":18,"edges":[[0,2],[1,2],[0,3],[0,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[1,6],[1,9],[10,11],[10,12],[10,13],[11,12],[14,15],[14,16],[14,17],[15,16],[13,17],[13,14],[3,11],[8,17],[4,10]],"stubs":[15,16,4,6,9,12]},"29154":{"n":16,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[4,6],[0,5],[1,6],[8,9],[8,10],[8,11],[9,10],[12,14],[12,15],[13,14],[11,13],[9,12],[8,13],[4,11],[3,15]],"stubs":[15,14,10,7,7,7]},"29426":{"n":15,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[4,5],[9,11],[10,11],[12,14],[13,14],[9,12],[9,14],[8,11],[6,10],[1,10]],"stubs":[7,12,0,3,13,13]},"29429":{"n":15,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[4,5],[9,11],[9,12],[10,11],[10,13],[12,14],[9,14],[8,10],[6,13],[1,13]],"stubs":[12,14,0,3,7,11]},"29685":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[0,8],[9,11],[9,12],[10,11],[13,15],[13,16],[14,15],[10,13],[10,15],[9,14],[1,16],[4,16],[3,12]],"stubs":[12,11,14,6,7,5]},"29793":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[0,8],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[10,14],[6,12],[5,13],[1,17]],"stubs":[4,15,16,7,3,13]},"29806":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[0,8],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,14],[12,15],[5,17],[4,16],[3,13]],"stubs":[1,10,17,6,7,13]},"29807":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[0,8],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,14],[12,15],[1,13],[4,13],[3,17]],"stubs":[17,5,16,10,6,7]},"30005":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[0,5],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,15],[12,14],[4,17],[8,16],[3,13]],"stubs":[13,6,7,1,17,10]},"30024":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[0,5],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[15,16],[15,17],[10,14],[13,14],[4,16],[1,17],[3,12]],"stubs":[8,10,13,17,6,7]},"30026":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[0,5],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[15,16],[15,17],[10,14],[13,14],[1,12],[8,17],[3,17]],"stubs":[4,16,10,13,6,7]},"30176":{"n":16,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[0,8],[3,6],[9,10],[9,11],[10,11],[12,14],[12,15],[13,14],[11,13],[11,14],[1,9],[5,12],[4,13]],"stubs":[7,10,4,8,15,15]},"30179":{"n":16,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[0,8],[3,6],[9,10],[9,11],[10,11],[12,14],[12,15],[13,14],[11,13],[11,14],[1,9],[7,12],[4,13]],"stubs":[10,5,4,8,15,15]},"30432":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[0,8],[3,6],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,14],[12,17],[1,13],[5,10],[4,13]],"stubs":[8,15,16,17,4,7]},"30459":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[0,8],[3,6],[9,11],[10,11],[9,12],[10,13],[11,12],[14,15],[14,16],[14,17],[15,16],[13,17],[13,14],[5,17],[7,10],[4,15]],"stubs":[4,16,1,9,12,8]},"30529":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[1,8],[9,11],[9,12],[10,11],[13,15],[13,16],[14,15],[10,13],[10,15],[12,14],[9,14],[0,16],[4,16]],"stubs":[5,12,6,7,3,11]},"31385":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[0,6],[1,7],[9,10],[9,11],[9,12],[10,11],[13,14],[13,15],[13,16],[14,15],[12,13],[10,14],[3,11],[5,16],[8,15]],"stubs":[16,12,8,9,4,4]},"31390":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[0,6],[1,7],[9,10],[9,11],[10,11],[10,12],[13,14],[13,15],[13,16],[14,15],[12,16],[12,13],[3,11],[5,14],[8,16]],"stubs":[15,8,9,9,4,4]},"31404":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[0,6],[1,7],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[10,14],[3,12],[5,15],[8,17]],"stubs":[16,8,4,4,13,13]},"31405":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[0,6],[1,7],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[10,14],[3,17],[5,13],[8,12]],"stubs":[8,13,15,16,4,4]},"31701":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[0,8],[1,5],[9,10],[9,11],[9,12],[10,11],[13,14],[13,15],[13,16],[14,15],[12,13],[10,14],[6,15],[7,16],[3,11]],"stubs":[12,8,16,9,4,4]},"31718":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[0,8],[1,5],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[10,14],[6,12],[7,13],[3,17]],"stubs":[8,13,15,16,4,4]},"31732":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[0,8],[1,5],[9,11],[10,11],[9,12],[10,13],[11,12],[14,15],[14,16],[14,17],[15,16],[9,17],[12,15],[3,14],[4,10],[4,13]],"stubs":[13,17,16,8,6,7]},"31733":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[0,8],[1,5],[9,11],[10,11],[9,12],[10,13],[11,12],[14,15],[14,16],[14,17],[15,16],[13,17],[10,17],[6,14],[7,13],[3,9]],"stubs":[12,15,16,8,4,4]},"31805":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[0,5],[1,8],[9,11],[9,12],[10,11],[13,15],[13,16],[14,15],[10,14],[10,15],[12,14],[4,13],[3,9]],"stubs":[12,11,6,7,16,16]},"31928":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[0,5],[1,8],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[15,16],[15,17],[10,14],[13,14],[4,16],[3,12]],"stubs":[6,7,10,13,17,17]},"31951":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[5,8],[6,7],[4,8],[0,5],[1,8],[9,11],[10,11],[9,12],[10,13],[11,12],[14,15],[14,16],[14,17],[15,16],[9,17],[10,14],[4,15],[3,12]],"stubs":[16,6,7,17,13,13]},"32222":{"n":16,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,8],[0,8],[9,11],[9,12],[10,11],[13,15],[14,15],[10,13],[12,14],[9,14],[11,13],[7,10],[1,12]],"stubs":[3,4,5,5,15,15]},"32270":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,8],[0,8],[9,10],[9,11],[9,12],[13,15],[13,16],[14,15],[10,14],[10,15],[11,16],[11,13],[7,14],[1,16]],"stubs":[4,3,5,5,12,12]},"32321":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,8],[0,8],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,14],[12,15],[1,13],[4,13],[3,17]],"stubs":[17,10,7,16,5,5]},"32412":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,5],[0,5],[9,10],[9,11],[9,12],[10,11],[13,14],[13,15],[13,16],[14,15],[12,14],[9,16],[7,10],[1,15],[8,9]],"stubs":[4,3,11,12,16,8]},"32413":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,5],[0,5],[9,10],[9,11],[9,12],[10,11],[13,14],[13,15],[13,16],[14,15],[12,14],[9,16],[7,10],[3,15],[8,9]],"stubs":[8,4,11,1,12,16]},"32417":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,5],[0,5],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[13,17],[7,15],[1,12],[8,14]],"stubs":[4,8,10,13,3,16]},"32421":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,5],[0,5],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,14],[12,17],[4,13],[1,13],[3,15]],"stubs":[16,7,10,17,8,8]},"32432":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,5],[0,5],[9,11],[10,11],[9,12],[10,13],[11,12],[14,15],[14,16],[14,17],[15,16],[13,17],[9,17],[7,15],[1,10],[8,14]],"stubs":[12,8,4,16,3,13]},"32452":{"n":16,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[0,8],[3,5],[9,11],[9,12],[10,11],[13,15],[14,15],[10,13],[12,14],[9,14],[5,10],[8,13],[4,12]],"stubs":[4,7,1,11,15,15]},"32573":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[0,8],[3,5],[9,11],[10,11],[9,12],[10,13],[11,12],[14,15],[14,16],[14,17],[15,16],[13,17],[13,14],[5,10],[7,17],[4,15]],"stubs":[8,4,1,9,12,16]},"32576":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[0,8],[3,5],[9,11],[10,11],[9,12],[10,13],[11,12],[14,15],[14,16],[14,17],[15,16],[13,17],[9,14],[5,13],[8,17],[4,12]],"stubs":[10,15,16,4,1,7]},"32627":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[0,8],[3,7],[9,10],[9,11],[10,11],[13,15],[13,16],[14,15],[12,14],[12,15],[9,16],[5,16],[5,13],[4,12]],"stubs":[4,1,10,11,14,8]},"32669":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[0,8],[3,7],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[10,14],[1,13],[8,17],[4,12]],"stubs":[4,13,15,16,5,5]},"32699":{"n":16,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,8],[1,8],[9,11],[9,12],[10,11],[13,15],[14,15],[10,13],[9,14],[11,14],[4,12],[5,13],[5,12]],"stubs":[7,0,3,10,15,15]},"32722":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,8],[1,8],[9,11],[9,12],[10,11],[13,15],[13,16],[14,15],[10,13],[10,15],[12,14],[9,14],[0,16],[4,16]],"stubs":[11,3,7,12,5,5]},"32798":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,8],[1,8],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[12,14],[4,13],[5,17],[5,13]],"stubs":[15,16,10,0,3,7]},"32858":{"n":15,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,5],[1,5],[9,11],[10,11],[12,14],[13,14],[9,12],[9,14],[7,11],[4,10],[8,10]],"stubs":[8,12,0,3,13,13]},"32964":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,5],[1,5],[9,10],[9,11],[10,11],[13,15],[13,16],[14,15],[12,14],[12,15],[9,14],[7,13],[4,16],[8,16]],"stubs":[8,12,10,11,0,3]},"33052":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,5],[1,5],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[13,17],[7,15],[4,12],[8,14]],"stubs":[16,10,13,8,0,3]},"33069":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,5],[1,5],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[15,16],[15,17],[10,17],[13,17],[7,16],[4,12],[8,14]],"stubs":[14,10,13,8,0,3]},"33113":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,5],[1,5],[9,11],[10,11],[9,12],[10,13],[11,12],[14,15],[14,16],[14,17],[15,16],[9,15],[10,16],[7,14],[4,17],[0,12]],"stubs":[3,17,8,8,13,13]},"33218":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,8],[1,5],[9,10],[9,11],[10,11],[13,14],[13,15],[13,16],[12,14],[9,15],[10,16],[8,12],[4,12],[7,11]],"stubs":[14,15,16,0,3,5]},"33392":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[5,7],[6,7],[6,8],[4,8],[1,7],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[15,16],[15,17],[10,14],[12,16],[8,17],[4,17],[5,13]],"stubs":[5,10,13,14,0,3]},"33777":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[7,8],[6,7],[6,8],[4,5],[0,5],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,14],[12,17],[4,13],[1,13],[3,15]],"stubs":[16,5,10,17,7,8]},"33858":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[7,8],[6,7],[6,8],[0,5],[3,7],[9,10],[9,11],[10,11],[13,15],[13,16],[14,15],[12,13],[12,15],[9,14],[8,12],[1,10],[4,14]],"stubs":[11,4,16,16,5,5]},"33912":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[7,8],[6,7],[6,8],[0,5],[3,7],[9,11],[10,11],[9,12],[10,13],[11,12],[14,15],[14,16],[15,16],[15,17],[13,14],[10,14],[8,13],[1,17],[4,16]],"stubs":[4,17,9,12,5,5]},"33929":{"n":16,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,6],[7,8],[6,7],[6,8],[4,5],[1,5],[9,11],[9,12],[10,11],[13,15],[14,15],[10,13],[12,13],[9,14],[11,14],[4,15],[0,15]],"stubs":[10,12,7,8,5,3]},"34513":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[4,9],[10,12],[10,13],[11,12],[14,16],[14,17],[15,16],[11,14],[13,17],[10,17],[1,15],[0,16],[8,12]],"stubs":[11,3,15,13,6,9]},"34603":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[4,9],[10,11],[10,12],[11,12],[14,16],[14,17],[15,16],[13,15],[13,16],[10,17],[0,14],[3,13],[8,15]],"stubs":[17,6,9,11,12,1]},"34608":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[4,9],[10,11],[10,12],[11,12],[14,16],[14,17],[15,16],[13,15],[13,16],[10,15],[1,17],[0,14],[8,13]],"stubs":[17,3,6,9,11,12]},"34618":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[4,9],[10,11],[10,12],[11,12],[14,16],[14,17],[15,16],[13,14],[13,16],[10,15],[0,15],[3,11],[8,12]],"stubs":[1,13,6,9,17,17]},"34657":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[4,9],[10,11],[10,12],[10,13],[11,12],[14,15],[14,16],[15,16],[13,14],[11,15],[1,12],[8,16],[6,17]],"stubs":[13,9,0,3,17,17]},"35015":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[0,6],[10,11],[10,12],[10,13],[14,16],[14,17],[15,16],[11,15],[11,16],[12,17],[12,14],[8,15],[1,17]],"stubs":[4,3,9,9,13,13]},"35019":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[0,6],[10,11],[10,12],[11,12],[14,16],[15,16],[13,14],[13,16],[10,16],[8,11],[3,15],[9,12]],"stubs":[4,1,9,13,14,15]},"35024":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[0,6],[10,11],[10,12],[11,12],[14,16],[15,16],[13,16],[10,14],[11,15],[8,13],[1,12],[9,16]],"stubs":[4,3,9,14,15,13]},"35025":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[0,6],[10,11],[10,12],[11,12],[14,16],[15,16],[13,16],[10,14],[11,15],[8,13],[3,12],[9,16]],"stubs":[4,1,9,13,14,15]},"35062":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[0,6],[10,11],[10,12],[11,12],[14,15],[14,16],[14,17],[13,15],[10,16],[11,17],[8,13],[1,12],[9,15]],"stubs":[4,3,9,16,17,13]},"35072":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[0,6],[10,11],[10,12],[10,13],[11,12],[14,15],[14,16],[15,16],[13,14],[11,15],[8,12],[1,16],[3,17]],"stubs":[4,13,17,17,9,9]},"35151":{"n":19,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[0,6],[10,12],[11,12],[10,13],[10,14],[12,13],[15,16],[15,17],[15,18],[16,17],[11,15],[13,16],[4,14],[1,14],[3,18]],"stubs":[18,8,11,17,9,9]},"35460":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[1,6],[10,12],[10,13],[11,12],[14,16],[14,17],[15,16],[11,14],[13,17],[10,17],[4,13],[8,15],[9,16]],"stubs":[11,12,9,15,0,3]},"35466":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[1,6],[10,12],[10,13],[11,12],[14,16],[14,17],[15,16],[11,14],[11,16],[13,15],[10,15],[4,17],[0,17]],"stubs":[3,13,8,12,9,9]},"35508":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[1,6],[10,11],[10,12],[11,12],[14,16],[15,16],[13,16],[10,14],[11,15],[4,12],[8,13],[9,16]],"stubs":[0,3,9,14,15,13]},"35558":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[1,6],[10,11],[10,12],[11,12],[14,15],[14,16],[14,17],[13,15],[10,16],[11,17],[4,12],[8,13],[9,15]],"stubs":[9,16,17,13,0,3]},"35616":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[1,6],[10,11],[12,13],[11,12],[11,13],[14,15],[14,16],[14,17],[15,16],[10,15],[12,16],[4,13],[8,17],[9,14]],"stubs":[9,17,0,3,10,10]},"36102":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[1,8],[10,12],[10,13],[11,12],[14,16],[14,17],[15,16],[11,15],[11,16],[10,14],[4,13],[6,13],[9,15]],"stubs":[9,0,3,12,17,17]},"36121":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[1,8],[10,11],[10,12],[10,13],[14,16],[14,17],[15,16],[11,14],[11,16],[12,15],[4,17],[6,17],[9,12]],"stubs":[9,15,0,3,13,13]},"36123":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,6],[1,8],[10,11],[10,12],[10,13],[14,16],[14,17],[15,16],[11,14],[11,16],[12,15],[4,13],[6,13],[9,17]],"stubs":[17,12,15,9,0,3]},"36351":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[5,9],[7,8],[4,8],[1,6],[10,11],[10,12],[11,12],[14,16],[14,17],[15,16],[13,15],[13,16],[10,17],[0,14],[3,13],[9,17]],"stubs":[9,15,11,12,4,6]},"36972":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[6,9],[7,8],[4,9],[4,5],[10,12],[10,13],[11,12],[14,16],[15,16],[11,14],[13,15],[10,15],[12,14],[1,16],[6,16]],"stubs":[9,8,0,3,11,13]},"37074":{"n":19,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[6,9],[7,8],[4,9],[4,5],[10,12],[11,12],[10,13],[10,14],[12,13],[15,16],[15,17],[15,18],[16,17],[11,15],[13,16],[9,14],[6,14],[8,18]],"stubs":[1,17,11,18,0,3]},"37173":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[6,9],[7,8],[4,9],[4,6],[10,12],[10,13],[11,12],[14,16],[15,16],[11,14],[13,15],[10,15],[12,14],[9,16],[5,16]],"stubs":[8,11,13,0,3,1]},"37197":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[6,9],[7,8],[4,9],[4,6],[10,12],[10,13],[11,12],[14,16],[14,17],[15,16],[11,14],[11,16],[13,15],[10,15],[9,17],[5,17]],"stubs":[1,13,8,0,3,12]},"37222":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[6,9],[7,8],[4,9],[4,6],[10,11],[10,12],[13,15],[13,16],[14,15],[12,14],[11,16],[11,13],[10,14],[9,12],[5,12]],"stubs":[8,1,15,16,0,3]},"37849":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[6,9],[7,8],[0,5],[3,6],[10,12],[10,13],[11,12],[14,16],[15,16],[11,14],[11,16],[13,16],[1,15],[8,12],[4,14]],"stubs":[13,15,10,4,9,9]},"37880":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[6,9],[7,8],[0,5],[3,6],[10,11],[10,12],[11,12],[14,16],[14,17],[15,16],[13,14],[13,16],[10,15],[1,17],[8,15],[4,13]],"stubs":[4,17,11,12,9,9]},"38004":{"n":17,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[6,9],[7,8],[4,5],[1,6],[10,12],[10,13],[11,12],[14,16],[15,16],[11,14],[11,16],[13,16],[0,14],[3,15],[8,12]],"stubs":[13,4,15,10,9,9]},"38273":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[6,9],[7,8],[4,9],[4,6],[1,5],[10,12],[10,13],[11,12],[14,16],[14,17],[15,16],[11,15],[11,16],[13,15],[9,14],[8,10]],"stubs":[13,12,0,3,17,17]},"38299":{"n":18,"edges":[[0,2],[1,2],[0,3],[1,4],[2,3],[5,7],[6,7],[5,8],[6,9],[7,8],[4,9],[4,6],[1,5],[10,11],[10,12],[11,12],[14,15],[14,16],[14,17],[13,15],[10,16],[11,17],[9,15],[8,12]],"stubs":[16,17,0,3,13,13]},"38620":{"n":18,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,6],[5,7],[5,8],[6,7],[0,6],[1,7],[9,11],[10,11],[9,12],[9,13],[11,12],[14,15],[14,16],[14,17],[15,16],[10,17],[10,14],[5,13],[2,17],[8,12]],"stubs":[8,13,4,3,15,16]},"38626":{"n":18,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,6],[5,7],[5,8],[6,7],[0,6],[1,7],[9,11],[10,11],[9,12],[10,13],[11,12],[14,15],[14,16],[14,17],[15,16],[13,17],[9,14],[10,15],[5,17],[2,13]],"stubs":[4,3,16,12,8,8]},"39352":{"n":15,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,6],[5,7],[6,7],[6,8],[0,5],[3,5],[9,10],[9,11],[10,11],[12,13],[12,14],[13,14],[9,12],[7,13],[1,10],[8,14]],"stubs":[4,2,8,11,11,11]},"39416":{"n":17,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,6],[5,7],[6,7],[6,8],[0,5],[3,5],[9,10],[9,11],[9,12],[10,11],[13,14],[13,15],[13,16],[14,15],[12,13],[10,14],[7,11],[1,15],[8,9]],"stubs":[8,12,4,2,16,16]},"39484":{"n":17,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,6],[5,7],[6,7],[6,8],[0,5],[3,5],[9,10],[9,11],[9,12],[10,11],[13,14],[13,15],[14,15],[12,16],[12,13],[9,16],[7,14],[1,16],[8,15]],"stubs":[9,10,11,4,2,8]},"39552":{"n":18,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,6],[5,7],[6,7],[6,8],[0,5],[3,5],[9,11],[10,11],[9,12],[10,13],[11,12],[14,15],[16,17],[15,16],[15,17],[13,14],[10,14],[7,9],[1,13],[8,12]],"stubs":[16,17,14,4,2,8]},"39639":{"n":15,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,6],[5,7],[6,7],[6,8],[0,7],[1,5],[4,5],[9,11],[9,12],[10,11],[13,14],[9,13],[11,13],[3,10],[8,12]],"stubs":[2,12,8,10,14,14]},"39830":{"n":17,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,6],[5,7],[6,7],[6,8],[0,7],[1,5],[4,5],[9,10],[9,11],[9,12],[10,11],[13,15],[13,16],[14,15],[12,13],[12,15],[3,14],[8,16]],"stubs":[16,8,10,11,14,2]},"40531":{"n":17,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,7],[6,7],[5,8],[5,9],[7,8],[0,6],[3,6],[10,12],[10,13],[11,12],[14,16],[15,16],[11,14],[11,16],[10,15],[8,14],[1,12],[9,16]],"stubs":[9,4,2,15,13,13]},"40563":{"n":15,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,7],[6,7],[5,8],[5,9],[7,8],[0,6],[3,6],[10,11],[10,12],[11,12],[13,14],[10,14],[8,11],[1,14],[9,12]],"stubs":[9,4,2,13,13,13]},"40615":{"n":17,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,7],[6,7],[5,8],[5,9],[7,8],[0,6],[3,6],[10,11],[10,12],[11,12],[14,16],[15,16],[13,14],[13,16],[10,15],[8,11],[1,15],[9,12]],"stubs":[4,2,9,13,14,16]},"40617":{"n":18,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,7],[6,7],[5,8],[5,9],[7,8],[0,6],[3,6],[10,11],[10,12],[11,12],[14,16],[14,17],[15,16],[13,15],[13,16],[10,17],[8,13],[1,14],[9,15]],"stubs":[17,4,2,11,12,9]},"40619":{"n":18,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,7],[6,7],[5,8],[5,9],[7,8],[0,6],[3,6],[10,11],[10,12],[11,12],[14,16],[14,17],[15,16],[13,15],[13,16],[10,15],[8,17],[1,13],[9,14]],"stubs":[11,12,4,2,9,17]},"41092":{"n":18,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,7],[6,7],[5,8],[6,9],[7,8],[0,5],[1,8],[10,11],[10,12],[10,13],[14,16],[14,17],[15,16],[11,15],[11,16],[12,17],[12,14],[6,13],[2,13]],"stubs":[4,3,15,17,9,9]},"41096":{"n":18,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,7],[6,7],[5,8],[6,9],[7,8],[0,5],[1,8],[10,11],[10,12],[11,12],[14,16],[14,17],[15,16],[13,14],[13,16],[10,15],[6,17],[2,15],[9,13]],"stubs":[4,3,9,17,11,12]},"41904":{"n":16,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,7],[6,7],[5,8],[6,9],[7,8],[0,5],[1,8],[2,9],[10,11],[10,12],[13,15],[14,15],[12,13],[11,14],[11,15],[6,15],[9,10]],"stubs":[13,14,4,3,12,12]},"44816":{"n":16,"edges":[[0,2],[1,2],[3,4],[0,3],[0,4],[5,6],[5,7],[6,7],[1,8],[3,8],[3,5],[9,10],[11,12],[10,11],[10,12],[13,14],[13,15],[14,15],[9,13],[11,14],[6,12],[1,15],[2,15]],"stubs":[4,7,8,9,9,9]},"45777":{"n":19,"edges":[[0,2],[1,2],[3,4],[0,3],[0,4],[5,6],[5,7],[5,8],[6,7],[3,8],[4,6],[2,5],[9,11],[10,11],[9,12],[10,13],[11,12],[14,16],[15,16],[14,17],[14,18],[16,17],[13,15],[10,18],[5,17],[1,15],[1,18]],"stubs":[9,12,7,3,8,13]},"45796":{"n":19,"edges":[[0,2],[1,2],[3,4],[0,3],[0,4],[5,6],[5,7],[5,8],[6,7],[3,6],[4,8],[2,5],[9,11],[10,11],[9,12],[10,13],[11,12],[14,16],[15,16],[14,17],[14,18],[16,17],[13,15],[10,18],[5,17],[1,15],[1,18]],"stubs":[9,12,7,8,3,13]},"46254":{"n":18,"edges":[[0,2],[1,2],[3,4],[0,3],[0,4],[5,7],[6,7],[8,9],[5,8],[6,9],[3,5],[3,8],[4,6],[10,11],[10,12],[10,13],[11,12],[14,15],[14,16],[15,16],[15,17],[13,16],[10,17],[11,14],[2,10],[1,14]],"stubs":[1,9,7,12,13,17]},"46261":{"n":18,"edges":[[0,2],[1,2],[3,4],[0,3],[0,4],[5,7],[6,7],[8,9],[5,8],[6,9],[3,5],[3,8],[4,6],[10,12],[11,12],[10,13],[10,14],[12,13],[15,17],[16,17],[11,17],[14,17],[13,15],[2,16],[1,16]],"stubs":[9,7,1,11,14,15]},"47553":{"n":16,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,6],[5,7],[3,6],[1,5],[0,6],[8,9],[8,10],[8,11],[9,10],[12,13],[12,14],[13,14],[11,12],[9,13],[2,10],[3,15],[4,15]],"stubs":[15,14,11,7,7,7]},"47946":{"n":19,"edges":[[0,2],[1,2],[3,4],[0,3],[1,4],[5,6],[5,7],[6,7],[3,8],[3,5],[1,6],[9,11],[10,11],[12,13],[9,12],[10,13],[14,16],[15,16],[14,17],[15,18],[16,17],[9,18],[10,15],[4,11],[8,13],[8,12]],"stubs":[14,17,2,0,18,7]},"49954":{"n":19,"edges":[[0,2],[1,2],[3,4],[0,3],[2,3],[5,7],[5,8],[6,7],[1,6],[4,6],[3,5],[9,11],[10,11],[9,12],[10,13],[11,12],[14,16],[15,16],[14,17],[14,18],[16,17],[13,15],[10,18],[7,17],[8,15],[8,18]],"stubs":[9,12,0,4,1,13]}};
const B=menuBank(graphs),R=boundedTri(B,2),S=boundedTri(B,3);console.log(JSON.stringify({R,S,fixture:adjacentFixture(graphs,B,R)},null,2));
