// Pass 248: exact arithmetic and local-tree/packing controls.
// The enormous asymptotic assembly is proved in writing by substituting
// the local supplier and pruning lemma into Fangtang §§7–9, not simulated.
const check=(x,m="assertion")=>{if(!x)throw Error(m)};
let rng=38294;function rand(n){rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng%n}
function shuffle(A){for(let i=A.length-1;i>0;i--){let j=rand(i+1);[A[i],A[j]]=[A[j],A[i]]}return A}
function graph(n,E){const A=Array.from({length:n},()=>new Set());for(const [u,v]of E){check(u!==v&&!A[u].has(v));A[u].add(v);A[v].add(u)}return A}
function ball(A,v,r){let Q=[v],d=new Map([[v,0]]),p=new Map();for(const u of Q)if(d.get(u)<r)for(const w of A[u])if(!d.has(w)){Q.push(w);d.set(w,d.get(u)+1);p.set(w,u)}return{Q,d,p}}
function cycleInBall(A,B){const {Q,d,p}=B;for(let u of Q)for(let v of A[u])if(d.has(v)&&u<v&&p.get(u)!==v&&p.get(v)!==u){
  let U=[u],V=[v];while(p.has(U.at(-1)))U.push(p.get(U.at(-1)));while(p.has(V.at(-1)))V.push(p.get(V.at(-1)));
  const i=U.findIndex(w=>V.includes(w)),j=V.indexOf(U[i]),C=[...U.slice(0,i+1),...V.slice(0,j).reverse()];
  check(new Set(C).size===C.length&&C.length>=3&&C.every((x,k)=>A[x].has(C[(k+1)%C.length])));
  return C;
 }return null}
function pack(A,k){let used=new Set(),out=[];for(let s=0;s<A.length;s++)if(!used.has(s)){let P=[s],S=new Set(P);function dfs(u){if(P.length>=3&&A[u].has(s))return P.slice();if(P.length>=k)return null;for(let v of A[u])if(v>s&&!used.has(v)&&!S.has(v)){P.push(v);S.add(v);let Q=dfs(v);P.pop();S.delete(v);if(Q)return Q}return null}let p;while(!used.has(s)&&(p=dfs(s))){out.push(p);p.forEach(v=>used.add(v))}}
 return {used,out}}
function localFixture(){
 let stats={graphs:0,balls:0,cyclicBalls:0,trees:0,fullCubicTrees:0,packingChecks:0,pruningIdentities:0,nonemptyPockets:0};
 for(let t=0;t<200;t++){
  const n=12+2*rand(12),E=Array.from({length:n},(_,i)=>[i,(i+1)%n]),A0=graph(n,E),L=shuffle(Array.from({length:n},(_,i)=>i));for(let i=0;i<n;i+=2){let u=L[i],v=L[i+1];if(!A0[u].has(v)){E.push([u,v]);A0[u].add(v);A0[v].add(u)}}
  const A=graph(n,E);stats.graphs++;
  for(let r=1;r<=4;r++){
   const {used,out}=pack(A,2*r+1);check(new Set(out.flat()).size===out.flat().length);
   for(let s=0;s<n;s++){const B=ball(A,s,r),cyc=cycleInBall(A,B);stats.balls++;
    if(cyc){stats.cyclicBalls++;check(cyc.length<=2*r+1&&cyc.every(v=>B.d.has(v)));check(cyc.some(v=>used.has(v)),"packing missed ball cycle");stats.packingChecks++}
    else{stats.trees++;if(B.Q.every(v=>A[v].size===3)){stats.fullCubicTrees++;check(B.Q.length===3*2**r-2);for(const u of B.Q)if(B.d.get(u)<r)check([...A[u]].every(v=>B.d.has(v)));}}
   }
  }
  // Check exact deficit accounting for arbitrary disjoint deleted sets of current boundary <= K.
  let R=new Set(Array.from({length:n},(_,i)=>i)),Q=new Set(shuffle([...R]).slice(0,2));for(const u of Q)R.delete(u);
  const initial=Array.from({length:n},(_,i)=>i).reduce((s,v)=>s+3-A[v].size,0),K=6,Ebudget=[];
  let sum=0;
  for(let j=0;j<6&&R.size>2;j++){let S=new Set(shuffle([...R]).slice(0,1+rand(Math.min(4,R.size-1))));
    let ext=new Set();for(const u of S)for(const v of A[u])if(R.has(v)&&!S.has(v))ext.add(v);
    if(ext.size>K)continue;
    let b=0;for(const u of S)b+=3-[...A[u]].filter(v=>S.has(v)).length;
    sum+=b;const cross=[...S].reduce((v,u)=>v+[...A[u]].filter(w=>R.has(w)&&!S.has(w)).length,0);check(cross<=3*K);Ebudget.push(cross);for(const u of S)R.delete(u)
  }
  if(Ebudget.length)stats.nonemptyPockets++;
  check(sum<=initial+3*Q.size+2*Ebudget.reduce((a,b)=>a+b,0),"deficit accounting");check(sum<=initial+3*Q.size+6*K*Ebudget.length);stats.pruningIdentities++;
 }
 return stats;
}
function params(){
 const cubic={threshold:2**18,K:21,seed:7,rounds:16,depth:20,f0:2**18/(100*19),bound:3*2**20-2};
 check(cubic.f0>6*cubic.K&&12*(1-6*cubic.K/cubic.f0)>=1);
 check(3+(cubic.seed-3)*2**cubic.rounds>cubic.threshold&&4+cubic.rounds===cubic.depth);
 check(4*4+1+4===cubic.K);
 const general={threshold:2**28,seed:15,rounds:25,depth:30};
 check(5+(general.seed-5)*2**general.rounds>general.threshold&&5+general.rounds===general.depth);
 const D=[];for(let d of [3,4,5,6,8,10,16,32,64,100,256,1000,10000]){
  const K=d===3?21:35;let a=1;while(2**a/(100*(a+1))<=2*d*K)a++;
  const r=a+2;const ball=1n+BigInt(d)*(BigInt(d-1)**BigInt(Math.min(r,30))-1n)/BigInt(d-2);
  D.push({d,K,a,modifiedRadius:r,chosenRadius:Math.min(r,30),ball:ball.toString(),maxCycle:2*Math.min(r,30)+1});
 }
 return {cubic,general,D,conditionalCubicPackingCoefficient:"1/"+String(2*41*cubic.bound)};
}
function explicitBoundary(){
 const L=2n**40n,M=L**3n,D=L**5n,B=L**100n,t=L**21n,m0=L**50n;
 const Q=4000n*(L+2n)**2n,H=20n*(L+1n)*Q; // nu=1/Q, integer H
 const alphaDen=1000n*(L+2n)**2n,dp=L**150n*(1n+2n*alphaDen),nFloor=4n*L**158n;
 const checks={
 scales:2n*H<=D&&B<nFloor/4n&&dp+2n*alphaDen*dp<nFloor/4n,
 alpha:4n*t*(t-1n)*alphaDen<m0-t+1n,
 backward:4n*Q*(L**40n+87n)<B,
 q:(1n+2n*alphaDen)*(t*B+L**40n)<=L**130n,
 growth:M>174n*Q,
 rounding:nFloor-dp-1n>2n*Q*(dp+1n),
 linkage:5n*(2n*(48n+M+H+1n)+2n*(H+1n)+2n)+6n*H+35n<=D,
 pairs:L**20n>=600n*D**2n,
 reservoirs:5n*L**20n+2n+20n*D**3n<=t,
 exclusion:L**20n*(3n*D+100n)+10n*D**3n*(2n*(H+1n)+2n)<=L**40n,
 base:800n*D**2n+2n*D<D**3n-30n*D
 };
 for(const [k,v]of Object.entries(checks))check(v,k);
 return {L:L.toString(),H:H.toString(),checks,nLowerBound:"4 L^158 < n; remaining monotonic estimates in proof"};
}
console.log(JSON.stringify({params:params(),explicitBoundary:explicitBoundary(),controls:localFixture()},null,2));
