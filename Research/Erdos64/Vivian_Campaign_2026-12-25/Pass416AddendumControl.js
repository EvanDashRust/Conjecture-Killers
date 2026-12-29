// Pass 416 addendum: verify bounded-menu sum saturation using explicit small DP.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 let cases=0,intervalTests=0,overlapTests=0,negative=0;
 for(let H=2;H<=12;H++)for(let mask=1;mask<(1<<H);mask++){
  const A=Array.from({length:H},(_,i)=>i+1).filter((_,i)=>mask>>i&1);
  if(A.length<2)continue;
  const a=A[0],b=A[A.length-1],g=A.reduce((d,x)=>gcd(d,x-a),0);
  if(g>2)continue;
  const B=A.map(x=>(x-a)/g),M=(b-a)/g,Q=[0],val=Array(M).fill(null),cnt=Array(M).fill(null);val[0]=cnt[0]=0;
  for(let i=0;i<Q.length;i++){const r=Q[i];for(const x of B){let z=(r+x)%M;if(val[z]===null){val[z]=val[r]+x;cnt[z]=cnt[r]+1;Q.push(z)}}}
  assert(Q.length===M,"residue reachability");
  const V=Math.max(...val),E=Math.max(...val.map((v,i)=>M*cnt[i]-v));
  assert(V<=M*(M-1)&&E<=M*(M-1),"certificate size");
  let S=new Set([0]);
  for(let n=1;n<=2*M+3;n++){let T=new Set();for(const y of S)for(const x of B)T.add(y+x);S=T;for(let x=V;x<=n*M-E;x++){assert(S.has(x),"sum saturation");intervalTests++}}
  let K=2*Math.ceil(Math.max(4,(2*a+g*(V+E))/(b-a),(g*(E+2*V))/(4*b-2*a),V+E+1)/2)+2;
  for(let tau=1;tau<=7;tau++){
    let lo=a*tau*K+g*V,hi=b*tau*4*K-g*E;assert(hi>=2*lo,"doubling");
    for(let k=K;k<4*K;k+=2)assert(a*tau*(k+2)+g*V<=b*tau*k-g*E+g,"overlap");
    let pow=1;while(pow<lo)pow*=2;assert(pow<=hi&&pow%g===0,"power");
    let ok=false;for(let k=K;k<=4*K;k+=2)if(pow>=a*tau*k+g*V&&pow<=b*tau*k-g*E&&(pow-a*tau*k)%g===0)ok=true;
    assert(ok,"no clique cycle length");overlapTests++;
  }
  cases++;
 }
 const A=[5,7];for(const x of A)for(const y of A){let n=x+y;assert((n&(n-1))!==0,"parallel counterexample");negative++}
 return {cases,intervalTests,overlapTests,negative,scope:"Exact small-menu arithmetic only; balanced clique theorem is a published input."};
}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
