// Pass 741: four-contact geometry, actual two-track cycle splices, parity/target controls.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=741;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function arc(a,b,n,dir){let out=[a];while(out[out.length-1]!==b)out.push((out[out.length-1]+dir+n)%n);return out}
function pairings(ports,n){
 let [a,b,c,d]=ports,out=[];
 for(const pairs of [[[a,c],[b,d]],[[a,d],[b,c]]])for(const d1 of [-1,1])for(const d2 of [-1,1]){
  let A=arc(...pairs[0],n,d1),B=arc(...pairs[1],n,d2),S=new Set(A);
  if(B.every(x=>!S.has(x)))out.push({A,B,total:A.length+B.length-2});
 }
 return out;
}
let geometry=0,alternating=0,nonalternating=0;
for(let n=5;n<=12;n++)for(let b=1;b<n;b++)for(let c=1;c<n;c++)if(c!==b)for(let d=1;d<n;d++)if(d!==b&&d!==c){
 const ports=[0,b,c,d],alt=((c<b)!==(d<b)),opts=pairings(ports,n);
 assert(opts.length===(alt?2:1),"number of noncrossing linkages");
 if(alt){assert(opts[0].total+opts[1].total===n,"complementary lengths");alternating++}
 else nonalternating++;
 geometry++;
}
console.log("Four-contact geometry: "+geometry+" cyclic layouts; "+alternating+" alternating; "+nonalternating+" nonalternating.");
let cycles=0;
for(let trial=0;trial<100;trial++){
 const count=3+rng(5),panels=[],G=[],allocate=()=>{G.push(new Set());return G.length-1};
 const add=(a,b)=>{G[a].add(b);G[b].add(a)};
 for(let i=0;i<count;i++){
  let n=5+rng(5),vs=Array.from({length:n},allocate),ps=[0];
  while(ps.length<4){let v=rng(n);if(!ps.includes(v))ps.push(v)}
  for(let j=0;j<n;j++)add(vs[j],vs[(j+1)%n]);
  panels.push({n,vs,ps,opts:pairings(ps,n)});
 }
 const links=[];
 for(let i=0;i<count-1;i++){
  let A=panels[i],B=panels[i+1],sw=rng(2),paths=[];
  for(let lane=0;lane<2;lane++){
   let P=[A.vs[A.ps[2+lane]]];for(let j=0;j<rng(3);j++)P.push(allocate());
   P.push(B.vs[B.ps[lane^sw]]);for(let j=1;j<P.length;j++)add(P[j-1],P[j]);paths.push(P);
  }links.push(paths);
 }
 for(let mask=0;mask<1<<(count-2);mask++){
  const union=Array.from({length:G.length},()=>new Set());
  const addPath=P=>{for(let i=1;i<P.length;i++){assert(G[P[i-1]].has(P[i]),"physical edge");union[P[i-1]].add(P[i]);union[P[i]].add(P[i-1]);}};
  let left=panels[0],right=panels[count-1];
  addPath(arc(left.ps[2],left.ps[3],left.n,1).map(x=>left.vs[x]));
  addPath(arc(right.ps[0],right.ps[1],right.n,-1).map(x=>right.vs[x]));
  for(let i=1;i<count-1;i++){let C=panels[i],o=C.opts[(mask>>(i-1)&1)%C.opts.length];addPath(o.A.map(x=>C.vs[x]));addPath(o.B.map(x=>C.vs[x]));}
  for(const link of links)for(const P of link)addPath(P);
  let V=union.map((x,i)=>x.size?i:-1).filter(x=>x>=0);
  assert(V.every(v=>union[v].size===2),"cycle degree");
  let seen=new Set([V[0]]),q=[V[0]];for(let i=0;i<q.length;i++)for(let v of union[q[i]])if(!seen.has(v)){seen.add(v);q.push(v)}
  assert(seen.size===V.length,"one simple cycle, not disconnected cycles");cycles++;
 }
}
console.log("Actual common-cycle splice: "+cycles+" physical pairing combinations verified as one simple cycle.");
let tests=0,evenCases=[0,0,0];
for(let trial=0;trial<30;trial++){
 const H=2+rng(8),g=6,W=H+g+2;let P=1;while(P<128*W*W)P*=2;
 const count=2*P+1,ui=[],li=[],ri=[],wi=[],gain=[];
 for(let i=0;i<count;i++){
  // Four positive arc lengths, sum 5 or 6, retain genuine gain1/2.
  let arcs;for(;;){
   arcs=[1,1,1,1];let n=5+rng(2);for(let j=0;j<n-4;j++)arcs[rng(4)]++;
   let a=arcs[0]+arcs[2],b=arcs[1]+arcs[3];if(Math.abs(a-b)>0)break;
  }
  const n=arcs.reduce((a,b)=>a+b,0),a=arcs[0]+arcs[2],b=arcs[1]+arcs[3];
  ui.push(Math.min(a,b));gain.push(Math.abs(a-b));
  let l=arcs[0]+arcs[1],r=arcs[1]+arcs[2];if((l+r-ui[i])%2)r=n-r;
  li.push(l);ri.push(r);wi.push(2+rng(H-1));
 }
 function block(i){
  let j=i+1,span=wi[i];
  while(span<P-10*W){span+=ui[j]+wi[j];j++}
  assert(j<count&&span<P-9*W,"first crossing");
  return {i,j,span,base:span+ri[i]+li[j]};
 }
 const A=block(0),B=block(A.j);
 const long=A.base+B.base+ui[A.j]-li[A.j]-ri[A.j];
 const cs=[A.base,B.base,long];
 assert((cs[0]+cs[1]+cs[2])%2===0,"three parity");
 const t=cs.findIndex(x=>x%2===0);assert(t>=0,"even cycle");evenCases[t]++;
 const target=t===2?2*P:P,delta=target-cs[t];assert(delta>=0&&delta<=22*W&&delta%2===0,"capture gap");
 const use=t===1?B:A;
 let ones=0,twos=0;
 for(let i=use.i+1;i<use.j;i++)if(gain[i]===1)ones++;else if(gain[i]===2)twos++;else assert(false,"gain");
 assert(twos+Math.floor(ones/2)>=delta/2,"adjustment bank");
 tests++;
}
console.log("Exact ordered-subchain capture arithmetic: "+tests+" parameter instances, even choice distribution "+evenCases+". All controls passed.");
