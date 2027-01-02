// Pass 1015: exact owner rectangle and K3,3 obstruction (ES2020).
"use strict";
function* perms(A){if(!A.length){yield [];return;}for(let i=0;i<A.length;i++)for(const q of perms(A.filter((_,j)=>j!==i)))yield [A[i],...q];}
function connected(E){const d=new Map();for(const [a,b] of E){if(!d.has(a))d.set(a,[]);if(!d.has(b))d.set(b,[]);d.get(a).push(b);d.get(b).push(a);}if([...d.values()].some(x=>x.length!==2))return false;let q=[E[0][0]],seen=new Set();while(q.length){const a=q.pop();if(seen.has(a))continue;seen.add(a);q.push(...d.get(a));}return seen.size===d.size;}
function assert(b,s){if(!b)throw Error(s);}
function run(){
 const E0=[[0,2],[0,3],[1,2],[1,3]],good=[],bad=[];
 for(const P of perms([0,1,2,3])){
  const E=[];for(let owner=0;owner<4;owner++){const tips=[];for(let i=0;i<4;i++)for(let j=0;j<2;j++)if(E0[P[i]][j]===owner)tips.push(2*i+j);E.push(tips);}
  const I=[[0,1],[2,3],[4,5],[6,7]],Q=[[1,2],[3,4],[5,6],[7,0]];
  assert(connected(I.concat(E)),"rectangle cycle");
  (connected(Q.concat(E))?good:bad).push(P.join(""));
 }
 assert(good.length===16&&bad.length===8,"rectangle counts");
 // Duplicate directed pairs on two selected edges give the valid 2-switch.
 assert(connected([[0,2],[1,3],[1,2],[3,0]]),"two-edge switch");
 const B=new Set(bad),rowOrient=P=>{const x=P.indexOf(0);return P[(x+1)%3]===1?1:-1;};
 let k23=0;for(const P of perms([0,1,2,3,4,5])){
   let okay=true;for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){
     const R=[a,b,a+3,b+3],key=P.filter(v=>R.includes(v)).map(v=>R.indexOf(v)).join("");
     if(!B.has(key))okay=false;
   }
   if(!okay)continue;k23++;
   assert(rowOrient(P.filter(v=>v<3))!==rowOrient(P.filter(v=>v>=3).map(v=>v-3)),"row reversal");
 }
 assert(k23===36,"K2,3 nontrivial controls");
 // Independent check on all partial orders of K3,3, pruning only a fully placed forbidden rectangle.
 const rect=[];for(let a=0;a<3;a++)for(let b=a+1;b<3;b++)for(let c=0;c<3;c++)for(let d=c+1;d<3;d++)rect.push([3*a+c,3*a+d,3*b+c,3*b+d]);
 let remaining=0,nodes=0,pruned=0;
 function dfs(P,used){
   nodes++;if(P.length===9){remaining++;return;}
   for(let i=0;i<9;i++)if(!(used>>i&1)){
     const Q=P.concat(i),M=used|1<<i;
     if(rect.some(R=>R.every(v=>M>>v&1)&&!B.has(Q.filter(v=>R.includes(v)).map(v=>R.indexOf(v)).join("")))){pruned++;continue;}
     dfs(Q,M);
   }
 }
 dfs([],0);assert(remaining===0&&nodes===53866,"K3,3 exhaustive");
 return {rectangleGood:good,rectangleBad:bad,k23Survivors:k23,k33PartialOrders:nodes,k33Pruned:pruned,k33Survivors:remaining};
}
if(typeof console!=="undefined")console.log(JSON.stringify(run(),null,2));
