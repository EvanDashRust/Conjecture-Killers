// Pass 1017: ordered path and contact-cover finite controls, no physical-minimum claim.
"use strict";
function* perms(A){if(!A.length){yield [];return;}for(let i=0;i<A.length;i++)for(const P of perms(A.filter((_,j)=>j!==i)))yield [A[i],...P];}
function assert(b,s){if(!b)throw Error(s);}
function chain(P,inc){
 const dp=P.map(()=>1),prev=P.map(()=>-1);let at=0;
 for(let i=0;i<P.length;i++){for(let j=0;j<i;j++)if((inc?P[j]<P[i]:P[j]>P[i])&&dp[j]+1>dp[i]){dp[i]=dp[j]+1;prev[i]=j;}if(dp[i]>dp[at])at=i;}
 const out=[];for(let a=at;a>=0;a=prev[a])out.push(a);return out.reverse();
}
function range(a,b){const v=[],s=a<=b?1:-1;for(let i=a;;i+=s){v.push(i);if(i===b)return v;}}
function run(){let ranks=0,incPairs=0,decChains=0,gridChecks=0;
 for(let n=2;n<=7;n++)for(const P of perms(Array.from({length:n},(_,i)=>i))){
   const l=Array.from({length:n},(_,i)=>2*i+1),r=P.map(i=>2*n+2*i+2),end=4*n+1;
   const I=chain(P,true),D=chain(P,false);assert(I.length*D.length>=n,"ES rank bound");ranks++;
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(r[i]<r[j]){
     // Ear l_i->r_i, reverse between r_i and l_j, second ear l_j->r_j.
     const path=range(0,l[i]).concat(range(r[i],l[j]),range(r[j],end));
     assert(new Set(path).size===path.length,"connected increasing two-switch");incPairs++;
   }
   // Descending chain: traverse private ears alternately and connect successive same-side tips.
   let path=[l[D[0]],r[D[0]]];for(let i=1;i<D.length;i++){
     const side=i%2===1?r:l,other=i%2===1?l:r;
     path.push(...range(side[D[i-1]],side[D[i]]).slice(1),other[D[i]]);
   }
   assert(new Set(path).size===path.length,"descending zigzag");decChains++;
 }
 // Rational grid of step tau/2, for tau=m/24 in [1/24,1].
 // Work in a price interval of length 48, so grid step=m.
 for(let m=1;m<=24;m++)for(let a=0;a<=48;a++)for(let b=a+2*m;b<=48;b++){
    let hit=false;for(let j=m;j<48;j+=m)if(a<j&&j<b){hit=true;break;}
    assert(hit,"strict interior grid point");gridChecks++;
 }
 return {ranks,incPairs,decChains,gridChecks};
}
if(typeof console!=="undefined")console.log(JSON.stringify(run(),null,2));
