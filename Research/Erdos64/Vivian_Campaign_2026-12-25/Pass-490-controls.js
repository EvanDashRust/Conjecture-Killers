// Pass 490: verify layered circular packing, mixed-tier cliques and exact dyadic deficits.
// Finite numerical ticket controls, not realizable graph claims.
const assert=(p,m)=>{if(!p)throw Error(m)};
const pow=x=>x>0&&(x&(x-1))===0;
const mod=(x,k)=>((x%k)+k)%k;
function bad(p,q,d,k){return d===0||pow(p+q+d)||pow(p+q+k-d)}
function okPair(i,j,p,q,k){let d=Math.abs(i-j);return !pow(p+q+d)&&!pow(p+q+k-d)}
let families=0,nextChecks=0,mixedChecks=0,massChecks=0,deficitChecks=0,cliqueChecks=0,weightedChecks=0;
function lam(A){let k=A.length;if(k%2||pow(k)||k<6)return;let K=2**Math.floor(Math.log2(k)),T=K/2,r=2*K-k;families++;
 // Verify actual arc condition independently.
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)for(let p of A[i])for(let q of A[j])assert(okPair(i,j,p,q,k),"original arc premise");
 // Multi-ticket next-scale label test.
 function labels(keep,wrap){let L=new Set(),R=new Set(),n=0,self=0;for(let i=0;i<k;i++)for(let p of A[i])if(keep(p)){let l=mod(i-p,k),rr=mod(i+p,k);assert(!L.has(l)&&!R.has(rr),"circular injection");L.add(l);R.add(rr);n++;if(p===K||wrap&&p===r/2)self++}let shifted=new Set([...L].map(x=>mod(x+2*K,k))),hit=[...R].filter(x=>shifted.has(x)).length;assert(hit===self,"only self overlap");assert(2*n-self<=k,"weighted next scale capacity");weightedChecks++}
 labels(p=>2*p>r&&p<=K,false);nextChecks++;
 if(pow(r)){labels(p=>p<=K,true);deficitChecks++}
 if(A.some(a=>a.length===0))return;
 let p=A.map(a=>Math.min(...a)),s=p.reduce((a,b)=>a+2*b,0);
 let a=p.filter(x=>x<T).length,b=p.filter(x=>x===T).length,c1=p.filter(x=>x===K).length,c2=p.filter(x=>x>K).length,c=c1+c2;
 assert(a<=c&&2*b+c1<=k&&3*c+c2>=k&&c>=Math.ceil(k/4),"general next-scale count");assert(3*(2*K*c1+4*K*c2)>=2*k*K,"separate high mass");
 let low=p.filter(x=>2*x<=r).length;assert(a+b<=c2+2*low,"deficit cutoff");assert(s>=2*K*(k-2*low),"deficit mass");
 let good=p.filter(x=>x<T&&k>=3*T-x).length;assert(good+2*b+c1<=k,"mixed-tier clique count");mixedChecks++;
 if(k>=3*T){assert(b<=c2&&c>=Math.ceil(k/3),"upper interval tail");assert(2*K*c1+4*K*c2>=k*K,"high tier pays whole baseline")}
 if(p.every(x=>x>=2)){assert(s>=k*K+4*Math.ceil(k/3),"universal additive mass");if(k>=3*T)assert(s>=k*K+2*k,"upper interval additive mass");massChecks++}
 if(pow(r)){let alpha=p.filter(x=>x===r/2).length,other=p.filter(x=>x<T&&x!==r/2).length;assert(c2>=other+b,"wrapped tier bound");assert(alpha<=r*Math.floor(k/r/3),"same-tier translated triangles");assert(s>=2*K*k-k*alpha+K*b,"wrapped mass");assert(s>=2*K*k-k*r*Math.floor(k/r/3),"triangle mass");if(r===2&&p.every(x=>x>=2))assert(s>=2*K*k,"two-below-power doubled mass");}
}
const P=[1,2,4,8,16,32];
function enumerate(k,opts){let A=[];function rec(){if(A.length===k){lam(A);return}let j=A.length;for(let O of opts){let good=true;for(let i=0;i<j&&good;i++)for(let p of A[i])for(let q of O)if(!okPair(i,j,p,q,k)){good=false;break}if(good){A.push(O);rec();A.pop()}}}rec()}
for(let k of [6,10])enumerate(k,P.slice(0,k===6?5:4).map(p=>[p]));
let opts=[];for(let mask=0;mask<8;mask++)opts.push(P.slice(0,3).filter((_,i)=>mask&(1<<i)));
enumerate(6,opts);
let seed=490;function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
for(let trial=0;trial<2000;trial++){let k=6+2*rand(50);if(pow(k))continue;let hi=2**Math.ceil(Math.log2(2*k)),A=Array.from({length:k},()=>[hi]);for(let t=0;t<5*k;t++){let i=rand(k),p=2**(1+rand(9));if(A[i].includes(p))continue;let good=true;for(let j=0;j<k&&good;j++)if(i!==j)for(let q of A[j])if(!okPair(i,j,p,q,k)){good=false;break}if(good)A[i].push(p)}lam(A)}
// General translated incompatibility clique: every token pair is forbidden or same-site different tier.
function clique(k,X){for(let i=0;i<X.length;i++)for(let j=i+1;j<X.length;j++){let [p,x]=X[i],[q,y]=X[j],d=mod(y-x,k);assert(d===0?p!==q:pow(p+q+d)||pow(p+q+k-d),"translated clique pair");cliqueChecks++}}
let lengthCases=0,specialLengths=0,checkedLocalCaps=0;
for(let k=6;k<=8192;k+=2){if(pow(k))continue;let K=2**Math.floor(Math.log2(k)),T=K/2,r=2*K-k;
 let X=[[K,0],[T,T],[T,-T]];for(let p=1;p<T;p*=2)if(k>=3*T-p)X.push([p,K-p]);clique(k,X);
 if(pow(r)){let d=K-r;clique(k,[[r/2,0],[r/2,d],[r/2,2*d]]);assert(k%r===0&&k/r%2===1,"dyadic deficit quotient");specialLengths++;assert(r*Math.floor(k/r/3)<=k/3,"residue refinement")}
 // Algebraic low-tier constraints and additive lower bounds, all possible integer class counts for small k.
 if(k<=80)for(let a=0;a<=k;a++)for(let b=0;b+a<=k;b++)for(let c1=0;c1+a+b<=k;c1++){let c2=k-a-b-c1;if(a>c1+c2||2*b+c1>k)continue;let mass=4*a+K*b+2*K*c1+4*K*c2;assert(mass>=k*K+4*Math.ceil(k/3),"universal additive algebra");if(k>=3*T&&b<=c2)assert(mass>=k*K+2*k,"upper interval algebra");checkedLocalCaps++}
 lengthCases++;
}
console.log(JSON.stringify({families,nextChecks,weightedChecks,mixedChecks,massChecks,deficitChecks,cliqueChecks,lengthCases,specialLengths,checkedLocalCaps},null,2));