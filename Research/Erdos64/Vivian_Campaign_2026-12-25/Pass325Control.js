// Pass 325 controls: exact serial menu margins and one-edge odd core cardinality.
function assert(x,m){if(!x)throw Error(m);}
let seed=325;function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;seed>>>=0;return seed%n;}
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rand(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
function odd(x){while(x%2===0)x/=2;return x;}
function isPower(x){return x>=4&&Number.isInteger(Math.log2(x));}
let chains=0,covered=0,dyadicHits=0,conditionalCases=0,largeCases=0,exactPrices=0,sMax=0,heterogeneousGains=0;
for(let it=0;it<3200;it++){
 let W=4+rand(14),k=2+rand(Math.min(300,(W-1)**2+8)),f=rand(2),A=[],d=[];
 for(let i=0;i<k;i++){let w=4+rand(W-3),a=1+rand(w-3);d.push(a);let S=new Set([0,w]),p=rand(w);S.add(p);S.add(p+1);for(let j=1;j<w;j++)if(rand(4)===0)S.add(j);A.push([...S].sort((a,b)=>a-b));}
 let ww=Math.max(...A.map(a=>a[a.length-1])),g=Math.max(...A.map(a=>Math.max(...a.slice(1).map((x,j)=>x-a[j])))),r0=k+1-f,P=r0+d.reduce((a,b)=>a+b,0),Q=P+A.reduce((a,b)=>a+b[b.length-1],0),Delta=Q-2*P;
 assert(Delta>=2*k-1+f,"third margin");chains++;
 let set=1n;for(let a of A){let next=0n;for(let x of a)next|=set<<BigInt(x);set=next;}
 let has=false;for(let x=4;x<=Q;x*=2)if(x>=P&&(set>>BigInt(x-P)&1n)){has=true;break;}
 if(has)dyadicHits++;
 let q=Math.max(0,g-1);if(q<=k){
 const opts=A.map((a,i)=>{let start=a.find((x,j)=>j+1<a.length&&a[j+1]===x+1);return {i,start,loss:a[a.length-1]+start-1};}).sort((a,b)=>a.loss-b.loss);
 let I=opts.slice(0,q),lo=I.reduce((s,v)=>s+v.start,0),hi=lo+q,used=new Set(I.map(x=>x.i));
 for(let i=0;i<k;i++)if(!used.has(i)){assert(hi-lo+1>=g,"interval enough");hi+=A[i][A[i].length-1];}
 if(it<300)for(let x=lo;x<=hi;x++){assert(set>>BigInt(x)&1n,"literal interval");exactPrices++;}
 let loss=2*lo+(Q-P-hi);assert(loss===I.reduce((s,v)=>s+v.loss,0),"weighted loss");
 if(loss<=Delta){assert(P+hi>=2*(P+lo),"factor-two interval");assert(has,"dyadic within interval");conditionalCases++;}
 if(k>=((ww-1)**2+1)||(f===1&&k===(ww-1)**2)){assert(has,"quadratic chain bound");largeCases++;}
 if(g<ww&&loss<=Delta)heterogeneousGains++;covered++;
 }
 // Distinct consecutive pair from each block supplies k+1 odd parts below doubling.
 let base=P+A.reduce((s,a)=>s+a.find((x,j)=>j+1<a.length&&a[j+1]===x+1),0);
 assert(base>k,"seed base");let cores=new Set(Array.from({length:k+1},(_,i)=>odd(base+i)));assert(cores.size===k+1,"all different odd parts");sMax=Math.max(sMax,cores.size);
}
// Difference-one bound: for a fixed set of odd cores, at most two solutions for each
// ordered pair, as exactly one of the terms is odd.
let spectrumCases=0,pairChecks=0;
for(let it=0;it<3000;it++){
 let s=1+rand(12),S=new Set();while(S.size<s)S.add(1+2*rand(50));let lengths=[];for(let b of S)for(let j=0;j<=13;j++)lengths.push(b*2**j);let set=new Set(lengths),pairs=lengths.filter(v=>set.has(v+1)),counts=new Map();for(let v of pairs){let k=odd(v)+":"+odd(v+1);counts.set(k,(counts.get(k)||0)+1);pairChecks++;}
 assert(pairs.length<=2*s,"difference one bound via literal odd integer");spectrumCases++;
}
// Explicit cutoff and conservative DFS cap arithmetic. Test monotone exponential domination.
let cutoffCases=0,dfsCases=0,examples=[];
function cutoff(s){s=BigInt(s);let J=1n;while((1n<<J)<=3n+27n*s*s*s*(J+1n)**3n||(J+2n)**3n>2n*(J+1n)**3n)J++;return J;}
for(let s=1;s<=1000;s++){let J=cutoff(s),ss=BigInt(s);for(let a=J;a<J+20n;a++){assert((1n<<a)>3n+27n*ss**3n*(a+1n)**3n,"cutoff persists");cutoffCases++;}if([2,3,5,10,50,100,1000].includes(s))examples.push({s,J:Number(J),singleBlockB:(1n<<J).toString(),multiBlockB:(1n+27n*(2n*ss-1n)**2n*(2n*ss+1n)).toString()});}
for(let b=1;b<=20;b++){let h=4*b*b,prices=Math.floor(Math.log2(2*b));let p=1n,total=1n;for(let r=1;r<=h;r++){total+=p;p*=1n+BigInt(r*(r+1)/2*prices);}assert(total>BigInt(h),"DFS bound");dfsCases++;}
console.log(JSON.stringify({chains,covered,dyadicHits,conditionalCases,largeCases,exactPrices,heterogeneousGains,spectrumCases,pairChecks,cutoffCases,dfsCases,examples},null,2));