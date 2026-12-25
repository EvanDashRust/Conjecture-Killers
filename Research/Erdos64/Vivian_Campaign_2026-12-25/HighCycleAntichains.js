// Pass 143. Exact antichain computation using CorrectedTurnMenus.json.
// All menus are sets of physical internal path lengths. Charge one connector
// per crossed module, then take Minkowski sums by Boolean convolution.
// Run: node HighCycleAntichains.js
// No dependency other than Node's standard fs and path modules.
function run(raw) {
  const ds=[6,7,8,10], g=[5,7,10,28];
  const mask=a=>a.reduce((m,x)=>m|(1n<<BigInt(x+1)),0n);
  const vals=x=>{const r=[];for(;x;x&=x-1n)r.push((x&-x).toString(2).length-1);return r};
  const pop=x=>{let n=0;while(x){x&=x-1n;n++}return n};
  function minimal(A){
    const a=[...new Set(A)].map(x=>[pop(x),x]).sort((x,y)=>x[0]-y[0]);
    const out=[];for(const [,x] of a)if(!out.some(y=>(x&y)===y))out.push(x);
    return out;
  }
  function sum(x,y){let z=0n;for(const b of vals(y))z|=x<<BigInt(b);return z}
  function prod(A,B){const seen=new Set;for(const x of A)for(const y of B)seen.add(sum(x,y));return minimal(seen)}
  function stats(x){
    const a=vals(x);let margin=-Infinity,width=-1;
    for(let i=0,j=0;i<a.length;i=j+1){
      j=i;while(j+1<a.length&&a[j+1]===a[j]+1)j++;
      if(a[j]-a[i]>=13)margin=Math.max(margin,a[j]-2*a[i]);
      width=Math.max(width,a[j]-a[i]);
    }return {margin,width};
  }
  const check=(c,msg)=>{if(!c)throw Error(msg)};
  const M={};for(const d in raw)M[d]=minimal(raw[d].map(mask));
  const pooledH=minimal(ds.flatMap(d=>M[d])),pooledL=minimal([3,4,5].flatMap(d=>M[d]));
  const extremes={};for(const d in raw)extremes[d]={
    margin:Math.min(...raw[d].map(a=>a.at(-1)-2*a[0]-1)),
    gap:Math.max(...raw[d].map(a=>Math.max(0,...a.slice(1).map((x,i)=>x-a[i]))))
  };
  check(JSON.stringify(Object.values(extremes).map(q=>q.margin))===JSON.stringify([-1,-3,-1,5,7,10,28]),"extrema");
  check(Object.values(extremes).every(q=>q.gap<=14),"gap");
  // DP indexed by ordered degree-count vector; inclusion-minimal supports.
  const combinations=(n,k=4)=>k===1?[[n]]:Array.from({length:n+1},(_,i)=>combinations(n-i,k-1).map(a=>[i,...a])).flat();
  const D=new Map([["0,0,0,0",[1n]]]), rows={};
  for(let n=1;n<=6;n++){
    const r=[];
    for(const c of combinations(n)){
      const i=c.findIndex(x=>x>0),p=c.slice();p[i]--;
      const A=prod(D.get(p.join(",")),M[ds[i]]);D.set(c.join(","),A);
      const S=A.map(stats),margin=Math.min(...S.map(x=>x.margin)),width=Math.min(...S.map(x=>x.width));
      const expected=c.reduce((s,x,i)=>s+x*g[i],0);
      const delta=Number.isFinite(margin)?margin-expected:null;
      if(n===6)check(delta>=0&&width>=63,"six-high seed");
      if(n===4)check(delta===(c[1]===0&&c[3]===0?-6*c[0]:0),"four-high exceptions");
      if(n===5)check(delta===(c[1]===0&&c[3]===0?Math.min(0,9-6*c[0]):0),"five-high exceptions");
      if(n===2&&c[3])check(delta===0,"degree-ten pair");
      r.push({counts:c,margin:Number.isFinite(margin)?margin:null,width,delta,states:A.length});
    }rows[n]=r;
  }
  // Independently pool all high and low menus and count avoiding pairs of
  // inclusion-minimal support masks. Do not discard a partial mask for hitting
  // a power: a later positive shift could remove that power.
  let high=[1n],HP=[high];for(let h=1;h<=10;h++){high=prod(high,pooledH);HP.push(high)}
  let P=0n;const bound=10*Math.max(...ds.flatMap(d=>raw[d].map(a=>a.at(-1)+1)))+16*Math.max(...[3,4,5].flatMap(d=>raw[d].map(a=>a.at(-1)+1)));
  for(let p=4;p<=bound;p*=2)P|=1n<<BigInt(p);
  let low=[1n],scan=[];
  for(let l=0;l<=16;l++){
    if(l)low=prod(low,pooledL);
    const count=[];
    for(let h=1;h<=10;h++){let bad=0;for(const x of HP[h])for(const y of low)if(!(sum(x,y)&P))bad++;count.push(bad)}
    scan.push({l,states:low.length,avoiding:count});
  }
  for(let l=0;l<=8;l++)check(scan[l].avoiding[3]===0,"four-high short return");
  for(let l=0;l<=13;l++)check(scan[l].avoiding.slice(4,8).every(x=>x===0),"five-high short return");
  for(let l=0;l<=14;l++)check(scan[l].avoiding.slice(5,8).every(x=>x===0),"six-high short return");
  for(let l=0;l<=15;l++)check(scan[l].avoiding.slice(6,9).every(x=>x===0),"seven-high short return");
  for(let l=0;l<=16;l++)check(scan[l].avoiding.slice(7,10).every(x=>x===0),"eight-high short return");
  // Weight bound for cycles of length >= 5; the six-high seed handles h>=6.
  const weightByLength=[];
  for(let L=5;L<=50;L++){
    let W=-3;
    for(let h=1;h<=Math.min(5,L);h++)for(const p of rows[h]){
      const gain=p.counts.reduce((s,x,i)=>s+x*g[i],0);
      const upper=Math.min(gain-(L-h),p.margin===null?Infinity:gain-p.margin-3);
      W=Math.max(W,upper);
    }weightByLength.push({length:L,upper:W});
  }
  check(weightByLength.filter(x=>x.length>=40).every(x=>x.upper<=0),"positive cycle length");
  check(weightByLength.filter(x=>x.length>=48).every(x=>x.upper<=-3),"long cycle bound");
  return {extremes,menuCounts:Object.fromEntries(Object.entries(M).map(([d,a])=>[d,a.length])),
    pooledHigh:pooledH.length,pooledLow:pooledL.length,highStates:HP.map(a=>a.length),rows,scan,weightByLength};
}

const fs=require("node:fs"), path=require("node:path");
const raw=JSON.parse(fs.readFileSync(path.join(__dirname,"CorrectedTurnMenus.json"),"utf8"));
console.log(JSON.stringify(run(raw),null,2));
