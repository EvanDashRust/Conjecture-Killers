// Pass 779 deterministic arithmetic/arc tests. No graph-order census.
const assert=(x,m)=>{if(!x)throw Error(m)};
const gcd=(a,b)=>b?gcd(b,a%b):a;
const power=(need,strict=false)=>{let D=1;while(strict?D<=need:D<need)D*=2;return D};
const mod=(a,L)=>(a%L+L)%L;
const dist=(a,b,L)=>Math.min(mod(a-b,L),mod(b-a,L));
const inter=(a,x,b,y,L)=>mod(a-b,L)<=y||mod(b-a,L)<=x;
let odd=0;
for(let m=2;m<=2048;m++){
 const n=2*m-1;
 assert(n%2===1&&gcd(n,m)===1,"odd shift cycle");
 for(let i=0;i<n;i++){let j=(i+m)%n;assert(Math.abs(i-j)===m||Math.abs(i-j)===m-1,"span");odd++}
}
let geometry=0, arithmetic=0;
for(const kind of ["half","quarter"])for(let s of [2,4,8,16,32])for(let H=2;H<=128;H++){
 if(kind==="quarter"&&(s<4||H%(s/2)!==s/4))continue;
 if(kind==="half"&&(2*H)%s!==0)continue;
 let delta=kind==="half"?s/2:s/4;
 let D=kind==="half"?power(2*H+2*s):Math.max(s,power(H,true));
 let M=D/s, m=kind==="half"?(D-2*H)/s:0;
 let n=(kind==="half"?20:80)*M,L=s*n;
 const us=kind==="half"?[1,2,3]:[2,3,4,5];
 const w=kind==="half"?m:2*M;
 const d1=delta,d2=s-delta;
 for(let d of [d1,d2]){
   let E=us.map(u=>2**u*D-2*H-d);
   assert(E.every(e=>e>0&&2*e+s<L),"positive short complement and gap");
   for(let a=0;a<E.length;a++)for(let b=a+1;b<E.length;b++){
     assert(dist(E[a],E[b],L)>s*w,"endpoint separation");
   }
   assert(E.every(e=>(e-d)%s===0),"same oriented residue");
   arithmetic++;
 }
 if(kind==="half"){
   assert(m>=2&&M>=m,"half sizes");
   assert(n-2*m-4>=4*(2*m-1),"clean odd window");
   assert(n>3*(m+1),"normal long record");
 }else{
   assert(n>6*(2*M+1)+4*M+2,"normal long record");
 }
 let eb=2**us.at(-1)*D-2*H-d1,ef=2**us.at(-1)*D-2*H-d2;
 // x_0=0, neighboring B sites are L-s+delta and delta.
 let Istart=L-s+delta;
 for(let j=1;j<n-1;j++){
   let y=s*j+delta;
   let left=inter(mod(y-eb,L),eb,Istart,s,L);
   let right=inter(y,ef,Istart,s,L);
   assert(!(left&&right),"one orientation avoids both A short arcs");
   const E=us.map(u=>2**u*D-2*H-(left?d2:d1));
   let endpoints=E.map(e=>mod(y+(left?e:-e),L));
   assert(endpoints.every(x=>x%s===0),"actual opposite-track endpoints");
   geometry++;
 }
}
let palette=0;
for(let miss=0;miss<4;miss++){
 let tracks=[0,1,2,3].filter(x=>x!==miss);
 for(let bits=0;bits<8;bits++){
   let ok=false;
   for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
     let opposite=(tracks[j]-tracks[i])%2===0;
     let equal=((bits>>i)&1)===((bits>>j)&1);
     if(opposite===equal)ok=true;
   }
   assert(ok,"three-track parity compatibility");palette++;
 }
}
console.log("Odd shift-cycle edges:",odd);
console.log("Half-/quarter-period complementary-price arithmetic:",arithmetic);
console.log("Actual cyclic arc orientation and endpoint separation:",geometry);
console.log("Three-distinct-residue parity assignments:",palette);
