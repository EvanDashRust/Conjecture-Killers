// Pass 880: finite induced low-union and maximum migration controls.
const A=(b,m)=>{if(!b)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
let seed=880;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let fixtures=0,paths=0,highs=0,components=0,shortest=0;
function test(adj,L,a){
 const n=adj.length,k=L.length,P=[];
 for(let x=0;x<k;x++)for(const v of L[x]){
  const seen=new Set([v]);
  function dfs(u,p){
   for(let y=x+1;y<k;y++)if(L[y].includes(u))P.push({x,y,p:[...p],len:p.length+1});
   for(const w of adj[u])if(!seen.has(w)){seen.add(w);p.push(w);dfs(w,p);p.pop();seen.delete(w)}
  }dfs(v,[v])
 }
 if(!P.length)return;
 const F=new Set(P.filter(p=>p.len<=a).flatMap(p=>p.p));
 const high=P.filter(p=>p.len>a);
 if(!high.length)return;
 const b=Math.min(...high.map(p=>p.len));A(b>6*a+4,"fixture gap");
 for(const p of high)A(p.p.some(v=>!F.has(v)),"high path inside induced low union");
 const comp=new Map();let ci=0;
 for(let v=0;v<n;v++)if(F.has(v)&&!comp.has(v)){
  let Q=[v];comp.set(v,ci);for(let j=0;j<Q.length;j++)for(const w of adj[Q[j]])if(F.has(w)&&!comp.has(w)){comp.set(w,ci);Q.push(w)}
  ci++;
 }
 components+=ci;
 const maxlow=new Map();
 for(const p of P)if(p.p.every(v=>F.has(v))){
  A(p.len<=a,"induced component path high");
  const c=comp.get(p.p[0]);A(p.p.every(v=>comp.get(v)===c),"low path component");
  maxlow.set(c,Math.max(maxlow.get(c)||0,p.len))
 }
 for(const c of comp.values())A(maxlow.has(c),"every low component has real proper low path");
 // Price segments: index 0 and last are true labels. All other vertices
 // outside F form maximal contiguous ordinary runs, each one physical child.
 const J=14*a*a+2;
 for(const p of high){
  let r=0,V=0,active=false,nv=0;
  for(const v of p.p){
   if(!F.has(v)){if(!active){active=true;nv=0;r++}nv++}
   else if(active){A(nv+1>=b-2*a,"child transferred min");V+=nv+1;active=false}
  }
  if(active){A(nv+1>=b-2*a,"terminal child min");V+=nv+1}
  A(r>=1&&V<=p.len&&p.len-V<=(r+1)*J,"price migration");
  if(p.len===b){A(r===1&&p.len-V<=2*a,"shortest high carrier");shortest++}
  highs++;
 }
 fixtures++;paths+=P.length;
}
// Several small ordinary low components, overlapping old labels, large
// physical bridges between them, and a long alternative same-pair passage.
for(let t=0;t<180;t++){
 const c=2+R(3),k=c+1,adj=[],L=range(k).map(()=>[]);
 function node(){adj.push([]);return adj.length-1}
 function edge(x,y){adj[x].push(y);adj[y].push(x)}
 const cores=[];
 for(let j=0;j<c;j++){
  const a0=node(),a1=node();edge(a0,a1);cores.push([a0,a1]);L[j].push(a0);L[j+1].push(a1);
  if(R(2)){const a2=node();edge(a0,a2);edge(a2,a1)}
 }
 const a=8,b=70+R(15);
 function long(x,y){let v=x;for(let i=0;i<b;i++){const w=node();edge(v,w);v=w}edge(v,y)}
 for(let j=1;j<c;j++)long(cores[j-1][1],cores[j][0]);
 if(R(2))long(cores[0][0],cores[c-1][1]);
 if(R(3)===0)long(cores[0][0],cores[0][1]);
 test(adj,L,a);
}
console.log("connected gapped fixtures "+fixtures+", actual proper paths "+paths+", high paths "+highs);
console.log("ordinary induced low components "+components+", least-high carrier checks "+shortest);
console.log("PASS: no high path in induced low union, actual high-component min and mass migration");
