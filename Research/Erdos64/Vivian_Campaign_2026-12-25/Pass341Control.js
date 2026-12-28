"use strict";
// Independent finite controls for disconnected exterior gap/price arithmetic.
const assert=(x,m)=>{if(!x)throw Error(m)};
const bits=x=>{let a=[];for(let i=0;x;i++,x>>>=1)if(x&1)a.push(i);return a};
const pop=x=>bits(x).length;
const gamma=(p,g)=>Math.max(0,Math.floor(3*Math.max(0,p+g-2)/2)-1);
let graphs={inputs:0,connected:0,squareFree:0,menus:0,gaps:0,siteDeficit:0,inducedFlips:0};
for(let n of [2,3,4,5,6]){
 let edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);
 for(let mask=0;mask<1<<edges.length;mask++){
  graphs.inputs++;if(pop(mask)<n-1)continue;const g=Array(n).fill(0);edges.forEach(([u,v],i)=>{if(mask>>i&1){g[u]|=1<<v;g[v]|=1<<u}});
  let cloud=1,todo=[0];while(todo.length){for(let v of bits(g[todo.pop()]&~cloud)){cloud|=1<<v;todo.push(v)}}if(cloud!==(1<<n)-1)continue;graphs.connected++;
  let ind=0,square=false;
  for(let U=0;U<1<<n;U++){let c=pop(U);if(c>=3&&bits(U).every(v=>pop(g[v]&U)===2)){
    let V=bits(U),r=V[0],z=1<<r,Q=[r];while(Q.length){for(let w of bits(g[Q.pop()]&U&~z)){z|=1<<w;Q.push(w)}}if(z===U)ind=Math.max(ind,c);
  }}
  // A noninduced square also disqualifies the site-deficit controls.
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(pop(g[i]&g[j])>=2)square=true;
  if(!square)graphs.squareFree++;
  for(let x=0;x<n;x++)for(let y=x+1;y<n;y++){
   const prices=new Set();function dfs(v,S,l){if(v===y){prices.add(l);return}for(let u of bits(g[v]&~S))dfs(u,S|1<<u,l+1)}
   dfs(x,1<<x,0);let A=[...prices].sort((a,b)=>a-b);assert(A.length>0,"no path");graphs.menus++;
   for(let i=1;i<A.length;i++){graphs.gaps++;assert(A[i]-A[i-1]<=ind-2,"gap exceeds induced circumference");graphs.inducedFlips++;}
   if(!square){let k=0;for(let v=0;v<n;v++)k+=Math.max(0,(v===x||v===y?2:3)-pop(g[v]));assert(A.at(-1)>=2*A[0]+1-Math.floor(3*k/2),"site margin");graphs.siteDeficit++;}
  }
 }
}
let algebra={cycles:0,paths:0,bandSums:0,smoothed:0,unsmoothed:0,actualMisses:0,largeGaps:0,intervalContradictions:0};
for(let P of [3,4]){
 let a=P===3?1:3,dp=[0,-Infinity,-Infinity];
 for(let k=1;k<=100;k++){
  let next=[-Infinity,-Infinity,-Infinity];for(let g=0;g<=2;g++)for(let h=0;h+g<=2;h++)for(let p=2;p<=P;p++)next[h+g]=Math.max(next[h+g],dp[h]+gamma(p,g));dp=next;
  assert(Math.max(...dp)<k*a+3,"cycle deficit cap");algebra.cycles++;
 }
}
for(let k=4;k<=1000;k++){const bound=k*3-(k-1)*gamma(4,0)-2*gamma(4,1)-2;assert(bound>=-2,"long terminal route");algebra.paths++}
for(let k=2;k<=100;k++){let S=new Set([0]);for(let i=0;i<k;i++){let T=new Set();for(let x of S)for(let y of [0,1,3,4])T.add(x+y);S=T}assert(S.size===4*k+1&&S.has(2*k)&&S.has(2*k-1),"four price fill");algebra.bandSums++}
let seed=341064;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
function hasPower(A){for(let x of A)if(x>=4&&Number.isInteger(Math.log2(x)))return true;return false}
function exact(l,u,menus){let A=new Set(Array.from({length:u-l+1},(_,i)=>l+i));for(let B of menus){let T=new Set();for(let x of A)for(let y of B)T.add(x+y);A=T;}return A}
function test(l,u,menus){
 let lo=l,hi=u,g=0;for(let B of menus){lo+=B[0];hi+=B.at(-1);for(let i=1;i<B.length;i++)g=Math.max(g,B[i]-B[i-1]);}
 const A=exact(l,u,menus),smooth=u-l>=g-1;if(smooth){assert(A.size===hi-lo+1,"not full interval");algebra.smoothed++}else algebra.unsmoothed++;
 if(!hasPower(A)){algebra.actualMisses++;if(2*lo-hi<=2&&lo>=3){assert(!smooth&&g>=u-l+2,"missing large gap");algebra.largeGaps++;} }
 if(smooth&&2*lo-hi<=2&&lo>=3){assert(hasPower(A),"strict gap violation");algebra.intervalContradictions++}
}
test(12,25,[[5,21]]);
for(let z=0;z<8000;z++){let k=1+rnd(5),l=0,u=0,menus=[];for(let i=0;i<k;i++){let a=1+rnd(4),x=1+rnd(20);l+=x;u+=2*x+a;let s=new Set();for(let j=0,m=1+rnd(5);j<m;j++)s.add(rnd(50));menus.push([...s].sort((a,b)=>a-b))}test(l,u,menus);}
console.log(JSON.stringify({graphs,algebra},null,2));
