// After absorbing every allowed Q4 double contact and suppressing singleton connectors,
// verify the exact parallel-link exclusion and dyadic compressed-cycle scale transfer.
const fs=require("node:fs"),path=require("node:path");
const raw=JSON.parse(fs.readFileSync(path.join(__dirname,"CorrectedTurnMenus.json"),"utf8"));
const D=JSON.parse(fs.readFileSync(path.join(__dirname,"N6MergedDoubleContactData.json"),"utf8"));
const A=[2,3,4,10,11,12],B=[5,6,7,8,9,10,11,12],N=[A,B,[4,6,7,8,9,10,11,12],...D.merged.flatMap(x=>[x.N,x.Q,x.C])];
const mask=a=>a.reduce((m,x)=>m|1n<<BigInt(x),0n),vals=x=>{let r=[];for(;x;x&=x-1n)r.push((x&-x).toString(2).length-1);return r};
const pop=x=>{let n=0;for(;x;x&=x-1n)n++;return n};
const sum=(x,y)=>{let z=0n;for(let a of vals(y))z|=x<<BigInt(a);return z};
const minimal=A=>{let r=[];for(let [,x] of [...new Set(A)].map(x=>[pop(x),x]).sort((a,b)=>a[0]-b[0]))if(!r.some(y=>(x&y)===y))r.push(x);return r};
const hasPower=x=>{for(let p=4;p<x.toString(2).length;p*=2)if(x&(1n<<BigInt(p)))return true;return false};
let noParallel=0;for(let i=0;i<N.length;i++)for(let j=i;j<N.length;j++)for(let c=2;c<=4;c++){
 if(!hasPower(sum(mask(N[i]),mask(N[j]))<<BigInt(c)))throw Error("parallel links not excluded");
 noParallel++;
}
const real=[];for(const d in raw)for(let a of raw[d])if(!(d==="3"&&a.length===1&&a[0]===0))for(let L of N)real.push(mask(L.flatMap(i=>a.map(j=>i+j+2))));
const direct=[];for(let c of [1,2])for(let L of N)direct.push(mask(L.map(x=>x+c)));
const paired=[];for(let i=0;i<direct.length;i++)for(let j=i;j<direct.length;j++)paired.push(sum(direct[i],direct[j]));
const C=minimal([...real,...paired]),P=[...new Set(C.flatMap(a=>C.map(b=>sum(a,b))))],Q=[...new Set(P.flatMap(a=>P.map(b=>sum(a,b))))];
if(C.length!==21||P.length!==175||Q.length!==2418)throw Error("antichain or sum counts");
const rows=C.map(vals);
for(let a of rows)if(a.at(-1)<16||a[0]>25||2*a.at(-1)<5*a[0]-16||a.slice(1).some((x,i)=>x-a[i]>5))throw Error("affine bound or gap");
if(P.some(x=>!hasPower(x)))throw Error("two-unit case");
let minWidth=Infinity;for(let q of Q){let a=vals(q);if(a.length!==a.at(-1)-a[0]+1||a.at(-1)-a[0]<32)throw Error("four-unit interval");minWidth=Math.min(minWidth,a.at(-1)-a[0])}
console.log(JSON.stringify({noParallel,unitAntichain:rows,pairMasks:P.length,fourMasks:Q.length,minWidth},null,2));
