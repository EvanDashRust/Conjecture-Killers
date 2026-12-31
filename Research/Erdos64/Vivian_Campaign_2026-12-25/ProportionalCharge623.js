// Pass 623: exact small numerical intervals and charge bookkeeping.
// Integer scale 20 for eta=1/20. Not a graph realization.
let seed=0x623a98;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
const den=20,eta=1;
function F(a){let v=-1e9;for(let i=0;i<a.length;i++){let j=i;while(j+1<a.length&&a[j+1]===a[j]+1)j++;v=Math.max(v,den*a[j]-(2*den-eta)*a[i]);i=j}return v}
function sum(a,b){let z=new Set;for(let i of a)for(let j of b)z.add(i+j);return [...z].sort((a,b)=>a-b)}
function menu(){let p=8+rand(33),d=1+rand(Math.floor(p/4)),a=[d,d+1,p];for(let x=d+2;x<p;x++)if(rand(3)!==0)a.push(x);return [...new Set(a)].sort((a,b)=>a-b)}
let rows=0,groups=0,smallChecks=0,bigBad=0;
for(let i=0;i<7000;i++){
 let k=1+rand(12),u=rand(k+4),A=Array.from({length:k},menu),H=1+rand(40);
 let small=[0],l=0,E=0,charge=0,good=0,big=0,full=[u],d=u;
 for(let a of A){let e=a[0],q=a[a.length-1];d+=e;full=sum(full,a);if(q<=H){small=sum(small,a);l++;}else{
  let bad=F(a)<den-eta*(e+1);if(bad){charge+=e+1;big++;let base=-(den-eta)*e,lower=den-eta-eta*e-den*(e+1);if(base<lower)throw Error("bad singleton");}else{good++;if(F(a)<den-eta-eta*e)throw Error("good witness")}
 }}
 // This generous universal allowance is not claimed optimal.
 let CH=150*den*H;if(F(small)<2*den*l-CH)throw Error("small group");
 let actual=F(full),lower=-eta*d-den*charge-CH-3*den;
 if(actual<lower)throw Error("scaled cap charge");
 // Recheck exact group-specific loss, including empty groups.
 let loss=Math.max(0,2*den*l-F(small));if(actual< -eta*d-den*charge-loss-3*den)throw Error("exact charge");
 rows++;groups+=k;smallChecks+=l;bigBad+=big;
}
console.log({rows,groups,smallChecks,bigBad});
// Count/weight envelope and dyadic-scale geometric aggregation.
let scales=0;for(let i=0;i<10000;i++){
 let r=2**(5+rand(35)),K=2**(10+rand(30)),n=r*K,H=n*Math.log2(2+r)/Math.sqrt(r);
 let actual=0;for(let j=0;j<100;j++){let P=H*2**j;actual+=n*(K/P)*Math.log2(2+P/K)**2}
 let bound=12*n*K/H*Math.log2(2+H/K)**2;
 if(actual>bound)throw Error("cap scale aggregation");scales++;
}
console.log({scales});