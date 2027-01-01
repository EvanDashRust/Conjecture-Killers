// Pass 746: synthetic small-side covers at arbitrary hub degree.
// Deficient side representatives are designated for the distance test;
// these graphs are not asserted dyadic-free or low-deficit.
"use strict";const ok=(v,m)=>{if(!v)throw Error(m)};
let seed=746;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let covers=0,sites=0,robust=0,highHub=0,maxRadius=0;
for(let z=0;z<1200;z++){
 const q=2+rnd(16),k=1+rnd(4),B=2+rnd(15),R=Array.from({length:q},(_,i)=>i),D=Array.from({length:k},(_,i)=>q+i);
 let n=q+k,E=[],sides=[],S=new Set(D);
 // Make a connected torso on q labels through small sides, with many additional sides.
 const side=(a,b)=>{
   const len=1+rnd(B),open=[];let x=a;
   for(let i=0;i<len;i++){let y=n++;open.push(y);E.push([x,y]);x=y}
   if(b!==null)E.push([x,b]);
   const v=open[rnd(open.length)];if(rnd(3)===0)S.add(v);else E.push([D[rnd(k)],v]);
   sides.push({open,a,b,v});
 };
 for(let i=1;i<q;i++)side(i-1,i);
 for(let j=0,m=5+rnd(50);j<m;j++){const a=rnd(q);let b=rnd(2)?null:rnd(q);if(b===a)b=null;side(a,b)}
 const A=Array.from({length:n},()=>[]);for(const[a,b]of E){A[a].push(b);A[b].push(a)}
 let dist=Array(n).fill(Infinity),Q=[...S];for(const v of Q)dist[v]=0;
 for(let j=0;j<Q.length;j++)for(const v of A[Q[j]])if(dist[v]===Infinity){dist[v]=dist[Q[j]]+1;Q.push(v)}
 for(const X of sides)for(const v of X.open){ok(dist[v]<=B,"side distance");sites++}
 for(const v of R){ok(dist[v]<=B+1,"robust distance");robust++}
 ok(dist.every(x=>x<=B+1),"full physical radius");
 maxRadius=Math.max(maxRadius,...dist);if(D.some(v=>A[v].length>=20))highHub++;covers++;
}
console.log(JSON.stringify({covers,sites,robust,highHub,maxRadius,scope:"synthetic distance covers only; not a replay of bounded-radius input"}));