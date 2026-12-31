// Pass 605: deterministic finite routing/arc/privacy checks.
let state=0x6051234;
const rnd=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return (state>>>8)%n;};
function assert(b,m){if(!b)throw Error(m);}
function shuffle(a){for(let i=a.length-1;i>0;i--){const j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
const range=n=>Array.from({length:n},(_,i)=>i);
let cases=0,pathCount=0,candidatePairs=0,retainedCount=0,actualRoutes=0,conflictCount=0;
for(let trial=0;trial<600;trial++){
 const k=5+rnd(20),T=48+rnd(80),b=8+rnd(Math.floor(T/4)-7),cycles=[],owner=[],edges=new Set();
 let v=0;const edge=(a,b)=>{assert(a!==b,"loop");edges.add(Math.min(a,b)+"/"+Math.max(a,b));};
 for(let i=0;i<k;i++){const s=T+rnd(T+1),C=range(s).map(()=>{owner[v]=i;return v++;});cycles.push(C);for(let j=0;j<s;j++)edge(C[j],C[(j+1)%s]);}
 const starts=cycles.map(C=>shuffle(C.slice()).slice(0,b).sort((a,b)=>a-b));
 const pool=shuffle(cycles.flatMap((C,i)=>C.filter(x=>!starts[i].includes(x))));
 const paths=[];
 for(let i=0;i<k;i++){
  const list=[]; for(const a of starts[i]){
   const P=[a];for(let j=0,limit=1+rnd(3);j<limit&&pool.length;j++){
    let h=pool.length-1;while(h>=0&&owner[pool[h]]===i)h--;if(h<0)break;const t=pool[h];pool[h]=pool.at(-1);pool.pop();P.push(t);
   }
   P.push(v++);for(let j=1;j<P.length;j++)edge(P[j-1],P[j]);list.push(P);pathCount++;
  }paths.push(list);
 }
 const global=new Set();for(const list of paths)for(const P of list)for(const x of P){assert(!global.has(x),"flow disjoint");global.add(x);}
 const goodPairs=[],selection=[],costs=[];
 for(let i=0;i<k;i++){
  const C=cycles[i],s=C.length,a=Math.floor(b/8),g=Math.floor(b/4),A=paths[i].map(P=>new Set(P.filter(x=>owner[x]!==undefined&&owner[x]!==i).map(x=>owner[x])).size);
  const good=range(b).map(j=>range(b).filter(l=>j!==l&&Math.min(Math.abs(starts[i][j]-starts[i][l]),s-Math.abs(starts[i][j]-starts[i][l]))>=a&&Math.abs(s-2*Math.abs(starts[i][j]-starts[i][l]))>=g));
  assert(good.every(x=>x.length>=b/2),"pair abundance");
  const prob=Array(b).fill(0);let best=null;
  for(let j=0;j<b;j++)for(const l of good[j]){
   prob[j]+=1/(b*good[j].length);prob[l]+=1/(b*good[j].length);candidatePairs++;
   const cost=A[j]+A[l];if(!best||cost<best.cost)best={j,l,cost};
  }
  assert(Math.max(...prob)<=3/b+1e-12,"marginal probability");
  assert(best.cost<=3*A.reduce((s,x)=>s+x,0)/b+1e-10,"minimum charged pair");
  selection.push(best);costs.push(A.reduce((s,x)=>s+x,0));
 }
 const adj=Array.from({length:k},()=>new Set());for(let i=0;i<k;i++){const {j,l}=selection[i];for(const P of [paths[i][j],paths[i][l]])for(const v of P){const q=owner[v];if(q!==undefined&&q!==i){adj[i].add(q);adj[q].add(i);}}}
 const e=adj.reduce((s,x)=>s+x.size,0)/2;conflictCount+=e;
 assert(e<=3*cycles.reduce((s,c)=>s+c.length,0)/b+1e-9,"charge total");
 const remain=new Set(range(k)),I=[];while(remain.size){let u=[...remain].sort((a,b)=>[...adj[a]].filter(x=>remain.has(x)).length-[...adj[b]].filter(x=>remain.has(x)).length)[0];I.push(u);remain.delete(u);for(const v of adj[u])remain.delete(v);}
 assert(I.length+1e-9>=k*k/(k+2*e),"independence");
 const usedOutside=new Set();
 for(const i of I){
  const {j,l}=selection[i],s=cycles[i].length,C=cycles[i],P=paths[i][j],Q=paths[i][l],a=C.indexOf(P[0]),z=C.indexOf(Q[0]);
  const A=[C[a]],B=[C[a]];for(let x=(a+1)%s;x!==z;x=(x+1)%s)A.push(C[x]);A.push(C[z]);
  for(let x=(a+s-1)%s;x!==z;x=(x+s-1)%s)B.push(C[x]);B.push(C[z]);
  const R=P.slice().reverse().concat(A.slice(1),Q.slice(1)),S=P.slice().reverse().concat(B.slice(1),Q.slice(1));
  for(const R0 of [R,S]){assert(new Set(R0).size===R0.length,"simple return");for(let j=1;j<R0.length;j++)assert(edges.has(Math.min(R0[j-1],R0[j])+"/"+Math.max(R0[j-1],R0[j])),"actual edge");actualRoutes++;}
  assert(Math.min(A.length-1,B.length-1)>=Math.floor(b/8)&&Math.abs(A.length-B.length)>=Math.floor(b/4),"arc length gap");
  for(const v of new Set([...R,...S])){assert(!usedOutside.has(v),"whole support privacy");usedOutside.add(v);}
 }retainedCount+=I.length;cases++;
}
console.log(JSON.stringify({cases,pathCount,candidatePairs,retainedCount,actualRoutes,conflictCount}));
