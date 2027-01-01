"use strict";
// Synthetic matching, physical route and exact integer certificate controls.
// This is not a census of candidate graphs and does not execute repository code.
const assert=(p,s)=>{if(!p)throw Error(s)};
const key=(a,b)=>[a,b].sort().join("|");
const graph=paths=>new Set(paths.flatMap(p=>p.slice(1).map((v,i)=>key(p[i],v))));
function check(g,p,n){
 assert(p.length===n+1,"wrong route length");
 assert(new Set(p).size===p.length,"not simple");
 assert(p.slice(1).every((v,i)=>g.has(key(p[i],v))),"missing physical edge");
}
let layouts=0;
for(let k=0;k<32;k++){
 let t=p=>p.map(x=>k+":"+x);
 let p=["Bz","Tz","h","z","w","a","Ta","Ma","Ba"];
 check(graph([p,["Tz","z"],["Ta","Ba2"]].map(t)),t(p),8);layouts++;
 p=["vHigh","w","a","Ta","Ba"];
 check(graph([p,["Ta","Ma"]].map(t)),t(p),4);layouts++;
 p=["vHigh","w","vHigh2"];
 check(graph([p,["w","a"]].map(t)),t(p),2);layouts++;
 p=["B1","T1","p1","g1","T0","g2","p2","T2","B2"];
 check(graph([p,["T1","T2"]].map(t)),t(p),8);layouts++;
}
let seed=5423;
const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;};
let budgetTests=0, tripleTests=0;
for(let t=0;t<4096;t++){
 const n=7, edges=[],h=Array(n).fill(0),deg=Array(n).fill(0);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
   let z=(rnd()>>>27)%3;
   for(let k=0;k<z;k++){edges.push([i,j]);deg[i]++;deg[j]++;}
 }
 for(let i=0;i<n;i++)h[i]=(rnd()>>>28)%4;
 // Degree beyond the mandatory ordinary paired T edge has budget 2+excess.
 // A mixed high-only recipient is assigned to a genuinely high label.
 const ex=deg.map((d,i)=>Math.max(h[i]?1:0,d+h[i]-2));
 const s=ex.reduce((a,v)=>a+v,0);
 let M=0, A=new Set();
 for(let [i,j] of edges)if(!A.has(i)&&!A.has(j)){A.add(i);A.add(j);M++;}
 assert(edges.every(([i,j])=>A.has(i)||A.has(j)),"nonmaximal pair matching");
 let sA=[...A].reduce((a,i)=>a+ex[i],0),F=edges.length,H=h.reduce((a,b)=>a+b,0);
 assert(F<=3*M+sA,"both-active matching");
 assert(F+H<=4*M+3*s-2*sA,"joint mixed high-P budget");
 assert(2*F+H<=7*M+3*s-sA,"joint active endpoint budget");
 budgetTests++;
 // Triangle-to-W triple bank: each actual pair group supports at most two
 // distinct chosen eligible receivers. Edges are actual J-W incidences.
 const nJ=8,nW=10;
 let jdeg=Array(nJ).fill(0),wdeg=Array(nW).fill(0),es=[];
 for(let j=0;j<nJ;j++)for(let w=0;w<nW;w++)if((rnd()>>>28)<3){
   es.push([j,w,Math.floor(w/2)]);jdeg[j]++;wdeg[w]++;
 }
 const EJ=jdeg.reduce((a,d)=>a+Math.max(d-1,0),0),EW=wdeg.reduce((a,d)=>a+Math.max(d-2,0),0);
 let J=new Set(),W=new Set(),P=new Set();M=0;
 for(let [j,w,p] of es)if(!J.has(j)&&!W.has(w)&&!P.has(p)){J.add(j);W.add(w);P.add(p);M++;}
 assert(es.every(([j,w,p])=>J.has(j)||W.has(w)||P.has(p)),"nonmaximal triple matching");
 assert(es.length<=5*M+EJ+2*EW,"triangle-specific all-degree budget");
 tripleTests++;
}

const certData={"vars":["X","y","a","s","m","z","p","g","i","j","w2","w","k","eP","ePR","eIW","eIR","EG","EI","EJ","ER","EW","eta"],"rows":[{"name":"excess","c":[1,-1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,-1,-1,0],"rhs":0,"loss":0,"weight":1614},{"name":"I excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0],"rhs":0,"loss":0,"weight":489},{"name":"J excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0],"rhs":0,"loss":0,"weight":27},{"name":"p lower","c":[0,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":1,"loss":47,"weight":1341},{"name":"g lower","c":[0,0,-2,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":29,"weight":534},{"name":"eta lower","c":[0,0,0,0,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3],"rhs":0,"loss":0,"weight":33},{"name":"eP lower","c":[0,0,0,-1,0,0,-2,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1],"rhs":0,"loss":339,"weight":267},{"name":"w2 lower","c":[3,-3,0,0,2,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,-3],"rhs":0,"loss":375,"weight":122},{"name":"w lower","c":[3,-3,0,0,-2,0,0,0,0,0,0,3,0,0,0,0,0,6,0,0,0,0,0],"rhs":0,"loss":351,"weight":56},{"name":"W2 cross","c":[0,2,0,3,0,-2,-2,0,0,0,-1,0,0,-1,0,0,0,1,0,0,1,1,0],"rhs":0,"loss":82,"weight":12},{"name":"cross occupied lower","c":[0,0,0,3,0,-2,0,2,0,0,-1,2,0,-1,1,0,0,1,0,0,1,1,0],"rhs":0,"loss":82,"weight":255},{"name":"triangle W2","c":[0,0,0,0,0,-1,0,1,0,-1,-1,1,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":16,"weight":99},{"name":"I W","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,2,0,0,1,0],"rhs":0,"loss":24,"weight":231},{"name":"I R degree","c":[0,3,0,0,0,0,-3,-3,0,0,0,-3,0,0,-1,0,-1,0,0,0,1,0,0],"rhs":0,"loss":0,"weight":261},{"name":"I incidence","c":[0,0,0,0,0,0,0,0,-2,1,0,0,0,0,0,1,1,2,0,0,0,0,0],"rhs":0,"loss":91,"weight":261},{"name":"joint I active service budget","c":[0,0,0,3,0,1,0,-1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":42,"weight":87},{"name":"joint I and Z0 budget","c":[0,0,-1,3,0,2,0,-1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":76,"weight":273},{"name":"I W physical capacity","c":[0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,-1,0,0,0,0,0,1,0],"rhs":0,"loss":0,"weight":3},{"name":"I W triangle-specific occupancy","c":[0,0,0,0,0,0,0,0,6,-6,0,0,0,0,0,-1,0,0,0,1,0,2,0],"rhs":0,"loss":12,"weight":27}]};
let sum=certData.vars.map((_,j)=>certData.rows.reduce((s,r)=>s+BigInt(r.weight)*BigInt(r.c[j]),0n));
const expected=certData.vars.map(v=>BigInt({X:2148,ePR:-6,ER:-1086,EW:-1059}[v]??0));
assert(sum.every((s,j)=>s===expected[j]),"certificate coefficient");
let rhs=certData.rows.reduce((s,r)=>s+BigInt(r.weight)*BigInt(r.rhs),0n),loss=certData.rows.reduce((s,r)=>s+BigInt(r.weight)*BigInt(r.loss),0n);
assert(rhs===1341n&&loss===311931n,"certificate right side");
assert(311931+3*4296<=76*4296,"boundary rounding");
assert(1879*4296===5637*1432,"density fraction");
assert(1879*10-13*1432===174,"strict density improvement");
console.log("PASS: "+layouts+" actual route layouts; "+budgetTests+" joint high-P matched budgets; "+tripleTests+" triangle-specific triple-matching controls; exact 2148X-6c_R-1086E_R-1059E_W >= 1341u-311931b.");
