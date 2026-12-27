// Pass 281: exact finite transport and dual-certificate controls.
// No third-party code or numerical LP solver. Run with node Pass281Control.js.
const assert=(x,m)=>{if(!x)throw Error(m)};
const gcd=(a,b)=>b===0?a:gcd(b,a%b);
function anyPath(A,marks,p) {
  const n=A.length;
  function visit(v,used,left) {
    if(!left)return marks[v];
    for(let w=0;w<n;w++)if(A[v][w]&&!used.has(w)){
      used.add(w); if(visit(w,used,left-1))return true; used.delete(w);
    }
    return false;
  }
  for(let v=0;v<n;v++)if(marks[v]&&visit(v,new Set([v]),p))return true;
  return false;
}
// All labelled radius-one balls of a maximum-degree-three graph.
let total=0,degreeOK=0,radiusOneOK=0,allGood=0,transportOK=0;
for(let n=1;n<=4;n++){
  const pairs=[];for(let a=1;a<n;a++)for(let b=a+1;b<n;b++)pairs.push([a,b]);
  for(let e=0;e<2**pairs.length;e++){
    const A=Array.from({length:n},()=>Array(n).fill(false));
    for(let a=1;a<n;a++)A[0][a]=A[a][0]=true;
    pairs.forEach(([a,b],i)=>{if((e>>i)&1)A[a][b]=A[b][a]=true});
    for(let mask=0;mask<2**n;mask++){
      const M=A.map((_,i)=>Boolean((mask>>i)&1));
      total++;
      if(n-1+Number(M[0])!==3)continue;
      degreeOK++;
      if(M[0]&&M.every(Boolean))radiusOneOK++;
      const noP2=!anyPath(A,M,2);
      if(M.every(Boolean)&&noP2)allGood++;
      if(noP2){
        const out=M[0]?M.slice(1).filter(x=>!x).length:0;
        const incoming=M[0]?0:M.slice(1).filter(Boolean).length;
        assert(out-incoming>= (M[0]?1:-1),"mark transport inequality");
        transportOK++;
      }
    }
  }
}
assert(allGood===0,"radius-one local rejection");
// Independently check the finite interval connectivity lemma for two gaps.
let windows=0,multiOwner=0;
for(let d=1;d<=128;d++){
  let p=1;while(p<=2*d)p*=2;
  const a=p-2*d,b=2*p-2*d,g=gcd(a,b),n0=a+b-g;
  for(let n=Math.max(1,n0-2);n<=n0+5;n++){
    const par=Array.from({length:n},(_,i)=>i);
    function root(i){while(par[i]!==i){par[i]=par[par[i]];i=par[i]}return i}
    for(let i=0;i<n;i++)for(const k of [a,b])if(i+k<n)par[root(i)]=root(i+k);
    if(n>=n0){
      for(let i=0;i<n;i++)assert(root(i)===root(i%g),"two-gap connectivity");
      multiOwner++;
    }
    windows++;
  }
}
// Exact certificate checker for a rational LP with integer rows a*x >= b.
// Any common denominator can be cleared in advance. Nonnegative integer weights
// give a verifiable inequality (sum w_i a_i)*x >= sum w_i b_i.
function dual(rows,weights,targetA,targetB){
  const A=targetA.map(()=>0n);let B=0n;
  rows.forEach((r,i)=>{const w=BigInt(weights[i]);assert(w>=0n,"negative weight");
    r.a.forEach((v,j)=>A[j]+=w*BigInt(v)); B+=w*BigInt(r.b)});
  assert(A.every((v,j)=>v===BigInt(targetA[j]))&&B>=BigInt(targetB),"invalid dual certificate");
}
// variables sigma, bad, far; 1-sigma <= bad+far, bad<=32*sigma,
// far<=tau=3/4.  Thus 132*sigma>=1. Scale inequalities by 4.
dual([{a:[4,4,4],b:4},{a:[128,-4,0],b:0},{a:[0,0,-4],b:-3}],[1,1,1],[132,0,0],1);
console.log(JSON.stringify({radiusOne:{labelledBalls:total,degreeOK,allMarksDegreeOK:radiusOneOK,goodBalls:allGood,markTransportTypes:transportOK},annularWindows:windows,twoGapConnected:multiOwner,exactDual:"132*sigma >= 1"},null,2));