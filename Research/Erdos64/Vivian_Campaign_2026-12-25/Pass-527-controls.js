
// Independent finite controls for Pass 527.
const assert=(v,m="assertion")=>{if(!v)throw Error(m)};
let seed=527;const rand=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
let algebra=0,weighted=0;
for(let t=0;t<2000;t++){
 const n=1+rand(20),h=1+rand(30),B=1+rand(10),R=1+rand(20);
 const p=Array.from({length:n},()=>100+rand(10000)),f=Array.from({length:n},()=>rand(40)),d=Array.from({length:n},()=>rand(20)),c=Array.from({length:n},()=>rand(3));
 const a=f.map((x,i)=>B*(1+c[i]+d[i]+R*x));
 let budget=B*h;
 const e=a.map(v=>{const k=rand(budget+1);budget-=k;return Math.max(0,v+k-rand(15))});
 const excess=e.map((v,i)=>Math.max(0,v-a[i]));
 assert(excess.reduce((x,y)=>x+y,0)<=B*h);
 for(let k=0;k<20;k++){
  let I=Array.from({length:n},(_,i)=>i).filter(()=>rand(2));
  assert(I.reduce((x,i)=>x+e[i],0)<=B*h+I.reduce((x,i)=>x+a[i],0));algebra++;
 }
 const bad=p.filter((v,i)=>4*excess[i]>v).reduce((x,y)=>x+y,0);assert(bad<=4*B*h);
 for(let i=0;i<n;i++)if(4*a[i]<=p[i]&&4*excess[i]<=p[i])assert(2*e[i]<=p[i]);
 weighted++;
}
console.log("Subset error budgets "+algebra+"; weighted exceptional length tests "+weighted);
// Graph helpers.
const add=(g,a,b)=>{if(!g.has(a))g.set(a,new Set);if(!g.has(b))g.set(b,new Set);g.get(a).add(b);g.get(b).add(a)};
function reach(g,a,cut){let S=new Set;if(cut.has(a))return S;S.add(a);let Q=[a];while(Q.length){for(let v of g.get(Q.pop())??[])if(!S.has(v)&&!cut.has(v)){S.add(v);Q.push(v)}}return S}
function checkPath(g,path){assert(new Set(path).size===path.length);for(let i=1;i<path.length;i++)assert(g.get(path[i-1]).has(path[i]))}
let regions=0,route=0;
for(let t=0;t<400;t++){
 const n=2+rand(10),g=new Map,B=new Set(["H0","H1"]),source=Array.from({length:n},(_,i)=>"p"+i);
 for(let j=1;j<n;j++)add(g,source[j-1],source[j]);
 const target=[],gates=[],access=[],W=[];
 for(let i=0;i<n;i++){
  let l=4+rand(18),C=Array.from({length:l},(_,j)=>"c"+i+"-"+j),gate="g"+i;target.push(C);gates.push(gate);
  for(let j=0;j<l;j++)add(g,C[j],C[(j+1)%l]);add(g,source[i],gate);add(g,gate,C[0]);access.push([source[i],gate,C[0]]);
  let j=1+rand(l-1);add(g,"H0",C[0]);add(g,"H1",C[j]);
  let arc=j>=l-j?C.slice(0,j+1):[C[0],...C.slice(j).reverse()];
  W.push(["H0",...arc,"H1"]);
 }
 const seen=new Set;
 for(let i=0;i<n;i++){
  checkPath(g,access[i]);
  let U=reach(g,target[i][0],new Set([...B,gates[i]]));
  assert(!source.some(v=>U.has(v)));assert(!target.some((C,j)=>j!==i&&C.some(v=>U.has(v))));
  assert([...U].every(v=>!seen.has(v)));for(let v of U)seen.add(v);
  checkPath(g,W[i]);assert(W[i].length-1>=target[i].length/2);assert(W[i].slice(1,-1).every(v=>U.has(v)));
  regions++;route++;
 }
}
console.log("Private rank-one physical regions "+regions+"; distinct-boundary longer-arc routes "+route);
// Two-contact case: build actual paths with target overlaps in reserved middle.
let two=0;
for(let t=0;t<500;t++){
 const len=40+rand(160),r=2+rand(8),g=new Map,P=Array.from({length:len+1},(_,i)=>"p"+i);
 for(let i=1;i<P.length;i++)add(g,P[i-1],P[i]);
 const a=r+1+rand(Math.floor((len-2*r-2)/2)),b=a+1+rand(len-r-a-1);
 const l=5+rand(12),C=Array.from({length:l},(_,i)=>"c"+i);
 // Add two selected direct accesses, sometimes replace by trivial target hits.
 let A=[P[a],C[0]],D=[P[b],C[2]];
 if(rand(2)){C[0]=P[a];A=[P[a]]}
 if(rand(2)){C[2]=P[b];D=[P[b]]}
 // Extra target sites on the middle P, possibly farther out than chosen starts.
 if(a>r+1&&rand(2))C[1]=P[a-1];
 if(b<len-r-1&&rand(2))C[3]=P[b+1];
 for(let i=0;i<l;i++)add(g,C[i],C[(i+1)%l]);
 if(A.length===2)add(g,...A);if(D.length===2)add(g,...D);
 const CS=new Set(C);
 let L=P.slice(0,a+1),M=P.slice(b).reverse();
 let hit=L.findIndex(v=>CS.has(v));L=hit>=0?L.slice(0,hit+1):L.concat(A.slice(1));
 hit=M.findIndex(v=>CS.has(v));M=hit>=0?M.slice(0,hit+1):M.concat(D.slice(1));
 assert(L.length-1>=r&&M.length-1>=r);assert(L.every(v=>!M.includes(v)));checkPath(g,L);checkPath(g,M);
 const x=C.indexOf(L.at(-1)),y=C.indexOf(M.at(-1));assert(x>=0&&y>=0&&x!==y);
 const cyc=(dir)=>{let out=[C[x]],i=x;while(i!==y){i=(i+dir+l)%l;out.push(C[i])}return out};
 let arc1=cyc(1),arc2=cyc(-1),arc=arc1.length>=arc2.length?arc1:arc2;
 let path=L.concat(arc.slice(1),M.slice(0,-1).reverse());checkPath(g,path);assert(path.length-1>=2*r+l/2);two++;
}
console.log("Two-contact end trimming, longer-arc simple path: "+two+" fixtures.");
console.log("Controls passed. Fixtures test geometry/algebra only, not dyadic-free minimal graphs.");
