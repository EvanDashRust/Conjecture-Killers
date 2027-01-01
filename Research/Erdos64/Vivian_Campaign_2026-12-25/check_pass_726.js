"use strict";
// Synthetic geometry, matching and exact integer controls; no graph census.
const assert=(p,s)=>{if(!p)throw Error(s)};
const key=(a,b)=>[a,b].sort().join("|");
const makeGraph=paths=>new Set(paths.flatMap(p=>p.slice(1).map((v,i)=>key(p[i],v))));
function check(g,p,k=8){
 assert(p.length===k+1,"wrong length");
 assert(new Set(p).size===p.length,"not a simple route");
 assert(p.slice(1).every((v,i)=>g.has(key(p[i],v))),"missing edge");
}
let layouts=0;
for(let k=0;k<32;k++){
 const tag=p=>p.map(v=>k+":"+v);
 let p=["Bj","Tj","h","z","w","p","Tp","Mp","Bp"];
 check(makeGraph([p,["Tj","z"],["Tp","Bp2"]].map(tag)),tag(p));layouts++;
 p=["Ba","Ta","ha","ja","w","jb","hb","Tb","Bb"];
 check(makeGraph([p,["Ta","ja"],["Tb","jb"]].map(tag)),tag(p));layouts++;
 p=["Bz","Tz","z","w","a","d","Td","Md","Bd"];
 check(makeGraph([p,["Tz","h"],["a","Ta","Ma","Ba"]].map(tag)),tag(p));layouts++;
 p=["Bz","Tz","z","w","a","v","c","Tc","Bc"];
 check(makeGraph([p,["Tz","h"],["a","Ta","Tc"]].map(tag)),tag(p));layouts++;
}
// Multigraph of triples (J site, receiver, paired T anchor).
// Every receiver is assigned ONE service anchor. E_J, E_R, s are
// required excess budgets, not asserted degree data for a true minimum.
let seed=1937;
const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;};
let tripleTests=0, twoLabelTests=0;
for(let t=0;t<4096;t++){
 let J=8,R=12,P=4;
 let p=Array.from({length:R},()=>rnd()%P);
 let jdeg=Array(J).fill(0), rdeg=Array(R).fill(0);
 let edges=[];
 for(let j=0;j<J;j++)for(let w=0;w<R;w++){
   if((rnd()>>>28)<3){edges.push([j,w,p[w]]);jdeg[j]++;rdeg[w]++;}
 }
 let pdeg=Array(P).fill(0);
 for(let w=0;w<R;w++)if(rdeg[w]>0)pdeg[p[w]]++;
 let EJ=jdeg.reduce((a,d)=>a+Math.max(0,d-1),0);
 let ER=rdeg.reduce((a,d)=>a+Math.max(0,d-2),0);
 let s=pdeg.reduce((a,d)=>a+Math.max(0,d-4),0);
 let js=new Set(),rs=new Set(),ps=new Set(),M=0;
 for(let [j,w,p] of edges)if(!js.has(j)&&!rs.has(w)&&!ps.has(p)){
   js.add(j);rs.add(w);ps.add(p);M++;
 }
 assert(edges.every(([j,w,p])=>js.has(j)||rs.has(w)||ps.has(p)),"nonmaximal triple matching");
 assert(edges.length<=9*M+EJ+2*s+2*ER,"triple matching edge bill");
 tripleTests++;
 // The J-S-J bank: maximal vertex-disjoint two-edge paths.
 js=new Set();rs=new Set();M=0;
 for(let w=0;w<R;w++){
   let neighbors=edges.filter(e=>e[1]===w&&!js.has(e[0])).map(e=>e[0]);
   if(neighbors.length>=2){js.add(neighbors[0]);js.add(neighbors[1]);rs.add(w);M++;}
 }
 let residual=edges.filter(([j,w])=>!js.has(j)&&!rs.has(w));
 for(let w=0;w<R;w++)assert(residual.filter(e=>e[1]===w).length<=1,"nonmaximal J-S-J bank");
 let ES=rdeg.reduce((a,d)=>a+Math.max(0,d-3),0);
 assert(edges.length<=R+2*M+EJ+ES,"two-edge path matching accounting");
 twoLabelTests++;
}
// Exact rows for [X,y,a,s,m,z; u term; boundary loss].
// Scale rows U/G/N by three and the advertised total by three.
const rows=[
 [1,-1,0,0,0,0,0,0],
 [1,-1,0,-1,0,0,0,0],
 [0,0,-1,1,0,1,0,34],
 [18,12,12,-3,-2,-9,18,3063],
 [54,-42,-18,-18,-4,6,6,2436],
 [108,21,6,15,5,-6,78,15384]
];
const weights=[30,252,222,20,5,12];
let total=rows[0].map((_,j)=>rows.reduce((a,row,k)=>a+row[j]*weights[k],0));
assert(JSON.stringify(total)===JSON.stringify([2208,0,0,0,0,0,1326,265596]),"joint coefficient certificate");
assert(88532+3*1472<=64*1472,"edge bound rounding");
assert(957*10-13*736===2&&3680*64===235520,"strict 1.3 certificate");
console.log("PASS: "+layouts+" physical path layouts; "+tripleTests+" maximal triple-matching controls; "+twoLabelTests+" maximal two-edge path controls; exact 736X >= 442u - 88532b; threshold 957/736 > 13/10.");
