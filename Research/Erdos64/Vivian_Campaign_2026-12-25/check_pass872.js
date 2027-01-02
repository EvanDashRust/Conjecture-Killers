"use strict";
function ok(x){if(!x)throw Error("assert")}let residues=0,gcd=0,bounds=0,partition=0;
for(let k=3;k<=100;k++)if(k!==4){let rem=k,groups=[];while(rem>7){groups.push(3);rem-=3}if(rem===4){groups.pop();rem+=3}if(rem===6)groups.push(3,3);else groups.push(rem);ok(groups.every(x=>x===3||x===5||x===7)&&groups.reduce((s,x)=>s+x,0)===k);partition++;
 for(let M=8;M<=4096;M*=2)if(M>k){let A=Math.floor((M-1)/k);for(let j=1;j<=k-1;j++){let h=k-j;ok(j*A+h<=k*A&&k*A<M);bounds++;for(let r=0;r<=A;r++){let v=j*r+h;ok(v>0&&v<M);residues++}}}
}
// Divisibility: a dyadic proper path forces its common divisor to be dyadic;
// odd-cycle closure then requires a multiple of it among 1..k-1.
for(let k=3;k<=100;k++)if(k!==4)for(let g=1;g<=128;g++){
 let power=false;for(let p=4;p<=4096;p*=2)if(p%g===0)power=true;
 if(power){ok((g&(g-1))===0);let h=0;for(let j=1;j<k;j++)if(j%g===0)h=j;if(h)ok(g<=k-1);else ok(g>k-1);gcd++}
}
console.log(JSON.stringify({residues,gcd,bounds,partition}));
