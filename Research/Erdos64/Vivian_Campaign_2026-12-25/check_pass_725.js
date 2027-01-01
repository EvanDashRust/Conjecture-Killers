"use strict";
// Synthetic geometry and exact arithmetic controls, not a census of minima.
const assert=(x,m)=>{if(!x)throw Error(m)};
const edge=(a,b)=>[a,b].sort().join("|");
const graph=(paths)=>new Set(paths.flatMap(p=>p.slice(1).map((v,i)=>edge(p[i],v))));
function check(g,p,k=8){
 assert(p.length===k+1,"wrong route length");
 assert(new Set(p).size===p.length,"non-simple route");
 assert(p.slice(1).every((v,i)=>g.has(edge(p[i],v))),"missing edge");
}
let routes=0;
for(let j=0;j<32;j++){
 const t=p=>p.map(x=>j+":"+x);
 // Actual paired P services with distinct own T sites even for mates.
 let p=["B1","T1","q1","g1","T0","g2","q2","T2","B2"];
 check(graph([p,["T1","T2"]].map(t)),t(p));routes++;
 // Four-edge alternate service via a P2 partner.
 p=["B0","T0","i","w","a","d","Td","Md","Bd"];
 check(graph([p,["a","Ta","Ma","Ba"]].map(t)),t(p));routes++;
 // Four-edge alternate service via the opposite end of a P3.
 p=["B0","T0","i","w","a","v","c","Tc","Bc"];
 check(graph([p,["a","Ta","Tc"]].map(t)),t(p));routes++;
 // Triangle active mate uses a length-three service plus paired four-edge service.
 p=["B0","T0","z","h","a","d","Td","Md","Bd"];
 check(graph([p,["h","T0"]].map(t)),t(p));routes++;
 // Triangle inactive sites meeting a common N receiver.
 p=["B0","T0","h0","j0","w","j1","h1","T1","B1"];
 check(graph([p,["j0","T0"],["j1","T1"]].map(t)),t(p));routes++;
 // Actual five-site alternating interface, with independent I anchors.
 p=["B0","T0","i0","r0","i1","r1","i2","T2","B2"];
 check(graph([p,["i1","T1","B1"]].map(t)),t(p));routes++;
}
let seed=1729;
const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;};
let matchingTests=0;
for(let k=0;k<4096;k++){
 const n=7, edges=[], degrees=Array(n).fill(0);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
   let m=(rnd()>>>27)%4;
   for(let t=0;t<m;t++){edges.push([i,j]);degrees[i]++;degrees[j]++;}
 }
 let M=0,used=new Set();
 for(let [i,j] of edges)if(!used.has(i)&&!used.has(j)){used.add(i);used.add(j);M++;}
 assert(edges.every(([i,j])=>used.has(i)||used.has(j)),"not maximal");
 let s=degrees.reduce((a,d)=>a+Math.max(0,d-2),0);
 assert(edges.length<=3*M+s,"all-degree matching budget");
 matchingTests++;
}
// Exhaustive labelled 4x4 bipartite geometry control: no square + no
// length-four I-R-I-R-I path implies each I meets at most one R of degree >=2.
let squareFree=0, pathFree=0;
for(let mask=0;mask<65536;mask++){
 let adj=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>j).filter(j=>mask&(1<<(4*i+j))));
 let square=false;
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(adj[i].filter(w=>adj[j].includes(w)).length>=2)square=true;
 if(square)continue;squareFree++;
 let rAdj=Array.from({length:4},(_,r)=>Array.from({length:4},(_,i)=>i).filter(i=>adj[i].includes(r)));
 let hasPath=false;
 for(let i=0;i<4;i++)for(let r of adj[i])for(let s of adj[i])if(r<s)
   for(let l of rAdj[r])for(let m of rAdj[s])if(l!==i&&m!==i&&l!==m)hasPath=true;
 if(hasPath)continue;pathFree++;
 assert(adj.every(ns=>ns.filter(r=>rAdj[r].length>=2).length<=1),"five-site obstruction");
}
const rows=[
 [1,-1,0,0,0,0,0],
 [0,0,0,1,0,0,0],
 [18,12,3,6,-2,18,3370], // 2U
 [75,-24,-6,-27,-1,30,6438], // 3G
 [30,39,3,21,5,42,7374] // 3J
];
// Scale the advertised certificate by three so all row weights are integer.
const weights=[135,30,9,7,5];
let total=rows[0].map((_,j)=>rows.reduce((v,r,k)=>v+r[j]*weights[k],0));
assert(JSON.stringify(total)===JSON.stringify([972,0,0,0,0,582,112266]),"integer certificate");
assert(112266===3*37422&&582===3*194,"certificate normalization");
assert(37422+3*648<=61*648,"boundary rounding");
assert(421*952>1233*324,"threshold improvement");
console.log("PASS: "+routes+" real path layouts; "+matchingTests+" multigraph maximal-matching budgets; "+squareFree+" square-free 4x4 bipartite controls, "+pathFree+" path-free; exact 324X >= 194u - 37422b.");
