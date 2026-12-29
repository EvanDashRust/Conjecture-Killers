// Pass 414 addendum: independent exact checks of the cardinality trimming ledger.
function run() {
  const assert=(x,m)=>{if(!x)throw Error(m)};
  let seed=41429;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed};
  let count=0,totalSurvivors=0;
  // Scale delta=1/D. Work entirely with integers for the loss thresholds.
  for(let t=0;t<5000;t++){
    const D=4+rnd()%20,n=16*D+(rnd()%1200),q=Math.ceil(n/D),L=8*D;
    let lengths=Array(q).fill(3),left=n-3*q;
    for(let i=0;i<q&&left>0;i++){let a=Math.min(left,rnd()%(12*D+1));lengths[i]+=a;left-=a}
    const long=new Set(lengths.map((v,i)=>v>L?i:-1).filter(i=>i>=0));
    assert(long.size*(L+1)<=n,"length ledger");
    assert(8*D*long.size<=n,"long cutoff");
    const chosenBadEdges=Math.floor(n/(16*D)),highSites=Math.floor(n/(8*D)),marks=Math.floor(n/(8*D));
    const bad=new Set(long);
    for(let i=0;i<2*chosenBadEdges;i++)bad.add(rnd()%q);
    for(let i=0;i<highSites;i++)bad.add(rnd()%q);
    for(let i=0;i<marks;i++)bad.add(rnd()%q);
    assert(2*D*(q-bad.size)>=n,"survivor ledger");
    totalSurvivors+=q-bad.size;count++;
  }
  return {count,totalSurvivors,scope:"Hypothetical packing lengths and incidence losses only; not a graph realizability check."};
}
const result=run();
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
