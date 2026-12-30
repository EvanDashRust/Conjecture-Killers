
// Authored independent finite controls for Pass 526; no downloaded code executed.
const assert=(x,msg="assertion")=>{if(!x)throw Error(msg)};
const data={
 P:{e:"01 12 23 34 40",p:"01234",q:"01 02",s:"01122"},
 X:{e:"01 12 23 34 40 25 56 60",p:"13456",q:"01 02",s:"01122"},
 R2:{e:"01 12 20 13 34 45 50",p:"2345",q:"01 02 12",s:"0112"},
 R6:{e:"01 12 20 13 34 45 50 56 67 73",p:"2467",q:"01 02 12",s:"0122"},
 R4:{e:"01 12 20 13 34 45 50 46 63",p:"256"},
 R5:{e:"01 12 20 13 34 45 50 26 64",p:"356"},
 T:{e:"01 12 20",p:"012"}
};
function paths(edges,a,b){
 const adj=Array.from({length:10},()=>[]);
 for(const e of edges.split(" ")){const [x,y]=[...e].map(Number);adj[x].push(y);adj[y].push(x)}
 const out=[];
 function dfs(x,mask,n){if(x===+b){out.push({mask,n});return}
 for(const y of adj[x])if(!(mask>>y&1))dfs(y,mask|1<<y,n+1)}
 dfs(+a,1<<+a,1);return out;
}
const menus={};let single=0,double=0,profiles=0,supply=0;
for(const type of ["P","X","R2","R6"]){
 const {e,p,q,s}=data[type];
 for(let mode=0;mode<(type==="P"?4:1);mode++){
 const rows=[];
 for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){
  const phy=paths(e,p[i],p[j]),log=paths(q,s[i],s[j]);
  for(const Q of new Set(log.map(z=>z.n))){
   let d=Math.min(...phy.filter(z=>z.n<=2*Q).map(z=>2*Q-z.n));
   assert(Number.isFinite(d));
   if(type==="P"){
    const key=""+i+j;
    if(key===((mode&1)?"34":"02")||key===((mode&2)?"12":"03"))d++;
   }
   assert(phy.some(z=>0<=2*Q-z.n&&2*Q-z.n<=d));single++;
   rows.push({i,j,Q,d,phy,log:log.filter(z=>z.n===Q)});
  }
 }
 for(const a of rows)for(const b of rows){
  if([a.i,a.j].includes(b.i)||[a.i,a.j].includes(b.j)||!a.log.some(x=>b.log.some(y=>!(x.mask&y.mask))))continue;
  const cap=a.d+b.d,Q=a.Q+b.Q;
  assert(a.phy.some(x=>b.phy.some(y=>!(x.mask&y.mask)&&0<=2*Q-x.n-y.n&&2*Q-x.n-y.n<=cap)),type+" double");double++;
 }
 const matrix=Array.from({length:p.length},()=>Array(p.length).fill(null));
 for(const {i,j,d} of rows)matrix[i][j]=matrix[j][i]=Math.max(matrix[i][j]??0,d);
 menus[type+mode]=matrix;profiles++;
 console.log(type+" mode "+mode+" port order "+p+" maxima "+JSON.stringify(matrix));
 }
}
for(const name of ["T","R4","R5"]){
 const {e,p}=data[name];for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){
  const a=new Set(paths(e,p[i],p[j]).map(z=>z.n));
  for(const Q of (name==="T"?[1]:[2,3])){assert(a.has(2*Q)&&a.has(2*Q+1));supply++}
 }
}
console.log("Local profiles "+profiles+", single logical prices "+single+", ordered disjoint double prices "+double+", supply price tests "+supply);
function toll(type,i,j,mode=0){return type==="U"?1: ["R4","R5","T"].includes(type)?-1:menus[type+mode][i][j]}
// Each orientation is an actual seam state, incoming to its head.
// Edges in the state graph go from an incoming seam to a different outgoing seam at that cell.
function stateGraph(types,seams,modes=[]){
 const arr=seams.flatMap(([u,i,v,j])=>[[u,i,v,j],[v,j,u,i]]);
 const edges=[];
 const outgoing=types.map(()=>[]);arr.forEach(([u],i)=>outgoing[u].push(i));
 for(let a=0;a<arr.length;a++)for(const b of outgoing[arr[a][2]]){
  if((a^1)===b)continue;
  const [,,v,j]=arr[a],[x,k]=arr[b];
  const w=toll(types[v],j,k,modes[v]??0);
  assert(w!==null&&Number.isFinite(w),"invalid port");
  edges.push([a,b,w]);
 }
 return {n:arr.length,edges,arr};
}
function solve(g){
 const p=Array(g.n).fill(0);
 for(let r=0;r<g.n;r++){
  let change=false;
  for(const [a,b,w] of g.edges)if(p[b]<p[a]+w){p[b]=p[a]+w;change=true}
  if(!change){
   for(const [a,b,w] of g.edges){assert(p[b]-p[a]>=w);const qa=p[a]-p[a^1],qb=p[b]-p[b^1];assert(qb-qa>=2*w)}
   return p;
  }
 }
 return null;
}
// Full degree assembly fixtures: a matching of bare vertices, with four different triangle suppliers per pair.
function paired(k){
 const types=Array(2*k).fill("U").concat(Array(4*k).fill("T")),seams=[];
 for(let j=0;j<k;j++)seams.push([2*j,0,2*j+1,0]);
 for(let j=0;j<2*k;j++)for(let t=1;t<=2;t++)seams.push([j,t,2*k+2*j+t-1,0]);
 for(let j=0;j<4*k;j++)seams.push([2*k+j,1,2*k+(j+1)%(4*k),2]);
 return {types,seams}
}
function validate({types,seams}){
 const ports=types.map(t=>Array(t==="U"?3:data[t].p.length).fill(false));
 for(const [u,i,v,j] of seams){assert(u!==v&&!ports[u][i]&&!ports[v][j]);ports[u][i]=ports[v][j]=true}
 assert(ports.every(p=>p.every(Boolean)));
}
for(let k=1;k<=100;k++){
 const f=paired(k);validate(f);const g=stateGraph(f.types,f.seams);
 assert(solve(g)!==null);
 // Explicit signed charge: 0 on U-U; +1 at U-T, -1 at T-U; 0 otherwise.
 const charges=g.arr.map(([u,,v])=>f.types[v]==="U"&&f.types[u]==="T"?1:f.types[v]==="T"&&f.types[u]==="U"?-1:0);
 for(const [a,b,w] of g.edges)assert(charges[a]+charges[b^1]>=w);
}
console.log("Paired bare-vertex assemblies: 100 full-degree fixtures; explicit direct-seam tolls and state certificates pass.");
// A genuinely clustered demand tree P--U--U. Each external contact receives a separate T;
// the T nodes are subdivisions of distant prism rungs, so they are far enough apart.
// No bridging cap: prism is 2-connected; the demand tree has multiple exits.
function clustered(){
 const types=["P","U","U"],seams=[[0,0,1,0],[1,1,2,0]];
 const exits=[[0,1],[0,2],[0,3],[0,4],[1,2],[2,1],[2,2]],n=28;
 const next=()=>{types.push("T");return types.length-1};
 const top=Array.from({length:n},next),bottom=Array.from({length:n},next);
 const terminals=exits.map(next);
 for(let j=0;j<n;j++){
  seams.push([top[j],1,top[(j+1)%n],2],[bottom[j],1,bottom[(j+1)%n],2]);
  if(j%4===0){const t=terminals[j/4];seams.push([top[j],0,t,1],[bottom[j],0,t,2]);const [u,i]=exits[j/4];seams.push([u,i,t,0])}
  else seams.push([top[j],0,bottom[j],0]);
 }
 return {types,seams};
}
const cf=clustered();validate(cf);
for(let mode=0;mode<4;mode++)assert(solve(stateGraph(cf.types,cf.seams,[mode]))!==null);
console.log("P--U--U prism-buffer assembly: "+cf.types.length+" cells, "+cf.seams.length+" seams, all four P modes feasible.");
// Positive directed cycles are precisely infeasible. Independent tiny simple-cycle enumeration.
let seed=526;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let ncases=0,positive=0;
function exhaustive(g){const adj=Array.from({length:g.n},()=>[]);for(const [a,b,w] of g.edges)adj[a].push([b,w]);for(let start=0;start<g.n;start++){
 function walk(v,S,w){for(const [u,c] of adj[v]){if(u===start&&w+c>0)return true;if(!(S>>u&1)&&walk(u,S|1<<u,w+c))return true}return false}
 if(walk(start,1<<start,0))return true;
}return false}
for(let z=0;z<1000;z++){
 // Symmetric oriented transitions as required by reversal: (a,b) and (rev b,rev a) have equal weight.
 const n=2*(2+rand(3)),m=new Map;
 for(let a=0;a<n;a++)for(let b=0;b<n;b++)if(b!==(a^1)&&rand(4)===0){
  const weight=rand(6)-3;
  m.set(a*n+b,weight);m.set((b^1)*n+(a^1),weight);
 }
 const g={n,edges:[...m].map(([k,w])=>[Math.floor(k/n),k%n,w])};
 const q=exhaustive(g);assert((solve(g)===null)===q);
 ncases++;positive+=q;
}
console.log("Independent positive-cycle controls "+ncases+" (positive "+positive+", feasible "+(ncases-positive)+").");


// Power-specific max-plus test, with positive odd walks allowed.
function unitExpand(n,edges){
 let S=n,es=[];
 for(const [a,b,q,w] of edges){
  let last=a;for(let j=1;j<q;j++){es.push([last,S,0]);last=S++;}es.push([last,b,w]);
 }
 return {n:S,edges:es};
}
function dyadicMatrix(n,edges,N){
 const g=unitExpand(n,edges);
 let A=Array.from({length:g.n},()=>Array(g.n).fill(-Infinity));
 for(const [a,b,w] of g.edges)A[a][b]=Math.max(A[a][b],w);
 const res=[];
 for(let k=1;k<=N;k*=2){
  if(k>=2)res.push([k,Math.max(...A.slice(0,n).map((r,i)=>r[i]))]);
  if(k*2>N)break;
  const B=Array.from({length:g.n},()=>Array(g.n).fill(-Infinity));
  for(let x=0;x<g.n;x++)for(let y=0;y<g.n;y++)if(Number.isFinite(A[x][y]))for(let z=0;z<g.n;z++)if(Number.isFinite(A[y][z]))B[x][z]=Math.max(B[x][z],A[x][y]+A[y][z]);
  A=B;
 }
 return res;
}
function dyadicDP(n,edges,N){
 const result=new Map;
 for(let k=2;k<=N;k*=2)result.set(k,-Infinity);
 for(let a=0;a<n;a++){
  const D=Array.from({length:N+1},()=>Array(n).fill(-Infinity));D[0][a]=0;
  for(let k=1;k<=N;k++)for(const [u,v,q,w] of edges)if(k>=q)D[k][v]=Math.max(D[k][v],D[k-q][u]+w);
  for(const k of result.keys())result.set(k,Math.max(result.get(k),D[k][a]));
 }
 return [...result];
}
const prismTypes=["U","U","U","T","T","T"],prismSeams=[];
for(let j=0;j<3;j++){prismSeams.push([j,0,(j+1)%3,1],[3+j,0,3+(j+1)%3,1],[j,2,3+j,2])}
validate({types:prismTypes,seams:prismSeams});
const prism=stateGraph(prismTypes,prismSeams);
assert(solve(prism)===null,"positive U triangle");
const es=prism.edges.map(([a,b,w])=>[a,b,1,w]);
const pm=dyadicMatrix(prism.n,es,6);
assert(pm.every(([k,w])=>w<=0));
assert(JSON.stringify(pm)===JSON.stringify(dyadicDP(prism.n,es,6)));
console.log("Bare triangle / supplier triangle prism: full-degree logical order 6, unrestricted positive walk, exact dyadic checks "+JSON.stringify(pm)+" (null = no closed walk).");
for(let z=0;z<100;z++){
 const n=2+rand(4),e=[];
 for(let a=0;a<n;a++)for(let b=0;b<n;b++)if(rand(3)===0)e.push([a,b,1+rand(3),rand(7)-3]);
 const A=dyadicMatrix(n,e,16),B=dyadicDP(n,e,16);assert(A.every(([k,w],i)=>k===B[i][0]&&w===B[i][1]));
}
console.log("Power-specific matrix checks: 100 variable-price synthetic state graphs replayed against direct length DP.");

// Mabel's new connected-word result: independent exact subset replay, including arbitrary parity constraints.
function pop(x){let r=0;for(;x;x&=x-1)r++;return r}
function rank(rows){let basis=new Map;for(let x of rows){while(x){let k=31-Math.clz32(x);if(basis.has(k))x^=basis.get(k);else{basis.set(k,x);break}}}return basis.size}
function connectedWord(p,word,gaps,mask,even){
 let adj=Array.from({length:p},()=>[]),deg=Array(p).fill(0),k=0;
 function add(a,b){adj[a].push(b);adj[b].push(a);deg[a]++;deg[b]++}
 for(let j=0;j<word.length;j++){
  let a=word[j];for(const [u,v] of gaps[j]){if(mask>>k&1){add(a,u);a=v;}k++}add(a,word[(j+1)%word.length]);
 }
 const seen=new Set([0]),todo=[0];while(todo.length){for(const v of adj[todo.pop()])if(!seen.has(v)){seen.add(v);todo.push(v)}}
 return seen.size===p&&(!even||deg.every(d=>d%2===0))
}
let wordcases=0,linearchecks=0;
for(let z=0;z<500;z++){
 const p=1+rand(5),m=1+rand(10),word=Array.from({length:p},(_,i)=>i);
 word.push(...Array.from({length:rand(4)},()=>rand(p)));
 const gaps=word.map(()=>[]);
 for(let j=0;j<m;j++)gaps[rand(gaps.length)].push([rand(p),rand(p)]);
 const constraints=Array.from({length:rand(5)},()=>rand(1<<m)),r=rank(constraints);
 const target=rand(1<<m);let best=-1,dist=m+1;
 for(let mask=0;mask<1<<m;mask++){
  if(connectedWord(p,word,gaps,mask,true))best=Math.max(best,pop(mask));
  if(constraints.every(x=>pop(x&mask)%2===0)&&connectedWord(p,word,gaps,mask,false))dist=Math.min(dist,pop(mask^target));
 }
 assert(best>=m-2*p+2);assert(dist<=r+p-1);wordcases++;linearchecks++;
}
console.log("Independent replay of Mabel's sharp connected word: "+wordcases+" even-selection tests, "+linearchecks+" arbitrary linear-restriction tests.");

console.log("All tests passed. Synthetic fixtures demonstrate criterion feasibility only, not dyadic-free examples or an absolute bound.");
