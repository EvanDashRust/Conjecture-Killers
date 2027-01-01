// Pass 777: arithmetic checks for the shifted line-set contraction and the short-ear halo bill.
// No graph census; the paper proves the structural claims.
const assert=(x,msg)=>{if(!x)throw Error(msg)};
let shifts=0;
for(let s=4n;s<=8n;s+=2n){
  const P=4096n;
  assert(2n**23n*(P+6n*s)**17n<(3n*P)**17n,"two clusters");
  assert(3n**23n*(5n*P+60n*s)**17n<(23n*P-12n*s)**17n,"three clusters");
  shifts++;
}
assert(4096n**23n<128n**40n,"base constant");
const forbidden=n=>{for(let d=1;d<=2*n;d*=2)if(2*d<=3*n&&n<=d)return true;return false};
for(let ell=2;ell<=4;ell++)assert(forbidden(2*ell),"neutral ear forbidden");
let near=0, far=0;
for(let P=32;P<=512;P*=2)for(let L=P+1;3*L<4*P;L++){
  for(let ell=2;ell<=4;ell++)for(let d=ell;2*d<=L;d++){
    if(forbidden(L-d+ell)||forbidden(d+ell))continue;
    assert(d>ell,"positive saving");
    if(d-ell<L-P){assert(Math.floor((3*d+1)/2)<=8*(d-ell),"near interval bill");near++}
    else {assert(3*(d-ell)>3*L-2*P,"far");assert(4*d>L,"far half split");far++}
  }
}
const P=2n**192n;
// 17.28 P^(-4/25) < 1/1024
assert((432n*1024n)**25n<25n**25n*P**4n,"far chord normalized");
// 10,616,832 P^(-3/20) < 1/32
assert((10616832n*32n)**20n<P**3n,"far ear normalized");
// 442.5/1024 + 1/1024 + 1/32 < 1/2
assert(885n+2n+64n<1024n,"final normalized bill");
console.log("Shifted contraction:",shifts,"shifts; exact base, two-/three-cluster inequalities passed.");
console.log("Admissible bounded-ear arithmetic:",near,"near,",far,"far cases; savings and split bounds passed.");
console.log("Explicit threshold P>=2^192, Delta<=P/1024: exterior-halo loss < P/2.");
