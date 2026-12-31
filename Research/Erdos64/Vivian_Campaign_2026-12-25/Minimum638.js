// Pass 638: logarithmic concentration ledger and ring-shift-resistant numerical control.
let seed=638;const rand=n=>{seed=(seed*1664525+1013904223)>>>0;return seed%n};
const assert=(x,m)=>{if(!x)throw Error(m)};
let ledger=0,weighted=0,scales=0,pairs=0,rings=0;
for(let j=0;j<50000;j++){
  const rho=(1+rand(40))/100,C=1+rand(100),d=1+rand(100000),T=1+rand(100000);
  const W=Math.floor(((.5-rho)*d+C*T+1)/rho),a=rand(d+1),B=W+a;
  assert(B<=(C*T+1+d/2)/rho+1e-6,"cumulative menu ledger");
  ledger++;
}
for(let j=0;j<10000;j++){
  const n=2+rand(100),H=1+rand(10000);
  const ell=Array.from({length:n},()=>1+rand(500)),b=ell.map(v=>v+rand(10000));
  const D=ell.reduce((a,v)=>a+v,0),P=b.reduce((a,v)=>a+v,0);
  let kept=0,small=0;
  for(let i=0;i<n;i++){if(ell[i]*H/b[i]<D*H/(4*P))small+=ell[i];else kept+=ell[i];}
  assert(small<=D/4+1e-6&&kept>=3*D/4-1e-6,"weighted bad openings charge");weighted++;
}
const ceild=(a,b)=>(a+b-1n)/b;
const power=v=>v>0n&&(v&(v-1n))===0n;
const nextpow=v=>{let n=1n;while(n<v)n*=2n;return n;};
for(let k=5;k<=28;k++){
  const T=2n**BigInt(k),d=T,H=T**3n,m=T*T;
  const L=ceild(m,6n),U=5n*m/12n,J=H/m,Jmax=(T**4n/BigInt(k))/m;
  const q=Jmax*m+U,n=T/4n,gap=2n*(n-1n);
  assert(Jmax>=2n*(J+1n),"room for doubled dyadic at every ring size");
  assert(2n*d+gap+4n<4n*d,"cap low-low gap");
  assert(2n*U+4n+gap<m&&U+d+4n+gap<m,"cap high residues bounded away from zero");
  const samples=[d-2n,d-1n,d];
  for(let j=0;j<12;j++){let Q=(J+BigInt(j)*(Jmax-J)/11n)*m;for(const r of [L,L+1n,U-1n,U])samples.push(Q+r);}
  for(const a of samples)for(const b of samples)for(const g of [2n,4n,gap]){
    assert(!power(a+b+4n+g),"actual shifted cap pair");pairs++;
  }
  const sizes=[...Array.from({length:50},(_,i)=>BigInt(i+1)),1000n,m,5n*m,2n**60n];
  for(const z of sizes){const offsets=z<100n?Array.from({length:Number(z)+2},(_,i)=>BigInt(i)):[0n,1n,z/2n,z,z+1n];
    for(const r of offsets){
      if(z<=2n){assert(r<=2n*z&&power(z*d),"low prices supply all allowed shifts");}
      else{
        const s=ceild(z*L+r,m)*m;
        assert(s<=z*U+r,"residue multiple for high-price ring");
        const lo=z*J*m+s,hi=z*Jmax*m+s,P=nextpow(lo);
        assert(lo>=m&&P<=hi&&P%m===0n,"high ring hits dyadic with exact allowed shift");
      }
      rings++;
    }
  }
  assert(q/H>1n&&d*H/q>=BigInt(k-1),"unbounded ratio scale");scales++;
}
const result={ledger,weighted,scales,pairs,rings};
if(typeof text==="function")text(result);else console.log(JSON.stringify(result));