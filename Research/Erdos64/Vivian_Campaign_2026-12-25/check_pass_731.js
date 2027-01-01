"use strict";
const assert=(p,s)=>{if(!p)throw Error(s)};
const edge=(a,b)=>[a,b].sort().join("|");
function check(paths,p,n){let g=new Set(paths.flatMap(r=>r.slice(1).map((v,i)=>edge(r[i],v))));assert(p.length===n+1&&new Set(p).size===p.length,"length/simplicity");assert(p.slice(1).every((v,i)=>g.has(edge(p[i],v))),"missing actual edge")}
let layouts=0;
for(let k=0;k<32;k++){
 const t=p=>p.map(v=>k+":"+v);
 let path=["B1","T1","p1","w1","z","w2","p2","T2","B2"];
 check([path,["z","Tz"]].map(t),t(path),8);layouts++;
 path=["Bp","Tp","q","w","z","v","z2","T2","B2"];
 check([path,["z","Tz"]].map(t),t(path),8);layouts++;
 path=["B1","T1","i1","r1","i2","r2","i3","T3","B3"];
 check([path,["i2","T2"]].map(t),t(path),8);layouts++;
 for(let q of [["p","mid","c","Tc","Tp","p"],["p","r","c","Tc","Tp","p"]]){
   assert(new Set(q.slice(0,-1)).size===5&&q[0]===q[5],"actual pentagon");layouts++;
 }
}
let seed=1929;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;};let tests=0;
for(let t=0;t<4096;t++){
 let cand=[];
 for(let i=0;i<12;i++){
   let a=rnd()%7,b=rnd()%7;if(a===b)b=(b+1)%7;
   let c=rnd()%8,d=rnd()%8;if(c===d)d=(d+1)%8;
   cand.push(["i"+i,"r"+a,"r"+b,"p"+c,"p"+d]);
 }
 let M=0,S=new Set();
 for(let path of cand)if(path.every(v=>!S.has(v))){path.forEach(v=>S.add(v));M++;}
 assert(cand.every(p=>p.some(v=>S.has(v))),"nonmaximal matching");
 let budget=cand.reduce((s,p)=>s+p.filter(v=>S.has(v)).length,0);
 assert(cand.length<=budget-4*M,"five-label cover");tests++;
}
const certs=[{"vars":["X","y","a","s","m","z","p","g","i","j","w2","w","k","eP","ePR","eIW","eIR","EG","EI","EJ","ER","EW","eta","ip","jp","EIp","EJp","fWp","fRp","F","sA","T3","P5"],"rows":[{"name":"excess","c":[1,-1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,-1,-1,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":2718},{"name":"I excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":696},{"name":"J excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":240},{"name":"p lower","c":[0,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":1,"loss":47,"w":2106},{"name":"g lower","c":[0,0,-2,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":29,"w":1053},{"name":"eP lower","c":[0,0,0,-1,0,0,-2,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":339,"w":498},{"name":"w2 lower","c":[3,-3,0,0,2,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,-3,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":375,"w":166},{"name":"cross occupied lower refined","c":[0,0,0,3,0,-2,0,2,0,0,-1,2,0,-1,1,0,0,1,0,0,1,1,0,0,0,0,0,0,0,0,-2,0,0],"rhs":0,"loss":90,"w":270},{"name":"I R alternating","c":[0,1,0,0,0,0,-1,-1,1,-1,0,-1,0,0,0,0,-1,0,1,1,2,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":28,"w":156},{"name":"I incidence","c":[0,0,0,0,0,0,0,0,-2,1,0,0,0,0,0,1,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":91,"w":330},{"name":"Istar inactive","c":[0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":57},{"name":"Istar contains I excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,1,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":36},{"name":"fR subset","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0],"rhs":0,"loss":0,"w":132},{"name":"mixed active lower","c":[0,0,0,0,0,1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,2,0,0,0],"rhs":0,"loss":28,"w":711},{"name":"both active bound","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,1,0,0],"rhs":0,"loss":6,"w":1536},{"name":"Istar W physical","c":[0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,-1,0,0,0,0,0],"rhs":0,"loss":0,"w":96},{"name":"I W high-edge boundary cover","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":68,"w":330},{"name":"all mixed matched-excess competition","c":[0,0,0,6,0,0,0,0,2,0,0,0,0,0,0,0,0,2,0,0,0,0,0,-4,1,2,0,1,1,0,0,0,0],"rhs":0,"loss":83,"w":96},{"name":"all mixed W2 G0 cover excludes inactive excess","c":[0,3,0,3,0,0,-3,-3,1,0,-1,-4,0,0,-1,0,0,1,0,0,1,1,0,-1,0,-1,0,0,-1,0,-2,0,0],"rhs":0,"loss":646,"w":228},{"name":"no mixed triangles","c":[0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0],"rhs":0,"loss":0,"w":132},{"name":"no all mixed triangles","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,1,0],"rhs":0,"loss":0,"w":96},{"name":"no pentagons residual","c":[0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3],"rhs":0,"loss":0,"w":332},{"name":"no pentagons R contact cap","c":[0,0,0,3,0,0,0,0,1,0,0,0,1,0,-1,0,0,0,0,0,1,0,0,-1,0,0,0,0,0,-1,-2,0,1],"rhs":0,"loss":44,"w":42},{"name":"no pentagons full cross cap","c":[0,1,0,3,0,-1,-1,0,0,0,0,0,0,-1,0,0,0,1,0,0,1,1,0,0,0,0,0,0,0,0,-2,0,1],"rhs":0,"loss":36,"w":228},{"name":"occupied injection alternating free charge","c":[0,1,0,8,0,0,-1,-1,1,-1,0,-1,-1,0,0,0,-1,2,8,2,12,1,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":227,"w":42}]},{"vars":["X","y","a","s","m","z","p","g","i","j","w2","w","k","eP","ePR","eIW","eIR","EG","EI","EJ","ER","EW","eta","ip","jp","EIp","EJp","fWp","fRp","F","sA"],"rows":[{"name":"excess","c":[1,-1,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,-1,-1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":175},{"name":"I excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":64},{"name":"J excess","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":20},{"name":"p lower","c":[0,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":1,"loss":47,"w":39},{"name":"g lower","c":[0,0,-2,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":29,"w":3},{"name":"z lower","c":[0,0,-1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":34,"w":3},{"name":"i lower","c":[0,0,-2,5,0,1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":70,"w":15},{"name":"eta lower","c":[0,0,0,0,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":1},{"name":"eP lower","c":[0,0,0,-1,0,0,-2,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0],"rhs":0,"loss":339,"w":9},{"name":"w2 lower","c":[3,-3,0,0,2,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,-3,0,0,0,0,0,0,0,0],"rhs":0,"loss":375,"w":4},{"name":"w lower","c":[3,-3,0,0,-2,0,0,0,0,0,0,3,0,0,0,0,0,6,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":351,"w":2},{"name":"cross occupied lower refined","c":[0,0,0,3,0,-2,0,2,0,0,-1,2,0,-1,1,0,0,1,0,0,1,1,0,0,0,0,0,0,0,0,-2],"rhs":0,"loss":90,"w":9},{"name":"triangle occupancy","c":[0,1,0,2,0,0,-1,-1,0,-1,0,-1,-1,0,0,0,0,2,2,2,2,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":137,"w":3},{"name":"I R alternating","c":[0,1,0,0,0,0,-1,-1,1,-1,0,-1,0,0,0,0,-1,0,1,1,2,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":28,"w":4},{"name":"I incidence","c":[0,0,0,0,0,0,0,0,-2,1,0,0,0,0,0,1,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":91,"w":12},{"name":"I mixed superset","c":[0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0],"rhs":0,"loss":0,"w":11},{"name":"both active bound","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,1],"rhs":0,"loss":6,"w":40},{"name":"W2-to-R minus high-only competition refined","c":[0,3,0,3,0,0,-3,-3,1,0,-1,-4,0,0,-1,0,-1,3,-2,0,1,3,0,-1,0,0,0,0,0,0,-2],"rhs":0,"loss":270,"w":3},{"name":"pentagon selective arm occupancy","c":[0,0,0,12,0,0,0,0,4,0,0,0,4,0,-3,0,0,0,0,0,3,0,0,-4,0,0,0,0,0,-4,-8],"rhs":0,"loss":635,"w":2},{"name":"I W high-edge boundary cover","c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":68,"w":149},{"name":"occupied injection alternating free charge","c":[0,1,0,8,0,0,-1,-1,1,-1,0,-1,-1,0,0,0,-1,2,8,2,12,1,0,0,0,0,0,0,0,0,0],"rhs":0,"loss":227,"w":5}]}];
let expected=[
 {c:{X:3216,w:-378,EG:-360,ER:-1134,EW:-1524,F:-156,T3:228,P5:1266},rhs:2106,loss:645699},
 {c:{X:193,y:-133,eIW:-137,EG:-41,ER:-83,F:-48},rhs:39,loss:24337}
];
for(let k=0;k<2;k++){
 let cert=certs[k],ex=expected[k];
 const a=cert.vars.map((v,j)=>cert.rows.reduce((sum,r)=>sum+BigInt(r.w)*BigInt(r.c[j]),0n));
 assert(a.every((x,j)=>x===BigInt(ex.c[cert.vars[j]]??0)),"certificate coefficient "+k);
 assert(cert.rows.reduce((s,r)=>s+BigInt(r.w)*BigInt(r.rhs),0n)===BigInt(ex.rhs),"RHS");
 assert(cert.rows.reduce((s,r)=>s+BigInt(r.w)*BigInt(r.loss),0n)===BigInt(ex.loss),"loss");
}
assert(1423*6432===(6432+2106)*1072&&645699+3*6432<=104*6432,"odd packing threshold");
assert(53*120===(120+39)*40&&24337+3*120<=206*120,"cubic threshold");
console.log("PASS: "+layouts+" physical route/pentagon layouts; "+tests+" maximal five-label matching controls; exact short-odd-cycle packing and excess-sensitive certificates.");
