// Pass 780 path-margin and budget controls (no graph-order search).
const assert=(v,m)=>{if(!v)throw Error(m)};
const power=(v,strict=false)=>{let D=1;while(strict?D<=v:D<v)D*=2;return D};
let half=0,quarter=0;
for(const kind of ["half","quarter"])for(const s of [2,4,8,16,32])for(let H=2;H<=512;H++){
 if(kind==="half"&&(2*H)%s)continue;
 if(kind==="quarter"&&(s<4||H%(s/2)!==s/4))continue;
 let D=kind==="half"?power(2*H+2*s):Math.max(s,power(H,true));
 let M=D/s;
 let delta=kind==="half"?s/2:s/4,trim=kind==="half"?10*M:35*M;
 let T=kind==="half"?24*M:80*M, m=(D-2*H)/s;
 if(kind==="half"){
   assert(m<=M&&m>=2&&T-2*m-4>=5*(2*m-1),"clean line window");
   assert(T-m>3*(m+2),"good normal long");
 }else{
   assert(T-4*M-1>6*(2*M+1)+4*M+4*M+2,"good normal long");
 }
 let us=kind==="half"?[1,2,3]:[2,3,4,5];
 for(let j of [trim,T-trim-1]){
   let y=s*j+delta;
   for(let direction of [-1,1])for(let u of us){
     let d=direction===-1?delta:s-delta;
     let e=2**u*D-2*H-d,endpoint=y+direction*e;
     assert(e>0&&endpoint%s===0,"physical A endpoint");
     assert(endpoint/s>=M&&endpoint/s<T-M,"outside unavailable end slots");
     assert(y>=0&&y<s*T,"actual B site");
     if(kind==="half")half++;else quarter++;
   }
 }
}
let budget=0;
for(let r=1;r<=10000;r++){
 let M2=4*r+4,T2=(40*r+24)*M2;
 assert(T2-2*r*20*M2===24*M2,"half induction");
 let M4=2*r+4,T4=(210*r+80)*M4;
 assert(T4-3*r*70*M4===80*M4,"four-track induction");
 budget+=2;
}
console.log("Half-period endpoint-safe margins:",half);
console.log("Quarter-period endpoint-safe margins:",quarter);
console.log("Exact additive induction budgets:",budget);
