// Pass 463 deterministic profile enumeration and local physical cycle controls.
// The numerical inequalities are necessary only at the stated two-defect cut.
function ok(x,s){if(!x)throw Error(s)}
function maskOK(m,h,e,opp){let k=BigInt(h-2);return BigInt(20*(m+5+e)+15*opp+24*(h-2))*5n**k<=720n*6n**k}
const result={profiles:0,feasible:0,localCycles:0,maxM:0,best:[],range:[Infinity,0]};
function cycle(edges,walk){const E=new Set(edges.map(([a,b])=>[a,b].sort().join("|")));ok(new Set(walk).size===walk.length,"distinct physical cycle sites");for(let i=0;i<walk.length;i++)ok(E.has([walk[i],walk[(i+1)%walk.length]].sort().join("|")),"actual physical cycle edge");ok(walk.length===8,"eight-cycle");result.localCycles++}
// First case: a third row at an ordinary neighbor has >=3 active contacts,
// choose another neighbor w sharing a different t than the second neighbor v.
cycle([["f","tv"],["tv","v"],["v","y"],["y","u"],["u","j"],["j","w"],["w","tw"],["tw","f"]],
 ["f","tv","v","y","u","j","w","tw"]);
// Both original neighbors are full cubic: third rows are bivalent,
// and the other neighbors of those rows share opposite t contacts.
cycle([["u","j"],["j","w"],["w","tv"],["tv","v"],["v","jp"],["jp","wp"],["wp","tu"],["tu","u"]],
 ["u","j","w","tv","v","jp","wp","tu"]);
// Check the elementary per-side pairing budget for any allowed number of
// singleton bivalent rows, paired bivalent rows, and cubic rows.
for(let s=0;s<=12;s++)for(let pairs=0;pairs<=12;pairs++)for(let c=0;c<=12;c++){
 const b=s+2*pairs,need=2*s+2*pairs+3*c;
 ok(b+3*c+b%2<=need,"paired overlap charge");
}
for(let eA=0;eA<=4;eA++){
 const eB=4-eA;
 for(let hA=6;hA<=16;hA++)for(let hB=6;hB<=16;hB++){
  if(hA-hB!==eA-2||eA>hA||eB>hB)continue;
  const lo=Math.max(4+hB+5*hA-eA,4+hA+5*hB-eB);
  for(let B_A=0;B_A<=4;B_A++)for(let B_B=0;B_B<=4;B_B++)for(let C_A=0;C_A<=3;C_A++)for(let C_B=0;C_B<=3;C_B++){
   if(B_A+3*C_A+B_A%2>4+eA||B_B+3*C_B+B_B%2>4+eB||B_A+C_A+B_B>4+eA||B_B+C_B+B_A>4+eB)continue;
   result.profiles++;let hi=Math.min(255-10*hA-eA+B_B+C_B,255-10*hB-eB+B_A+C_A);
   while(hi>=lo&&(!maskOK(hi,hA,eA,eB)||!maskOK(hi,hB,eB,eA)))hi--;
   if(hi<lo)continue;result.feasible++;
   const row={eA,eB,hA,hB,B_A,B_B,C_A,C_B,lo,hi};
   if(2*hi>result.maxM){result.maxM=2*hi;result.best=[row]}else if(2*hi===result.maxM)result.best.push(row);
   result.range[0]=Math.min(result.range[0],2*lo);result.range[1]=Math.max(result.range[1],2*hi);
  }
 }
}
ok(result.maxM===292&&result.range[0]===76,"exact necessary profile range");
result.note="Profile feasibility is arithmetic only; no assertion of graph existence, general cut hypothesis, or Lean verification.";
console.log(JSON.stringify(result,null,2));
