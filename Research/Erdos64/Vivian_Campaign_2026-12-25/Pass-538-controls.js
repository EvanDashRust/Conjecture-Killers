// Pass 538 synthetic integer/graph controls; no imported repository code.
let seed=5382026;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ck(b,s){if(!b)throw Error(s)}
let switchGraphs=0,switchRoutes=0,swaps=0,spectralGaps=0,cycleChecks=0,reserveChecks=0,hullChecks=0,budgetChecks=0;
const key=(a,b)=>Math.min(a,b)+","+Math.max(a,b);
function paths(adj,s,t){let ans=[];function go(v,arr,mask){if(v===t){ans.push(arr.slice());return;}for(let w of adj[v])if(!(mask&(1<<w)))go(w,[...arr,w],mask|(1<<w))}go(s,[s],1<<s);return ans}
for(let z=0;z<360;z++){
 const n=4+rand(4),adj=Array.from({length:n},()=>[]),edges=new Map();
 function edge(a,b){let k=key(a,b);if(edges.has(k))return;const d=1+rand(7);edges.set(k,{d});adj[a].push(b);adj[b].push(a)}
 for(let i=1;i<n;i++)edge(i-1,i);edge(0,n-1);
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rand(10)<4)edge(a,b);
 const cost=p=>p.slice(1).reduce((s,v,i)=>s+edges.get(key(p[i],v)).d,0);
 let K=3;for(let s=0;s<n;s++)for(let t of adj[s])if(t>s)for(let p of paths(adj,s,t))if(p.length>2){K=Math.max(K,cost(p)+edges.get(key(s,t)).d);cycleChecks++}
 for(let e of edges.values()){e.menu=[e.d,e.d+rand(K+1),e.d+2*K];let a=e.menu.slice().sort((a,b)=>a-b); // explicitly ensure all gaps <= K
 e.menu=[...new Set([a[0],a[1],a[0]+K,a[2]])].sort((a,b)=>a-b)}
 const s=rand(n),t=(s+1+rand(n-1))%n,ps=paths(adj,s,t),all=new Set;
 for(let p of ps){let sums=new Set([0]);for(let i=1;i<p.length;i++){let next=new Set;for(let x of sums)for(let v of edges.get(key(p[i-1],p[i])).menu)next.add(x+v);sums=next}for(let x of sums)all.add(x);switchRoutes++}
 let sorted=[...all].sort((a,b)=>a-b);for(let i=1;i<sorted.length;i++){ck(sorted[i]-sorted[i-1]<=K,"global gap");spectralGaps++}
 for(let t0=0;t0<Math.min(40,ps.length*2);t0++){
  let P=ps[rand(ps.length)].slice(),Q=ps[rand(ps.length)];let loops=0;
  while(P.join()!=Q.join()){
    let v=0;while(v+1<P.length&&v+1<Q.length&&P[v+1]===Q[v+1])v++;
    let w=v+1;while(w<Q.length&&!P.includes(Q[w]))w++;
    ck(w<Q.length&&P.indexOf(Q[w])>v,"next hit");
    let x=P.indexOf(Q[w]),old=P,arc1=P.slice(v,x+1),arc2=Q.slice(v,w+1);
    ck(arc1.slice(1,-1).every(a=>!arc2.includes(a)),"separate interiors");
    ck(cost(arc1)+cost(arc2)<=K,"circuit weight");
    P=[...P.slice(0,v),...arc2,...P.slice(x+1)];
    ck(new Set(P).size===P.length&&Math.abs(cost(P)-cost(old))<=K,"switch");
    ck(++loops<=n,"termination");swaps++;
  }
 }
 switchGraphs++;
}
// Actual dense-window + unit-pair reserves in smaller finite scaled examples.
for(let z=0;z<280;z++){
 let K=6+rand(28),T=4+rand(9),F=2+rand(4),reserve=[],reserveMin=0,reserveMax=0,mask=1n;
 const sumset=(A,B)=>[...new Set(A.flatMap(a=>B.map(b=>a+b)))].sort((a,b)=>a-b);
 for(let j=0;j<24+K;j++){
  let p=T+rand(5*T),base=1+rand(p),A=Array.from({length:p},(_,i)=>i+1).filter((i)=>rand(F)<2||i===p);if(!A.length)A=[p];
  let best=[];for(let v=1;v<=p;v+=T){let w=A.filter(a=>a>=v&&a<v+T);if(w.length>best.length)best=w}
  let B=sumset(best,[base,base+1]),min=B[0],max=B.at(-1),nmask=0n;
  reserveMin+=min;reserveMax+=max;
  for(let v of B)nmask|=mask<<BigInt(v-min);
  mask=nmask;reserve.push(B);
 }
 let length=reserveMax-reserveMin,bestlo=0,besthi=-1,run=0;
 for(let i=0;i<=length;i++){
   if((mask>>BigInt(i)&1n)===1n){run++;if(run>besthi-bestlo+1){bestlo=i-run+1;besthi=i}}else run=0;
 }
 ck(besthi-bestlo>=K,"reserve width");
 let L=reserveMin+bestlo,U=reserveMin+besthi,low=L,high=U;
 ck(bestlo>=0&&U-2*L>=-reserveMax,"reserve price contribution");
 // Test overlapping translates by a set with potentially very large holes, but each gap <=K.
 for(let k=0;k<4;k++){
    let A=[1+rand(30)];for(let j=0;j<4;j++)A.push(A.at(-1)+1+rand(K));
    let bmask=0n,amin=A[0],amax=A.at(-1),wid=high-low;
    for(let a of A) bmask|=((1n<<BigInt(wid+1))-1n)<<BigInt(a-amin);
    ck(bmask===(1n<<BigInt(wid+amax-amin+1))-1n,"absorb full hull");
    low+=amin;high+=amax;hullChecks++;
 }
 reserveChecks++;
}
// Exact bound order: heavy-count constants absolute after selecting tau, and
// trimming interval endpoints with the count-density premise.
for(let i=0;i<25000;i++){
 let F=1+rand(20),den=32+rand(400),Q=100000+rand(100000000),T=Math.floor(Q/den);
 ck(T>=Q/(2*den),"floor lower bound");
 let ell=Math.ceil(128*F*Q/T),q=2*ell,QL=ell*T/(2*F);
 ck(ell<=Math.ceil(256*F*den)&&QL>=64*Q,"constant number and reserve mass");
 ck(QL-24*T-2>=Q,"absolute reserve width");
 let H=T+1+rand(100000),gamma=1/(2+rand(6)),j=Math.ceil((q+6*den)/gamma)+1;
 ck(gamma*j*H-3*Q-q*H>0,"heavy count excess");
 let S=1000+rand(100000),W=Math.ceil(S/2)+rand(Math.floor(S/2)+1),E=12*F*T;
 if(W<2*E)ck(S<4*E,"short spread");
 // Check the elementary trim and exact dyadic interval rule.
 let lo=3+rand(100000),hi=2*lo;let p=4;while(p<lo)p*=2;ck(p<=hi,"dyadic in double interval");
 budgetChecks++;
}
console.log(JSON.stringify({switchGraphs,switchRoutes,swaps,spectralGaps,cycleChecks,reserveChecks,hullChecks,budgetChecks,result:"PASS"}));