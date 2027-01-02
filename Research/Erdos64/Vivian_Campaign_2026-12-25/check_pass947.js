// Pass947 two-class physical rail controls and geometric shift/damage accounting.
const assert=(b,m)=>{if(!b)throw Error(m)};
let seed=881;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
function bfs(g,S,goal,ok){let p=new Map(S.map(x=>[x,-1])),q=S.slice();for(let i=0;i<q.length;i++){let x=q[i];if(goal(x)){let a=[];while(x!==-1){a.push(x);x=p.get(x);}return a.reverse();}for(let y of g[x])if(ok(y)&&!p.has(y)){p.set(y,x);q.push(y);}}return null;}
let fixtures=0,children=0,pairs=0,stars=0,shiftCases=0,ledger=0;
for(let trial=0;trial<600;trial++){
 const A=[0,1],B=[2,3],n=9+rnd()%7,ordinary=Array.from({length:n-4},(_,i)=>i+4),g=Array.from({length:n},()=>new Set()),e=(a,b)=>{g[a].add(b);g[b].add(a);};
 for(let i=4;i<n-1;i++)e(i,i+1);
 e(0,4);e(2,5+rnd()%(n-5));e(1,4+rnd()%(n-4));e(3,4+rnd()%(n-4));
 for(let i=4;i<n;i++)for(let j=i+2;j<n;j++)if(rnd()%14===0)e(i,j);
 const J=bfs(g,A,x=>B.includes(x),x=>x>=4||B.includes(x)),t=J.length-1,Jset=new Set(J);fixtures++;
 for(let k=0;k<J.length;k++){
  const j=J[k],AA=new Set([...J.slice(0,k),...A.filter(x=>!Jset.has(x))]),BB=new Set([...J.slice(k+1),...B.filter(x=>!Jset.has(x))]);
  let free=new Set(ordinary.filter(v=>!Jset.has(v))),cand=[];
  while(free.size){let x=free.values().next().value,q=[x];free.delete(x);for(let i=0;i<q.length;i++)for(const v of g[q[i]])if(free.delete(v))q.push(v);
   const Z=new Set(q),lab=[...new Set(q.flatMap(x=>[...g[x]].filter(y=>AA.has(y)||BB.has(y))))],a=lab.filter(x=>AA.has(x)),b=lab.filter(x=>BB.has(x));
   if(a.length&&b.length)cand.push({Z,a,b,d:bfs(g,a,x=>b.includes(x),x=>Z.has(x)||b.includes(x)).length-1});}
  if(!cand.length||[...AA].some(a=>[...g[a]].some(b=>BB.has(b))))continue;
  const h=Math.min(...cand.map(q=>q.d));if(h<2)continue;
  const Q=bfs(g,A.filter(a=>a!==j),x=>B.includes(x)&&x!==j,x=>x!==j&&(x>=4||B.includes(x)));if(!Q)continue;
  const marks=Q.map((x,i)=>({x,i})).filter(({x})=>AA.has(x)||BB.has(x));let a,b;
  for(let i=1;i<marks.length;i++)if(AA.has(marks[i-1].x)&&BB.has(marks[i].x)){a=marks[i-1];b=marks[i];break;}
  assert(a&&b&&b.i-a.i>=h,"cross extraction");const Z=cand.find(q=>q.Z.has(Q[a.i+1]));assert(Z&&Z.Z.size<ordinary.length,"rank decrease");children++;
  for(const x of Z.Z){assert([...g[x]].every(y=>Z.Z.has(y)||Z.a.includes(y)||Z.b.includes(y)||y===j),"degree lost");stars++;}
  for(const a of Z.a)for(const b of Z.b){const aa=J.indexOf(a),bb=J.indexOf(b),u=aa<0?0:aa,v=bb<0?0:t-bb;assert(u+v<=t,"shift");shiftCases++;assert(bfs(g,[a],x=>x===b,x=>Z.Z.has(x)||x===b).length-1>=h,"new D");pairs++;}
 }
}
for(let t=1;t<200;t++)for(let s0=0;s0<7;s0++){
 let sum=0,z=0,t0=t;
 for(let i=0;i<8;i++){const e0=-s0+(rnd()%(2*s0+sum+1)),E0=Math.min(t0+e0-1,rnd()%t0),E=E0-e0,sigma=2*s0+sum;
  assert(E<t0,"reference debt");const h=4*t0-2*E+2*sigma,r=Math.floor(h/4),next=h-r+1;
  assert(h+2*sigma<=16*t0-2*E0+10*s0,"wide bound");
  sum+=t0;z+=h/10;t0=next;assert(sum<=2*t0&&z<=.4*t0,"cumulative ledger");ledger++;
 }
}
console.log(JSON.stringify({fixtures,children,pairs,stars,shiftCases,ledger}));