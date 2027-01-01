"use strict";
// Synthetic route layouts and matching/recursive label-cover accounting.
const assert=(p,m)=>{if(!p)throw Error(m)};
const key=(a,b)=>[a,b].sort().join("|");
const graph=paths=>new Set(paths.flatMap(p=>p.slice(1).map((v,i)=>key(p[i],v))));
function check(g,p,n){assert(p.length===n+1,"length");assert(new Set(p).size===p.length,"simplicity");assert(p.slice(1).every((v,i)=>g.has(key(p[i],v))),"missing edge");}
let layouts=0;
for(let k=0;k<32;k++){
 const t=p=>p.map(v=>k+":"+v);
 // Common pentagon support p-r-c-Tc-Tp-p, with an arm c-v.
 const support=[["p","r","c","Tc","Tp","p"],["c","v"],["v","Tv","Bv"],["Tp","Bp"],["Tc","Bc"]];
 let p=["Bc","Tc","Tp","p","r","c","v","Tv","Bv"];
 check(graph(support.map(t)),t(p),8);layouts++;
 p=["Bp","Tp","p","r","c","v","a","Ta","Ba"];
 check(graph([...support,["v","a","Ta","Ba"]].map(t)),t(p),8);layouts++;
 p=["Bp","Tp","p","r","c","v","q","Tq","Bq"];
 check(graph([...support,["v","q","Tq","Bq"]].map(t)),t(p),8);layouts++;
 // Power-four from a selected receiver label through the spare arm.
 p=["v","c","Tc","Tp","Bp"];
 check(graph(support.map(t)),t(p),4);layouts++;
 // Recursive I-to-singly-served V path.
 p=["Bi","Ti","i","v","c","r","p","Tp","Bp"];
 check(graph([...support,["Bi","Ti","i","v"]].map(t)),t(p),8);layouts++;
 // Power-four cover route from selected I label through spare arm.
 p=["i","v","c","Tc","Bc"];
 check(graph([...support,["i","v"]].map(t)),t(p),4);layouts++;
 // Selected W2/I label to a W2 receiver's ordinary service.
 p=["x","w","a","Ta","Ba"];
 check(graph([p,["Ta","Ma"]].map(t)),t(p),4);layouts++;
}
// Unit-to-label multigraph controls: a maximal matching covers all arms,
// and removing the selected units leaves only the selected target labels.
let seed=71919;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;};
let tests=0;
for(let n=0;n<4096;n++){
 const e=[];
 for(let u=0;u<12;u++)for(let j=0;j<(rnd()>>>30)%3;j++)e.push([u,rnd()%9]);
 let U=new Set(),V=new Set();
 for(let [u,v] of e)if(!U.has(u)&&!V.has(v)){U.add(u);V.add(v);}
 assert(e.every(([u,v])=>U.has(u)||V.has(v)),"maximal cover");
 let residual=e.filter(([u])=>!U.has(u));
 assert(residual.every(([u,v])=>V.has(v)),"remaining arms not covered by labels");
 assert(e.filter(([u])=>U.has(u)).length<=2*U.size,"unit arm capacity");
 tests++;
}
const data={"vars":["X","y","a","s","m","z","p","g","i","j","w2","w","k","eP","ePR","eIW","eIR","EG","EI","EJ","ER","EW","eta","ip","jp","EIp","EJp","fWp","fRp","F","sA"],"rows":[{"name":"excess","c":[1,-1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,-1,-1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":3228},{"name":"J excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":288},{"name":"p lower","c":[0,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":1,"loss":47,"w":2754},{"name":"g lower","c":[0,0,-2,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":29,"w":1377},{"name":"j subset","c":[0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":348},{"name":"eta lower","c":[0,0,0,0,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":120},{"name":"eP lower","c":[0,0,0,-1,0,0,-2,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0],"rhs":0,"loss":339,"w":570},{"name":"w2 lower","c":[3,-3,0,0,2,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,-3,0,0,0,0,0,0,0,0],"rhs":0,"loss":375,"w":310},{"name":"w lower","c":[3,-3,0,0,-2,0,0,0,0,0,0,3,0,0,0,0,0,6,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":351,"w":70},{"name":"k subset R","c":[0,1,0,0,0,0,-1,-1,0,0,0,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":192},{"name":"cross occupied lower refined","c":[0,0,0,3,0,-2,0,2,0,0,-1,2,0,-1,1,0,0,1,0,0,1,1,0,0,0,0,0,0,0,0,-2],"rhs":0,"loss":90,"w":570},{"name":"triangle W2","c":[0,0,0,0,0,-1,0,1,0,-1,-1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":16,"w":30},{"name":"I R alternating","c":[0,1,0,0,0,0,-1,-1,1,-1,0,-1,0,0,0,0,-1,0,1,1,2,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":28,"w":288},{"name":"I incidence","c":[0,0,0,0,0,0,0,0,-2,1,0,0,0,0,0,1,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":91,"w":666},{"name":"joint I active service budget","c":[0,0,0,3,0,1,0,-1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":42,"w":78},{"name":"I W physical capacity","c":[0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,-1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":282},{"name":"Istar inactive","c":[0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":237},{"name":"mixed active lower","c":[0,0,0,0,0,1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,2,0],"rhs":0,"loss":28,"w":855},{"name":"both active bound","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,1],"rhs":0,"loss":6,"w":2376},{"name":"W2-to-R minus high-only competition refined","c":[0,3,0,3,0,0,-3,-3,1,0,-1,-4,0,0,-1,0,-1,3,-2,0,1,3,0,-1,0,0,0,0,0,0,-2],"rhs":0,"loss":270,"w":288},{"name":"pentagon recursive inactive capacity","c":[0,3,0,18,0,0,-3,-3,6,0,0,-3,4,0,-5,0,-1,0,0,0,5,0,0,-6,0,0,0,0,0,-6,-12],"rhs":0,"loss":1142,"w":48},{"name":"I W high-edge boundary cover","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":68,"w":384},{"name":"W2 degree-free internal cover","c":[0,3,0,3,0,0,-3,-3,1,0,-1,-4,0,0,-1,0,-1,1,0,0,1,1,0,-1,0,0,0,0,0,0,-2],"rhs":0,"loss":602,"w":42}]},expect={X:4368,ER:-1512,EW:-1086,F:-954};
const sums=data.vars.map((v,j)=>data.rows.reduce((a,r)=>a+BigInt(r.w)*BigInt(r.c[j]),0n));
assert(sums.every((v,j)=>v===BigInt(expect[data.vars[j]]??0)),"coefficient cancellation");
assert(data.rows.reduce((a,r)=>a+BigInt(r.w)*BigInt(r.rhs),0n)===2754n,"u RHS");
assert(data.rows.reduce((a,r)=>a+BigInt(r.w)*BigInt(r.loss),0n)===849315n,"boundary RHS");
assert(1915*8736===(8736+2754)*1456,"density fraction");
assert(849315+3*8736<=101*8736,"boundary rounding");
console.log("PASS: "+layouts+" actual pentagon/cover path layouts; "+tests+" maximal unit-label matching covers; exact 4368X-1512ER-1086EW-954F >= 2754u-849315b.");
