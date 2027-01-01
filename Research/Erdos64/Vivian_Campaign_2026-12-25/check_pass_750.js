// Pass 749: finite controls for the strengthened served-leaf restrictions,
// radius-one projection accounting and repeated neighborhood bill.
"use strict";const ok=(v,m)=>{if(!v)throw Error(m)};
let seed=749;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
function adj(n,E){const A=Array.from({length:n},()=>[]);for(const[a,b]of E){A[a].push(b);A[b].push(a)}return A}
function cycle(A,w){if(w>A.length)return false;for(let r=0;r<A.length;r++){const P=new Set([r]);function f(v,k){if(k===w-1)return A[v].includes(r);for(const x of A[v])if(x>r&&!P.has(x)){P.add(x);if(f(x,k+1))return true;P.delete(x)}return false}if(f(r,0))return true}return false}
function markPath(A,M,w){if(w>=A.length)return false;for(const r of M){const P=new Set([r]);function f(v,k){if(k===w)return v!==r&&M.has(v);for(const x of A[v])if(!P.has(x)){P.add(x);if(f(x,k+1))return true;P.delete(x)}return false}if(f(r,0))return true}return false}
function admiss(A,M){return !cycle(A,4)&&!cycle(A,8)&&!markPath(A,M,2)&&!markPath(A,M,6)}
let partitions=0,motifs=0,marked=0,leafChecks=0,radiusOne=0,overlapChecks=0,mixedControls=0,chargedMarks=0;
function allParts(n,cb){const p=[0];function f(k,m){if(k===n){cb(p.slice(),m+1);return}for(let x=0;x<=m+1;x++){p.push(x);f(k+1,Math.max(m,x));p.pop()}}f(1,0)}
// Two disjoint length-two S paths whose first positions share unmarked u.
allParts(6,(p,k)=>{
 const E=[[0,1],[1,2],[3,4],[4,5],[0,6],[3,6]];
 for(let i=0;i<6;i++)E.push([i,7+p[i]]);
 const A=adj(7+k,E),M=new Set(Array.from({length:k},(_,i)=>7+i));
 ok(!admiss(A,M),"two long leaves cannot share U");partitions++;
});
// Two leaves in one S component joined along a path of 2,3,4 edges.
for(let l=2;l<=4;l++)allParts(l+1,(p,k)=>{
 const E=[];for(let i=0;i<l;i++)E.push([i,i+1]);E.push([0,l+1],[l,l+1]);for(let i=0;i<=l;i++)E.push([i,l+2+p[i]]);
 ok(!admiss(adj(l+2+k,E),new Set(Array.from({length:k},(_,i)=>l+2+i))),"same component long leaves");motifs++;
});
function check(A,M){
 if(!admiss(A,M))return;
 const S=new Set(A.map((_,i)=>i).filter(i=>!M.has(i)&&A[i].length>=3&&A[i].some(x=>M.has(x))));
 const U=new Set(A.map((_,i)=>i).filter(i=>!M.has(i)&&!S.has(i)));
 const b=[...M].filter(v=>A[v].length<2).length;
 let L1=[];
 for(const v of S){const a=A[v].filter(x=>S.has(x));if(a.length===1&&A[a[0]].some(x=>x!==v&&S.has(x)))L1.push(v)}
 for(const u of U){ok(A[u].filter(v=>L1.includes(v)).length<=1,"long leaf cap");leafChecks++}
 ok(S.size<=8*U.size+1.5*b,"improved served bound");
 ok(A.length<=14*U.size+4*b,"further improved marked order bound");
 const markOf=v=>A[v].find(x=>M.has(x)),isL1=new Set(L1),L0=[...S].filter(v=>A[v].filter(x=>S.has(x)).length===1&&!isL1.has(v)),assign=new Map;
 for(const v of [...L0,...L1]){const u=A[v].find(x=>U.has(x));ok(u!==undefined,"leaf U neighbor");if(!assign.has(u))assign.set(u,[]);assign.get(u).push(v)}
 const Q=new Map;
 for(const [u,L]of assign){
   const x=L.find(v=>!isL1.has(v)),v=L.find(w=>isL1.has(w));if(x===undefined||v===undefined)continue;
   const xp=A[x].find(w=>S.has(w)),vp=A[v].find(w=>S.has(w)),m=markOf(xp);
   ok(m===markOf(vp)&& (markOf(x)===m||markOf(v)===m),"mixed label");
   if(!Q.has(m))Q.set(m,new Set);ok(!Q.get(m).has(xp),"distinct charged mate");Q.get(m).add(xp);mixedControls++;
 }
 for(const [m,Z]of Q){ok(A[m].filter(x=>!M.has(x)).length>=Z.size+2,"extra mark incidence");chargedMarks++}
 marked++;
}
for(let n=1;n<=5;n++){
 let E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)E.push([a,b]);
 for(let e=0;e<2**E.length;e++){
   const A=adj(n,E.filter((_,i)=>(e>>i)&1));if(cycle(A,4)||cycle(A,8))continue;
   for(let m=0;m<2**n;m++)check(A,new Set(A.map((_,i)=>i).filter(i=>(m>>i)&1)));
 }
}
for(let z=0;z<20000;z++){
 const n=6+rnd(6),E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rnd(12)<3)E.push([a,b]);
 const A=adj(n,E),M=new Set(A.map((_,i)=>i).filter(()=>rnd(3)===0));check(A,M);
 if(cycle(A,4)||cycle(A,8)||!M.size)continue;
 const U=A.map((_,i)=>i).filter(i=>!M.has(i));if(!U.every(v=>A[v].length>=3&&A[v].some(x=>M.has(x))))continue;
 ok(U.length<=26*M.size,"radius-one small-order bound");radiusOne++;
}
for(let z=0;z<3000;z++){
 const n=15+rnd(100),y=2+rnd(n-2),R=1+rnd(25),T=Array.from({length:R},()=>new Set);
 for(let i=0;i<y;i++)if(rnd(5))T[rnd(R)].add(i);
 const E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rnd(36)<2)E.push([a,b]);
 const H=adj(n,E),M=H.map((_,i)=>i).filter(i=>i>=y&&H[i].filter(v=>v<y).length>=2);
 const em=M.reduce((p,v)=>p+H[v].filter(x=>x<y).length,0);
 const ey=E.filter(([a,b])=>a<y&&b<y).length;
 const A=Math.max(1,M.length/y,em/(M.length+y),ey/y);
 const Nsum=T.reduce((p,X)=>p+new Set([...X].flatMap(v=>H[v])).size,0);
 ok(Nsum<=n+(A*A+2*A-1)*y+1e-9,"overlap budget");overlapChecks++;
}
let mixedMotifs=0,mixedSurvivors=0,twoPairMotifs=0,twoPairSurvivors=0;
// One short component and one length-two branch at a common U site.
// Indices x,x',v,v',w,u. Check the credit directly without requiring
// that the finite displayed support has all ambient degrees.
allParts(5,(p,k)=>{
 const E=[[0,1],[2,3],[3,4],[0,5],[2,5]];
 for(let i=0;i<5;i++)E.push([i,6+p[i]]);
 const A=adj(6+k,E),M=new Set(Array.from({length:k},(_,i)=>6+i));mixedMotifs++;
 if(!admiss(A,M))return;mixedSurvivors++;
 const m=p[1];ok(m===p[3]&&(p[0]===m||p[2]===m),"mixed actual credit identity");
 ok(p.filter(x=>x===m).length>=3,"at least three unmarked neighbors");
});
// Two charged short mates at one mark, testing the only potentially
// deficient case of a single non-short service site shared by long leaves.
// x,x',y,y',v,w,z plus distinct U labels u,q. Same short component
// can be modeled by the alternative second fixture below.
for(const same of [false,true]){
 const N=same?5:7;
 allParts(N,(p,k)=>{
  const E=same?[[0,1],[2,4],[3,4],[0,5],[2,5],[1,6],[3,6]]:[[0,1],[2,3],[4,6],[5,6],[0,7],[4,7],[2,8],[5,8]];
  const t=same?7:9, mate1=1,mate2=same?0:3,center=same?4:6, v=same?2:4,w=same?3:5;
  if(p[mate1]!==p[mate2]||p[mate1]!==p[center])return;
  const m=p[center];if(p[v]===m||p[w]===m)return;
  for(let i=0;i<N;i++)E.push([i,t+p[i]]);
  const A=adj(t+k,E),M=new Set(Array.from({length:k},(_,i)=>t+i));twoPairMotifs++;
  if(admiss(A,M))twoPairSurvivors++;
 })
}
ok(twoPairSurvivors===0,"one non-short site cannot carry two charges");
console.log(JSON.stringify({partitions,motifs,marked,leafChecks,radiusOne,overlapChecks,mixedControls,chargedMarks,mixedMotifs,mixedSurvivors,twoPairMotifs,twoPairSurvivors,scope:"finite marked-pattern and arithmetic controls only; not an unrestricted counterexample census"}));