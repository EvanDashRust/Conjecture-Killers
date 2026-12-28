// Pass 367 independent finite controls. Run: node Pass367Control.js
"use strict";
function ok(x,m){if(!x)throw Error(m);}
function hit(l,u){for(let p=4;p<=u;p*=2)if(p>=l)return true;return false;}
let seed=367;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
let menuCases=0, intervalValues=0, resourceSteps=0, exceptions=0, actualAvoiding=0, budgetChecks=0, noExcChecks=0;
for(let trial=0;trial<1600;trial++){
 let R=1+rnd(5), W0=10+rnd(51), D=2**(7+rnd(4)), m=D+1+rnd(D-W0-1), u=m+W0, h=2*D-u;
 let menus=[];
 for(let j=0,n=1+rnd(4);j<n;j++){
  let l=2+rnd(W0-2), d=1+rnd(l), g=1+rnd(d), P=[d],x=d;
  while(x<l){x=Math.min(l,x+1+rnd(Math.max(1,Math.min(R*x,10))));P.push(x);}
  for(x=l+1;x<=2*l+1;x++)P.push(x);
  x=P.at(-1);
  for(let z=0,nTail=rnd(7);z<nTail;z++){x+=1+rnd(Math.min(R*x,100));P.push(x);}
  for(let k=1;k<P.length;k++)ok(P[k]-P[k-1]<=R*P[k-1],"bounded relative gap");
  let A=[...new Set([0,...P.map(p=>p-g)])].sort((a,b)=>a-b);
  menus.push({l,d,g,P,A,canonical:2*l+1-g});
 }
 let all=new Set(Array.from({length:W0+1},(_,i)=>m+i)),width=W0,E=0,paid=0,fullPaid=0,canon=0;
 for(let {l,d,g,P,A,canonical} of menus){
  let z=A.findIndex((a,i)=>i>0&&a-A[i-1]>width+1);
  let gain;
  if(z<0){gain=A.at(-1);fullPaid+=gain;}
  else{
   E++;exceptions++;
   let x=A[z-1]+g;ok(x>width/R,"raw gap lower bound");
   let prefix=A[z-1];
   gain=Math.max(prefix,canonical);
   ok(gain>width/(2*R),"exception fractional gain");
  }
  ok(gain>=canonical,"canonical retained");
  canon+=canonical;paid+=gain;width+=gain;
  let next=new Set();for(let a of all)for(let b of A)next.add(a+b);all=next;
  for(let a=m;a<=m+width;a++){ok(all.has(a),"claimed interval not in exact sum");intervalValues++;}
  resourceSteps++;
 }
 const avoid=[...all].every(a=>a<4||!Number.isInteger(Math.log2(a)));
 if(avoid){
  actualAvoiding++;ok(paid<=h-1 && fullPaid<=h-1 && canon<=h-1,"headroom");
  let limit=Math.log((W0+h-1)/W0)/Math.log1p(1/(2*R));ok(E<=limit+1e-10,"exception clock");
  budgetChecks++;
  if(h-1<=W0/(2*R)){ok(E===0,"small phase no exception");noExcChecks++;}
 }
 if(hit(m,m+width))ok(!avoid,"dyadic in filled interval");
 menuCases++;
}
// Independently enumerate small restored simple 3-connected skeletons.
function comps(adj,skipMask=0){
 let n=adj.length, seen=skipMask, out=[];
 for(let i=0;i<n;i++)if(!(seen>>i&1)){
  let mask=0,st=[i];seen|=1<<i;
  while(st.length){let v=st.pop();mask|=1<<v;let nb=adj[v]&~seen;while(nb){let bit=nb&-nb,j=31-Math.clz32(bit);nb-=bit;seen|=bit;st.push(j);}}
  out.push(mask);
 }
 return out;
}
function blocks(adj){
 let n=adj.length,disc=Array(n).fill(-1),low=Array(n).fill(-1),time=0,stack=[],out=[];
 function dfs(u,p){
  disc[u]=low[u]=time++;
  for(let v=0;v<n;v++)if(adj[u]>>v&1){
   if(disc[v]<0){stack.push([u,v]);dfs(v,u);low[u]=Math.min(low[u],low[v]);
    if(low[v]>=disc[u]){let b=[],a;do{a=stack.pop();b.push(a);}while(a[0]!==u||a[1]!==v);out.push(b);}
   }else if(v!==p&&disc[v]<disc[u]){stack.push([u,v]);low[u]=Math.min(low[u],disc[v]);}
  }
 }
 dfs(0,-1);return out;
}
let skeletons=0,omissions=0,cutChecks=0,shapes={};
for(let n=4;n<=6;n++){
 let pairs=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)pairs.push([a,b]);
 for(let mask=0;mask<(1<<pairs.length);mask++){
  let adj=Array(n).fill(0),E=[];
  for(let i=0;i<pairs.length;i++)if(mask>>i&1){let [a,b]=pairs[i];adj[a]|=1<<b;adj[b]|=1<<a;E.push([a,b]);}
  if(adj.some(a=>{let k=0;while(a){a&=a-1;k++;}return k<3;}))continue;
  let good=true;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(comps(adj,(1<<a)|(1<<b)).length!==1)good=false;
  if(!good)continue;skeletons++;
  for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++){
   let [a,b]=E[i],[c,d]=E[j],K=adj.slice();
   K[a]^=1<<b;K[b]^=1<<a;K[c]^=1<<d;K[d]^=1<<c;
   ok(comps(K).length===1,"two-edge omission connected");
   const bl=blocks(K),bridges=bl.filter(x=>x.length===1).length,large=bl.length-bridges;
   ok(bridges<=1 && large>=1 && large<=2,"block-chain counts");
   let shape=large+" nonbridge "+bridges+" bridge";shapes[shape]=(shapes[shape]||0)+1;
   for(let z=0;z<n;z++){
    let cc=comps(K,1<<z);if(cc.length===1)continue;
    ok(cc.length===2&&![a,b,c,d].includes(z),"cut not omitted ends, two sides");
    ok(cc.every(s=>Boolean(s>>a&1)!==Boolean(s>>b&1)&&Boolean(s>>c&1)!==Boolean(s>>d&1)),"both omitted edges cross");
    cutChecks++;
   }
   omissions++;
  }
 }
}
console.log(JSON.stringify({menuCases,resourceSteps,intervalValues,exceptions,actualAvoiding,budgetChecks,noExcChecks,skeletons,unorderedOmissions:omissions,cutChecks,shapes},null,2));
