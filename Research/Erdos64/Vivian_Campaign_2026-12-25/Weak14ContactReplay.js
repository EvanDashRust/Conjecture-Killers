// Erdős #64: mathematical replay of the corrected ordered four-/five-/six-/seven-port signatures.
// Node.js (modern BigInt support); no dependencies. No formal proof verifier.
// The intermediate objects are large; this reports exact downward matching and triple-contact profiles.
const notify = x => console.error(JSON.stringify(x));
const base = (()=>{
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

const result=replay(reps); return {Q:result.Q,R:result.R,O:opts(reps)};
})();
const fs=require("node:fs"),path=require("node:path"),weak=JSON.parse(fs.readFileSync(path.join(__dirname,"Weak14ResidualData.json"),"utf8")).profiles;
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

const P4=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],MM=[[0,5],[1,4],[2,3]],raw=JSON.parse(fs.readFileSync(path.join(__dirname,"CorrectedTurnMenus.json"),"utf8"));
const sum=(a,b)=>[...new Set(a.flatMap(x=>b.map(y=>x+y)))].sort((a,b)=>a-b),safe=(a,b)=>!sum(sum(a,b),[2]).some(power);
const Rcomp=weak.map(q=>q.M.map(m=>[3,4].flatMap(d=>raw[d].filter(S=>safe(m,S)).map(S=>({d,S})))));
let direct=0,invalidDirect=0,other=0;
for(let q of weak)for(let m of q.M){if(!m.some(x=>power(x+1))){direct++;if(m.includes(1))invalidDirect++}for(let d in raw)if(Number(d)>=5)for(let a of raw[d])if(safe(m,a))other++}
if(direct!==6||invalidDirect!==6||other!==0)throw Error("unhandled direct or high connector");
let triples=0,triBad=0,doubleTests=0,doubleBad=0,q4DoubleTests=0;
const q3=O.map(o=>({n:o.adj.length,b:3,m:o.m})),q4=Q.map(o=>({n:o.n,b:4,m:o.m,d:o.d}));
function tmenu(q,i,j){let p=q.b===3?[[0,1],[0,2],[1,2]]:P4;return q.m[p.findIndex(([x,y])=>x===Math.min(i,j)&&y===Math.max(i,j))]}
for(let r=0;r<weak.length;r++){let q={b:4,m:weak[r].M};for(let [a,b,c] of [[0,1,2],[0,1,3],[0,2,3],[1,2,3]])for(let t of [...q3,...q4])for(let i=0;i<t.b;i++)for(let j=0;j<t.b;j++)if(j!==i)for(let k=0;k<t.b;k++)if(k!==i&&k!==j){triples++;if(safe(tmenu(q,a,b),tmenu(t,i,j))&&safe(tmenu(q,a,c),tmenu(t,i,k))&&safe(tmenu(q,b,c),tmenu(t,j,k)))triBad++}}
for(let r=0;r<weak.length;r++){let q=weak[r];for(let k=0;k<3;k++){let [i,j]=MM[k];for(let A of Rcomp[r][i])for(let B of Rcomp[r][j]){
 doubleTests++;let cross=[];for(let z=0;z<3;z++)if(z!==k)for(let p of q.D[z]){let [x,y]=p.split(",").map(Number);cross.push(x+y)}
 let L=sum(sum(sum(cross,A.S),B.S),[4]);if(!L.some(power))doubleBad++;
}}}
let q4Eligible=[];
for(let [i,q] of q4.entries()){let e=q.m.map(m=>weak.reduce((s,r)=>s+r.M.filter(x=>safe(m,x)).length,0));for(let [u,v] of MM)q4DoubleTests+=e[u]*e[v];if(e.some(x=>x))q4Eligible.push({id:i,n:q.n,pairs:e.map((c,i)=>({i,c,m:q.m[i]})).filter(x=>x.c)})}
if(triples!==62424||triBad||doubleTests!==24||doubleBad||q4DoubleTests)throw Error("simultaneous contacts");
let S={3:O.map(fromO),4:Q.map(fromQ)},D={3:new Map,4:new Map},roles={3:new Map,4:new Map},counts={3:0,4:0};
for(let id=0;id<weak.length;id++){
 let w=fromQ({n:14,m:weak[id].M,d:weak[id].D});
 for(let b of [3,4])for(let i=0;i<S[b].length;i++)for(let A of orientations(w,2))for(let B of orientations(S[b][i],2))if(safe2(A,B)){
  let G=merge(A,B),q=canon(G);counts[b]++;
  if(!D[b].has(q.k))D[b].set(q.k,q);
  let z=keySig(G);if(!roles[b].has(z))roles[b].set(z,{b,n:G.n,s:G.s,source:[id,i]});
 }
}
const full=Object.fromEntries([3,4].map(b=>[b,[...D[b].values()]])),role=Object.fromEntries([3,4].map(b=>[b,[...roles[b].values()]]));
if(counts[3]!==360||counts[4]!==108||full[3].length!==22||full[4].length!==26||role[3].length!==24||role[4].length!==30)throw Error("merge census");
const stats={};let U=weak.flatMap(q=>q.M),M=[];
for(let b of [3,4]){let n=full[b],menus=new Map;for(let q of n)for(let i=0;i<b;i++)for(let j=i+1;j<b;j++){let m=menu(q,i,j);menus.set(m.join(),m)}let a=[...menus.values()];M.push(...a);stats[b]={count:counts[b],states:n.length,roleStates:role[b].length,menuCount:a.length,minOrder:Math.min(...n.map(q=>q.n)),maxOrder:Math.max(...n.map(q=>q.n)),minMargin:Math.min(...a.map(m=>m.at(-1)-2*m[0])),maxGap:Math.max(...a.map(m=>Math.max(0,...m.slice(1).map((x,i)=>x-m[i]))))}}
let all=[...new Map([...U,...M].map(m=>[m.join(),m])).values()],par=0,parBad=0,possibleVirtual={3:0,4:0};for(let i=0;i<all.length;i++)for(let j=i;j<all.length;j++){par++;for(let c=2;c<=4;c++)if(!sum(sum(all[i],all[j]),[c]).some(power)){if(c===2)parBad++;else possibleVirtual[c]++}}
if(all.length!==79||par!==3160||parBad)throw Error("new direct parallel link");
return {counts,full,roles:role,contacts:{direct,invalidDirect,other,triples,triBad,doubleTests,doubleBad,q4DoubleTests,q4Eligible},stats,parallel:{menus:all.length,tests:par,parBad,possibleVirtual}};
})(base.Q,base.R,base.O);
console.log(JSON.stringify(result));
