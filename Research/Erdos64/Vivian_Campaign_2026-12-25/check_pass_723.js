// Synthetic layout controls, not graph census or Lean verification.
"use strict";
const assert=(p,m)=>{if(!p)throw Error(m)};
let count=0;
const service=(z,len)=>len===2?[z,z+"T",z+"B"]:[z,z+"T",z+"M",z+"B"];
for(let swap of [false,true]){
 let a="a",c="c",d="d",z="z";
 if(swap)[a,c]=[c,a];
 let path=[...service(a,3).reverse(),z,...service(c,3)];
 assert(path.length===9&&new Set(path).size===9,"nonmate 8 route");count++;
 // c is a's mate; d belongs to a's P2 but has a different T pair.
 let s1=service(d,3).reverse(),s2=service(c,2);
 path=[...s1,a,z,...s2];assert(path.length===9&&new Set(path).size===9,"mate repaired 8 route");count++;
}
const coeffs=[[1,-1,0,0,0],[0,2,-1,0,0],[1,-1,0,-1,0],[6,24,3,21,2],[18,12,3,24,-2]];
const weights=[3,6,45,1,1];
const sum=coeffs[0].map((_,j)=>coeffs.reduce((a,r,i)=>a+r[j]*weights[i],0));
assert(JSON.stringify(sum)===JSON.stringify([72,0,0,0,0]),"exact certificate");
const rhs=[0,1,0,18,18],loss=[0,47,0,2560,3370];
assert(rhs.reduce((a,r,i)=>a+r*weights[i],0)===42,"u coefficient");
assert(loss.reduce((a,r,i)=>a+r*weights[i],0)===6212,"boundary loss");
assert(6212+432<=47*144,"edge boundary rounding");
assert(31*7-9*24===1&&168*47===7896,"fixed expansion example");
console.log("PASS: "+count+" physical route layout controls; exact 72X >= 42u - 6212b certificate; edge loss and expansion constants.");
