// Pass 301: finite neutral-ear, distinct-label and fan-charge controls.
"use strict";const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=73911;function r(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let ear=0,short=0,reversed=0,long=0;
for(let k=0;k<100000;k++){
 let m=2+r(30),coords=[0],avail=Array.from({length:m-1},(_,i)=>i+1);
 for(let j=0,w=r(Math.min(m,8));j<w;j++)coords.push(avail.splice(r(avail.length),1)[0]);coords.push(m);
 let lengths=coords.slice(1).map((v,i)=>1+r(1+Math.abs(v-coords[i])+2));
 let total=lengths.reduce((a,b)=>a+b,0);
 if(coords.some((v,i)=>i&&v<coords[i-1]))reversed++;
 if(total<m){assert(lengths.some((v,i)=>v<Math.abs(coords[i+1]-coords[i])),"short path has no short ear");short++}
 if(lengths.every((v,i)=>v===Math.abs(coords[i+1]-coords[i])))assert(total>=m,"neutral transitions permit shorter traversal");
 if(total>m)long++;ear++;
}
let labels=0,pairs=0;for(let i=0;i<10000;i++){let b=1+r(12),d=1+r(20),q=Array.from({length:d},()=>r(b)),seen=new Map;
 for(let j=0;j<d;j++){if(seen.has(q[j])){let a=seen.get(q[j]);assert(a!==j,"label collision");let D=2**q[j],L=2*D;assert((L&(L-1))===0&&L>=2,"not power");pairs++}else seen.set(q[j],j)}
 if(d>b)assert(seen.size<d,"pigeonhole failed");labels++;
}
// D is fan on x0,x1,x2 and apex3; line edges 0,1; arms 2,3,4.
const E=[[0,1],[1,2],[0,3],[1,3],[2,3]];
const cycles=[];for(let s=1;s<32;s++){let deg=[0,0,0,0];for(let e=0;e<5;e++)if(s>>e&1)for(let v of E[e])deg[v]++;if(deg.every(x=>x===0||x===2)&&deg.filter(Boolean).length>=3)cycles.push(s)}
let cls=new Map;for(let i=0;i<5;i++){let sig=cycles.map(s=>s>>i&1).join("");if(!cls.has(sig))cls.set(sig,[]);cls.get(sig).push(i)}
assert(cls.size===3,"fan series classes");
let fan=0,forced=0,spares=[0,0,0];for(let k0=0;k0<7;k0++)for(let k1=0;k1<7;k1++)for(let k2=0;k2<7;k2++)for(let t0=0;t0<=k0+1;t0++)for(let t1=0;t1<=k1+1;t1++)for(let t2=0;t2<=k2+1;t2++){if(!k0&&!t0||!k1&&!t1||!k2&&!t2)continue;
 let ks=[0,0,k0,k1,k2],ts=[1,1,t0,t1,t2],B=0;
 for(let c of cls.values()){let K=c.reduce((a,e)=>a+ks[e],0),T=c.reduce((a,e)=>a+ts[e],0);B+=Math.max(0,T-K-1)}
 assert(B===Math.max(0,t0-k0)+Math.max(0,t2-k2),"budget error");if(t0<=k0||t2<=k2){assert(B<=1,"one donor end fails");forced++}fan++;spares[B]++}
console.log(JSON.stringify({ear,short,reversed,long,labels,pairs,fan,forced,spares,classes:[...cls.values()]}));