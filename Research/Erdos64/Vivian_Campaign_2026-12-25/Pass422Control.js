// Pass 422 independent controls. Arithmetic and counting only.
// Run: node Pass422Control.js
function run(){
  let signedCases=0,frontierCases=0,bankCases=0;
  for(let q=4;q<=80;q++)for(let k=1;k<=q;k++)for(let joins=0;joins<=k+1;joins++){
    // Lower bound on selected slot's excess, other q-1 slots signed <=1.
    const totalSigned=q-1+joins-3*k;
    if(totalSigned>=3){
      if(2*k>q-3)throw Error('child count');
      const exterior=q-1+joins-3*(k-1);
      if(exterior>q+1||exterior-3>q-2)throw Error('child interval cap');
      signedCases++;
    }
  }
  for(let m=3n;m<=128n;m++)for(let s=2n;s<=30n;s++){
    let W=(1n<<32n)*m**17n,T=m*m*W,H=128n*T*T,sigma=2n*s-2n;
    let D=T+2n*T*(H+1n)*T;
    if(D>259n*T**4n)throw Error('D bound');
    const raw=5n*D+2n*sigma,cap=(1n<<139n)*m**76n+2n*sigma;
    if(raw>cap)throw Error('local price bound');
    let maxPath=s*((s+1n)+(s-2n)*cap);
    let count=0;for(let p=2n;p<=maxPath;p*=2n)count++;
    if(count!==maxPath.toString(2).length-1)throw Error('power count');
    frontierCases++;
  }
  // Synthetic bank counting using abstract repeated endpoint pairs and unique
  // witnessed exponents; test the combinatorial conclusion for tame members.
  let seed=422;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
  for(let t=0;t<20000;t++){
    const pairs=1+rand(35),limit=1+rand(40);
    let count=0;
    for(let i=0;i<pairs;i++){
      const used=new Set();let n=1+rand(100);
      for(let j=0;j<n;j++)used.add(1+rand(150));
      for(const exponent of used)if(exponent<=limit&&rand(2)===0)count++;
    }
    if(count>pairs*limit)throw Error('repeated bank power count');
    bankCases++;
  }
  // Negative control: scalar menus are not actual raw bodies. Each of 64
  // paths has the chosen interval [9,12], one private exceptional dyadic,
  // and a path of eight logical slots (one active plus seven bare).
  const menus=Array.from({length:64},(_,i)=>[9n,10n,11n,12n,1n<<BigInt(i+5)]);
  const isPow=x=>x>=4n&&(x&(x-1n))===0n;
  let negativePairs=0;
  for(let i=0;i<menus.length;i++)for(let j=i+1;j<menus.length;j++){
    for(const a of menus[i])for(const b of menus[j])if(isPow(a+b))throw Error('invalid negative fixture');
    negativePairs++;
  }
  return {signed_cases:signedCases,frontier_cases:frontierCases,bank_count_cases:bankCases,negative_fixture_parallel_paths:menus.length,negative_fixture_pair_checks:negativePairs,scope:'integer ledgers and abstract menu countercontrol; not a physical construction or Lean proof'};
}
const receipt=run(); if(typeof console!=="undefined")console.log(JSON.stringify(receipt,null,2));
