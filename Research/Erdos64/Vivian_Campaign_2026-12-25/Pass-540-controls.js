// Pass 540 synthetic graph/comparison checks.
let seed=5402026;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ck(b,m){if(!b)throw Error(m)}
function adj(n,E){let a=Array.from({length:n},()=>[]);for(let[u,v]of E){a[u].push(v);a[v].push(u)}return a}
function paths(A,s,t){let out=[];function go(p,mask){let v=p.at(-1);if(v===t){out.push(p);return;}for(let u of A[v])if(!(mask&(1<<u)))go([...p,u],mask|(1<<u))}go([s],1<<s);return out}
function cyc(A){let lens=new Set,cycles=[];for(let s=0;s<A.length;s++){function go(p,mask){let v=p.at(-1);for(let u of A[v]){if(u===s&&p.length>=3&&p[1]<p.at(-1)){lens.add(p.length);cycles.push(p)}else if(u>s&&!(mask&(1<<u)))go([...p,u],mask|(1<<u))}}go([s],1<<s)}return {lens,cycles}}
function V(A,e,g){let S=new Set;for(let y=0;y<2;y++)for(let P of paths(A,e[0],g[y]))for(let Q of paths(A,e[1],g[1-y]))if(P.every(v=>!Q.includes(v)))S.add(P.length+Q.length-2);return S}
function quotient(n,E,map,adds=[]){let key=new Map;for(let [a,b]of E){let u=map[a],v=map[b];if(u!==v)key.set([Math.min(u,v),Math.max(u,v)].join(),[u,v])}for(let [u,v]of adds){ck(u!==v,"loop");key.set([Math.min(u,v),Math.max(u,v)].join(),[u,v])}return adj(n,[...key.values()])}
let num=0,opCases=0,sameCases=0,evenCycles=0,capCases=0,capCycles=0,filterCases=0,pathCounts=0,degreeCases=0;
for(let z=0;z<450;z++){
 let E=[];for(let i=0;i<4;i++)for(let j=4;j<8;j++)if(rand(10)<5)E.push([i,j]);
 let A=adj(8,E),orig=cyc(A).lens,ports=[0,4,1,5];if(!A[0].includes(4)&&!A[1].includes(5)){
  let v=V(A,[0,4],[1,5]);let map=[0,1,2,3,0,1,6,7];let Q=quotient(8,E,map);
  for(let d of cyc(Q).lens)if(d%2===0){ck(orig.has(d)||v.has(d),"two merges");evenCycles++}
  let map2=[0,1,2,3,0,5,6,7];let Q2=quotient(9,E,map2,[[1,8],[8,5]]);
  for(let d of cyc(Q2).lens)if(d%2===0){ck(orig.has(d)||v.has(d-2),"merge and spacer");evenCycles++}
  opCases++;
 }
 let v=V(A,[0,1],[4,5]);let Q=quotient(8,E,[0,1,2,3,4,5,6,7],[[0,1],[4,5]]);
 for(let d of cyc(Q).lens)if(d%2===0){ck(orig.has(d)||v.has(d-2),"two new edges");evenCycles++}sameCases++;
 if(A[0].filter(v=>A[1].includes(v)).length<=1){let M=quotient(8,E,[0,0,2,3,4,5,6,7],[[4,5]]);let pp=new Set(paths(A,0,1).map(p=>p.length-1));for(let d of cyc(M).lens)if(d%2===0){ck(orig.has(d)||pp.has(d),"individual merge");capCycles++}capCases++}
 num++;
}
for(let z=0;z<250;z++){
 let E=[];for(let i=0;i<6;i++)for(let j=6;j<12;j++)if(rand(5)<2){let A=adj(12,[...E,[i,j]]),cs=cyc(A).lens;if(!cs.has(4)&&!cs.has(8))E.push([i,j])}
 let A=adj(12,E);
 for(let side=0;side<2;side++){
  let central=Array.from({length:6},(_,i)=>i+6*side),exact=0,lift=0,upper=0;
  for(let z of central)for(let i=0;i<A[z].length;i++)for(let j=i+1;j<A[z].length;j++)exact+=(A[A[z][i]].length-1)*(A[A[z][j]].length-1);
  for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){let x=central[i],y=central[j],k=paths(A,x,y).filter(p=>p.length===5).length,cap=Math.max(0,...[...A[x],...A[y]].map(p=>A[p].length-1));ck(k<=cap,"path cap");lift+=k;upper+=cap}
  ck(lift===exact&&exact<=upper,"exact count");pathCounts++;
 }filterCases++;
}
for(let x of [0,2,4])for(let a=6;a<=60;a++)for(let t=1;t<=4;t++)for(let EA=t;EA<=20;EA++){
 let y=4-x,b=a+1-x/2,EB=EA+1-x/2,DA=3*t+EA;
 if(EB<0||a-t-x-EB-3<0)continue;let d=(b-1)-(a-t-x-EB-3);ck(d===DA-2*t+4,"dimension identity");degreeCases++;
}
let profiles=[];function bin(n){return n*(n-1)/2}
for(let x of [0,2,4])for(let t=1;t<=3;t++){
 let u=t+1-x/2;if(u<1||u>3)continue;let y=4-x;
 for(let a=1;a<=100;a++){let b=a+1-x/2;if(a<x+t+4*u||b<y+u+4*t)continue;
 if(12*a-8*x+12*t+16*u-10*y<=3*bin(a)-bin(a-4*u)&&12*b-8*y+12*u+16*t-10*x<=3*bin(b)-bin(b-4*t)){profiles.push([x,t,u,a,b,a+b]);break}}
}
console.log(JSON.stringify({num,opCases,sameCases,evenCycles,capCases,capCycles,filterCases,pathCounts,degreeCases,profiles,result:"PASS"}));