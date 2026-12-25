// Erdős #64: exact port density replay from corrected full matching signatures.
// Node.js, no dependencies. Reconstructs mathematical catalogue and integer fractional-cover DP.
const notify=x=>console.error(JSON.stringify(x));
const base=(()=>{
function enumerate(n,cap=3e6){
 const A=new Uint32Array(n),d=new Uint8Array(n),target=Array.from({length:n},(_,i)=>i<3?2:3);
 let nodes=0,leaves=0,connected=0,aborted=false, tables=new Map,examples=new Map;
 function pathExact(v,t,depth,used){if(depth===0)return v===t;if(v===t)return false;let x=A[v]&~used;while(x){const bit=x&-x;x^=bit;const u=31-Math.clz32(bit);if(pathExact(u,t,depth-1,used|bit))return true}return false}
 function add(v,u){if(pathExact(v,u,3,1<<v)|| (n>=8&&pathExact(v,u,7,1<<v)) ||(n>=16&&pathExact(v,u,15,1<<v)))return false;A[v]|=1<<u;A[u]|=1<<v;d[v]++;d[u]++;return true}
 function rem(v,u){A[v]^=1<<u;A[u]^=1<<v;d[v]--;d[u]--}
 function menu(a,b){let mask=0;function rec(v,seen,l){if(v===b){mask|=1<<l;return}let X=A[v]&~seen;while(X){let bit=X&-X;X^=bit;rec(31-Math.clz32(bit),seen|bit,l+1)}}rec(a,1<<a,0);return mask}
 function finish(){leaves++;let seen=1,front=1;while(front){let bit=front&-front;front^=bit;let u=31-Math.clz32(bit),newb=A[u]&~seen;seen|=newb;front|=newb}if(seen!==((1<<n)-1))return;connected++;let T=[menu(0,1),menu(0,2),menu(1,2)],key=T.join(",");tables.set(key,(tables.get(key)||0)+1);if(!examples.has(key))examples.set(key,Array.from(A))}
 function rec(v,nv){if(aborted)return;if(++nodes>cap){aborted=true;return}if(v===n){if(nv===n)finish();return}if(v>=nv)return;let need=target[v]-d[v];if(need<0)return;
 // choose already discovered, later vertices then any newly discovered consecutive ids
 let opts=[];for(let u=v+1;u<nv;u++)if(d[u]<target[u]&&!(A[v]>>u&1))opts.push(u);
 function choose(j,left){if(aborted)return;
  if(left<=n-nv){let ok=0;for(;ok<left;ok++)if(!add(v,nv+ok))break;
   if(ok===left)rec(v+1,nv+left);
   while(ok)rem(v,nv+--ok);
  }
  if(!left)return;
  for(let k=j;k<opts.length;k++){let u=opts[k];if(add(v,u)){choose(k+1,left-1);rem(v,u)}}
 }
 choose(0,need)
 }
 rec(0,3);
 let T=[...tables.entries()].map(([k,count])=>({m:k.split(",").map(Number),count,A:examples.get(k)}));return {n,nodes,leaves,connected,aborted,T}
}

const reps=[{"adj":[[]],"ports":[0,0,0],"name":"S"},{"adj":[[1,2],[0,2],[0,1]],"ports":[0,1,2],"name":"T"},{"adj":[[3,4],[5,6],[3,5],[0,2,4],[0,3,6],[1,2,6],[1,4,5]],"ports":[0,1,2],"name":"P7"},{"adj":[[3,4],[3,5],[3,6],[0,1,2],[0,5,6],[1,4,6],[2,4,5]],"ports":[0,1,2],"name":"P7+"},{"adj":[[3,4],[5,6],[7,8],[0,9,10],[0,5,11],[1,4,11],[1,7,12],[2,6,12],[2,13,14],[3,10,11],[3,9,13],[4,5,9],[6,7,14],[8,10,14],[8,12,13]],"ports":[0,1,2],"name":"P15"}];

const perm3=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]], pairs4=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]], matches=[[0,5],[1,4],[2,3]];
function pathMasks(G,a,b){let P=new Set;let count=0;function dfs(v,mask,l){if(v===b){P.add(mask);return}for(const u of G.adj[v])if(!(mask&(1n<<BigInt(u)))){if(++count>2e7)throw Error("path budget");dfs(u,mask|1n<<BigInt(u),l+1)}}dfs(a,1n<<BigInt(a),0);return [...P]}
function pop(x){let n=0;while(x){x&=x-1n;n++}return n}
function menus(G){return G.ports.flatMap((a,i)=>G.ports.slice(i+1).map(b=>[...new Set(pathMasks(G,a,b).map(x=>pop(x)-1))].sort((a,b)=>a-b)))}
function signature(G){let P=pairs4.map(([i,j])=>pathMasks(G,G.ports[i],G.ports[j]).map(x=>[x,pop(x)-1]));let m=P.map(a=>[...new Set(a.map(x=>x[1]))].sort((a,b)=>a-b));let d=matches.map(([i,j])=>{let S=new Set;for(let [a,l] of P[i])for(let [b,k] of P[j])if(!(a&b))S.add(l+","+k);return [...S].sort()});return {m,d,key:JSON.stringify([m,d])}}
function disjointUnion(Gs){let A=[],P=[];for(let g of Gs){let off=A.length;P.push(g.ports.map(x=>x+off));for(let nbr of g.adj)A.push(nbr.map(x=>x+off))}return {adj:A,ports:P}}
function edge(A,a,b){A[a].push(b);A[b].push(a)}
function ring(gs){let G=disjointUnion(gs),p=G.ports;for(let i=0;i<p.length;i++)edge(G.adj,p[i][2],p[(i+1)%p.length][1]);G.ports=p.map(x=>x[0]);return G}
function ext(Q,i,j,A,B){let G=disjointUnion([Q,A,B]),p=G.ports;edge(G.adj,p[0][i],p[1][1]);edge(G.adj,p[1][2],p[2][1]);edge(G.adj,p[2][2],p[0][j]);G.ports=[...p[0].filter((_,k)=>k!==i&&k!==j),p[1][0],p[2][0]];return G}
function opts(reps){let R=[],seen=new Set;for(let g of reps)for(let p of perm3){let G={adj:g.adj,ports:p.map(i=>g.ports[i]),name:g.name};let m=menus(G),key=JSON.stringify(m);if(!seen.has(key)){seen.add(key);R.push({...G,m,turn:m[2]})}}return R}
function hit(S,T,U){for(let s of S)for(let t of T)for(let u of U){let x=3+s+t+u;if(x>=4&&(x&(x-1))===0)return true}return false}


const P=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],M=[[0,5],[1,4],[2,3]];
const pi=(a,b)=>P.findIndex(([x,y])=>x===Math.min(a,b)&&y===Math.max(a,b));const perms=[];function perm(a,r){if(!r.length)perms.push(a);else for(let x of r)perm([...a,x],r.filter(y=>y!==x))}perm([],[0,1,2,3]);
function dsel(G,a,b,c,d){let x=pi(a,b),y=pi(c,d),i=M.findIndex(([u,v])=>u===Math.min(x,y)&&v===Math.max(x,y));return G.d[i].map(z=>{let w=z.split(",").map(Number);return x<y?w:w.reverse()})}
function relabel(G,p){return {n:G.n,m:P.map(([i,j])=>G.m[pi(p[i],p[j])]),d:M.map(([x,y])=>dsel(G,...P[x].map(i=>p[i]),...P[y].map(i=>p[i])).map(z=>z.join(",")).sort())}}
function canonical(G){let best=null,B=null;for(let p of perms){let g=relabel(G,p),key=JSON.stringify([g.m,g.d]);if(best===null||key<best){best=key;B=g}}return {...B,key:best}}
function can(A,B){for(let x of A.m[0])for(let y of B.m[0]){let z=x+y+2;if(z>=4&&(z&(z-1))===0)return false}return true}
// Connector pair always ports 0,1 in each operand, order determines matching 0-0,1-1.
function merge(A,B){
 let m=Array.from({length:6},()=>new Set),d=Array.from({length:3},()=>new Set);
 function cross(x,y){let S=new Set;for(let k=0;k<2;k++)for(let a of A.m[pi(x,k)])for(let b of B.m[pi(y,k)])S.add(a+b+1);return S}
 m[0]=new Set(A.m[5]);m[5]=new Set(B.m[5]);
 for(let k=0;k<2;k++){for(let [a,b] of dsel(A,2,k,3,1-k))for(let t of B.m[0])m[0].add(a+b+t+2);for(let [a,b] of dsel(B,2,k,3,1-k))for(let t of A.m[0])m[5].add(a+b+t+2)}
 for(let x=2;x<4;x++)for(let y=2;y<4;y++)m[pi(x-2,y)]=cross(x,y);
 for(let a of A.m[5])for(let b of B.m[5])d[0].add(a+","+b);
 for(let k=0;k<2;k++){for(let [a,b] of dsel(A,2,k,3,1-k))for(let [x,y] of dsel(B,0,1,2,3))d[0].add((a+b+x+2)+","+y);for(let [a,b] of dsel(B,2,k,3,1-k))for(let [x,y] of dsel(A,0,1,2,3))d[0].add(y+","+(a+b+x+2))}
 for(let i=1;i<3;i++){let [e,f]=M[i],y=P[e][1],z=P[f][1];for(let k=0;k<2;k++)for(let [a,b] of dsel(A,2,k,3,1-k))for(let [c,u] of dsel(B,y,k,z,1-k))d[i].add((a+c+1)+","+(b+u+1))}
 return {n:A.n+B.n,m:m.map(s=>[...s].sort((a,b)=>a-b)),d:d.map(s=>[...s].sort())}
}
function turns(G){let T=new Map;for(let p of perms){let g=relabel(G,p),key=JSON.stringify([g.m,g.d]);T.set(key,g)}return [...T.values()]}


function replay(reps){
 const O=opts(reps),S0=O[0],T0=O[1],M0=O.find(x=>x.name==="P7"&&x.turn[0]===3);
 let todo=[ring([T0,S0,S0,S0]),ring([M0,T0,T0,S0]),ring([M0,T0,S0,T0])],seen=new Map,edges=[],states=[];
 for(let G of todo){G.sig=signature(G);seen.set(G.sig.key,todo.indexOf(G))}
 for(let id=0;id<todo.length;id++){let G=todo[id],s=G.sig;for(let k=0;k<6;k++){let [i,j]=pairs4[k];for(let ai=0;ai<O.length;ai++)for(let bi=0;bi<O.length;bi++){
 let a=O[ai],b=O[bi];if(hit(s.m[k],a.turn,b.turn))continue;let H=ext(G,i,j,a,b),sig=signature(H);
 if(!seen.has(sig.key)){seen.set(sig.key,todo.length);H.sig=sig;todo.push(H)}
 let dest=seen.get(sig.key);if(todo[dest].adj.length!==H.adj.length)throw Error("size collision");edges.push([id,dest,k,ai,bi]);
 }}states.push({n:G.adj.length,m:s.m,d:s.d,adj:G.adj,ports:G.ports})}
 let R=[];for(let a of O)for(let b of O){let g=disjointUnion([a,b]),p=g.ports;edge(g.adj,p[0][2],p[1][1]);g.ports=[p[0][1],p[1][2],p[0][0],p[1][0]];R.push({...signature(g),n:g.adj.length})}
 for(let [i,j,k,a,b] of edges){let [x,y]=pairs4[k],p=[x,y,...[0,1,2,3].filter(z=>z!==x&&z!==y)],s=merge(relabel(states[i],p),R[a*O.length+b]),t=states[j];if(JSON.stringify([s.m,s.d])!==JSON.stringify([t.m,t.d]))throw Error("symbolic mismatch")}
 let D=new Map;for(let q of states){let g=canonical(q);if(D.has(g.key)&&D.get(g.key).n!==g.n)throw Error("canonical size mismatch");D.set(g.key,g)}
 let Q=[...D.values()],V=Q.map(turns),prev=0,rounds=[];
 for(let r=0;r<12;r++){let end=Q.length,trans=0,tri=0,added={};function add(g){let old=D.get(g.key);if(old){if(old.n!==g.n)throw Error("closure size mismatch");return}D.set(g.key,g);Q.push(g);V.push(turns(g));added[g.n]=(added[g.n]||0)+1}
 for(let i=0;i<end;i++){if(i>=prev)for(let a of V[i])for(let b of R)if(can(a,b)){tri++;add(canonical(merge(a,b)))}
 for(let j=Math.max(i,prev);j<end;j++)for(let a of V[i])for(let b of V[j])if(can(a,b)){trans++;add(canonical(merge(a,b)))}}
 rounds.push({r,end,trans,tri,added,total:Q.length});if(Q.length===end)return{closed:true,Q,rounds,states,edges,R};prev=end}return{closed:false,Q,rounds,states,edges,R}
}

const result=replay(reps);return {Q:result.Q,R:result.R,O:opts(reps)};
})();
const result=((Q,R,O)=>{
const BASE=256, memo=new Map();
const key=P=>P.map(p=>p.join("-")).join(",");
const enc=v=>v.reduce((a,n)=>a*BASE+n,0);
function dec(x,k){let v=Array(k);while(k){v[--k]=x%BASE;x=Math.floor(x/BASE)}return v}
function matchings(b){if(memo.has(b))return memo.get(b);let out=[];function rec(rem,p){if(!rem.length){if(p.length)out.push(p);return}let [a,...r]=rem;rec(r,p);for(let j=0;j<r.length;j++)rec(r.filter((_,k)=>k!==j),[...p,[a,r[j]]])}rec(Array.from({length:b},(_,i)=>i),[]);out.sort((a,c)=>a.length-c.length||key(a).localeCompare(key(c)));memo.set(b,out);return out}
function query(G,P){if(!P.length)return [[]];let a=P.map(([x,y],i)=>[Math.min(x,y),Math.max(x,y),i]);a.sort((u,v)=>u[0]-v[0]||u[1]-v[1]);let z=G.s[key(a.map(t=>t.slice(0,2)))];if(!z)throw Error("missing matching");return z.map(n=>{let x=dec(n,P.length),v=[];for(let i=0;i<a.length;i++)v[a[i][2]]=x[i];return v})}
function fromQ(q){let G={b:4,n:q.n,s:{}};let P=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],M=[[0,5],[1,4],[2,3]];for(let i=0;i<6;i++)G.s[key([P[i]])]=q.m[i];for(let i=0;i<3;i++)G.s[key(M[i].map(j=>P[j]))]=q.d[i].map(x=>enc(x.split(",").map(Number))).sort((a,b)=>a-b);return G}
function fromO(o){let G={b:3,n:o.adj.length,s:{}};let P=[[0,1],[0,2],[1,2]];for(let i=0;i<3;i++)G.s[key([P[i]])]=o.m[i];return G}
function re(G,p,maxK=99){let s={};for(let P of matchings(G.b).filter(x=>x.length<=maxK))s[key(P)]=query(G,P.map(a=>a.map(x=>p[x]))).map(enc).sort((a,b)=>a-b);return {b:G.b,n:G.n,s}}
function perms(r){if(!r.length)return [[]];return r.flatMap((x,i)=>perms(r.filter((_,j)=>i!==j)).map(p=>[x,...p]))}
function keySig(G){return matchings(G.b).map(P=>G.s[key(P)].join(".")).join("|")}
function canon(G){let groups=new Map;for(let v=0;v<G.b;v++){let f=[];for(let u=0;u<G.b;u++)if(u!==v)f.push(G.s[key([[Math.min(u,v),Math.max(u,v)]])].join("."));let k=f.sort().join("|");if(!groups.has(k))groups.set(k,[]);groups.get(k).push(v)}let C=[[]];for(let k of [...groups.keys()].sort())C=C.flatMap(p=>perms(groups.get(k)).map(q=>[...p,...q]));let best=null,R=null;for(let p of C){let x=re(G,p),k=keySig(x);if(best===null||k<best){best=k;R=x}}return {...R,k:best}}
function menu(G,a,b){return G.s[key([[Math.min(a,b),Math.max(a,b)]])]}
function power(x){return x>=4&&(x&(x-1))===0}
function safe2(A,B){for(let x of menu(A,0,1))for(let y of menu(B,0,1))if(power(x+y+2))return false;return true}
function safe3(A,B,C){for(let x of menu(A,0,1))for(let y of menu(B,0,1))for(let z of menu(C,0,1))if(power(x+y+z+3))return false;return true}
function merge(A,C,L=2,maxK=99){
 let b=A.b+C.b-2*L,n=A.n+C.n;if(n>=BASE)throw Error("order too large");
 let out={b,n,s:{}},u=Array.from({length:b},(_,i)=>i<A.b-L?[0,i+L]:[1,i-(A.b-L)+L]);
 for(let P of matchings(b).filter(p=>p.length<=maxK)){let cross=[],within=[];
  for(let i=0;i<P.length;i++){let [x,y]=P[i].map(j=>u[j]);(x[0]!==y[0]?cross:within).push([i,x,y])}
  let ans=new Set();
  function route(links,detour){let local=[[],[]],id=[[],[]],added=Array(P.length).fill(0);
   function add(side,a,b,i){local[side].push([a,b]);id[side].push(i)}
   for(let [i,x,y] of within){if(detour&&detour[0]===i){let k=detour[1],side=x[0];add(side,x[1],k,i);add(side,y[1],1-k,i);add(1-side,0,1,i);added[i]=2}else add(x[0],x[1],y[1],i)}
   for(let j=0;j<cross.length;j++){let [i,x,y]=cross[j],k=links[j];add(x[0],x[1],k,i);add(y[0],y[1],k,i);added[i]=1}
   for(let a of query(A,local[0]))for(let c of query(C,local[1])){let val=added.slice();for(let j=0;j<a.length;j++)val[id[0][j]]+=a[j];for(let j=0;j<c.length;j++)val[id[1][j]]+=c[j];ans.add(enc(val))}
  }
  if(!cross.length){route([],null);if(L===2)for(let [i] of within){route([],[i,0]);route([],[i,1])}}
  else if(cross.length===1){for(let k=0;k<L;k++)route([k],null)}
  else if(cross.length===2&&L===2){route([0,1],null);route([1,0],null)}
  out.s[key(P)]=[...ans].sort((a,b)=>a-b)
 }return out
}
function orientations(G,L=2,maxK=99){let out=[],r=Array.from({length:G.b},(_,i)=>i);for(let i of r)for(let j of r)if(i!==j)out.push(re(G,[i,j,...r.filter(k=>k!==i&&k!==j)],maxK));return out}
function triangle(A,B,C,maxK=99){
 let pb=[1,0,...Array.from({length:B.b-2},(_,i)=>i+2)],pc=[1,0,...Array.from({length:C.b-2},(_,i)=>i+2)];
 let R=merge(re(B,pb,maxK+1),re(C,pc,maxK+1),1,maxK+1),pp=[0,B.b-1,...Array.from({length:B.b-2},(_,i)=>i+1),...Array.from({length:C.b-2},(_,i)=>B.b+i)];
 return merge(A,re(R,pp,maxK+1),2,maxK)
}
// Reconstructed all-ordered seed/extension driver. Inputs Q,R,O from Pass136 replay and primitives from higher-port replay. Output full states and downward signatures; this variant stores them for explicit membership tests. All ordered input modes; no sorting symmetry filter.

function info(m){let b=0n,t2=0n,t3=0n;for(let a of m){b|=1n<<BigInt(a);for(let p=4;p<=512;p*=2){if(p-a-2>=0)t2|=1n<<BigInt(p-a-2);if(p-a-3>=0)t3|=1n<<BigInt(p-a-3)}}return{m,b,t2,t3}}
function groups(S,b){let x=new Map;for(let g of S[b])for(let o of orientations(g,2))x.set(keySig(o),o);let D=new Map;let i=0;for(let o of x.values()){o.i=i++;let m=menu(o,0,1),k=m.join(",");if(!D.has(k))D.set(k,{...info(m),O:[]});D.get(k).O.push(o)}return [...D.values()]}
function good3(a,b,c){let s=0n;for(let x of a.m)s|=b.b<<BigInt(x);return !(s&c.t3)}
function Rjoin(B,C){let pb=[1,0,...Array.from({length:B.b-2},(_,i)=>i+2)],pc=[1,0,...Array.from({length:C.b-2},(_,i)=>i+2)],rr=merge(re(B,pb),re(C,pc),1),pp=[0,B.b-1,...Array.from({length:B.b-2},(_,i)=>i+1),...Array.from({length:C.b-2},(_,i)=>B.b+i)];return re(rr,pp)}
function seeds(S,types){let D=new Map,hist={},cache=new Map,ct={};for(let [a,b,c] of types){let A=groups(S,a),B=groups(S,b),C=groups(S,c),tag=a+""+b+c;for(let X of A)for(let Y of B)for(let Z of C){if(!good3(X,Y,Z))continue;for(let x of X.O)for(let y of Y.O)for(let z of Z.O){let kk=b+":"+y.i+"|"+c+":"+z.i,R=cache.get(kk);if(!R){R=Rjoin(y,z);cache.set(kk,R)}let G=canon(merge(x,R));ct[tag]=(ct[tag]||0)+1;let q=D.get(G.k);if(q&&q.n!==G.n)throw Error("size");if(!q){D.set(G.k,G);hist[G.n]=(hist[G.n]||0)+1}}}notify({seedType:tag,ct:ct[tag],total:D.size})}return {p:[...D.values()],hist,ct}}
function extension(seed,S,R){
let D=new Map(seed.map(x=>[x.k,x])),a=[...D.values()],D0=groups(S,4),O=groups(S,3),R0=new Map,stats=[],down=new Map,prev=0;
for(let g of R){let o=fromQ(g),m=menu(o,0,1),k=m.join(",");if(!R0.has(k))R0.set(k,{...info(m),O:[]});R0.get(k).O.push(o)}
let groups0=[...D0.map(x=>({...x,kind:"p"})),...R0.values()].map(x=>({...x,kind:x.kind??"t"})).concat(O.map(x=>({...x,kind:"d"})));
for(let round=0;round<10;round++){let end=a.length,added=0,ct={p:0,t:0,d:0};for(let i=prev;i<end;i++){let G=a[i],ports=Array.from({length:G.b},(_,j)=>j);for(let x=0;x<G.b;x++)for(let y=x+1;y<G.b;y++){let mm=info(menu(G,x,y));let opts=groups0.filter(z=>!(mm.b&z.t2));if(!opts.length)continue;for(let [u,v] of [[x,y],[y,x]]){let g=re(G,[u,v,...ports.filter(z=>z!==u&&z!==v)]);for(let z of opts)for(let h of z.O){ct[z.kind]++;let q=canon(merge(g,h));if(z.kind==="d"){down.set(q.k,q);continue}let old=D.get(q.k);if(old){if(old.n!==q.n)throw Error("size");continue}D.set(q.k,q);a.push(q);added++;if(a.length>2000)throw Error("cap")}}}}
stats.push({end,added,ct});if(!added)return{a,stats,down:[...down.values()]};prev=end}throw Error("unclosed")}
let S={3:O.map(fromO),4:Q.map(fromQ)};
let output={};
for(let [d,types] of [[5,[[4,4,3]]],[6,[[5,4,3],[4,4,4]]],[7,[[6,4,3],[5,5,3],[5,4,4]]]]){let x=seeds(S,types),y=extension(x.p,S,R);S[d]=y.a;let m=new Map;for(let g of y.a)for(let i=0;i<g.b;i++)for(let j=i+1;j<g.b;j++){let z=menu(g,i,j);m.set(z.join(","),z)}output[d]={full:y.a,downFull:y.down,seeds:x.p.length,states:y.a.length,hist:x.hist,stats:y.stats,down:y.down.length,menus:[...m.values()],max:Math.max(...y.a.map(x=>x.n))};notify({degree:d,seeds:x.p.length,states:y.a.length,stats:y.stats,down:y.down.length,menus:m.size,max:output[d].max});}

function margin(m){let a=m[0],last=a,best=-Infinity;for(let i=1;i<=m.length;i++){if(m[i]===last+1){last=m[i];continue}best=Math.max(best,last-2*a);a=m[i];last=a}return best}
function gamma(G){
 let b=G.b,W=Array.from({length:b},(_,i)=>Array.from({length:b},(_,j)=>i===j?0:margin(menu(G,i,j))));
 // 2*minimum fractional matching cost; components pair or odd cycle.
 let cycles=new Map,cover=new Map;function pc(x){let n=0;while(x){x&=x-1;n++}return n}
 function cyc(mask){if(cycles.has(mask))return cycles.get(mask);let i=31-Math.clz32(mask&-mask),rest=mask^(1<<i),D=new Map;
 function f(S,v){let z=S*b+v;if(D.has(z))return D.get(z);if(!S)return W[v][i];let c=Infinity;for(let u=0;u<b;u++)if(S>>u&1)c=Math.min(c,W[v][u]+f(S^(1<<u),u));D.set(z,c);return c}
 let x=f(rest,i);cycles.set(mask,x);return x}
 function f(mask){if(!mask)return 0;if(cover.has(mask))return cover.get(mask);let i=31-Math.clz32(mask&-mask),rem=mask^(1<<i),best=Infinity;
 for(let j=0;j<b;j++)if(rem>>j&1)best=Math.min(best,2*W[i][j]+f(rem^(1<<j)));
 for(let s=rem;s;s=(s-1)&rem)if(pc(s)>=2&&pc(s)%2===0)best=Math.min(best,cyc(s|(1<<i))+f(rem^s));
 cover.set(mask,best);return best}
 return {g:f((1<<b)-1)-b,W};
}
let dens={};function addDensity(G,id){let q=gamma(G),k=G.b+":"+G.n;let z=dens[k]??={b:G.b,n:G.n,count:0,min:Infinity,max:-Infinity,hist:{},ex:null};z.count++;if(q.g<z.min){z.min=q.g;z.ex={id,W:q.W}}z.max=Math.max(z.max,q.g);z.hist[q.g]=(z.hist[q.g]||0)+1}
for(let b=3;b<=7;b++)for(let i=0;i<S[b].length;i++)addDensity(S[b][i],i);
notify({lowDensity:Object.fromEntries(Object.entries(dens).map(([k,z])=>[k,[z.count,z.min,z.max]]))});
// Recreate exact high single pair matrices using input signatures restricted to at most 2 matching pairs for the intermediate R.
function views(S,b){let D=new Map;for(let gi=0;gi<S[b].length;gi++){let G=S[b][gi],r=Array.from({length:b},(_,i)=>i);for(let i of r)for(let j of r)if(i!==j){let p=[i,j,...r.filter(z=>z!==i&&z!==j)],m=menu(G,i,j),k=m.join(",");if(!D.has(k))D.set(k,{...info(m),O:[]});D.get(k).O.push({id:b+":"+gi+":"+i+":"+j,G,p})}}return [...D.values()]}
let V={};for(let b=3;b<=7;b++)V[b]=views(S,b);let cache=new Map,Rcache=new Map,counts={},seen=new Set;
function orient(x){if(!cache.has(x.id))cache.set(x.id,re(x.G,x.p,2));return cache.get(x.id)}
function partR(b,c){let kk=b.id+"|"+c.id;if(Rcache.has(kk))return Rcache.get(kk);let pb=[b.p[1],b.p[0],...b.p.slice(2)],pc=[c.p[1],c.p[0],...c.p.slice(2)],rr=merge(re(b.G,pb,2),re(c.G,pc,2),1,2),pp=[0,b.G.b-1,...Array.from({length:b.G.b-2},(_,i)=>i+1),...Array.from({length:c.G.b-2},(_,i)=>b.G.b+i)];let z=re(rr,pp,2);Rcache.set(kk,z);return z}
function partialMerge(A,C){let b=A.b+C.b-4,n=A.n+C.n,s={};for(let i=0;i<b;i++)for(let j=i+1;j<b;j++){let x=i<A.b-2?[0,i+2]:[1,i-(A.b-2)+2],y=j<A.b-2?[0,j+2]:[1,j-(A.b-2)+2],ans=new Set,gs=[A,C];if(x[0]===y[0]){for(let v of menu(gs[x[0]],x[1],y[1]))ans.add(v);for(let k=0;k<2;k++)for(let [a,b] of query(gs[x[0]],[[x[1],k],[y[1],1-k]]))for(let t of menu(gs[1-x[0]],0,1))ans.add(a+b+t+2)}else for(let k=0;k<2;k++)for(let a of menu(gs[x[0]],x[1],k))for(let b of menu(gs[y[0]],y[1],k))ans.add(a+b+1);s[key([[i,j]])]=[...ans].sort((a,b)=>a-b)}return{n,b,s}}
for(let [a,b,c] of [[6,4,4],[5,5,4],[7,4,3],[7,5,4]]){let deg=a+b+c-6,tag=a+""+b+c,ct=0;for(let A of V[a])for(let B of V[b])for(let C of V[c])if(good3(A,B,C))for(let x of A.O)for(let y of B.O)for(let z of C.O){let G=partialMerge(orient(x),partR(y,z));ct++;let wkey=G.b+":"+G.n+":"+Object.values(G.s).map(margin).join(",");if(seen.has(wkey))continue;seen.add(wkey);addDensity(G,[x.id,y.id,z.id])}counts[tag]=ct;notify({high:tag,ct,uniqueMarginMatrices:seen.size})}
return {dens,counts}

})(base.Q,base.R,base.O);
console.log(JSON.stringify(result,null,2));
