// Pass 379: independent controls for degree-free tree pairing and contact bounds.
// Synthetic graphs; topology and accounting only, not dyadic-free examples.
'use strict';
function ck(x,s){if(!x)throw Error(s);}
const bit=i=>1n<<BigInt(i);
function pop(v){let n=0;while(v){v&=v-1n;n++;}return n;}
function basis(V){const B=new Map();for(let v of V){while(v){let p=v.toString(2).length-1;if(B.has(p))v^=B.get(p);else{B.set(p,v);break;}}}return B;}
let seed=37964;function rnd(n){seed=(1664525*seed+1013904223)>>>0;return(seed>>>8)%n;}
function graph(n){return{n,E:[],A:Array.from({length:n},()=>[])};}
function add(G,a,b){let j=G.E.length;G.E.push([a,b]);G.A[a].push([b,j]);if(a!==b)G.A[b].push([a,j]);return j;}
function squareFree(G){
 for(let i=0;i<G.n;i++)for(let j=i+1;j<G.n;j++)
 if(G.A[i].filter(([v])=>G.A[j].some(([u])=>u===v)).length>=2)return false;
 return true;
}
function cubic(n){
 const G=graph(n);for(let i=0;i<n;i++)add(G,i,(i+1)%n);
 let L=Array.from({length:n},(_,i)=>i);
 while(L.length){let a=L.splice(rnd(L.length),1)[0],can=L.filter(b=>!G.A[a].some(([u])=>u===b));
 if(!can.length)return null;let b=can[rnd(can.length)];L.splice(L.indexOf(b),1);add(G,a,b);}
 if(!squareFree(G))return null;
 return G;
}
function cycles(G,cap,allowed=null){
 const out=new Set();
 for(let s=0;s<G.n;s++)if(!allowed||allowed.has(s)){
  for(const [u,i] of G.A[s])if(u===s&&cap>=1)out.add(bit(i));
  function dfs(v,seen,E,len){for(const [u,i] of G.A[v]){
   if(E&bit(i)||allowed&&!allowed.has(u))continue;
   if(u===s&&len>=1&&len+1<=cap)out.add(E|bit(i));
   if(u>s&&!(seen&bit(u))&&len+1<cap)dfs(u,seen|bit(u),E|bit(i),len+1);
  }}dfs(s,bit(s),0n,0);
 }return [...out];
}
function choosePartition(candidates,branches){
 // Conditional expectation, scaled by four.
 const C=new Map();
 function score(){let tot=0;for(const {s,t} of candidates){
   const a=C.has(s)?(C.get(s)===0?2:0):1,
         b=t<0?2:C.has(t)?(C.get(t)===1?2:0):1;tot+=a*b;
 }return tot;}
 const initial=score();
 for(const b of branches){C.set(b,0);const x=score();C.set(b,1);const y=score();if(x>=y)C.set(b,0);}
 const selected=candidates.filter(({s,t})=>C.get(s)===0&&(t<0||C.get(t)===1));
 ck(4*selected.length>=initial&&4*selected.length>=candidates.length,'partition gain');
 return {selected,C};
}
function pairTokens(H,dist,par,br,selected,C,arm){
 const n=dist.length,pending=Array.from({length:n},()=>[]),out=[],labels=new Set(H);let direct=0,pairs=0,star=0,roots=0,discard=0,passed=0;
 for(const c of selected){const P=arm(c.v);P.push(c.u);
  if(c.t<0){out.push(P);direct++;}else pending[c.u].push(P);
 }
 const order=Array.from({length:n},(_,i)=>i).filter(v=>C.get(br[v])===1&&!H.has(v)).sort((a,b)=>dist[b]-dist[a]);
 for(const v of order){
  const T=pending[v];if(!T.length)continue;
  for(const P of T)ck(P.at(-1)===v,'token ends');
  if(T.length>=4){labels.add(v);star++;for(const P of T)out.push(P);}
  else if(T.length>=2){const[a,b]=T;out.push(a.concat([...b].reverse().slice(1)));pairs++;discard+=T.length-2;}
  else{let P=T[0];P.push(par[v]);if(H.has(par[v])){out.push(P);roots++;}else{pending[par[v]].push(P);passed++;}}
 }
 ck(selected.length===direct+2*pairs+out.filter(P=>!H.has(P.at(-1))).length+roots+discard,'input token conservation');
 ck(selected.length<=3*out.length,'three tokens per output');
 ck(4*(labels.size-H.size)<=out.length,'new label budget');
 return{out,labels,direct,pairs,star,roots,discard,passed};
}
function multigraphRank(G,Ps,H,B){
 const labs=[...H],P=graph(labs.length),supports=[];
 let usedVertices=new Set(),usedEdges=0n;
 for(const p of Ps){
  ck(H.has(p[0])&&H.has(p.at(-1)),'ends labels');
  let n=p.length-1,loop=p[0]===p.at(-1);
  ck(n>= (loop?4:2)&&n<=B,'connector length');
  let distinct=new Set(loop?p.slice(0,-1):p);ck(distinct.size===p.length-(loop?1:0),'simple');
  for(const v of p.slice(1,-1)){ck(!H.has(v)&&!usedVertices.has(v),'private interiors');usedVertices.add(v);}
  let E=0n;for(let i=1;i<p.length;i++){let edge=G.A[p[i-1]].find(([u])=>u===p[i]);ck(edge!==undefined,'actual edge');E|=bit(edge[1]);}
  ck(pop(E)===n&&!(usedEdges&E),'edge private');usedEdges|=E;
  add(P,labs.indexOf(p[0]),labs.indexOf(p.at(-1)));supports.push(E);
 }
 const L=2*Math.ceil(Math.log2(labs.length+1))+1,
     Cs=cycles(P,L),lifted=Cs.map(c=>{let E=0n;for(let i=0;i<supports.length;i++)if(c&bit(i))E|=supports[i];return E;});
 const W=basis(Cs),r=W.size;ck(basis(lifted).size===r,'rank projection injective');
 let rem=0n;for(const i of W.keys())rem|=bit(i);
 for(const c of Cs)ck(c&rem,'hit short circuits');
 const alive=new Set(Array.from({length:P.n},(_,i)=>i));while(alive.size){
  let v=[...alive].find(v=>P.A[v].reduce((d,[u,i])=>d+((!(rem&bit(i))&&alive.has(u))?(u===v?2:1):0),0)<=2);
  ck(v!==undefined,'2deg residual projection');alive.delete(v);
 }
 ck(P.E.length<=2*P.n+r,'projected edge bound');
 for(const E of lifted){
  const degrees=Array(G.n).fill(0);for(let i=0;i<G.E.length;i++)if(E&bit(i)){let[a,b]=G.E[i];degrees[a]++;degrees[b]++;}
  ck(degrees.every(d=>d===0||d===2)&&pop(E)>=4,'lifted circuit profile');
 }
 return{r,cycles:Cs.length,maxLen:L};
}
function full(){
 let graphs=0,attempts=0,regions=0,branches=0,affected=0,large=0,rich=0,poor=0,retained=0,outputs=0,stars=0,paired=0,discarded=0,passes=0,shortCycles=0,rank=0;
 for(let attempt=0;attempt<18000&&graphs<420;attempt++){
  attempts++;let G=cubic(12+2*(attempt%10));if(!G)continue;
  for(let j=0;j<12;j++){
   let a=rnd(G.n),b=rnd(G.n);if(a===b||G.A[a].some(([v])=>v===b))continue;
   add(G,a,b);if(!squareFree(G)){G.A[a].pop();G.A[b].pop();G.E.pop();}
  }
  graphs++;
  for(let trial=0;trial<6;trial++){
   regions++;const h=1+rnd(5),rho=1+rnd(5),Q=2+rnd(10),H=new Set();while(H.size<h)H.add(rnd(G.n));
   const dist=Array(G.n).fill(Infinity),par=Array(G.n).fill(-1),br=Array(G.n).fill(-1),lab=Array(G.n).fill(-1),queue=[...H];
   for(const v of H){dist[v]=0;lab[v]=v;}
   for(let j=0;j<queue.length;j++){let v=queue[j];for(const[u]of G.A[v])if(dist[u]===Infinity){dist[u]=dist[v]+1;par[u]=v;lab[u]=lab[v];br[u]=dist[u]===1?u:br[v];queue.push(u);}}
   const sets=new Map();
   for(let v=0;v<G.n;v++)if(dist[v]>0&&dist[v]<=rho){let b=br[v];if(!sets.has(b))sets.set(b,[]);sets.get(b).push(v);}
   branches+=sets.size;
   let affect=0,big=0,ri=0,richVec=[],candidates=[];
   for(const [b,L] of sets){
    if(L.some(v=>G.A[v].some(([u])=>dist[u]>rho))){ck(L.length>=rho,'boundary branch has depth rho');affect++;affected++;continue;}
    if(L.length>Q){big++;large++;continue;}
    const S=new Set(L),cycle=cycles(G,L.length,S).find(c=>pop(c)>=4);
    if(cycle!==undefined){ri++;rich++;richVec.push(cycle);continue;}
    poor++;let exits=[];for(const v of L)for(const[u]of G.A[v])if(!S.has(u))exits.push([v,u]);
    ck(exits.length>=3,'poor exits');
    const good=[];
    for(const[v,u]of exits){
     if(H.has(u)){if(u!==lab[v])good.push({v,u,s:b,t:-1});}
     else if(dist[u]<=rho&&br[u]!==b&&!(lab[v]===lab[u]&&dist[v]+dist[u]+1===3))good.push({v,u,s:b,t:br[u]});
    }ck(good.length,'good exit');candidates.push(good[rnd(good.length)]);
   }
   ck(affect*rho<=G.n&&big*(Q+1)<=G.n,'count omitted branches');
   ck(basis(richVec).size===ri,'rich rank');
   const{selected,C}=choosePartition(candidates,sets.keys());
   function arm(v){let p=[v];while(!H.has(v)){v=par[v];p.push(v);}return p.reverse();}
   const R=pairTokens(H,dist,par,br,selected,C,arm);
   retained+=selected.length;outputs+=R.out.length;stars+=R.star;paired+=R.pairs;discarded+=R.discard;passes+=R.passed;
   const M=multigraphRank(G,R.out,R.labels,4*rho+2);shortCycles+=M.cycles;rank+=M.r;
   ck(R.out.length<=4*h+2*M.r,'tree pairing rank bound');
   ck(candidates.length<=48*h+24*M.r,'poor count bound');
   const bound=G.n/rho+G.n/Q+48*h+25*Math.max(ri,M.r);
   ck(sets.size<=bound,'contact inequality');
  }
 }
 return{graphs,attempts,regions,branches,affected,large,rich,poor,retained,outputs,stars,paired,discarded,passes,shortCycles,rank};
}
// Adversarial token stars and deep target trees with many arms, independent of min degree.
function stress(){
 let rows=0,stars=0,outputs=0,rank=0;
 for(let j=0;j<300;j++){
  const G=graph(2),H=new Set([0,1]),dist=[0,0],par=[-1,-1],br=[-1,-1],C=new Map();
  function node(d,p,b){let v=G.n++;G.A.push([]);dist[v]=d;par[v]=p;br[v]=b;add(G,p,v);return v;}
  const target=node(1,1,2);C.set(target,1);
  let targets=[target];for(let i=0;i<3+(j%8);i++){let p=targets[rnd(targets.length)];if(dist[p]>3)p=target;targets.push(node(dist[p]+1,p,target));}
  const a=5+j%25,selected=[];
  for(let i=0;i<a;i++){let v=G.n;const s=node(1,0,v);C.set(s,0);let u=targets[rnd(targets.length)];add(G,s,u);selected.push({v:s,u,s,t:target});}
  const arm=v=>[0,v],R=pairTokens(H,dist,par,br,selected,C,arm);
  // The stress graph can have logical squares. The token routing/rank alone is tested.
  const M=multigraphRank(G,R.out,R.labels,18);stars+=R.star;outputs+=R.out.length;rank+=M.r;rows++;
 }
 return{rows,stars,outputs,rank};
}
const result={finite:full(),stress:stress()};
console.log(JSON.stringify(result,null,2));
