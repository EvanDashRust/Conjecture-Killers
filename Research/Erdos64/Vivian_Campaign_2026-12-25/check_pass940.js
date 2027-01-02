// Pass940 exact cut-deletion incidence quota checks.
const assert=(b,m)=>{if(!b)throw Error(m)};
let armCases=0,incidenceCases=0,highCases=0,bridgeCases=0;
for(let m=5;m<=16;m++)for(let a=0;a<=m;a++)assert(Math.min(a,m-a)<=m-3,"hub reserve");
for(let m=6;m<=14;m++)for(let k=2;k<=5;k++){
 const arr=Array(k).fill(0);
 function f(i,r){if(i===k-1){arr[i]=r;const big=arr.filter(a=>m-a<3);assert(big.length<=1,"two big sides");armCases++;return;}
 for(let a=0;a<=r;a++){arr[i]=a;f(i+1,r-a);}}
 f(0,m);
}
for(let d=3;d<=12;d++)for(let k=2;k<=Math.min(5,d);k++)for(let hub=0;hub<=Math.min(2,d-k);hub++){
 const e=Array(k).fill(1);
 function f(i,r){if(i===k-1){if(r<1)return;e[i]=r;const ordinary=e.filter(x=>d-x<=2).length;
  assert(ordinary<=(d>=5?1:d===4?2:3),"ordinary cut quota");
  if(d>=5){assert(ordinary<=1,"high cut quota");highCases++;}
  const strict=e.flatMap((x,i)=>d-x<=1?[i]:[]);
  for(const i of strict){assert(hub===0&&k===2&&e[1-i]===1,"defect-side bridge");bridgeCases++;}
  if(strict.length>=2)throw Error("two critical sides with no retained defect");incidenceCases++;return;}
 for(let x=1;x<=r-(k-i-1);x++){e[i]=x;f(i+1,r-x);}}
 f(0,d-hub);
}
console.log(JSON.stringify({armCases,incidenceCases,highCases,bridgeCases}));