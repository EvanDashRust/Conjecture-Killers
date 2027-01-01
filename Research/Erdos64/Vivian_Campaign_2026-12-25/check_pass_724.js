"use strict";
// Synthetic physical route and integer-algebra controls. No graph census.
const assert=(p,s)=>{if(!p)throw Error(s)};
const edge=(a,b)=>[a,b].sort().join("|");
const makeGraph=(paths)=>new Set(paths.flatMap(p=>p.slice(1).map((w,i)=>edge(p[i],w))));
function checkPath(g,p,n=8){
 assert(p.length===n+1,"wrong length");
 assert(new Set(p).size===p.length,"not simple");
 assert(p.slice(1).every((w,i)=>g.has(edge(p[i],w))),"missing actual edge");
}
function clash(p,q){let s=new Set(p.slice(1,-1));return q.slice(1,-1).some(v=>s.has(v));}
let routes=0;
for(let j=0;j<32;j++){
 const pre="fixture"+j+":";
 const tag=p=>p.map(v=>pre+v);
 // Nonmate receiver, and repaired receiver where c need not be eligible.
 let nonmate=["ba","aM","aT","a","z","c","cT","cM","bc"];
 let g=makeGraph([nonmate,["aT","ba2"],["cT","bc2"]].map(tag));
 checkPath(g,tag(nonmate));
 let repaired=["bd","dM","dT","d","a","z","c","cT","bc2"];
 g=makeGraph([repaired,["a","aT","cT","c"],["aT","ba2"],["dT","bd2"]].map(tag));
 checkPath(g,tag(repaired));routes+=2;
 // Mixed anchor: w receives a different isolated T site.
 let r=["bw","Tw","w","z","Tz","h","q","Tq","bq"];
 g=makeGraph([r,["Tz","bz"],["Tq","TqMate","bqm"],["z","h"]].map(tag));
 checkPath(g,tag(r));routes++;
}
// Two distinct anchor pairs can share the cubic P start, and the
// thinning must separate them. The service mates q,r remain independent.
let r1=["b1","T1","w1","z1","A1","h1","q","Q","bQ"];
let r2=["b2","T2","w2","z2","A2","h2","q","Q","bQ"];
let r3=["b3","T3","w3","z3","A3","h3","r","R","bR"];
let G=makeGraph([r1,r2,r3,["Q","R"]]);
for(let r of [r1,r2,r3])checkPath(G,r);
assert(clash(r1,r2)&&!clash(r1,r3)&&!clash(r2,r3),"anchor conflict");
routes+=3;
// Exhaustive simple group graphs on five anchors of degree <=4;
// the proof also allows parallel edges and true excess.
let pairs=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)pairs.push([i,j]);
let tests=0;
for(let mask=0;mask<(1<<pairs.length);mask++){
 const es=pairs.filter((_,i)=>mask>>i&1);
 const used=new Set();let m=0;
 for(let [a,b] of es)if(!used.has(a)&&!used.has(b)){used.add(a);used.add(b);m++;}
 assert(es.every(([a,b])=>used.has(a)||used.has(b)),"not maximal");
 assert(es.length<=7*m,"anchor matching budget");tests++;
}
// Rows scaled to integral coefficients: excess, 2U, A, 2B, 3C.
const rows=[
 [1,-1,0,-1,0,0,0],
 [18,12,3,24,-2,18,3370],
 [3,10,2,11,1,8,1402],
 [9,-3,-3,-6,-2,3,580],
 [39,36,-18,27,-1,42,7038]
];
const w=[1530,8,135,56,7];
const total=rows[0].map((_,j)=>rows.reduce((s,row,i)=>s+row[j]*w[i],0));
assert(JSON.stringify(total)===JSON.stringify([2856,0,0,0,0,1686,297976]),"integer certificate");
assert(1686*476===281*2856,"reduced X");
assert(297976+3*5712<=56*5712,"edge loss");
assert(1233*24-31*952===80&&5*24*952===80*1428,"margin");
assert(1428*56===79968,"expansion constant");
console.log("PASS: "+routes+" genuine path layout controls; "+tests+" maximal anchor matching controls; exact 2856X >= 1686u - 297976b certificate; edge and expansion constants.");
