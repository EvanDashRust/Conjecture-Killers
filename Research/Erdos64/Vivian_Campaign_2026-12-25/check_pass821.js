// Pass 821 deterministic exact bounded-menu fringe arithmetic.
let seed=821;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
const add=(A,B)=>{let S=new Set;for(let x of A)for(let y of B)S.add(x+y);return S};
function actual(types,counts){let S=new Set([0]);for(let i=0;i<types.length;i++)for(let j=0;j<counts[i];j++)S=add(S,types[i]);return S}
function truncated(types,counts,C,upper){let S=new Set([0]);for(let i=0;i<types.length;i++){let A=types[i],m=upper?A.at(-1):A[0],diff=A.map(x=>upper?m-x:x-m);
 for(let j=0;j<Math.min(counts[i],C);j++){let U=new Set;for(let x of S)for(let d of diff)if(x+d<C)U.add(x+d);S=U}}
 return S}
function predicted(types,counts,K){let C=K*K,A=0,B=0,n=0;for(let i=0;i<types.length;i++){n+=counts[i];A+=counts[i]*types[i][0];B+=counts[i]*types[i].at(-1)}
 if(n<K)return actual(types,counts);
 // For n>=K seed gives at least width K; use exact fringe formula even when central interval empty.
 let S=new Set;for(let v of truncated(types,counts,C,false))S.add(A+v);for(let v of truncated(types,counts,C,true))S.add(B-v);
 for(let v=A+C;v<=B-C;v++)S.add(v);return S}
function equal(A,B){return A.size===B.size&&[...A].every(v=>B.has(v))}
let T={banks:0,menus:0,originalTotals:0,shortenedTotals:0,lowerFringeChecks:0,equalRatioSubstitutions:0};
for(let trial=0;trial<240;trial++){
 let K=4+rng(5),types=[],counts=[];
 for(let i=0;i<2+rng(3);i++){let a=2+rng(5),width=2+rng(K-1),b=a+width,u=a+rng(width);types.push([...new Set([a,b,u,u+1])].sort((x,y)=>x-y));counts.push(10+rng(60))}
 let full=actual(types,counts),model=predicted(types,counts,K);ok(equal(full,model),"exact full fringe");T.banks++;T.menus+=types.length;T.originalTotals+=full.size;
 let A=types.reduce((s,t,i)=>s+t[0]*counts[i],0),B=types.reduce((s,t,i)=>s+t.at(-1)*counts[i],0),C=K*K;
 for(let j=0;j<8;j++){let cts=counts.map(n=>rng(n+1)),shift=rng(cts.reduce((x,y)=>x+y,0)+1),s=actual(types,cts),p=predicted(types,cts,K);ok(equal(s,p),"exact shortened fringe");T.shortenedTotals+=s.size;
  let hi=types.reduce((s,t,i)=>s+t.at(-1)*cts[i],0)-shift;if(hi<=B-C)for(let v of s){let x=v-shift;if(!full.has(x)){ok(x<A+C,"outside lower band");if(x>=A)ok(!truncated(types,counts,C,false).has(x-A),"lower fringe hole");T.lowerFringeChecks++}}
 }
}
// Abstract equal-ratio but strictly cheaper competitor; both extremal semigroups miss only 1.
const X=[4,6,7,9,10,12],Y=[3,5,6,7,9];
for(let h=66;h<=300;h+=3){let r=h*4/3,S=actual([X],[h]),U=actual([Y],[r]);ok(r*12<h*20,"strict cost");ok([...U].every(v=>S.has(v)),"equal-ratio full-menu inclusion");T.equalRatioSubstitutions++;}
console.log(JSON.stringify(T));