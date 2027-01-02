"use strict";
function ok(x){if(!x)throw Error("assert")}
let seed=73;function rnd(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n}
function add(A){A.push(new Set);return A.length-1}
function edge(A,x,y){A[x].add(y);A[y].add(x)}
function dist(A,s){let ds=Array(A.length).fill(Infinity),q=[s];ds[s]=0;for(let i=0;i<q.length;i++)for(let y of A[q[i]])if(ds[y]===Infinity){ds[y]=ds[q[i]]+1;q.push(y)}return ds}
function cycles(A){let out=[];for(let s=0;s<A.length;s++){function f(p,used){let v=p.at(-1);for(let w of A[v])if(w===s&&p.length>=3&&p[1]<v)out.push(p.slice());else if(w>s&&!used.has(w)){used.add(w);p.push(w);f(p,used);p.pop();used.delete(w)}}f([s],new Set([s]))}return out}
const power=x=>x>=4&&(x&(x-1))===0;
let fixtures=0,dyadicFree=0,tipChecks=0,augmented=0,unitCases=0,halo=0,independent=0;
for(let it=0;it<2500;it++){
 let d=5+rnd(7),i=rnd(d-2),j=i+2+rnd(d-i-1),s=j-i,p=1;while(p<s)p*=2;if(p===s)p*=2;if(rnd(4)===0)p*=2;
 let A=Array.from({length:d+1},()=>new Set),tips=new Map;
 for(let h=0;h<d;h++){edge(A,h,h+1);if(rnd(3)!==0){let v=add(A);edge(A,h,v);edge(A,h+1,v);tips.set(h,v)}}
 let slots=Array(p+1).fill(-1);slots[0]=i;slots[p]=j;
 for(let [h,v] of tips)if(rnd(4)===0){let t=1+rnd(p-1);if(slots[t]===-1)slots[t]=v}
 for(let k=1;k<p;k++)if(slots[k]===-1)slots[k]=add(A);
 for(let k=1;k<=p;k++)edge(A,slots[k-1],slots[k]);
 if(dist(A,0)[d]!==d)continue;
 let c4=false;for(let x=0;x<A.length&&!c4;x++)for(let y=x+1;y<A.length&&!c4;y++)if([...A[x]].filter(z=>A[y].has(z)).length>=2)c4=true;if(c4)continue;
 fixtures++;let rs=new Set(slots),dlt=p-s;
 for(let [h,v] of tips)for(let [k,w] of tips)if(h!==k){ok(!A[v].has(w));tipChecks++}
 for(let [h,v] of tips)if(rs.has(v)){if(h<i)ok(2*(i-h)<=dlt+2);if(h>=j)ok(2*(h+1-j)<=dlt+2);halo++}
 let safe=[...tips].filter(([h,v])=>h>=i&&h<j&&!rs.has(v)),cs=cycles(A),no=cs.every(q=>!power(q.length));
 for(let k=0;k<=safe.length;k++){let sel=new Set(safe.slice(0,k).map(x=>x[0])),q=[...slots];for(let h=j-1;h>=i;h--){if(sel.has(h))q.push(tips.get(h));if(h>i)q.push(h)}
  ok(new Set(q).size===q.length&&q.length===p+s+k);for(let z=0;z<q.length;z++)ok(A[q[z]].has(q[(z+1)%q.length]));augmented++
 }
 if(no){dyadicFree++;ok(safe.length<dlt);let n=[...tips].filter(([h])=>h>=i&&h<j).length;ok(n<=Math.floor(p/2)+dlt-1)}
 if(dlt===1&&tips.has(i+p/2-1)){ok(!no);unitCases++}
}
// Independently check triangle reserve lost by genuine disjoint owner paths.
for(let it=0;it<1500;it++){
 let d=12+rnd(10),A=Array.from({length:d+1},()=>new Set),tips=new Map;
 for(let h=0;h<d;h++){edge(A,h,h+1);if(rnd(2)){let v=add(A);edge(A,h,v);edge(A,h+1,v);tips.set(h,v)}}
 let ears=[];for(let a of [1,7]){let b=a+2,p=[a];for(let k=0;k<3+rnd(3);k++)p.push(add(A));p.push(b);for(let k=1;k<p.length;k++)edge(A,p[k-1],p[k]);ears.push({a,b,p})}
 let fixed=new Set(ears.flatMap(e=>e.p.slice(1,-1))),safe=[...tips].filter(([h,v])=>!ears.some(e=>e.a<=h&&h<e.b)&&!fixed.has(v));
 for(let k=0;k<=safe.length;k++){let active=new Set(safe.slice(0,k).map(v=>v[0])),q=[0];for(let h=0;h<d;){let ear=ears.find(e=>e.a===h);if(ear){q.push(...ear.p.slice(1));h=ear.b}else{if(active.has(h))q.push(tips.get(h));q.push(h+1);h++}}
  ok(new Set(q).size===q.length&&q.length-1===d+ears.reduce((s,e)=>s+e.p.length-1-e.b+e.a,0)+k);for(let z=1;z<q.length;z++)ok(A[q[z-1]].has(q[z]));independent++
 }
}
console.log(JSON.stringify({fixtures,dyadicFree,tipChecks,augmented,unitCases,halo,independent}));
