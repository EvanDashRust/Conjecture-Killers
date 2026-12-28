// Pass373 finite hard-collar and K4 phase-matching controls.
"use strict";
function ok(v,m){if(!v)throw Error(m)}
let seed=373;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
let hullCases=0,hardWorstCases=0,fringeChecks=0;
for(let l=2;l<=7;l++){
 let n=l+4,limit=3**n;
 for(let z=0;z<limit;z++){
  let t=z,M=new Set;
  for(let i=0;i<n;i++){let mode=t%3;t=Math.floor(t/3);let q=l+i;
   if(mode!==1)M.add(q);
   if(mode!==0){M.add(q+2);M.add(q+3);}
  }
  hullCases++;
  let V=[...M].sort((a,b)=>a-b),a=V[0],b=V.at(-1),E=b-2*a;
  if(E>0)continue;hardWorstCases++;
  ok(a===l+2&&(E===-1||E===0),"hard worst lower and excess");
  for(let r=0;r<=2;r++){ok(M.has(a+r)&&M.has(b-r),"both fringes");fringeChecks++;}
  for(let i=1;i<V.length;i++)ok(V[i]-V[i-1]<=3,"hard gaps");
 }
}
function hit(l,u){for(let p=4;p<=u;p*=2)if(p>=l)return true;return false;}
let dominanceCases=0,activeChecks=0,bareChecks=0,equalityEdgeCases=0;
for(let z=0;z<200000;z++){
 let D=2**(4+rnd(9)),bare=!!rnd(2),c=bare?6+rnd(3):3+rnd(2),r=1+rnd(Math.floor((c-1)/2)),E=-c,l=5+rnd(D-7),e=rnd(2)-1;
 let p=3+rnd(Math.max(1,l-5));if(p>l-3||(e===0&&c===(bare?8:4)))continue;
 let L=D+r,U=2*L+E,Lo=L-l,Up=U-(2*l+e);
 if(Up<Lo||Lo<3||hit(L,U)||hit(Lo+p,Up+p))continue;
 dominanceCases++;
 ok(D>l||Lo<=r,"lower range");
 if(!bare){ok(D<2*l,"active dominance");activeChecks++;}
 else{ok(D<=2*l,"bare weak dominance");if(D===2*l)equalityEdgeCases++;bareChecks++;}
}
const pairs=[[[0,1],[0,2],[1,2]],[[0,1],[0,3],[1,3]],[[0,2],[0,3],[2,3]],[[1,2],[1,3],[2,3]]];
// Use actual K4 edge-set cycles to map a turn (vertex + two incident neighbors)
// to the unique triangle and square containing that turn.
const triangles=[[0,1,2],[0,1,3],[0,2,3],[1,2,3]],squares=[[0,1,2,3],[0,1,3,2],[0,2,1,3]];
function covers(c,v,a,b){let i=c.indexOf(v);if(i<0)return false;let x=c[(i+c.length-1)%c.length],y=c[(i+1)%c.length];return x===a&&y===b||x===b&&y===a;}
let turnMaps=[];
for(let v=0;v<4;v++){
 let oth=[0,1,2,3].filter(x=>x!==v),A=[];
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
  let t=triangles.findIndex(c=>covers(c,v,oth[i],oth[j])),q=squares.findIndex(c=>covers(c,v,oth[i],oth[j]));ok(t>=0&&q>=0,"unique cycle per turn");A.push([t,q]);
 }
 turnMaps.push(A);
}
let matchings3=[],matchings4=0;
for(let mask=0;mask<81;mask++){
 let x=mask,A=[];for(let v=0;v<4;v++){A.push(turnMaps[v][x%3]);x=Math.floor(x/3);}
 if(new Set(A.map(x=>x[0])).size===4&&new Set(A.map(x=>x[1])).size===4)matchings4++;
 for(let omit=0;omit<4;omit++){let B=A.filter((_,i)=>i!==omit);if(new Set(B.map(x=>x[0])).size===3&&new Set(B.map(x=>x[1])).size===3)matchings3.push(B);}
}
ok(matchings4===0,"four into three quadrilaterals");
let phaseVectors=0,phaseMatches=0;
const pow=[8,16,32,64,128];
for(let n=0;n<5**7;n++){
 let z=n,P=[];for(let i=0;i<7;i++){P.push(pow[z%5]);z=Math.floor(z/5);}
 if(P.slice(0,4).reduce((s,x)=>s+x,0)!==P.slice(4).reduce((s,x)=>s+x,0))continue;
 phaseVectors++;for(let M of matchings3)if(M.every(([t,q])=>P[t]===P[q+4]))phaseMatches++;
}
ok(phaseMatches===0,"three equal pairs plus equal sums impossible");
let exampleL=[65,65,65,65,65,65,130],exampleE=[-3,-3,-3,-4,-3,-3,-7];
for(let i=0;i<7;i++)ok(!hit(exampleL[i],2*exampleL[i]+exampleE[i]),"illustrative phase mask");
// A physical triangle of three triangular collars linked pairwise externally:
let edges=[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3],[6,7],[7,8],[8,6],[1,4],[5,7],[8,2]];
const C=[1,4,3,5,7,6,8,2];
ok(new Set(C).size===8&&C.every((v,i)=>edges.some(([a,b])=>a===v&&b===C[(i+1)%8]||b===v&&a===C[(i+1)%8])),"8-cycle of collars");
console.log(JSON.stringify({hullCases,hardWorstCases,fringeChecks,dominanceCases,activeChecks,bareChecks,equalityEdgeCases,matchings3:matchings3.length,matchings4,phaseVectors,phaseMatches,illustrativeIntervalOnlySurvives:true,triangleCollars8CycleValidated:true},null,2));
