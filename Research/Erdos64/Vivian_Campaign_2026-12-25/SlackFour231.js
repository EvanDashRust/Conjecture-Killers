function run(){
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
const cube=[0];for(let e=0;e<128;e++)if(pop(e)===4)cube.push(e);
let moments=[];for(let k=0;k<=4;k++){let values=[];for(let m=0;m<128;m++)if(pop(m)===k){let s=cube.filter(e=>(e&m)===m).length;values.push(s);if(k<=3&&s%2)throw Error("nonzero low moment")}moments.push({k,subsets:values.length,counts:[...new Set(values)]})}
function degree(vals,d){let z=Uint8Array.from(vals);for(let j=0;j<d;j++)for(let x=0;x<z.length;x++)if(x>>j&1)z[x]^=z[x^(1<<j)];let dmax=-1;for(let i=0;i<z.length;i++)if(z[i])dmax=Math.max(dmax,pop(i));return dmax}
let seed=2312026;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function q(w){return (w+w*(w-1)/2)%2}
let degreeChecks=0;
for(let d=2;d<=8;d++)for(let l=1;l<=5;l++)for(let trial=0;trial<12;trial++){
 let forms=Array.from({length:l},()=>{let n=2+rnd(5);return {m:Array.from({length:n},()=>rnd(1<<d)),sh:Array.from({length:7},()=>rnd(1<<n))}});
 let vals=new Uint8Array(1<<d);for(let c=0;c<vals.length;c++)for(let e of cube){let p=1;for(let f of forms){let u=f.m.reduce((u,m,i)=>u|((pop(m&c)%2)<<i),0);for(let i=0;i<7;i++)if(e>>i&1)u^=f.sh[i];p&=1^q(pop(u))}vals[c]^=p}
 if(degree(vals,d)>2*l-4&&degree(vals,d)!==-1)throw Error("four-fold cancellation");
 degreeChecks++;
}
// Check deficit identities with all three low degrees allowed.
let wasteChecks=0;
for(let d=0;d<=3;d++)for(let removed=0;removed<=d;removed++){
 let below=Math.max(0,2-(d-removed)),old=Math.max(0,2-d);
 let hit=d===3&&removed>0?1:0;if(removed!==hit+below-old)throw Error("loss accounting");wasteChecks++;
}
let quotient=[]
for(let t=0;t<=3;t++)for(let c=-3;c<=3;c++){
 let maxD=t===0?0:2*t-2;let h=maxD-2*t+6+c;
 quotient.push({t,c,maxD,maxH:h,maxDistinctPairLabels:h<0?0:2**h})
}
return {weightFourMomentCounts:moments,degreeChecks,wasteChecks,quotient}
}
if(typeof module!=="undefined")module.exports=run;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));