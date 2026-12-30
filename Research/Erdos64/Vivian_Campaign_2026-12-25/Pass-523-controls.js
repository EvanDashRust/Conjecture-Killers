// Pass 523: finite price, parity and physical lift controls.
// No fixture is asserted to be a minimal dyadic-free counterexample.
let seed=52330;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(v,m){if(!v)throw Error(m)}
function dyad(n){return n>=4&&(n&(n-1))===0}
let stats={massProfiles:0,farLedger:0,shorteningProfiles:0,fullRanges:0,evenRanges:0,unitRanges:0,reserveOddRanges:0,shorteningTargets:0,dyadicTurnProfiles:0,pentagonPhysical:0,pentagonFactor2:0,pentagonFactor4:0,mixedPhysical:0,physicalVertices:0};
for(let i=0;i<10000;i++){
 let h=1+R(10000),A=1+R(100),K=4+R(100),T=4*A*(K+1)+R(10000),k=R(100),M=k*T+1+R(10000);
 if(M<=A*(h+K*k)){ok(k*(T-A*K)<=A*h,"long count");ok(k*(3*K+4)<=h,"contaminated bound");ok(M*3<=4*A*h,"mass");stats.massProfiles++}
 let s=100+R(10000),x=R(s+1),B=1+R(100),bin=1+R(100),r=1+R(30),v=Math.ceil(s/bin)+r;
 ok(v>=s/bin+r&&Math.floor(B*(s+x)/bin)<=B*(s+x)/bin,"price/size bound");stats.farLedger++
}
// Exhaust small and random larger local shortening menus.
for(let trial=0;trial<2600;trial++){
 let L=4+R(18),n=2*L+R(25),pieces=Array.from({length:n},()=>{let d=1+R(2),b=d+R(L-d);return {d,b}});
 if(trial%5===0)pieces=pieces.map(({b})=>({d:2,b:2*Math.max(1,Math.floor(b/2))}));
 if(trial%5===1){pieces=pieces.map(({b})=>({d:2,b:2*Math.max(1,Math.floor(b/2))}));pieces[R(n)].b=3}
 let T=pieces.reduce((s,p)=>s+p.b,0),poss=new Set([0]);for(let {d,b}of pieces){let q=new Set(poss);for(let x of poss){q.add(x+b-d);q.add(x+b)}poss=q}
 let units=pieces.map((p,i)=>p.d===1?i:-1).filter(i=>i>=0);
 let from,to,step;
 if(units.length>=L){let sel=units.slice(0,L);from=sel.reduce((s,i)=>s+pieces[i].b-1,0);to=T;step=1;stats.unitRanges++}
 else{
  let odd=pieces.findIndex(({d,b})=>b%2||(b-d)%2);
  let sel=pieces.map((p,i)=>p.d===2&&i!==odd?i:-1).filter(i=>i>=0).slice(0,L);
  ok(sel.length===L,"reserve supply");let a=sel.reduce((s,i)=>s+pieces[i].b-2,0);
  if(odd>=0){let {d,b}=pieces[odd],z=b%2?b:b-d;ok(z>0&&z%2===1,"odd menu");from=a+z;to=T-b;step=1;ok(from<=L*L+L&&to>=T-L,"odd endpoints");stats.reserveOddRanges++}
  else{from=a;to=T;step=2;ok(from%2===0&&to%2===0,"even range endpoints");stats.evenRanges++}
 }
 for(let i=from;i<=to;i+=step){ok(poss.has(i),"missing reserved shortening");stats.shorteningTargets++}
 if(step===1)stats.fullRanges++;stats.shorteningProfiles++
}
// Exhaust all adjacent/nonadjacent counts for powers of two through 2^16.
for(let k=2;k<=65536;k*=2)for(let b=0;b<=k;b++){
 let a=k-b,value;if(!b)value=2*k;else{let u=Math.floor(a/3),v=a-3*u;ok(u<=a&&v<=b,"pentagon count");value=5*a+4*b-3*u-v;ok(value===4*k,"factor4")}
 ok(dyad(value),"not dyadic");stats.dyadicTurnProfiles++
}
// Lift actual polygon arcs and seam paths in vertex-disjoint cells.
// Quotient cycles of 2,4,... vertices; k=2 has two distinct seams.
function edge(a,b){return a<b?a+","+b:b+","+a}
for(let trial=0;trial<1600;trial++){
 let k=2<<R(6),E=new Set(),cells=[],n=0,pentOnly=trial<1000,types=[];
 const add=(a,b)=>{ok(a!==b,"physical loop");E.add(edge(a,b))}
 for(let j=0;j<k;j++){
  let len=pentOnly?5:R(2)?5:3,vs=Array.from({length:len},()=>n++);
  for(let a=0;a<len;a++)add(vs[a],vs[(a+1)%len]);
  let u=R(len),v=R(len-1);if(v>=u)v++;
  let inc=vs[u],out=vs[v],p=[inc],w=[inc],i=u;
  while(i!==v){i=(i+1)%len;p.push(vs[i])}
  i=u;while(i!==v){i=(i+len-1)%len;w.push(vs[i])}
  if(p.length>w.length)[p,w]=[w,p];
  cells.push({inc,out,short:p,long:w});types.push(p.length-1)
 }
 let turns=[],seamLen=[],a=types.filter(x=>x===1).length,b=k-a;
 if(pentOnly){
  if(!b){turns=cells.map(c=>c.short);stats.pentagonFactor2++}
  else{
   let u=Math.floor(a/3),v=a-3*u;turns=cells.map((c,i)=>types[i]===1&&u>0?(u--,c.short):types[i]===2&&v>0?(v--,c.short):c.long);
   ok(u===0&&v===0,"switch counts");stats.pentagonFactor4++
  }seamLen=cells.map(()=>1);stats.pentagonPhysical++;
 }else{
  turns=cells.map(c=>c.short);seamLen=types.map(d=>4-d);ok(seamLen.every(x=>x===2||x===3),"seam calibration");stats.mixedPhysical++
 }
 let seams=[];for(let j=0;j<k;j++){
  let x=cells[j].out,y=cells[(j+1)%k].inc,p=[x];for(let i=1;i<seamLen[j];i++){let z=n++;add(x,z);p.push(z);x=z}p.push(y);add(x,y);seams.push(p)
 }
 let cyc=[];for(let j=0;j<k;j++)cyc.push(...turns[j].slice(0,-1),...seams[j].slice(0,-1));
 ok(cyc.every((a,i)=>E.has(edge(a,cyc[(i+1)%cyc.length]))),"missing lift edge");ok(new Set(cyc).size===cyc.length,"physical site repeated");
 let expected=pentOnly&&!b?2*k:4*k;ok(cyc.length===expected&&dyad(expected),"wrong physical length");stats.physicalVertices+=cyc.length
}
console.log(JSON.stringify(stats));console.log("All synthetic price, parity and genuine physical lift controls passed. No universal pentagon supply or unrestricted proof asserted.");
// Reduced turn-menu sumset controls for Pass 247 non-T types.
let mixedTurn=0;let menus={G:[2,5],C:[3,5,6],Nminus:[3,4],Nplus:[4,5]};
for(let k=4;k<=32;k*=2)for(let a=0;a<=k;a++)for(let b=0;b<=k-a;b++)for(let nm=0;nm<=k-a-b;nm++){
 let np=k-a-b-nm,d=nm+np;if(b+d<2)continue;
 let have=new Set([0]);for(let [kind,count]of [["G",a],["C",b],["Nminus",nm],["Nplus",np]])for(let i=0;i<count;i++){let q=new Set();for(let p of have)for(let c of menus[kind])q.add(p+c);have=q}
 ok(have.has(4*k),"mixed menu target hole");mixedTurn++
}
function sums(list){let have=new Set([0]);for(let m of list){let q=new Set();for(let p of have)for(let c of m)q.add(p+c);have=q}return [...have]}
ok(sums([menus.G,menus.G,menus.G,menus.C]).every(x=>!dyad(x)),"single C control");
ok(sums([...Array(7).fill(menus.G),menus.Nplus]).every(x=>!dyad(x)),"single N control");
console.log("Mixed non-T menu profiles: "+mixedTurn+"; two single-exception holes independently checked.");