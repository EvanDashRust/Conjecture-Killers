// Pass 910: metric upper rounding and exact arithmetic countercontrol.
const ok=(x,m)=>{if(!x)throw Error(m)};
const pairs=[[0,1],[0,2],[1,2]];
let count=0;const C=144,a=3,b=8,rho=b/a;
for(let x=0;x<30;x++)for(let y=0;y<30;y++)for(let z=0;z<30;z++){if((x+y)%2||(x+z)%2||(y+z)%2)continue;
 const e=[x/2,y/2,z/2],A=[3000,3400,3500],B=[9000,10000,11000],t=e.map((v,i)=>Math.floor((B[i]+v-C/2)/b));
 for(const [i,j] of pairs){const p=e[i]+e[j],M=B[i]+B[j]+p-C,s=t[i]+t[j];ok(b*s<=M,'upper');ok(a*s>(M-2*b)/rho-1e-8,'lower');count++}
}
let old=0,caps=0,short=0,shape=0,donor=0;
for(const h0 of [16,20,100,1000,10000,1000000]){
 const h=BigInt(h0),A=6n*h,B=16n*h,C0=64n;
 let L=1n;while(L<64n*h)L*=2n;
 const LL=16n*L,ML=8n*LL/5n,lowLeft=LL-B-4n;let D=1n;while(D<64n*(ML+B+2n))D*=2n;
 let Q=D;while(Q<D*BigInt(h0+16))Q*=2n;
 const menus=[D,Q].map(z=>[z-L-A-1n,8n*z/5n]);
 for(let k=0;k<2;k++){
  const z=[D,Q][k],[m,M]=menus[k];
  ok(L+m+A+2n===z+1n,'exact lower old window');ok(ML+M+B+2n<2n*z,'old upper window');old++;
  for(const c of [0n,1n,2n,h,4n*h,B+2n])for(let s=0n;s<=2n;s++){
   ok(lowLeft<=LL-c-s&&LL-c-s<=ML,'left cap');ok(m<=z-c-s&&z-c-s<=M,'right cap');caps++}
  // Every possible x<A is serviced; endpoints and midpoint prove interval inclusion.
  for(const x of [0n,1n,A/2n,A-1n]){ok(m<=z-L-x-2n&&z-L-x-2n<=M,'shortening');short++}
  ok(3n*(B+M-C0)<8n*(A+m+C0),'donor ratio interval too narrow');donor++;
 }
 ok(3n*(B+8n*L/5n-C0)<8n*(A+L+C0),'left first donor fail');ok(3n*(B+ML-C0)<8n*(A+lowLeft+C0),'left second donor fail');donor+=2;ok(8n*ML<=16n*(8n*L/5n)+23n*(ML-lowLeft)+40n,'left gap shape');shape++;const [a0,b0]=menus[0],[c0,d0]=menus[1];ok(c0-b0>B-A+1n,'large gap');
 ok(8n*d0<=16n*b0+23n*(d0-c0)+40n,'central gap shape');shape++;
}
console.log('upper metric rounding checks',count);
console.log('safe original windows',old,'cap endpoints',caps,'shortening endpoints',short,'donor failures',donor,'gap-shape checks',shape);
console.log('PASS: exact arithmetic/rounding controls, synthetic menus not real graphs.');
