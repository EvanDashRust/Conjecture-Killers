// Pass 637: arithmetic for deletion-width transfer, cheap-template selection,
// and a numerical obstruction to proving the remaining branch by pair sums alone.
let seed=637;const rand=n=>{seed=(seed*1664525+1013904223)>>>0;return seed%n};
const assert=(x,m)=>{if(!x)throw Error(m)};
let ledger=0,packets=0,model=0,modelPairs=0;
for(let i=0;i<50000;i++){
  const C=1+rand(100),s=rand(1000),E=rand(1000),a=rand(1000),e1=rand(1000),e2=rand(1000);
  const maxS=Math.floor(2*(s+C*(2+11*s+E+a+e1)));
  const S=rand(maxS+1);
  const maxb=Math.floor(2*C*(2+S+s+E+e2));
  const b=rand(maxb+1);
  assert(b<=100*C*C*(s+1+E+a+e1+e2),"absolute width bound");
  ledger++;
}
for(let i=0;i<15000;i++){
  const B=100+rand(50000),theta=(1+rand(16))/32,cap=theta*B/4;
  const count=2+rand(200),terms=Array.from({length:count},()=>1+rand(10000));
  const sum=terms.reduce((a,b)=>a+b,0);let scaled=terms.map(v=>v*B/sum);
  if(Math.max(...scaled)>=cap)continue;
  let W=0,k=0;while(W<cap&&k<scaled.length)W+=scaled[k++];
  assert(W>=cap&&W<=2*cap+1e-8,"one small packet at positive fraction");
  packets++;
}
// Abstract identical menus, not graph constructions.
// T=2^k, positions 2i, d=T, H=T^3, q~T^4/k, m=T^2.
for(let k=5;k<=28;k++){
  const T=2n**BigInt(k),H=T**3n,m=T*T,q0=T**4n/BigInt(k);
  const q=(q0/m)*m+m/4n;
  const n=T/4n,maxGap=2n*(n-1n);
  const e=T;
  const isPower=v=>v>0n&&(v&(v-1n))===0n;
  assert(isPower(e),"supplied genuine numerical even power");
  assert(2n*e+2n+maxGap<4n*e,"low-low sums stay strictly between powers");
  assert(m/8n+e+2n>0n&&m/4n+e+1n+maxGap<m,"high-low residues");
  assert(m/4n+2n>0n&&m/2n+maxGap<m,"high-high residues");
  assert(q>H&&e*H/q>=BigInt(k-1),"unbounded-ratio product");
  // Exact smaller-scale checks on sample allowed high prices and station gaps.
  const highs=[];
  const blocks=(q-H)/m;
  for(let a=0;a<16;a++){
    const B=H+BigInt(a)*blocks/16n*m;
    for(const r of [m/8n,m/8n+1n,m/4n-1n,m/4n]) highs.push(B+r);
  }
  const menu=[e,e+1n,...highs.filter(v=>v>H&&v<=q)];
  for(const v of menu)for(const w of menu)for(const g of [2n,4n,maxGap]){
    assert(!isPower(v+w+g),"sample abstract pair avoidance");
    modelPairs++;
  }
  model++;
}
const result={ledger,packets,model,modelPairs};
if(typeof text==="function")text(result);else console.log(JSON.stringify(result));