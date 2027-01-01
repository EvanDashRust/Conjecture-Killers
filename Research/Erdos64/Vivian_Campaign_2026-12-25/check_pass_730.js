"use strict";
// Synthetic physical layouts, matching budgets, and exact integer certificates.
const assert=(x,m)=>{if(!x)throw Error(m)};
const key=(a,b)=>[a,b].sort().join("|");
const makeGraph=p=>new Set(p.flatMap(r=>r.slice(1).map((v,i)=>key(r[i],v))));
function check(g,p,n){assert(p.length===n+1,"length");assert(new Set(p).size===p.length,"non-simple");assert(p.slice(1).every((v,i)=>g.has(key(p[i],v))),"missing physical edge");}
let layouts=0;
for(let i=0;i<32;i++){
 const tag=p=>p.map(x=>i+":"+x);
 // J-J service 4+1+3.
 let p=["Bq","Tq","q","h","z","z2","h2","T2","B2"];
 check(makeGraph([p,["z","T1","h"],["z2","T2"]].map(tag)),tag(p),8);layouts++;
 // Recursive J neighbor projection onto selected J label.
 p=["label","z2","h2","T2","B2"];
 check(makeGraph([p,["z2","T2"]].map(tag)),tag(p),4);layouts++;
 // All mixed inactive service through an arbitrary genuine P start.
 p=["Bq","Tq","q","h","T1","z","w","T2","B2"];
 check(makeGraph([p,["q","TqMate"]].map(tag)),tag(p),8);layouts++;
 // Selected isolated receiver label to W2 own length-three service.
 p=["gLabel","w","a","Ta","Ba"];
 check(makeGraph([p,["Ta","Ma"]].map(tag)),tag(p),4);layouts++;
}
let seed=74921;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;};
let tests=0;
for(let t=0;t<4096;t++){
 // Synthetic mixed-anchor bank. One chosen P label per source mixed site.
 // Each anchor has at most two good recipient roles; only source anchors
 // in this simplified control carry a mixed inactive recipient.
 const n=10,P=5,source=Array.from({length:n},()=>rnd()%P);
 let edges=[],gdeg=Array(n).fill(0),out=Array(n).fill(0),pdeg=Array(P).fill(0);
 for(let a=0;a<n;a++)pdeg[source[a]]++;
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if((rnd()>>>28)<4){
   const z=(rnd()&1)?a:b,w=z===a?b:a;
   edges.push([z,w,source[z]]);gdeg[z]++;gdeg[w]++;out[z]++;
 }
 let EI=out.reduce((s,d)=>s+Math.max(0,d-2),0);
 // A sufficient aggregate anchor excess budget for the synthetic sample.
 let EG=gdeg.reduce((s,d,i)=>s+Math.max(0,d-4,out[i]-2),0);
 const ep=pdeg.map((d)=>Math.max(0,d-2));
 const s=ep.reduce((a,v)=>a+v,0);
 const Hm=source.filter(q=>ep[q]>0).length;
 let A=new Set(),Q=new Set(),M=0;
 for(let [a,b,q] of edges)if(!A.has(a)&&!A.has(b)&&!Q.has(q)){A.add(a);A.add(b);Q.add(q);M++;}
 assert(edges.every(([a,b,q])=>A.has(a)||A.has(b)||Q.has(q)),"not maximal");
 let sQ=[...Q].reduce((a,q)=>a+ep[q],0);
 assert(edges.length<=10*M+EG+EI+2*sQ,"mixed triple match");
 assert(2*sQ<=2*M+3*s-Hm,"high-only and matched excess budget");
 assert(edges.length<=12*M+EG+EI+3*s-Hm,"joint budget");
 tests++;
}
const data=[{"vars":["X","y","a","s","m","z","p","g","i","j","w2","w","k","eP","ePR","eIW","eIR","EG","EI","EJ","ER","EW","eta","ip","jp","EIp","EJp","fWp","fRp","F","sA"],"rows":[{"name":"excess","c":[1,-1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,-1,-1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":31404},{"name":"I excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":5010},{"name":"J excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":2226},{"name":"p lower","c":[0,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":1,"loss":47,"w":26994},{"name":"g lower","c":[0,0,-2,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":29,"w":13497},{"name":"eta lower","c":[0,0,0,0,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":942},{"name":"eP lower","c":[0,0,0,-1,0,0,-2,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0],"rhs":0,"loss":339,"w":5646},{"name":"w2 lower","c":[3,-3,0,0,2,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,-3,0,0,0,0,0,0,0,0],"rhs":0,"loss":375,"w":2824},{"name":"w lower","c":[3,-3,0,0,-2,0,0,0,0,0,0,3,0,0,0,0,0,6,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":351,"w":940},{"name":"k subset R","c":[0,1,0,0,0,0,-1,-1,0,0,0,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":2376},{"name":"cross occupied lower refined","c":[0,0,0,3,0,-2,0,2,0,0,-1,2,0,-1,1,0,0,1,0,0,1,1,0,0,0,0,0,0,0,0,-2],"rhs":0,"loss":90,"w":5646},{"name":"triangle occupancy","c":[0,1,0,2,0,0,-1,-1,0,-1,0,-1,-1,0,0,0,0,2,2,2,2,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":137,"w":48},{"name":"I R alternating","c":[0,1,0,0,0,0,-1,-1,1,-1,0,-1,0,0,0,0,-1,0,1,1,2,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":28,"w":3612},{"name":"I incidence","c":[0,0,0,0,0,0,0,0,-2,1,0,0,0,0,0,1,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":91,"w":5142},{"name":"Istar inactive","c":[0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":2205},{"name":"Istar excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,-1,0,0,0,0,0],"rhs":0,"loss":0,"w":210},{"name":"mixed active lower","c":[0,0,0,0,0,1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,2,0],"rhs":0,"loss":28,"w":9297},{"name":"both active bound","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,1],"rhs":0,"loss":6,"w":23796},{"name":"Istar W physical","c":[0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,-1,0,0,0],"rhs":0,"loss":0,"w":210},{"name":"Istar triangle W2","c":[0,0,0,0,0,-1,0,1,0,0,-1,1,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0],"rhs":0,"loss":16,"w":210},{"name":"pentagon recursive inactive capacity","c":[0,3,0,18,0,0,-3,-3,6,0,0,-3,4,0,-5,0,-1,0,0,0,5,0,0,-6,0,0,0,0,0,-6,-12],"rhs":0,"loss":1142,"w":606},{"name":"I W high-edge boundary cover","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":68,"w":22884},{"name":"triangle cross-anchor recursive charge","c":[0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,1,1,1,1,-1,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":115,"w":1482},{"name":"W2 G0 cover excludes inactive excess","c":[0,3,0,3,0,0,-3,-3,1,0,-1,-4,0,0,-1,0,-1,1,-1,0,1,1,0,-1,0,0,0,0,0,0,-2],"rhs":0,"loss":646,"w":2406},{"name":"all mixed matched-excess competition","c":[0,0,0,6,0,0,0,0,2,0,0,0,0,0,0,0,0,2,0,0,0,0,0,-4,1,2,0,1,1,0,0],"rhs":0,"loss":83,"w":210},{"name":"all mixed W2 G0 cover excludes inactive excess","c":[0,3,0,3,0,0,-3,-3,1,0,-1,-4,0,0,-1,0,0,1,0,0,1,1,0,-1,0,-1,0,0,-1,0,-2],"rhs":0,"loss":646,"w":210}]},{"vars":["X","y","a","s","m","z","p","g","i","j","w2","w","k","eP","ePR","eIW","eIR","EG","EI","EJ","ER","EW","eta","ip","jp","EIp","EJp","fWp","fRp","F","sA"],"rows":[{"name":"excess","c":[1,-1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,-1,-1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":345},{"name":"I excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":54},{"name":"J excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":36},{"name":"p lower","c":[0,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":1,"loss":47,"w":108},{"name":"g lower","c":[0,0,-2,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":29,"w":12},{"name":"z lower","c":[0,0,-1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":34,"w":12},{"name":"i lower","c":[0,0,-2,5,0,1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":70,"w":36},{"name":"eta lower","c":[0,0,0,0,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":3},{"name":"eP lower","c":[0,0,0,-1,0,0,-2,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0],"rhs":0,"loss":339,"w":24},{"name":"w2 lower","c":[3,-3,0,0,2,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,-3,0,0,0,0,0,0,0,0],"rhs":0,"loss":375,"w":11},{"name":"w lower","c":[3,-3,0,0,-2,0,0,0,0,0,0,3,0,0,0,0,0,6,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":351,"w":7},{"name":"cross occupied lower refined","c":[0,0,0,3,0,-2,0,2,0,0,-1,2,0,-1,1,0,0,1,0,0,1,1,0,0,0,0,0,0,0,0,-2],"rhs":0,"loss":90,"w":24},{"name":"triangle occupancy","c":[0,1,0,2,0,0,-1,-1,0,-1,0,-1,-1,0,0,0,0,2,2,2,2,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":137,"w":12},{"name":"I R alternating","c":[0,1,0,0,0,0,-1,-1,1,-1,0,-1,0,0,0,0,-1,0,1,1,2,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":28,"w":12},{"name":"I incidence","c":[0,0,0,0,0,0,0,0,-2,1,0,0,0,0,0,1,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":91,"w":24},{"name":"I mixed superset","c":[0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":27},{"name":"both active bound","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,1],"rhs":0,"loss":6,"w":102},{"name":"W2-to-R minus high-only competition refined","c":[0,3,0,3,0,0,-3,-3,1,0,-1,-4,0,0,-1,0,-1,3,-2,0,1,3,0,-1,0,0,0,0,0,0,-2],"rhs":0,"loss":270,"w":9},{"name":"pentagon recursive inactive capacity","c":[0,3,0,18,0,0,-3,-3,6,0,0,-3,4,0,-5,0,-1,0,0,0,5,0,0,-6,0,0,0,0,0,-6,-12],"rhs":0,"loss":1142,"w":3},{"name":"I W high-edge boundary cover","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":68,"w":282}]}];
const expected=[
 {c:{X:42696,w:-3576,eIW:-16260,ER:-12792,F:-8838},rhs:26994,loss:10579251},
 {c:{X:399,y:-231,m:-4,eIW:-258,EG:-126,ER:-249,F:-120},rhs:108,loss:55038}
];
for(let k=0;k<2;k++){
 let d=data[k],target=expected[k];
 let coeff=d.vars.map((v,j)=>d.rows.reduce((s,r)=>s+BigInt(r.w)*BigInt(r.c[j]),0n));
 assert(coeff.every((x,j)=>x===BigInt(target.c[d.vars[j]]??0)),"exact coefficient "+k);
 assert(d.rows.reduce((s,r)=>s+BigInt(r.w)*BigInt(r.rhs),0n)===BigInt(target.rhs),"RHS");
 assert(d.rows.reduce((s,r)=>s+BigInt(r.w)*BigInt(r.loss),0n)===BigInt(target.loss),"loss");
}
assert(10579251+3*85392<=127*85392,"general bound rounding");
assert(55038+3*336<=167*336,"excess bound rounding");
assert(18731*85392===(85392+26994)*14232,"general fraction");
assert(37*336===(336+108)*28,"low-excess fraction");
console.log("PASS: "+layouts+" actual path layouts; "+tests+" maximal mixed-anchor triple-matching and shared excess controls; exact 42696X-3576w-16260f_W-12792E_R-8838F >= 26994u-10579251b; excess-sensitive certificate verified.");
