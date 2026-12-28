// Pass 392 — route swap, absolute gap, crossing geometry and clock controls.
// Self-contained synthetic tests; no repository code or external packages.
'use strict';
function assert(x,m){if(!x)throw Error(m)}
let seed=0x392c0de;
function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
function sum(a){return a.reduce((s,v)=>s+v,0)}
function unique(a){return [...new Set(a)].sort((a,b)=>a-b)}
function range(a,b){return Array.from({length:b-a+1},(_,i)=>a+i)}
function allPaths(G,s,t,ban=new Set){let out=[];function dfs(v,p,used){if(v===t){out.push(p);return}for(let w of G[v])if(!ban.has(w)&&!used.has(w)){used.add(w);dfs(w,[...p,w],used);used.delete(w)}}if(!ban.has(s)&&!ban.has(t))dfs(s,[s],new Set([s]));return out}
function key(a,b){return a<b?a+','+b:b+','+a}
function pathEdges(P){return P.slice(1).map((x,i)=>key(x,P[i]))}
function pathCost(P,W){return sum(pathEdges(P).map(e=>W.get(e)))}
function cycleCost(C,W){return pathCost([...C,C[0]],W)}
function graph(n,mask){let G=Array.from({length:n},()=>[]),E=[],idx=0;for(let u=0;u<n;u++)for(let v=u+1;v<n;v++,idx++){if(mask&(1<<idx)){G[u].push(v);G[v].push(u);E.push(key(u,v))}}return {G,E}}
function cycles(G){let out=[];for(let s=0;s<G.length;s++){function dfs(p,seen){let v=p.at(-1);for(let w of G[v]){if(w===s&&p.length>=3&&p[1]<v)out.push(p);else if(w>s&&!seen.has(w)){seen.add(w);dfs([...p,w],seen);seen.delete(w)}}}dfs([s],new Set([s]))}return out}
function pair(P,Q){let i=0;while(i+1<P.length&&i+1<Q.length&&P[i+1]===Q[i+1])i++;if(i===P.length-1||i===Q.length-1)return null;let j=0;while(j+1<P.length-1-i&&j+1<Q.length-1-i&&P[P.length-2-j]===Q[Q.length-2-j])j++;const A=P.slice(i,P.length-j),B=Q.slice(i,Q.length-j);if(A.length<2||B.length<2||A[0]!==B[0]||A.at(-1)!==B.at(-1))return null;if(A.slice(1,-1).some(v=>B.slice(1,-1).includes(v)))return null;const C=[...A,...B.slice(1,-1).reverse()];if(C.length<3||new Set(C).size!==C.length)return null;return {A,B,C,prefix:P.slice(0,i+1),suffix:P.slice(P.length-1-j),P,Q}}
function transform(P,Q,counts){let R=P.slice();for(let guard=0;R.join()!==Q.join();guard++){assert(guard<Q.length,'prefix guard');let i=0;while(R[i]===Q[i]&&i<R.length&&i<Q.length)i++;assert(i>0&&i<Q.length,'proper prefix');let j=i;while(!R.includes(Q[j]))j++;let hit=R.indexOf(Q[j]);assert(hit>=i,'return before shared prefix');let S=[...R.slice(0,i),...Q.slice(i,j+1),...R.slice(hit+1)];assert(new Set(S).size===S.length,'simple swap');const c=pair(R,S);assert(c,'single exchange');counts.swaps++;R=S}return R}
function shortest(G,s,t,ban,W){let d=Array(G.length).fill(Infinity),U=new Set(G.map((_,i)=>i).filter(i=>!ban.has(i)));if(!U.has(s)||!U.has(t))return Infinity;d[s]=0;while(U.size){let v=-1,b=Infinity;for(let u of U)if(d[u]<b){v=u;b=d[u]}if(v<0)return Infinity;if(v===t)return b;U.delete(v);for(let u of G[v])if(U.has(u)){let w=W?W.get(key(u,v)):1;d[u]=Math.min(d[u],b+w)}}return Infinity}
function distanceCycle(C,i,j,W){let x=0,t=i;while(t!==j){let u=(t+1)%C.length;x+=W?W.get(key(C[t],C[u])):1;t=u}let total=W?cycleCost(C,W):C.length;return Math.min(x,total-x)}
function geom(G,X,W,counts){let C=X.C,flanks=[...X.prefix.slice(0,-1),...X.suffix.slice(1)],ban=new Set(flanks);
for(let i=0;i<C.length;i++)for(let j=i+1;j<C.length;j++){let d=shortest(G,C[i],C[j],ban,W);assert(d===distanceCycle(C,i,j,W),'isometric cycle outside flanks');counts.isometric++}
const U=new Set([...X.P,...X.Q]);
for(const F of [X.prefix.slice().reverse(),X.suffix]){
  let r=0;for(let j=0;j<F.length;j++){
    if(j)r+=W?W.get(key(F[j-1],F[j])):1;
    let w=F[j],center=C.indexOf(F[0]);assert(center>=0,'flank anchor');
    if(j===0)continue;
    for(let i=0;i<C.length;i++){const b=new Set(U);b.delete(w);b.delete(C[i]);let d=shortest(G,w,C[i],b,W);assert(r+d>=distanceCycle(C,center,i,W),'flank shortcut');counts.flank++}
  }
}
}
function sumset(A){let S=new Set([0]);for(const M of A){const T=new Set;for(let x of S)for(let v of M)T.add(x+v);S=T}return unique([...S])}
function maxgap(A){let g=0;for(let i=1;i<A.length;i++)g=Math.max(g,A[i]-A[i-1]);return g}
function noPower(A){for(let x of A)if(x>=4&&(x&(x-1))===0)return false;return true}
function noW(A){for(let i=0;i<A.length;){let j=i;while(j+1<A.length&&A[j+1]===A[j]+1)j++;if(A[j]-2*A[i]>=3)return false;i=j+1}return true}
const counts={graphs:0,routePairs:0,swaps:0,weightedColorings:0,logicalColorings:0,isometric:0,flank:0,menuGraphs:0,menuGaps:0,largeGaps:0,crossings:0,weightedGapChecks:0,singleEdgeLink:0,absorptionRows:0,dyadicFreeRows:0,failedWRows:0,clockRows:0,physicalLedgerRows:0,stoppedLarge:0,stoppedEmpty:0,sharpFixture:0};
function geomCase(G,E,P,labels,W){let best=null,bestCost=Infinity;for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++)if(labels[i]!==labels[j]){let X=pair(P[i],P[j]);if(!X)continue;let k=W?cycleCost(X.C,W):X.C.length;if(k<bestCost){bestCost=k;best=X}}assert(best,'exists crossing');geom(G,best,W,counts);return best}
for(let n=3;n<=5;n++)for(let mask=1;mask<(1<<(n*(n-1)/2));mask++){
  let {G,E}=graph(n,mask),P=allPaths(G,0,n-1);if(P.length<2)continue;counts.graphs++;
  for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){transform(P[i],P[j],counts);counts.routePairs++}
  const C=cycles(G),M=Math.max(...C.map(x=>x.length));
  let W=new Map(E.map(e=>[e,1+rand(12)])),labels=P.map(()=>rand(2));if(labels.every(x=>x===labels[0]))labels[0]^=1;
  geomCase(G,E,P,labels,null);counts.logicalColorings++;
  geomCase(G,E,P,labels,W);counts.weightedColorings++;
  // shortest through a designated edge in a biconnected graph.
  const full=G.every((_,v)=>{let start=v===0?1:0,seen=new Set([start]),q=[start];for(let u of q)for(let z of G[u])if(z!==v&&!seen.has(z)){seen.add(z);q.push(z)}return seen.size===n-1});
  if(full)for(const e of E){let m=Math.min(...P.filter(p=>pathEdges(p).includes(e)).map(p=>p.length-1));assert(m<=Math.floor(M/2)+M-2,'short prescribed edge');counts.singleEdgeLink++}
}
for(let r=0;r<2200;r++){
  let n=4+rand(4),{G,E}=graph(n,rand(1<<(n*(n-1)/2))),P=allPaths(G,0,n-1);if(P.length<2)continue;
  const h=1+rand(5),menus=new Map(E.map(e=>{let a=1+rand(30),A=[a];for(let j=0,k=rand(5);j<k;j++)A.push(A.at(-1)+1+rand(h));return [e,A]}));
  const D=new Map(E.map(e=>[e,menus.get(e)[0]])),V=Math.max(...D.values()),X=new Map(E.map(e=>[e,menus.get(e).at(-1)]));
  const C=cycles(G),M=Math.max(...C.map(x=>x.length)),K=Math.max(...C.map(c=>cycleCost(c,D)-Math.min(...pathEdges([...c,c[0]]).map(e=>D.get(e)+X.get(e)))));
  const rx=P.map(p=>sumset(pathEdges(p).map(e=>menus.get(e)))),U=unique(rx.flat());counts.menuGraphs++;
  assert(maxgap(U)<=Math.max(h,K),'weighted gap');
  assert(maxgap(U)<=Math.max(h,(M-1)*V-1),'circumference gap');
  for(let j=1;j<U.length;j++){let x=U[j-1],y=U[j],g=y-x;counts.menuGaps++;if(g<=h)continue;counts.largeGaps++;
    const label=rx.map(A=>{assert(A.at(-1)<=x||A[0]>=y,'path monochromatic');return A[0]>=y?1:0});
    const best=geomCase(G,E,P,label,null);
    for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++)if(label[i]!==label[j]){
      const low=label[i]===0?P[i]:P[j],high=label[i]===0?P[j]:P[i],c=pair(low,high);if(!c)continue;
      let F=[...pathEdges(c.prefix),...pathEdges(c.suffix)],width=sum(F.map(e=>X.get(e)-D.get(e)));
      assert(pathCost(c.B,D)-pathCost(c.A,X)>=g+width,'exchange gap ledger');
      let pc=cycleCost(c.C,D),Kc=pc-Math.min(...pathEdges([...c.C,c.C[0]]).map(e=>D.get(e)+X.get(e)));
      assert(g+width<=Kc,'weighted crossing gap');counts.crossings++;
    }
    geomCase(G,E,P,label,D);counts.weightedGapChecks++;
  }
}
// Sharp scope: triangle with scalar high prices (not a physical weak-slot cycle).
let {G}=graph(3,7);for(let V=2;V<=100;V++){let S=unique([1,2*V]);assert(maxgap(S)===(3-1)*V-1,'sharp triangle');counts.sharpFixture++}
// Absolute-gap absorption and baseline sum. gamma=0.1; use rational arithmetic.
for(let r=0;r<3200;r++){
  let h=1+rand(20),bare=rand(160),m=1+rand(6);
  let A=Array.from({length:m},()=>{let d=1+rand(18),l=d+rand(Math.min(5,h+1)),u=2*l+1;
  let menu=unique([d,...range(l,u)]);while(10*(menu.at(-1)-2*d)<menu.at(-1)-11)menu.push(menu.at(-1)+1+rand(h));
  return {d,l,u,w:u-l,menu};});
  assert(A.every(t=>maxgap(t.menu)<=h),'fixture gap');
  let W=Math.max(...A.map(t=>t.w)),j=bare+m,base=bare+sum(A.map(t=>t.l)),tBound=h+W+Math.ceil((11*j+20)/1);
  const S=sumset(A.map(t=>t.menu)).map(v=>bare+v);counts.absorptionRows++;
  if(noPower(S)&&S[0]>=3){assert(base<=tBound,'cycle baseline');counts.dyadicFreeRows++}
  if(noW(S)){assert(base<=tBound,'failed-W baseline');counts.failedWRows++}
}
for(let r=0;r<25000;r++){
  const M=3n+BigInt(rand(1000)),T=1n+BigInt(rand(100000)),G=1n+BigInt(rand(Number(T))),H=128n*T*T;
  const oldD=T+2n*G*(H+1n)*T;
  assert(oldD<=259n*G*T*T*T,'separate gap frontier D');
  assert(5n*oldD+4n<=2048n*G*T*T*T,'separate gap frontier p');
  const D=2n*G*((H+1n)*(M*M+2n)+T);
  assert(D<=316n*G*T*T*M*M,'physical unit ledger D');
  assert(5n*D+4n<=2048n*G*T*T*M*M,'physical unit ledger p');counts.clockRows++;
}
// Finite maximizing-tree style ledgers, with last frontier allowed to be huge.
for(let r=0;r<3500;r++){
 let M=3+rand(10),W=2+rand(10),G=M*W,T=M*M*W,H=2+rand(8);
 let level=[1+rand(W)],F=0,depth=0,expBefore=0,childBefore=0;
 while(level.length&&level.length<2*G){
   const old=level, fixedBefore=F, next=[];
   let added=0,paid=0;
   for(let p of old){
     let bare=rand(M*M+1),k=depth+1>=H?0:rand(6),joins=k?rand(k+2):0;
     assert(bare<=M*M&&joins<=2*k,'junction count');
     let ds=Array.from({length:k},()=>1+rand(W));
     while(bare+joins+sum(ds)>T&&ds.length){ds.pop();k=ds.length;joins=Math.min(joins,k?2*k:0)}
     let rate=bare+joins+sum(ds);
     assert(rate<=T,'expansion baseline');
     next.push(...ds);added+=bare+joins;paid+=rate;
   }
   F+=added;depth++;
   assert(fixedBefore<=expBefore*M*M+2*childBefore,'physical units before final');
   if(!next.length||next.length>=2*G){
     let D=F+sum(next);
     assert(D===fixedBefore+paid,'last frontier exact units');
     assert(D<=2*G*((H+1)*(M*M+2)+T),'last frontier bound');
     if(next.length)counts.stoppedLarge++;else counts.stoppedEmpty++;
     counts.physicalLedgerRows++;break;
   }
   expBefore+=old.length;childBefore+=next.length;
   level=next;
 }
}
console.log(JSON.stringify(counts,null,2));
