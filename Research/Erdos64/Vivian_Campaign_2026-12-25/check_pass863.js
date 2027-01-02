"use strict";
function ok(x){if(!x)throw Error("assert")}
let rng=8;function rnd(n){rng=(Math.imul(1664525,rng)+1013904223)>>>0;return rng%n}
function add(A){A.push(new Set);return A.length-1}
function edge(A,x,y){A[x].add(y);A[y].add(x)}
function path(A,x,y,n){let p=[x];for(let i=1;i<n;i++)p.push(add(A));p.push(y);for(let i=1;i<p.length;i++)edge(A,p[i-1],p[i]);return p}
function bfs(A,x){let ds=Array(A.length).fill(Infinity),q=[x];ds[x]=0;for(let i=0;i<q.length;i++)for(let w of A[q[i]])if(ds[w]===Infinity){ds[w]=ds[q[i]]+1;q.push(w)}return ds}
function proper(A,x,y,B){let lo=Infinity,hi=-Infinity;function f(v,seen,n){if(v===y){lo=Math.min(lo,n);hi=Math.max(hi,n);return}for(let w of A[v])if(!seen.has(w)&&(!B.has(w)||w===y)){seen.add(w);f(w,seen,n+1);seen.delete(w)}}f(x,new Set([x]),0);return [lo,hi]}
let fixtures=0,selected=0,priceChecks=0,deepChecks=0,fanChecks=0,spanChecks=0;
for(let it=0;it<3000;it++){
 let d=8+rnd(15),L=1+rnd(4),K=1+rnd(5),A=Array.from({length:d+1},()=>new Set),B=new Set([0,d]),old=[],arms=[],ears=[];
 for(let i=0;i<d;i++)edge(A,i,i+1);
 let n=1+rnd(6);
 for(let i=0;i<n;i++){let x=1+rnd(d-2),y=x+1+rnd(Math.min(L,d-x)),g=rnd(12),pp=path(A,x,y,y-x+g+(y-x+g===1?1:0));ears.push({a:x,b:y,g:pp.length-1-(y-x),pp,id:i})}
 for(let i=0;i<2+rnd(3);i++){let z=add(A);B.add(z);old.push(z)}
 for(let i=0;i<2+rnd(5);i++){let v=1+rnd(d-1),z=old[rnd(old.length)],p=d+rnd(4),pp=path(A,v,z,p);arms.push({v,z,pp})}
 let [lo,hi]=proper(A,0,d,B);ok(lo===d);priceChecks++;
 for(let z of old){let ds=bfs(A,z);for(let i=1;i<d;i++){ok(ds[i]>=Math.min(i,d-i));deepChecks++}}
 let records=ears.flatMap(e=>[{...e,x:e.a},{...e,x:e.b}]),S=0,chosen=[];
 while(true){let e=records.find(x=>x.g>=K&&chosen.every(y=>Math.abs(x.x-y.x)>2*L));if(!e)break;chosen.push(e);S+=e.g;ok(S<=hi-d);selected++}
 let tail=chosen.slice().sort((a,b)=>a.a-b.a),p=[0],at=0;
 for(let e of tail){ok(e.a>=at);for(let j=at+1;j<=e.a;j++)p.push(j);p.push(...e.pp.slice(1));at=e.b}
 for(let j=at+1;j<=d;j++)p.push(j);
 ok(new Set(p).size===p.length&&p.length-1===d+S);for(let i=1;i<p.length;i++)ok(A[p[i-1]].has(p[i]));
 for(let x=1;x<d;x++)if(!chosen.some(y=>Math.abs(y.x-x)<=3*L))for(let e of records.filter(e=>e.x===x))ok(e.g<K);
 for(let i=0;i<arms.length;i++)for(let j=i+1;j<arms.length;j++){let e=arms[i],f=arms[j];if(e.z===f.z)continue;let p=[...e.pp].reverse(),v=e.v,w=f.v;for(let z=v;z!==w;){z+=Math.sign(w-v);p.push(z)}p.push(...f.pp.slice(1));ok(new Set(p).size===p.length);for(let i=1;i<p.length;i++)ok(A[p[i-1]].has(p[i]));ok(p.length-1>=Math.min(v,d-v)+Math.min(w,d-w));fanChecks++}
 for(let e of ears){ok(e.b-e.a<=L);spanChecks++}fixtures++
}
console.log(JSON.stringify({fixtures,selected,priceChecks,deepChecks,fanChecks,spanChecks}));
