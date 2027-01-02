// Pass 1007 exact abstract-menu controls for extremal common flanks.
// No synthetic menu is claimed to be an ordinary strict body.
function ck(x,m){if(!x)throw Error(m)}
let cases=0,ears=0,equalTies=0,bareEars=0,independentChecks=0,greedyChecks=0;
let state=1007;function rand(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n}
function routes(G,s,t,ban=new Set()){
 let out=[],seen=new Set([s]);function f(x,P){if(x===t){out.push(P);return}
 for(let y=0;y<G.length;y++)if(G[x][y]&&!seen.has(y)&&(!ban.has(y)||y===t)){seen.add(y);f(y,P.concat(y));seen.delete(y)}
 }f(s,[s]);return out
}
function extrema(P,G){let d=0,p=0;for(let i=1;i<P.length;i++){let A=G[P[i-1]][P[i]];d+=A[0];p+=A.at(-1)}return {d,p}}
function exchange(P,Q,G){let i=0,j=0;while(i+1<Math.min(P.length,Q.length)&&P[i+1]===Q[i+1])i++;
 while(j+1<Math.min(P.length,Q.length)-i&&P[P.length-2-j]===Q[Q.length-2-j])j++;
 let A=P.slice(i,P.length-j),B=Q.slice(i,Q.length-j);
 if(A.length<2||B.length<2||A[0]!==B[0]||A.at(-1)!==B.at(-1)||A.slice(1,-1).some(x=>B.includes(x)))return null;
 let F1=P.slice(0,i+1),F2=P.slice(P.length-j-1),C=A.concat(B.slice(1,-1));
 let f=extrema(F1,G),g=extrema(F2,G),lo=extrema(A,G),hi=extrema(B,G);
 let dF=f.d+g.d,pF=f.p+g.p;return {F1,F2,C,A,B,D:lo.d+hi.d,S:pF-dF,pF,dF,H:hi.d};
}
for(let it=0;it<18000;it++){
 let n=4+rand(4),G=Array.from({length:n},()=>Array(n).fill(null));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(5)<3){let d=1+rand(9),A=rand(5)===0?[d,d+1]:[d];G[i][j]=G[j][i]=A}
 let rs=routes(G,0,n-1).map(P=>({P,...extrema(P,G)})),prices=[...new Set(rs.flatMap(r=>[r.d,r.p]))].sort((a,b)=>a-b);
 for(let k=0;k+1<prices.length;k++){
  let a=prices[k],b=prices[k+1];if(b-a<3||rs.some(r=>r.d<=a&&r.p>=b))continue;
  let low=rs.filter(r=>r.p<=a),L=Array.from({length:n},()=>Array(n).fill(null));
  for(let r of low)for(let i=1;i<r.P.length;i++)L[r.P[i-1]][r.P[i]]=L[r.P[i]][r.P[i-1]]=G[r.P[i]][r.P[i-1]];
  let hi=routes(L,0,n-1).map(P=>({P,...extrema(P,L)})).filter(r=>r.d>=b),best=null;
  if(!low.length||!hi.length)continue;
  for(let p of low)for(let q of hi){let e=exchange(p.P,q.P,L);if(e&&(!best||e.D<best.D||e.D===best.D&&(e.S>best.S||e.S===best.S&&e.pF>best.pF)))best=e}
  ck(best,'crossing pair');cases++;
  let ban=new Set(best.C.concat(best.F1,best.F2));
  for(let F of [best.F1,best.F2])for(let i=0;i<F.length;i++)for(let j=i+1;j<F.length;j++){
   let blocked=new Set(ban);blocked.delete(F[i]);blocked.delete(F[j]);
   let old=extrema(F.slice(i,j+1),L);
   for(let E of routes(L,F[i],F[j],blocked)){
    if(E.length===2&&j===i+1)continue;
    let ee=extrema(E,L);if(old.d+ee.d>=best.D)continue;
    ck(ee.p-ee.d<=old.p-old.d,'spread nonincrease');ears++;
    if(ee.p-ee.d===old.p-old.d){ck(ee.p<=old.p,'secondary max');equalTies++}
    if(old.p===old.d){ck(ee.p===ee.d&&ee.p<=old.p,'fixed-price ear');bareEars++}
   }
  }
 }
}
// Independent switch ledger with old intervals of singleton prices.
for(let D=5;D<=60;D++)for(let gap=3;gap<=D;gap++)for(let S=0;S<=D-gap;S++){
 let H=D-gap-S,vals=[0];for(let k=1;k<=4;k++){
  let h=Math.floor((H-Math.max(...vals))/(5-k));vals=vals.concat(vals.map(x=>x+h));ck(Math.max(...vals)<=H,'slack bound');independentChecks++;
 }
}
// A maximal disjoint interval list of bounded integer spans covers all
// endpoints within a 3J+1 neighborhood per chosen interval.
for(let J=2;J<=9;J++)for(let n=10;n<=120;n+=7){
 let intervals=[];for(let i=0;i<n;i++)for(let j=i+2;j<Math.min(n,i+J+1);j++)if(rand(4)===0)intervals.push([i,j]);
 let keep=[];for(let x of intervals)if(!keep.some(y=>!(x[1]<y[0]||y[1]<x[0])))keep.push(x);
 let endpoints=new Set(intervals.flat());ck(endpoints.size<=(3*J+1)*keep.length,'contact charge');greedyChecks++;
}
console.log(JSON.stringify({cases,ears,equalTies,bareEars,independentChecks,greedyChecks}));