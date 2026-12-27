// Pass 282 arithmetic ledger. All arithmetic exact BigInt; n itself is not constructed
// for the enormous core cutoff. Power-of-two log upper bounds suffice.
const A=(x,m)=>{if(!x)throw Error(m)};
const cl2=n=>{let x=n-1n,k=0n;while(x>0n){x>>=1n;k++}return k};
const ceil=(a,b)=>(a+b-1n)/b;
const max=(a,b)=>a>b?a:b;
let cases=0,sep=0;
const results=[];
for(const lam of [100n,101n,200n,1000n,10000n,1000000n,1000000000n,1000000000000n,1n<<100n]){
 const h=cl2(16n*lam), H0=cl2((1n<<40n)*lam),B=16n*lam*h,C=B*(cl2(B+2n)-1n)+1n;
 const L0=max(ceil(1n<<71n,20n*lam),(1n<<40n)*lam*H0*H0);
 A(2n*lam*(L0+1n)>=4000n*C,"return-to-old-rule tilt");
 for(const fac of [1n,2n,10n,100n,1n<<20n]){
  const L=L0*fac,R=20n*lam*L,ell=cl2(R),a=8000n*lam*ell,kappa=4000n*lam*ell,DC=2n*(C+lam*ell);
  A(R>=(1n<<71n)&&L<=R,"stable budget");
  A(L>=(1n<<35n)*lam*ell*ell,"log envelope");
  A(L-2n>=1000n*ell,"n dominates R^1000");
  A(B<a&&a<=R&&6n*h<=(1n<<h),"good cutoff");
  A(B*2n<=kappa&&C<=17n*lam*ell*ell,"charge bounds");
  A(1n+2n*ell+a*(1n+325n*ell)<=L/1000n,"small light exceptional exponent");
  A(654n*ell<=L/1000n,"polynomial exceptional exponent");
  A(4n*kappa<=lam*(L-1n),"volume absorption");
  A(4000n*DC<=lam*(L-1n),"bad link fraction");
  A(2000n*DC<=L&&DC<=R*R,"paid error and matching budgets");
  A(1n+54n*ell+2n*(B+2n)<L-2n,"physical dyadic scale");
  cases++;
 }
 results.push({lambda:lam.toString(),B:B.toString(),L0:L0.toString(),epsilonDenominator:(2n*lam*(L0+1n)).toString()});
}
for(const r of [2n,3n,10n,100n,1n<<10n]){
 const n=2n*r**2000n;const m=9n*n/20n;
 A(m>n/10n+(r**600n+r**5n+4n)*r*r,"separator DFS gap");sep++;
}
console.log(JSON.stringify({exactLedgerCases:cases,separatorArithmeticCases:sep,examples:results},null,2));