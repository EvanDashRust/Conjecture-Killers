"use strict";
const out={moduli:0,circuitLengths:0,offsets:0,randomPhysicalCycles:0,repeatResidues:0,ledgerChecks:0};
function ok(v,msg){if(!v)throw Error(msg);}
function hasPower(a,b){let x=4n;while(x<a)x*=2n;return x<=b;}
for(let p=4;p<=4096;p*=2){out.moduli++;for(let k=2;k<=p/2;k++){out.circuitLengths++;for(let j=1;j<=Math.floor((3*k-1)/2);j++){ok(j%p!==2*k%p,"offset residue");out.offsets++;}}}
let seed=0xa405c0de;function r(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n;}
for(let z=0;z<20000;z++){
 let p=1n<<BigInt(2+r(9)),k=2+r(Number(p/2n)-1),L=0n,c=0n;
 for(let a=0;a<k;a++){let weight=(1n+(BigInt(r(10000))<<BigInt(r(64))))*p;L+=weight+2n;c+=BigInt(1+r(3));}
 ok(hasPower(L,2n*L-c),"cycle has dyadic");out.randomPhysicalCycles++;
 let D=1n<<BigInt(1+r(80));ok((D-1n)%p!==0n,"repeat distinct residues");out.repeatResidues++;
 let h=2+r(1000),mu=r(2000),B=r(6*h+2*mu+7),E=r(47*h),runs=Math.floor(3*B/2+E),pp=Number(p);
 let n=h+B+3*B+E+2*pp*(h+runs);
 ok(n<=(3*pp+4)*B+(96*pp+48)*h,"first count");ok(n<=(114*pp+72)*h+(6*pp+8)*mu+18*pp+24,"rank count");out.ledgerChecks++;
}
console.log(JSON.stringify(out,null,2));
