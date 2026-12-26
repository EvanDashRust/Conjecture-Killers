function run(){
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
let truncChecks=0,truthChecks=0,deltaChecks=0,translationChecks=0,dimensionChecks=0,smallQuotient=[];
for(let k=1;k<=2;k++)for(let v=k+1;v<=16;v++){
 const cutoff=v-k-1;
 for(let w=0;w<=v;w++){
   let parity=0;
   // Pascal recurrence counts subsets by cardinality mod 2, independently of direct evaluation.
   let p=Array(w+1).fill(0);p[0]=1;
   for(let i=0;i<w;i++)for(let j=i+1;j>=1;j--)p[j]^=p[j-1];
   for(let j=0;j<=Math.min(cutoff,w);j++)parity^=p[j];
   if(w===0&&parity!==1||w>=1&&w<=cutoff&&parity!==0)throw Error("truncated");
   truncChecks++;
 }
 // Literal subset sum at every bit vector in the finite small space.
 if(v<=9)for(let x=0;x<1<<v;x++){
   let sum=0;for(let m=x;;m=(m-1)&x){if(pop(m)<=cutoff)sum^=1;if(m===0)break}
   let w=pop(x);if(w===0&&sum!==1||w>=1&&w<=cutoff&&sum!==0)throw Error("literal");
   truthChecks++;
 }
}
function degree(values,n){const z=Uint8Array.from(values);for(let j=0;j<n;j++)for(let x=0;x<z.length;x++)if(x>>j&1)z[x]^=z[x^(1<<j)];let d=-1;for(let x=0;x<z.length;x++)if(z[x])d=Math.max(d,pop(x));return d}
for(let d=0;d<=12;d++){let values=new Uint8Array(1<<d);values[0]=1;if(degree(values,d)!==d)throw Error("delta");deltaChecks++}
let state=399281;
function rnd(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n}
for(let d=2;d<=10;d++)for(let l=1;l<=5;l++)for(let trial=0;trial<25;trial++){
 const forms=Array.from({length:l},()=>{let n=1+rnd(7);return{masks:Array.from({length:n},()=>rnd(1<<d)),shift:rnd(1<<n)}});
 const values=new Uint8Array(1<<d);
 // q evaluates to 1 for physical coordinate weight 1 or 2 mod four.
 function q(w){return (w+w*(w-1)/2)%2}
 for(let x=0;x<values.length;x++){let p=1,p2=1;for(let f of forms){let u=f.masks.reduce((u,m,i)=>u|((pop(m&x)%2)<<i),0);p&=1^q(pop(u));p2&=1^q(pop(u^f.shift))}values[x]=p^p2}
 if(degree(values,d)>2*l-1)throw Error("translation degree");translationChecks++;
}
for(let k=1;k<=2;k++)for(let del=-k;del<=k;del++)for(let t=0;t<=20;t++)for(let E=0;E<=20;E++){
 let a=1000,b=a+del,dA=2*k-2*del,dB=2*k+2*del,EA=E,EB=E+del;if(EB<0)continue;
 let r=5;if(EB<r-3)continue;
 let nC=a-t-dA-r-(EB-(r-3)),W=b-1-nC,U=3*t+EA;
 if(W!==U-2*t+2*k+2)throw Error("dimensions");
 if(3*a+EA-dA!==3*b+EB-dB)throw Error("degree sums");dimensionChecks++;
}
for(let k=1;k<=2;k++)for(let t=0;t<=k;t++)smallQuotient.push({k,t,quotientDimension:2*k+2-2*t,maxLabels:2**(2*k+2-2*t)})
return {truncChecks,truthChecks,deltaChecks,translationChecks,dimensionChecks,smallQuotient}
}
if(typeof module!=="undefined")module.exports=run;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));