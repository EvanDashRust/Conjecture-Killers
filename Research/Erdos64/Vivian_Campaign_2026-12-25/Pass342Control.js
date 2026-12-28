"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=342064;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
const pc=x=>{let q=0;while(x){x&=x-1;q++}return q};
const stats={graphs:0,quotientEvenSets:0,activeEdges:0,inactiveEdges:0,loopSeparated:0,componentTests:0,signedAverages:0};
for(let trial=0;trial<2500;trial++){
 const n=3+rnd(8),E=[],seen=new Set();
 function add(u,v){if(u===v)return;if(u>v)[u,v]=[v,u];let s=u*n+v;if(seen.has(s))return;seen.add(s);E.push({u,v,w:rnd(3)?1:-(1+rnd(4)),selected:rnd(3)===0});}
 for(let v=1;v<n;v++)add(v,rnd(v));for(let j=0;j<rnd(12)+2;j++)add(rnd(n),rnd(n));
 const F=E.filter(e=>e.selected&&e.w<0),L=E.filter(e=>!F.includes(e));if(!F.length)continue;
 const c=Array(n).fill(-1),adj=Array.from({length:n},()=>[]),T=[];
 L.forEach((e,i)=>{adj[e.u].push([e.v,i]);adj[e.v].push([e.u,i])});
 let q=0;for(let r=0;r<n;r++)if(c[r]<0){c[r]=q;let Q=[r];while(Q.length){let v=Q.pop();for(let [x,i] of adj[v])if(c[x]<0){c[x]=q;T.push(L[i]);Q.push(x)}}q++}
 const A=Array.from({length:n},()=>[]);T.forEach((e,i)=>{A[e.u].push([e.v,i]);A[e.v].push([e.u,i]);});
 let active=Array(T.length).fill(0),count=0,sum=0,selectedCounts=Array(F.length).fill(0);
 const sides=T.map((e,i)=>{const S=new Set([e.u]),todo=[e.u];while(todo.length)for(const [v,j] of A[todo.pop()])if(j!==i&&!S.has(v)){S.add(v);todo.push(v)}return S;});
 for(let mask=0;mask<1<<F.length;mask++){
  let at=Array(n).fill(0),par=Array(q).fill(0),value=0;for(let j=0;j<F.length;j++)if(mask>>j&1){const e=F[j];at[e.u]^=1;at[e.v]^=1;par[c[e.u]]^=1;par[c[e.v]]^=1;value+=e.w;}if(par.some(Boolean))continue;
  count++;stats.quotientEvenSets++;for(let j=0;j<F.length;j++)if(mask>>j&1)selectedCounts[j]++;
  let check=at.slice();
  for(let j=0;j<T.length;j++){let v=0;for(let x of sides[j])v^=at[x];if(v){active[j]++;value+=T[j].w;check[T[j].u]^=1;check[T[j].v]^=1;}}
  assert(check.every(x=>x===0),"lift even");sum+=value;
 }
 let rhs=0;for(let j=0;j<F.length;j++){assert(selectedCounts[j]===0||selectedCounts[j]*2===count,"uniform quotient edge");if(selectedCounts[j])rhs+=F[j].w;}
 for(let j=0;j<T.length;j++){
  assert(active[j]===0||active[j]*2===count,"uniform tree edge");
  const e=T[j],v=c[e.u],S=sides[j],comp=Array(q).fill(-1);comp[v]=-2;let k=0;for(let u=0;u<q;u++)if(comp[u]===-1){comp[u]=k;let todo=[u];while(todo.length){let z=todo.pop();for(let f of F){let a=c[f.u],b=c[f.v],w=a===z?b:b===z?a:-1;if(w>=0&&comp[w]===-1){comp[w]=k;todo.push(w)}}}k++}
  let labels=Array(k).fill(0),loop=false;for(let f of F){let a=c[f.u],b=c[f.v];if(a===v&&b===v){if(S.has(f.u)!==S.has(f.v))loop=true;}else if(a===v)labels[comp[b]]|=S.has(f.u)?1:2;else if(b===v)labels[comp[a]]|=S.has(f.v)?1:2;}
  assert(Boolean(active[j])===(loop||labels.includes(3)),"active cut characterization");stats.componentTests++;
  if(active[j]){stats.activeEdges++;rhs+=e.w;}else stats.inactiveEdges++;if(loop)stats.loopSeparated++;
 }
 assert(2*sum===count*rhs,"exact mean identity");stats.signedAverages++;stats.graphs++;
}
let arithmetic={bounds:0};
for(let K=2;K<=50;K++)for(let k=1;k<=50;k++){
 let a=3*K-3,base=3*K-4;assert(k*a+3>k*base+3,"socket deficit margin");
 for(let p=2;p<=K;p++)for(let g=0;g<=2;g++){const gamma=Math.max(0,Math.floor(3*(2*p+g-2)/2)-1);assert(gamma<=base+Math.floor(3*g/2),"socket deficit");arithmetic.bounds++;}
}
console.log(JSON.stringify({stats,arithmetic},null,2));