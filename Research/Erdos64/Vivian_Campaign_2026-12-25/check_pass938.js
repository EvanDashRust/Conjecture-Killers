// Pass938 finite connector/connected closure accounting.
const assert=(b,m)=>{if(!b)throw Error(m)};
let connectors=0,blocks=0,steps=0,minimum=0,seed=817;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
// Every spanning-tree connector has price 8 or 13; nearer endpoint <=6.
for(const a of [0,8,13])for(const b of [0,8,13])for(let x=0;x<=a;x++)for(let y=0;y<=b;y++){
 const d=Math.min(x,a-x)+Math.min(y,b-y);assert(d+1<=13&&d+2<=14&&d+2<=20,"cluster separation price");connectors++;
}
function blockCount(g){
 let clock=0,ans=0,stack=[],tin=Array(g.length).fill(-1),low=[];
 function f(u,p){tin[u]=low[u]=clock++;
  for(const v of g[u])if(v!==p){if(tin[v]<0){stack.push([u,v]);f(v,u);low[u]=Math.min(low[u],low[v]);if(low[v]>=tin[u]){let q;do{q=stack.pop();assert(q,"edge stack underflow");}while(q[0]!==u||q[1]!==v);ans++;}}
   else if(tin[v]<tin[u]){stack.push([u,v]);low[u]=Math.min(low[u],tin[v]);}}
 }
 f(0,-1);assert(tin.every(x=>x>=0)&&stack.length===0,"connected blocks");return ans;
}
for(let t=0;t<500;t++){
 let g=[],k=2+rnd()%5;
 function vertex(){g.push(new Set());return g.length-1;}function edge(a,b){g[a].add(b);g[b].add(a);}
 // tree of cycles, optionally connected by a bridge (minimum internal degree 2).
 let last=-1;
 for(let j=0;j<k;j++){const n=3+rnd()%5,a=vertex(),v=[a];for(let i=1;i<n;i++)v.push(vertex());for(let i=0;i<n;i++)edge(v[i],v[(i+1)%n]);if(last>=0)edge(last,a);last=a;}
 assert(g.every(a=>a.size>=2),"base minimum");minimum++;let b=blockCount(g);assert(b===2*k-1,"base block tree");blocks++;
 for(let i=0;i<20;i++){const n=g.length,v=vertex(),a=rnd()%n;let z=rnd()%n;while(z===a)z=rnd()%n;edge(v,a);edge(v,z);if(rnd()%3===0)edge(v,rnd()%n);
  const b2=blockCount(g);assert(b2<=b&&g.every(a=>a.size>=2),"extension block or degree");b=b2;steps++;}
}
let K=1n,p=1n;for(let i=0;i<127;i++){K+=6n*p;p*=5n;}const Kbase=24n*K,q=Kbase*(Kbase-1n)/2n;
console.log(JSON.stringify({connectors,blocks,steps,minimum,Kbase:Kbase.toString(),q:q.toString()}));