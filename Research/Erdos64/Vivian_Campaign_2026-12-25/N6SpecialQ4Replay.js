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

const result=[];
for(const q of base.Q){
 const pairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
 const edges=pairs.flatMap((p,i)=>["1,5,6","1,5,6,8,9"].includes(q.m[i].join(","))?[{p,m:q.m[i]}]:[]);
 if(edges.length)result.push({n:q.n,edges});
 if(edges.length>1)throw Error("two special pairs");
}
if(base.Q.length!==36||result.length!==2)throw Error("catalogue counts");
console.log(JSON.stringify({states:base.Q.length,result},null,2));
