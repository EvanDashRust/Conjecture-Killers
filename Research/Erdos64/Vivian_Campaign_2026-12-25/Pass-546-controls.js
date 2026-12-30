// Pass 546 finite controls: companion matching and price-mesh arithmetic.
'use strict';let seed=5462026;
const rng=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n},ok=(x,m)=>{if(!x)throw Error(m)};
const S={systems:0,goodContacts:0,matchedPairs:0,sharedNeighborChecks:0,billChecks:0,deficitChecks:0};
for(let t=0;t<3000;t++){
 const n=20+rng(200),x=[],p=[],y=[],L=20*n;
 for(let i=0;i<n;i++){x.push((i?x[i-1]:0)+1+rng(8));p.push(8+rng(100000));y.push(rng(3+rng(12)))}
 const f=p=>Math.log2(2+p)**2,dist=(i,j)=>Math.min(Math.abs(x[i]-x[j]),L-Math.abs(x[i]-x[j]));
 const adj=(i,j)=>y[i]===y[j]&&dist(i,j)<=200*f(Math.max(p[i],p[j]));
 let nxt=Array(n).fill(-1);
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j&&y[i]===y[j]&&p[j]>=p[i]&&dist(i,j)<=100*f(p[i])){nxt[i]=j;break}
 let mt=Array(n).fill(-1),k=0;for(let i=0;i<n;i++)if(mt[i]<0)for(let j=i+1;j<n;j++)if(mt[j]<0&&adj(i,j)){mt[i]=j;mt[j]=i;k++;break}
 let seen=new Set(),good=0;
 for(let i=0;i<n;i++)if(nxt[i]>=0){good++;if(mt[i]<0){let v=nxt[i];ok(mt[v]>=0,"maximality");ok(!seen.has(v),"shared neighbor collision");seen.add(v);S.sharedNeighborChecks++}}
 ok(good<=4*k,"matching fraction");S.systems++;S.goodContacts+=good;S.matchedPairs+=k;
}
for(let i=0;i<50000;i++){
 let p=1000+rng(10000000),d=rng(Math.floor(p/20)+1),q=rng(Math.floor(p/20)+1),g=rng(Math.floor(p/100)+1),H=1+rng(Math.floor(p/100)+1),delta=.25,E=Math.ceil(12*H/delta);
 let W=2*g+4*E+rng(1000);if(W<=p&&p-2*d-q>3*E){let V=Math.floor(W/2),lo=V+E,hi=W-E;ok(hi-lo>=g,"mesh width");ok(p-2*d-q-3*E>0,"surplus");S.billChecks++}
 let u=1+rng(1000),v=1+rng(1000),debt=rng(Math.min(u+v,100)+1),t=rng(debt+1),a=u,b=v,qscore=a+b-debt;
 // Both proper-ear comparisons t+qpos<=a, t+qscore-qpos<=b imply t<=debt/2.
 let pos=rng(qscore+1);if(t+pos<=a&&t+qscore-pos<=b){ok(2*t<=debt&&pos>=a-debt+t&&pos<=a-t,"deficit window");S.deficitChecks++}
}
console.log(JSON.stringify(S,null,2));