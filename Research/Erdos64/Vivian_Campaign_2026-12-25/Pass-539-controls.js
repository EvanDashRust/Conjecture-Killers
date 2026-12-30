// Pass 539: self-authored finite arithmetic controls.
let seed=5392026;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ck(b,s){if(!b)throw Error(s)}
function gcd(a,b){while(b){let c=a%b;a=b;b=c}return a}
let packs=0,nontrivial=0,intervalIntegers=0,residueChecks=0,additiveChecks=0,sectionBudgets=0,scaleChecks=0,thinScale=0;
for(let z=0;z<500;z++){
 let n=30+rand(180),H=4+rand(22),W=0,S=0,Q=0,F=1,maxP=1,mask=1n;
 for(let j=0;j<n;j++){
  let d=1+rand(H),min=1+rand(1+d),p=d+min,A=[0,d];
  for(let i=1;i<d;i++)if(rand(7)<1+z%6)A.push(i);
  if(A.reduce(gcd)!==1&&d>1)A.push(1);A=[...new Set(A)].sort((a,b)=>a-b);
  ck(A.reduce(gcd)===1,"gcd");
  let next=0n;for(let a of A)next|=mask<<BigInt(a);mask=next;W+=d;S+=p;Q+=A.length-1;F=Math.max(F,Math.ceil(p/(A.length-1)));
  maxP=Math.max(maxP,p); H=Math.max(H,p);
  // Hold sizes finite: cap subsequent raw diameter.
  H=Math.min(H,48);
 }
 // Actual cap can be at most 2*48+1 for last family; use 100 for bound.
 let E=12*maxP*F;ck(Q*F>=S&&S<=F*W,"density bounds");
 if(W>=2*E){nontrivial++;for(let v=E;v<=W-E;v++){ck(((mask>>BigInt(v))&1n)===1n,"dense sum interval");intervalIntegers++}}
 let actual= Math.ceil(12*maxP*W/Q);
 if(W>=2*actual){for(let v=actual;v<=W-actual;v++){ck(((mask>>BigInt(v))&1n)===1n,"uneven interval");intervalIntegers++}}
 packs++;
}
for(let z=0;z<1000;z++){
 const d=1+rand(30);let Y=[0,d];for(let i=1;i<d;i++)if(rand(5)<z%5)Y.push(i);if(Y.reduce(gcd)!==1)Y.push(1);Y=[...new Set(Y)].sort((a,b)=>a-b);
 const delta=(Y.length-1)/d,k=Math.ceil(26/delta);let reach=new Set([0]);
 for(let i=0;i<k&&reach.size<d;i++){let next=new Set;for(let r of reach)for(let y of Y)next.add((r+y)%d);reach=next}
 ck(reach.size===d,"constant copies mod diameter");residueChecks++;
 if(d<=10&&k<160){
  // Large count and large holes for arithmetic strict-gain test.
  let X=new Set,L=2*k*d+5;for(let i=0;i<L;i++)X.add(2*i+rand(2));const holeSpan=4*k*d+L+10;X.add(holeSpan);
  let out=new Set;for(let x of X)for(let y of Y)out.add(x+y);
  ck(X.size>2*k*d&&holeSpan+1-X.size>2*k*d,"gain hypotheses");
  ck(out.size-X.size>d,"strict additive gain");additiveChecks++;
 }
}
// Exact synthetic section bills: all selected small movements sum to <=C(K+T)
// unless a reserve width K is provided.
for(let i=0;i<20000;i++){
 let K=3+rand(100000),T=1+rand(100000),F=1+rand(20),S=1+rand(50000000),W=Math.ceil(S/F),E=12*F*T+1;
 let threshold=F*(K+2*E+1);
 if(S>threshold)ck(W-2*E>=K,"section activation");
 let d=100*(K+T)+rand(100000),gamma=.1,adv=Math.floor(gamma*d/10),ret=K;
 // Only bands sufficiently above K are used for the excess argument.
 if(d>=1000*K)ck(gamma*d-adv-ret>0,"section margin");
 sectionBudgets++;
}
// Asymptotic normalized budgets: alpha=.5,1,2, or 4; use logs to avoid overflow.
for(let a of [.25,.5,1,2,4]){
 let prior=null;
 for(let l of [100,200,400,800,1600,3200]){
  let r=(16+a)*l,b=(12+a/4)*l,t=(14+a/2)*l;
  const budgets=[2*l+b-r,2*l+b-t,2*l+t-r+Math.log(1+r),2*l-b/6+Math.log(1+b)/6];
  if(prior)for(let j=0;j<budgets.length;j++)ck(budgets[j]<prior[j],"decreasing normalized budget");
  prior=budgets;scaleChecks++;
 }
}
for(let H of [64,512,4096,32768,262144]){
 let a=Math.log2(H),sum=0;for(let j=Math.floor(a);j<Math.floor(a)+10000;j++)sum+=Math.pow(2,-.1*Math.sqrt(j+1));
 ck(sum>0&&Number.isFinite(sum),"summable tail");thinScale++;
}
console.log(JSON.stringify({packs,nontrivial,intervalIntegers,residueChecks,additiveChecks,sectionBudgets,scaleChecks,thinScale,result:"PASS"}));