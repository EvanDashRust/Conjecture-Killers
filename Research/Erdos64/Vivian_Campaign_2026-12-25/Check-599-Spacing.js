// Independent finite check of Mabel's polynomial spacing budgets.
// Run separately with Node.
"use strict";
const ok=(x,s)=>{if(!x)throw Error(s);};
let seed=1123599;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
const power=x=>x>0&&Number.isInteger(Math.log2(x));
let tests=0,occupied=0,holes=0,levelChecks=0,imageChecks=0;
for(let trial=0;trial<2200;trial++){
 let s=rand(7),L=2**s,n=8+rand(350),a=Array(n).fill(0),idx=[];
 // Greedy valid assignments in deliberately shuffled order, leaving holes.
 let order=Array.from({length:n},(_,i)=>i);
 for(let k=n-1;k>0;k--){let j=rand(k+1);[order[k],order[j]]=[order[j],order[k]];}
 for(let i of order){
   let cands=Array.from({length:s+1},(_,j)=>2**j);
   while(cands.length){let b=cands.splice(rand(cands.length),1)[0];if(idx.every(j=>!power(2*Math.abs(i-j)+b+a[j]))){a[i]=b;idx.push(i);break;}}
 }
 let h=n-idx.length,F=0;
 for(let j=0;j<=s;j++){
   const step=2**j,R=idx.filter(i=>a[i]>=step),Rnext=idx.filter(i=>a[i]>=2*step);
   const Hj=Math.max(...[-1,1].map(sign=>Rnext.filter(i=>a[i+sign*step]!==step).length));
   for(let sign of [-1,1]){
      let src=R.filter(i=>{for(let b=step;b<=2*L;b*=2)if(a[i+sign*b]>0&&a[i+sign*b]<step)return true;return false;});
      ok(src.length<=F,"lower-level displacement count");levelChecks++;
   }
   ok(Hj<=2*Rnext.length-R.length+step+h+F,"H recurrence");
   ok(R.length<=2*Rnext.length+step+h+F,"r recurrence");
   if(j<s){
     let images=new Set();
     for(let i of Rnext){let b=a[i]/2;for(let x of [i+b,i-b+2*L]){ok(!images.has(x),"distinct images");images.add(x);imageChecks++;}}
     ok(2*Rnext.length<=R.length+2.5*L+2*h+3*F,"image budget");
     ok(Hj<=3*(L+h)+4*F,"combined recurrence");
   }
   F+=Hj;levelChecks++;
 }
 ok(9*(n-h)<=10*(L+h)*10**s,"polynomial spacing");
 tests++;occupied+=idx.length;holes+=h;
}
console.log(JSON.stringify({tests,occupied,holes,levelChecks,imageChecks},null,2));
