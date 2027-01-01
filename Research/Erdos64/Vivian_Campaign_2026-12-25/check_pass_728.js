"use strict";
// Synthetic local geometry and exact integer certificates, not a census.
const assert=(p,m)=>{if(!p)throw Error(m)};
const edge=(a,b)=>[a,b].sort().join("|");
const graph=paths=>new Set(paths.flatMap(p=>p.slice(1).map((v,i)=>edge(p[i],v))));
function check(g,p,k=8){assert(p.length===k+1,"wrong length");assert(new Set(p).size===p.length,"not simple");assert(p.slice(1).every((v,i)=>g.has(edge(p[i],v))),"missing actual edge");}
let layouts=0;
for(let k=0;k<32;k++){
 const t=p=>p.map(v=>k+":"+v);
 // Nonmate eligible receivers (3+3+2).
 let p=["B1","M1","T1","a","w","w2","c","T2","B2"];
 check(graph([p,["T2","M2"]].map(t)),t(p));layouts++;
 // Mated starts in a P3, repair with the middle d.
 p=["Bd","Td","d","a","w","w2","c","Tc","Bc"];
 check(graph([p,["a","Ta","Tc"],["d","c"]].map(t)),t(p));layouts++;
 // Mated starts in separate P2s, repair with d partner of a.
 check(graph([p,["a","Ta","Tc"],["c","e"],["Td","Md"]].map(t)),t(p));layouts++;
 // W2 receiver with a P2 alternate to G0 (5+1+2).
 p=["Bd","Md","Td","d","a","w","g","Tg","Bg"];
 check(graph([p,["a","Ta","Ma"]].map(t)),t(p));layouts++;
 // W2 receiver with a P3 alternate to G0.
 p=["Bc","Tc","c","d","a","w","g","Tg","Bg"];
 check(graph([p,["a","Ta","Tc"]].map(t)),t(p));layouts++;
}
// Test a maximal matching's actual edge-incidence budget for general graphs.
let seed=1827;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;};
let tests=0;
for(let k=0;k<4096;k++){
 const n=10, es=[], deg=Array(n).fill(0);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if((rnd()>>>28)<5){es.push([i,j]);deg[i]++;deg[j]++;}
 let used=new Set(),M=0;
 for(let [a,b] of es)if(!used.has(a)&&!used.has(b)){used.add(a);used.add(b);M++;}
 assert(es.every(([a,b])=>used.has(a)||used.has(b)),"nonmaximal matching");
 let E=deg.reduce((s,v)=>s+Math.max(0,v-2),0);
 assert(es.length<=3*M+E,"degree budget with one mandatory nonbank edge");
 tests++;
}
const certs=[{"vars":["X","y","a","s","m","z","p","g","i","j","w2","w","k","eP","ePR","eIW","eIR","EG","EI","EJ","ER","EW","eta","ip","jp","EIp","EJp","fWp","fRp","F","sA"],"rows":[{"name":"excess","c":[1,-1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,-1,-1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":4824},{"name":"I excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":528},{"name":"J excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":72},{"name":"p lower","c":[0,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":1,"loss":47,"w":4032},{"name":"g lower","c":[0,0,-2,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":29,"w":1620},{"name":"z lower","c":[0,0,-1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":34,"w":594},{"name":"eta lower","c":[0,0,0,0,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":70},{"name":"eP lower","c":[0,0,0,-1,0,0,-2,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0],"rhs":0,"loss":339,"w":810},{"name":"w2 lower","c":[3,-3,0,0,2,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,-3,0,0,0,0,0,0,0,0],"rhs":0,"loss":375,"w":340},{"name":"w lower","c":[3,-3,0,0,-2,0,0,0,0,0,0,3,0,0,0,0,0,6,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":351,"w":200},{"name":"cross occupied lower","c":[0,0,0,3,0,-2,0,2,0,0,-1,2,0,-1,1,0,0,1,0,0,1,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":82,"w":810},{"name":"cross upper R","c":[0,0,0,3,0,0,0,0,0,0,0,0,2,0,-1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":14,"w":18},{"name":"triangle occupancy","c":[0,1,0,2,0,0,-1,-1,0,-1,0,-1,-1,0,0,0,0,2,2,2,2,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":137,"w":36},{"name":"I W","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,2,0,0,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":24,"w":213},{"name":"I R degree","c":[0,3,0,0,0,0,-3,-3,0,0,0,-3,0,0,-1,0,-1,0,0,0,1,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":582},{"name":"I incidence","c":[0,0,0,0,0,0,0,0,-2,1,0,0,0,0,0,1,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":91,"w":792},{"name":"joint I and Z0 budget","c":[0,0,-1,3,0,2,0,-1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":76,"w":198},{"name":"I W physical capacity","c":[0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,-1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":201},{"name":"I W triangle plus actual nonJ excess","c":[0,0,0,0,0,0,0,0,2,-2,0,0,0,0,0,-1,0,0,1,0,0,2,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":10,"w":378},{"name":"mixed active lower","c":[0,0,0,0,0,1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,2,0],"rhs":0,"loss":28,"w":630},{"name":"both active bound","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,1],"rhs":0,"loss":6,"w":840},{"name":"joint actual high-only bound","c":[0,0,0,3,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,-1,-2],"rhs":0,"loss":8,"w":420},{"name":"W2-to-R minus high-only competition","c":[0,3,0,3,0,0,-3,-3,1,0,-1,-4,0,0,-1,0,-1,3,-2,0,1,3,0,-1,0,0,0,0,0,0,0],"rhs":0,"loss":262,"w":210}]},{"vars":["X","y","a","s","m","z","p","g","i","j","w2","w","k","eP","ePR","eIW","eIR","EG","EI","EJ","ER","EW","eta","ip","jp","EIp","EJp","fWp","fRp","F","sA"],"rows":[{"name":"excess","c":[1,-1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,-1,-1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":279},{"name":"I excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":66},{"name":"J excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":36},{"name":"p lower","c":[0,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":1,"loss":47,"w":126},{"name":"g lower","c":[0,0,-2,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":29,"w":63},{"name":"i subset","c":[0,0,0,0,0,1,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":9},{"name":"i active","c":[0,0,0,0,0,-1,0,1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":9},{"name":"eP lower","c":[0,0,0,-1,0,0,-2,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0],"rhs":0,"loss":339,"w":27},{"name":"w2 lower","c":[3,-3,0,0,2,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,-3,0,0,0,0,0,0,0,0],"rhs":0,"loss":375,"w":9},{"name":"w lower","c":[3,-3,0,0,-2,0,0,0,0,0,0,3,0,0,0,0,0,6,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":351,"w":10},{"name":"cross occupied lower","c":[0,0,0,3,0,-2,0,2,0,0,-1,2,0,-1,1,0,0,1,0,0,1,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":82,"w":27},{"name":"cross upper R","c":[0,0,0,3,0,0,0,0,0,0,0,0,2,0,-1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":14,"w":9},{"name":"triangle occupancy","c":[0,1,0,2,0,0,-1,-1,0,-1,0,-1,-1,0,0,0,0,2,2,2,2,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":137,"w":18},{"name":"I W","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,2,0,0,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":24,"w":15},{"name":"I incidence","c":[0,0,0,0,0,0,0,0,-2,1,0,0,0,0,0,1,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":91,"w":18},{"name":"I W physical capacity","c":[0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,-1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":3},{"name":"mixed active lower","c":[0,0,0,0,0,1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,2,0],"rhs":0,"loss":28,"w":54},{"name":"both active bound","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,1],"rhs":0,"loss":6,"w":72},{"name":"joint actual high-only bound","c":[0,0,0,3,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,-1,-2],"rhs":0,"loss":8,"w":36},{"name":"W2-to-R minus high-only competition","c":[0,3,0,3,0,0,-3,-3,1,0,-1,-4,0,0,-1,0,-1,3,-2,0,1,3,0,-1,0,0,0,0,0,0,0],"rhs":0,"loss":262,"w":18}]}];
const expected=[
 {c:{X:6444,ER:-3132,EW:-2178},rhs:4032,loss:977646},
 {c:{X:336,y:-138,m:-2,w2:-18,ER:-189,EW:-162},rhs:126,loss:37539}
];
for(let k=0;k<2;k++){
 let data=certs[k],target=expected[k];
 const coeff=data.vars.map((v,j)=>data.rows.reduce((s,r)=>s+BigInt(r.w)*BigInt(r.c[j]),0n));
 assert(coeff.every((x,j)=>x===BigInt(target.c[data.vars[j]]??0)),"certificate coefficients "+k);
 assert(data.rows.reduce((s,r)=>s+BigInt(r.w)*BigInt(r.rhs),0n)===BigInt(target.rhs),"certificate RHS");
 assert(data.rows.reduce((s,r)=>s+BigInt(r.w)*BigInt(r.loss),0n)===BigInt(target.loss),"certificate boundary loss");
}
assert(977646+3*12888<=79*12888,"general boundary rounding");
assert(37539+3*396<=98*396,"excess sensitive boundary rounding");
assert(235*12888===(12888+4032)*179,"general density fraction");
assert(29*396===(396+126)*22,"excess sensitive density fraction");
console.log("PASS: "+layouts+" physical eight-edge layouts; "+tests+" maximal matching degree budgets; exact general 6444X-3132ER-2178EW >= 4032u-977646b and excess-sensitive 198X+138(X-y)-2m-18w2-189ER-162EW >= 126u-37539b.");
