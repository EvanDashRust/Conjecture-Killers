// Pass 466: direct partition control for balanced reciprocal/ring wiring.
// Run: node Pass-466-controls.js
function assert(x,m){if(!x)throw Error(m)}
function pop(x){let n=0;while(x){x&=x-1;n++}return n}
function* perms(a){if(!a.length){yield [];return}for(let i=0;i<a.length;i++)for(const p of perms(a.filter((_,j)=>i!==j)))yield [a[i],...p]}
function partition(order,k,m){
 const p=Array.from({length:2*k},(_,i)=>i);
 function f(x){while(p[x]!==x)x=p[x];return x}function j(x,y){p[f(x)]=f(y)}
 for(let i=0;i<k;i++)j(2*i+1,2*((i+1)%k)); // fixed red joins in exterior order
 for(let i=0;i<k;i++){const a=order[i],b=order[(i+1)%k];j(2*a+1-(m>>a&1),2*b+(m>>b&1))}
 const roots=p.map((_,i)=>f(i)),ids=[...new Set(roots)],v=roots.map(x=>ids.indexOf(x));
 return {c:ids.length,v}
}
function tree(part,w,excluded=-1){
 const k=w.length,edges=w.map((x,i)=>[x,part.v[2*i],part.v[2*i+1],i]);
 const deg=Array(part.c).fill(0);for(const [x,a,b] of edges){deg[a]++;deg[b]++}
 assert(deg.every(d=>d%2===0),"touch graph not Eulerian");
 const p=Array.from({length:part.c},(_,i)=>i);
 function f(x){while(p[x]!==x)x=p[x];return x}
 let cost=0,nn=0;for(const [w,a,b,i] of edges.slice().sort((a,b)=>a[0]-b[0]))if(i!==excluded&&f(a)!==f(b)){p[f(a)]=f(b);cost+=w;nn++}
 assert(nn===part.c-1,"touch graph disconnected");
 if(excluded<0)assert(cost<=w.reduce((a,b)=>a+b,0)-Math.max(...w),"maximum edge omission");
 return cost
}
let orders=0,assignments=0,weightedCases=0,treeChecks=0,interpolationCases=0,steps=0,pairChecks=0,universalGainChecks=0;
let seed=1234883;
function rnd(m){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%m}
for(let k=2;k<=7;k++)for(const p of perms(Array.from({length:k-1},(_,i)=>i+1))){
 const order=[0,...p];orders++;
 const parts=Array.from({length:1<<k},(_,m)=>partition(order,k,m));assignments+=parts.length;
 const connected=parts.flatMap((v,m)=>v.c===1?[m]:[]);
 assert(connected.length>0,"no alternating connected routing");
 for(let z=0;z<12;z++){
  const d=Array.from({length:k},()=>3+rnd(8)),a=d.map(x=>1+rnd(x-1)),b=d.map(x=>1+rnd(x-1));
  const v=a.map((x,i)=>x-b[i]),w=v.map(Math.abs),S=w.reduce((a,b)=>a+b,0);
  let hi=0;for(let i=0;i<k;i++)if(v[i]<0)hi|=1<<i;
  const lo=hi^((1<<k)-1);
  const cst=m=>v.reduce((s,x,i)=>s+((m>>i&1)?-x:x),0);
  let min=Infinity,max=-Infinity,imin=-1,imax=-1;
  for(const m of connected){const x=cst(m);if(x<min){min=x;imin=m}if(x>max){max=x;imax=m}}
  const thi=tree(parts[hi],w),tlo=tree(parts[lo],w);treeChecks+=2;
  assert(max===S-2*thi&&min===-S+2*tlo,"exact min/max by spanning tree");
  assert(max>=-S+2*Math.max(...w),"universal max lower");universalGainChecks++;
  if(k===2){assert(max>=Math.abs(w[0]-w[1]),"reciprocal two-leaf gain");pairChecks++}
  // Desired-state switches can be installed in connected steps of at most two.
  let m=imin,remaining=m^imax;
  while(remaining){
   const bit=remaining&-remaining;let move=bit;
   if(parts[m^bit].c!==1){
    move=0;for(let z=remaining^bit;z;z&=z-1){const other=z&-z;if(parts[m^bit^other].c===1){move=bit^other;break}}
    assert(move!==0,"no two-move connected repair");
   }
   const next=m^move;assert(parts[next].c===1,"disconnected step");
   assert(Math.abs(cst(next)-cst(m))<=4*Math.max(...w),"price step");
   m=next;remaining=m^imax;steps++;
  }
  interpolationCases++;weightedCases++;
 }
}
// Direct complementary root-port arithmetic for a pair, arbitrary bounded
// integers. Both pairings have two assignments; each uses opposite portions
// in its complementary assignment.
let complementCases=0;
for(let di=3;di<=10;di++)for(let dj=3;dj<=10;dj++)
for(let pi=1;pi<di;pi++)for(let qi=1;qi<di;qi++)
for(let pj=1;pj<dj;pj++)for(let qj=1;qj<dj;qj++){
 const wi=pi-qi,wj=pj-qj;
 for(let pair=0;pair<2;pair++){
  const u=di+dj+wi+(pair?-wj:wj),v=di+dj-wi-(pair?-wj:wj);
  assert(u+v===2*(di+dj)&&Math.max(u,v)>=di+dj,"pair complement arithmetic");complementCases++
 }
}
let fixedCases=0,fixedTreeChecks=0,sharpCases=0,balancedCases=0,extractedRings=0,defectiveRings=0;
for(let k=2;k<=6;k++)for(const p of perms(Array.from({length:k-1},(_,i)=>i+1))){
 const order=[0,...p],parts=Array.from({length:1<<k},(_,m)=>partition(order,k,m)),connected=parts.flatMap((x,m)=>x.c===1?[m]:[]);
 for(let fixed=0;fixed<k;fixed++)for(let fixedBit=0;fixedBit<2;fixedBit++){
  const w=Array.from({length:k},(_,i)=>i===fixed?0:rnd(7)),v=w.map(x=>rnd(2)?x:-x),S=w.reduce((a,b)=>a+b,0);
  let hi=0;for(let i=0;i<k;i++)if(v[i]<0)hi|=1<<i;
  hi=(hi&~(1<<fixed))|(fixedBit<<fixed);
  const lo=hi^(((1<<k)-1)^(1<<fixed));
  const options=connected.filter(m=>(m>>fixed&1)===fixedBit);
  assert(options.length>0,"one fixed assignment cannot connect");
  const cost=m=>v.reduce((t,x,i)=>t+((m>>i&1)?-x:x),0);
  const hiTree=tree(parts[hi],w,fixed),loTree=tree(parts[lo],w,fixed);fixedTreeChecks+=2;
  assert(Math.max(...options.map(cost))===S-2*hiTree&&Math.min(...options.map(cost))===-S+2*loTree,"fixed-site tree extrema");
  fixedCases++;
 }
 // Aligned high orientation is a cycle of touch edges; universal bound sharp.
 if(order.every((x,i)=>x===i))for(let t=0;t<30;t++){
  const w=Array.from({length:k},()=>rnd(7)),S=w.reduce((a,b)=>a+b,0),max=Math.max(...connected.map(m=>w.reduce((s,x,i)=>s+((m>>i&1)?-x:x),0)));
  assert(max===-S+2*Math.max(...w),"aligned ring bound not sharp");sharpCases++;
 }
}
// Balanced local incidence pairing: 4 half-edges per leaf, two at each branch.
// Random connector matchings plus the canonical opposite-branch transitions.
for(let z=0;z<4000;z++){
 const n=2+rnd(20),N=4*n,arr=Array.from({length:N},(_,i)=>i),link=Array(N);
 for(let i=N-1;i>0;i--){const j=rnd(i+1);[arr[i],arr[j]]=[arr[j],arr[i]]}
 for(let i=0;i<N;i+=2){link[arr[i]]=arr[i+1];link[arr[i+1]]=arr[i]}
 let start=0,at=start,seq=[],incoming=[],outgoing=[];
 do{
  const inH=at,outH=(inH^2); // at leaf match the opposite-branch port
  seq.push(inH>>2);incoming.push(inH);outgoing.push(outH);
  at=link[outH];
  assert(seq.length<=N,"balanced traversal failed to close");
 }while(at!==start);
 // Take a shortest segment between equal leaf visits in the cyclic sequence;
 // if no repeat, use the whole sequence.
 let best=seq.length,ix=0;
 for(let i=0;i<seq.length;i++)for(let d=1;d<best;d++)if(seq[i]===seq[(i+d)%seq.length]){best=d;ix=i;break}
 const ids=Array.from({length:best},(_,j)=>seq[(ix+j)%seq.length]);
 assert(new Set(ids).size===best,"shortest segment repeats leaf");
 let fixed=0;
 for(let j=0;j<best;j++){
  const out=outgoing[(ix+j)%seq.length],next=(j+1)%best,inc=link[out];
  assert((inc>>2)===ids[next],"ring connector wrong leaf");
  const inH=(j===0?link[outgoing[(ix+best-1)%seq.length]]:incoming[(ix+j)%seq.length]);
  if((inH>>1&1)===(out>>1&1))fixed++;
 }
 assert(fixed<=1,"more than one closure branch defect");
 defectiveRings+=fixed;extractedRings++;balancedCases++;
}
console.log(JSON.stringify({orders,assignments,weightedCases,treeChecks,interpolationCases,steps,pairChecks,universalGainChecks,complementCases,fixedCases,fixedTreeChecks,sharpCases,balancedCases,extractedRings,defectiveRings},null,2));
