// Pass 827 synthetic nearest-anchor cut controls; no conjecture census.
'use strict';
let seed=8272027;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
const ck=(b,m)=>{if(!b)throw Error(m)};
let hosts=0,cuts=0,anchorEdges=0,kept=0,exposed=0,stripEdges=0,bands=0;
for(let trial=0;trial<300;trial++){let M=40+rnd(80),x=0,y=10+rnd(M-20),n=M,es=[],F=new Set();
const dc=(a,b)=>Math.min(Math.abs(a-b),M-Math.abs(a-b));
const dd=a=>Math.min(dc(a,x),dc(a,y));
for(let i=0;i<M;i++)es.push([i,(i+1)%M]);
for(let i=0;i<M;i++){let prev=i;for(let j=0;j<rnd(5);j++){es.push([prev,n]);prev=n++}}
for(let j=0;j<M/3;j++){let a=rnd(M),b=(a+1+rnd(5))%M,len=dc(a,b)+rnd(4),prev=a;for(let k=1;k<len;k++){es.push([prev,n]);prev=n++}es.push([prev,b]);}
let jn=n,adj=Array.from({length:jn},()=>new Set());for(let [a,b] of es){adj[a].add(b);adj[b].add(a)}
let anchor=Array(jn).fill(-1),d=Array(jn).fill(Infinity),q=[];for(let a=0;a<M;a++){anchor[a]=a;d[a]=0;q.push(a)}
for(let i=0;i<q.length;i++)for(let b of adj[q[i]])if(!Number.isFinite(d[b])){d[b]=d[q[i]]+1;anchor[b]=anchor[q[i]];q.push(b)}
let hmax=1+rnd(8);for(let end of [x,y]){let prev=end;for(let h=1;h<=hmax;h++){let f=n++;F.add(f);es.push([prev,f]);prev=f;for(let v=0;v<jn;v++)if(rnd(100)<5&&dc(anchor[v],end)<=h+d[v]+1){es.push([f,v]);stripEdges++;}}}
let all=Array.from({length:n},()=>new Set());for(let [a,b] of es){all[a].add(b);all[b].add(a)}
hosts++;
for(let K=1;K<=5;K++){for(let a=0;a<jn;a++)if(d[a]<=K)for(let b of adj[a])if(d[b]<=K){anchorEdges++;ck(dc(anchor[a],anchor[b])<=2*K+1,'anchor metric');}
for(let r=1;r<=K;r++)for(let t=hmax+K+1;t<=hmax+K+7;t++){cuts++;let Y=new Set();for(let v=0;v<M;v++)Y.add(v);for(let v=M;v<jn;v++)if(d[v]<=r&&dd(anchor[v])>t)Y.add(v);
let layer=0,band=0,near=0,loss=0;for(let v=0;v<jn;v++){if(d[v]===r)layer++;if(d[v]<=K&&dd(anchor[v])>t&&dd(anchor[v])<=t+2*K+1)band++;if(v<M&&dd(v)<=t+2)near++}
for(let v of Y){if(v>=M)kept++;if([...all[v]].some(w=>!Y.has(w))){loss++;exposed++;if(v<M)ck(dd(v)<=t+2,'unpaid C exposure');else ck(d[v]===r||(dd(anchor[v])>t&&dd(anchor[v])<=t+2*K+1),'unpaid interior exposure');}}
bands+=band;ck(loss<=layer+band+near,'total exposure bill');}}}
console.log(JSON.stringify({hosts,cuts,anchorEdges,kept,exposed,stripEdges,bands}));
