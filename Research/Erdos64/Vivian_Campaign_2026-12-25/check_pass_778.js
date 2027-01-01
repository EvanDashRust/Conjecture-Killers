// Pass 778: arithmetic and circulant-deletion controls, not a graph-order census.
const assert=(v,m)=>{if(!v)throw Error(m)};
const gcd=(a,b)=>b?gcd(b,a%b):a;
const pow=h=>{let D=1;while(D<=2*h)D*=2;return D};
let thresholds=0;
for(let r=1;r<=512;r++){
  let P=1;while(2*P<=r)P*=2;
  for(let t=2;t<=8;t++){
    let b=0;
    for(let h=1;h<=r;h++)b=Math.max(b,2**(t-1)*pow(h)-2*h);
    assert(b===(2**(t+1)-2)*P,"max shift");
    thresholds++;
  }
}
let gcdChecks=0;
for(let L=3;L<=4096;L++)for(let h=1;h<=128;h++){
  const D=pow(h),a=D-2*h,b=2*D-2*h;
  assert(gcd(gcd(L,a),b)===gcd(L,gcd(a,b)),"cyclic gcd");
  if(L%4!==0&&b<L)assert(gcd(gcd(L,a),b)=== (L%2?1:2),"two-shift parity");
  gcdChecks++;
}
// Verify the exact finite threshold test for length in a sphere with no holes.
const maxCandidate=r=>{
 let P=1;while(2*P<=r)P*=2;
 let mx=[0,0];
 for(let L=3;L<=6*P;L++){
   if(L%4===0||(L&(L-1))===0)continue;
   const parity=L%2?0:1, q=2**parity;
   let obstruction=false;
   for(let h=1;h<=r;h++){
     let g=L;
     for(let D=pow(h);D-2*h<L;D*=2)g=gcd(g,D-2*h);
     if(g!==q){obstruction=true;break}
   }
   if(obstruction)mx[parity]=L;
 }
 return mx;
};
let cases=0;
// Small exact circulant controls for the four-generator, three-hole conclusion.
for(let L=13;L<=45;L++)for(let h=1;h<=8;h++){
 const D=pow(h),a=D-2*h,b=2*D-2*h;
 if(2*b>=L)continue;
 const g=gcd(gcd(L,a),b),m=L/g,aa=a/g,bb=b/g;
 assert(m>=5,"distinct symmetric shifts");
 const adj=Array.from({length:m},(_,i)=>[aa,bb,-aa,-bb].map(d=>(i+d+m)%m));
 const check=holes=>{
   const gone=new Set(holes);let root=0;while(gone.has(root))root++;
   let q=[root],seen=new Set(q);for(let i=0;i<q.length;i++)for(const j of adj[q[i]])if(!gone.has(j)&&!seen.has(j)){seen.add(j);q.push(j)}
   assert(q.length===m-gone.size,"three-hole connectivity");cases++;
 };
 check([]);
 // Translation symmetry: one hole can always be translated to zero.
 check([0]);
 for(let i=1;i<m;i++){
   check([0,i]);for(let j=i+1;j<m;j++)check([0,i,j]);
 }
}
console.log("Maximal shift formula:",thresholds,"radius/shift-count checks.");
console.log("Cyclic gcd:",gcdChecks,"checks.");
console.log("Four-generator circulants:",cases,"exact deletion cases.");
console.log("Exact sufficient exclusion cutoff; largest lengths not refused by the gcd criterion alone (odd, 2 mod 4):");
for(let r of [1,2,3,4,5,6,7,8,9,12,16,24,32,64,128])console.log(r,...maxCandidate(r));
