// Pass 733: exact bounded transition spectra and physical path controls.
// Run with node check_pass_733.js. No external dependencies.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const forbidden=d=>{for(let p=4;p<=3*d;p*=2) if(p>=2*d)return true;return false};
const types=[[5,1],[5,2],[9,1],[9,2],[9,3],[10,1],[10,2],[10,3]];
let states=0, counts=[];
for(let k=2;k<=11;k++){
  let n=0;
  function visit(i,left,A,bits){
    if(i===types.length){
      if(left)return;
      n++;states++;
      for(let j=0;j<=8*k;j++)if(((bits>>BigInt(j))&1n)&&forbidden(A+j))return;
      throw Error("admissible short-port spectrum at k="+k);
    }
    const [L,d]=types[i],delta=BigInt(L-2*d);
    let b=bits;
    for(let q=0;q<=left;q++){visit(i+1,left-q,A+q*(1+d),b);b|=b<<delta}
  }
  visit(0,k,0,1n);counts.push(n);
}
console.log("Short-port multiset spectra k=2..11: "+counts.join(", ")+"; total "+states);
let chordCases=0;
for(const L of [5,9,10])for(let d=2;d<=Math.floor(L/2);d++){
  assert(forbidden(d+1)||forbidden(L-d+1),"chord escaped");chordCases++;
}
console.log("Induced-cycle chord checks: "+chordCases);
let triples=0, pairChecks=0;
function available(L,a,b){
  let d=Math.abs(a-b),out=[];
  for(const x of [d,L-d])for(const p of [8,16])if(2*x+1<=p-2&&p-2<=3*x+2)out.push(p);
  return out;
}
for(const L of [5,9,10]){
  for(let a=0;a<L;a++)for(let b=a+1;b<L;b++){
    if(L===5)assert(available(L,a,b).length,"pentagon pair");
    pairChecks++;
    for(let c=b+1;c<L;c++){
      assert([available(L,a,b),available(L,a,c),available(L,b,c)].some(x=>x.length),"triple");
      triples++;
    }
  }
}
console.log("Physical port pairs inspected: "+pairChecks+"; triples with an 8/16 route: "+triples);
let bills=0;
for(let k5=0;k5<=12;k5++)for(let k9=0;k9<=12;k9++)for(let k10=0;k10<=12;k10++){
  let t=5*k5+9*k9+10*k10,k=k5+k9+k10;if(!k)continue;
  const deficit=2*k5+5*k9+6*k10;
  assert(5*deficit>=2*t,"relative cell charge");
  for(const d0 of [0,1]){
    let b=Math.ceil((deficit+2-d0)/32);
    assert(240*b>=3*t,"full bound");
    bills++;
  }
}
console.log("Full mixed forest port charges: "+bills);
const escape=[9,10];
assert(escape.every(d=>!forbidden(d))&&[5,10].every(d=>!forbidden(d)),"countercontrol lengths");
console.log("Unrestricted short-port removal countercontrol: two Q bodies (5,10), contact distances (2,5); only simple Q cycle lengths 5,9,10, all allowed.");
console.log("All checks passed (finite arithmetic and geometry controls; not an unrestricted proof).");
