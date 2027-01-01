// Deterministic synthetic controls for Pass 824. Not a graph census.
'use strict';
let seed=8242027;
const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
function check(ok,msg){if(!ok)throw Error(msg)}
function graph(n,edges){const a=Array.from({length:n},()=>new Set());for(const [x,y] of edges)if(x!==y){a[x].add(y);a[y].add(x)}return a}
function paths(a,s,t){let all=[];function dfs(p,vis){let x=p.at(-1);if(x===t){all.push(p.slice());return}for(let y of a[x])if(!vis.has(y)){vis.add(y);p.push(y);dfs(p,vis);p.pop();vis.delete(y)}}dfs([s],new Set([s]));return all}
function exchange(P,Q){let i=0,j=0;while(i+1<Math.min(P.length,Q.length)&&P[i+1]===Q[i+1])i++;while(j+1<Math.min(P.length-i,Q.length-i)&&P[P.length-j-2]===Q[Q.length-j-2])j++;let U=P.slice(i,P.length-j),V=Q.slice(i,Q.length-j);if(U.length<2||V.length<2||U[0]!==V[0]||U.at(-1)!==V.at(-1))return null;const set=new Set(U.slice(1,-1));if(V.slice(1,-1).some(x=>set.has(x)))return null;return {U,V,prefix:P.slice(0,i),suffix:P.slice(P.length-j),M:U.length+V.length-2}}
function bfs(a,s,forbid){let d=new Map([[s,0]]),q=[s];for(let i=0;i<q.length;i++)for(let v of a[q[i]])if(!forbid.has(v)&&!d.has(v)){d.set(v,d.get(q[i])+1);q.push(v)}return d}



let hosts=0,top=0,compatibleBodies=0,exactPairs=0,crossExclusions=0,triples=0,goodMiddle=0,physicalPairs=0,fanVolume=0,singleTripods=0;
function choose(a,s,t,lo,hi){let ps=paths(a,s,t),best=null;for(const P of ps)if(P.length-1<=lo)for(const Q of ps)if(Q.length-1>=hi){let z=exchange(P,Q);if(!z)continue;let c=z.prefix.length+z.suffix.length;if(!best||z.M<best.M||(z.M===best.M&&c<best.c))best={...z,c,P,Q};}return best}
function components(a,ban){let seen=new Set(ban),cs=[];for(let i=0;i<a.length;i++)if(!seen.has(i)){let q=[i];seen.add(i);for(let j=0;j<q.length;j++)for(let v of a[q[j]])if(!seen.has(v)){seen.add(v);q.push(v)}cs.push(q)}return cs}
function bodyPaths(a,Z,u,v){let out=[],B=new Set(Z);function go(p,vis){for(let y of a[p.at(-1)])if(!vis.has(y)){if(y===v&&p.length>1){out.push([...p,y]);continue}if(!B.has(y))continue;vis.add(y);p.push(y);go(p,vis);p.pop();vis.delete(y)}}go([u],new Set([u]));return out}
function test(a,s,t){hosts++;let ps=paths(a,s,t),lens=[...new Set(ps.map(p=>p.length-1))].sort((a,b)=>a-b);if(lens.length<2||lens.at(-1)-lens.at(-2)<2)return;let hi=lens.at(-1),lo=lens.at(-2),g=hi-lo,z=choose(a,s,t,lo,hi);top++;let U=z.U,V=z.V,l=U.length-1,L=V.length-1,delta=lo-(z.P.length-1),D=Math.floor(delta/2),C=[...U,...V.slice(1,-1).reverse()],Bset=new Set(C),F=new Set([...z.prefix,...z.suffix]),vs=new Map(V.map((v,i)=>[v,i])),us=new Set(U.slice(1,-1)),good=new Map();
for(let Z of components(a,Bset)){if(Z.some(v=>F.has(v)))continue;let B=[...new Set(Z.flatMap(v=>[...a[v]].filter(x=>Bset.has(x))))];if(B.length<2)continue;compatibleBodies++;let VC=B.filter(v=>vs.has(v)).map(v=>vs.get(v)).sort((a,b)=>a-b);if(VC.some(j=>j>0&&j<L)){crossExclusions++;check(!B.some(v=>us.has(v)),'top cross body linked tracks');}
for(let i=0;i<VC.length;i++)for(let j=i+1;j<VC.length;j++){let s=VC[j]-VC[i],paths=bodyPaths(a,Z,V[VC[i]],V[VC[j]]);check(paths.length>0,'no clean path');if(2*s<2*L-delta){exactPairs++;check(paths.every(p=>p.length-1===s),'rigid short span')}}
for(let i=0;i<VC.length;i++)for(let j=i+1;j<VC.length;j++)for(let k=j+1;k<VC.length;k++){triples++;check(2*(VC[k]-VC[i])>=2*L-delta,'triple span too short')}
if(VC.length>=3){let mid=VC.filter(j=>D<j&&j<L-D);check(mid.length===0,'middle tripod contradicts minimum crossing');if(mid.length){let j=mid[0],a0=VC[0],b0=VC.at(-1);check(a0<=D&&b0>=L-D,'extreme contacts missing');check(j>=1+Math.ceil(g/2)&&L-j>=1+Math.ceil(g/2),'early-middle body');let p=bodyPaths(a,Z,V[a0],V[j])[0];check(p.length-1===j-a0,'left path length');good.set(j,{a:a0,p,Z});}}
}
let sites=[...good.keys()].sort((a,b)=>a-b);goodMiddle+=sites.length;check(sites.length<=1,'backtracking exceeds top price');
for(let i=0;i<sites.length;i++)for(let j=i+1;j<sites.length;j++){let r=good.get(sites[i]),q=good.get(sites[j]);check(r.Z!==q.Z,'same component for two middle');let seq=[...r.p.slice().reverse(),...V.slice(Math.min(r.a,q.a),Math.max(r.a,q.a)+1).filter(v=>v!==V[r.a]&&v!==V[q.a])];let cycLen=(r.p.length-1)+(q.p.length-1)+Math.abs(r.a-q.a)+(sites[j]-sites[i]);check(cycLen===2*(sites[j]-Math.min(r.a,q.a)),'pair cycle price');check(!r.p.slice(1,-1).some(v=>q.p.slice(1,-1).includes(v)),'pair paths shared interior');physicalPairs++;}
if(sites.length)fanVolume+=sites.length;
}
for(let n=5;n<=10;n++)for(let trial=0;trial<100;trial++){let es=[];for(let i=1;i<n;i++)es.push([i,rand(i)]);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(100)<16)es.push([i,j]);let s=rand(n),t=rand(n-1);if(t>=s)t++;test(graph(n,es),s,t)}
// Real long V with multiple tripod bodies. Some fixtures contain dyadic cycles;
// only the structural cycle identity is tested here.
for(let l=5;l<=11;l+=2)for(let diff=2;diff<=8;diff+=2){let L=l+diff,M=l+L,n=M,es=[];for(let i=0;i<M;i++)es.push([i,(i+1)%M]);for(let j=diff/2+1;j<=diff/2+1;j++){let v=M-j,z=n++;for(let [u,arm] of [[0,j-diff/2],[v,diff/2],[l,L-j-diff/2]]){let prev=u;for(let k=1;k<arm;k++){es.push([prev,n]);prev=n++}es.push([prev,z])}}let a=graph(n,es);let pp=paths(a,0,l),lens=[...new Set(pp.map(p=>p.length-1))].sort((x,y)=>x-y);check(lens.at(-1)===L,'single tripod top price');let best=choose(a,0,l,lens.at(-2),L);check(best.M<M,'single eligible tripod should force smaller crossing');singleTripods++;test(a,0,l)}
let twoTripods=0;for(let l=5;l<=11;l+=2)for(let diff=2;diff<=8;diff+=2){let L=l+diff,M=l+L,n=M,es=[];for(let i=0;i<M;i++)es.push([i,(i+1)%M]);for(let j=diff/2+1;j<=diff/2+2;j++){let v=M-j,z=n++;for(let [u,arm] of [[0,j-diff/2],[v,diff/2],[l,L-j-diff/2]]){let prev=u;for(let k=1;k<arm;k++){es.push([prev,n]);prev=n++}es.push([prev,z])}}let a=graph(n,es);check(Math.max(...paths(a,0,l).map(p=>p.length-1))>=L+2,'two independent tripods should force longer route');twoTripods++}
console.log(JSON.stringify({hosts,top,compatibleBodies,exactPairs,crossExclusions,triples,goodMiddle,physicalPairs,fanVolume,singleTripods,twoTripods}));
