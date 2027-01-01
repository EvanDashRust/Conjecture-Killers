// Pass 781: index arithmetic and exact geometry controls, not graph-order enumeration.
const assert=(v,m)=>{if(!v)throw Error(m)};
const power=(v,strict=false)=>{let d=1;while(strict?d<=v:d<v)d*=2;return d};
const gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(a,L)=>(a%L+L)%L;
const inter=(a,x,b,y,L)=>mod(a-b,L)<=y||mod(b-a,L)<=x;
const cd=(a,b,L)=>Math.min(mod(a-b,L),mod(b-a,L));
let periods=0,coverage=0,budgets=0,geometry=0;
for(let r=1;r<=512;r++){
 const R=r+1;
 for(let h=1;h<=r;h++){
   const D=power(2*h,true),q=D-2*h,b=2*D-2*h;
   if(h%2===0){assert(q%4===0&&q/4<=r/2,"even period");periods++}
   else {assert(gcd(q/2,b/2)===1&&q/2+b/2-1<=4*r,"odd A-even propagation");periods++}
 }
 const F=r+2,oldM=2*r+8;
 assert(8*F+16*r+64<=1000*R,"752 local budget");
 assert(16*(F+oldM+r+16)<=1000*R,"754 local budget");
 assert(1000*R-2*r-12*(2*r+3)>=13*(r+2),"odd H clean run");
 assert(1000*R*R-2*r*80*R>=Math.max(1000*R,(210*r+80)*(2*r+4)),"quadratic total budget");
 budgets++;
}
for(let H=3;H<=511;H+=2){
 const D=Math.max(4,power(H,true)),d=D-H;
 for(let pairs of [[[0,3],[1,2]],[[0,3],[2,3]]]){
   for(let [a,b] of pairs){
     let f=mod(b-a,4)===mod(d,4),rev=mod(a-b,4)===mod(d,4);
     assert(f!==rev,"one equal-price orientation");
     let start=f?a:b,end=f?b:a;
     assert(mod(start+d,4)===end,"fixed track translation");
     coverage++;
   }
 }
}
for(let H=2;H<=128;H+=2){
 let D=power(2*H+8),M=D/4,m=(D-2*H)/4,N=100*M,L=4*N;
 assert(m>=2&&m<=M,"joint half m");
 for(let ax of [0,1]){
   let x=ax;
   let sh1=[x,2],sh2=[mod(x-2,L),2];
   for(let j=0;j<N;j++)for(let b of [2,3]){
     let y=4*j+b;
     // Both short endpoints normal, so y differs from each.
     if(y===(x+2)%L||y===mod(x-2,L))continue;
     let short=!inter(sh1[0],2,y,0,L)?sh1:sh2;
     assert(!inter(short[0],2,y,0,L),"one short avoids other-track y");
     let e=8*D-2*H-2,back=inter(mod(y-e,L),e,short[0],2,L),forward=inter(y,e,short[0],2,L);
     assert(!(back&&forward),"one maximum long direction avoids chosen short");
     let dir=back?1:-1;
     let endpoints=[1,2,3].map(u=>mod(y+dir*(2**u*D-2*H-2),L));
     assert(endpoints.every(z=>z%4===b-2),"actual partner even if different residue from x");
     for(let i=0;i<endpoints.length;i++)for(let k=i+1;k<endpoints.length;k++)assert(cd(endpoints[i],endpoints[k],L)>4*m,"normal endpoint spacing");
     geometry++;
   }
 }
}
console.log("Ancestor propagation arithmetic:",periods);
console.log("Equal-price pair-family orientation coverage:",coverage);
console.log("Uniform linear/quadratic slot budgets:",budgets);
console.log("Joint half-period other-track cyclic disjoint-arc controls:",geometry);
