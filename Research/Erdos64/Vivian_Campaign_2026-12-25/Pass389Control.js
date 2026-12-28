// Pass 389: exact bounded-menu central intervals, extremal signatures,
// and directional thin-gap checks. Node.js, no dependencies.
const sort=S=>[...S].sort((a,b)=>a-b), add=(A,B)=>new Set([...A].flatMap(a=>[...B].map(b=>a+b)));
const interval=(l,w)=>new Set(Array.from({length:w+1},(_,i)=>l+i));
const eq=(A,B)=>A.size===B.size&&[...A].every(x=>B.has(x));
const dyadic=x=>x>=4&&((BigInt(x)&(BigInt(x)-1n))===0n);
function stats(menu){
 const A=sort(menu),d=A[0],p=A.at(-1),gap=Math.max(0,...A.slice(1).map((x,i)=>x-A[i])),pair=A.find(x=>menu.has(x+1));
 return {A,d,p,span:p-d,gap,pair};
}
function fullSum(menus){
 let S=new Set([0]);for(const A of menus)S=add(S,A);return S;
}
// Explicit central interval from reserve pairs; exact endpoints and
// losses are computed, not assumed to be extrema of the full sum.
function central(menus){
 const a=menus.map(stats),H=Math.max(0,...a.map(x=>x.span)),G=Math.max(1,...a.map(x=>x.gap)),r=G-1;
 if(a.some(x=>x.pair===undefined)||a.length<r)return null;
 const d=a.reduce((s,x)=>s+x.d,0),p=a.reduce((s,x)=>s+x.p,0);
 let l=0,u=0;
 for(let i=0;i<a.length;i++){
   const x=a[i];
   if(i<r){l+=x.pair;u+=x.pair+1;}
   else{l+=x.d;u+=x.p;}
 }
 return {H,G,r,d,p,l,u,lossL:l-d,lossR:p-u,E0:r*Math.max(0,H-1)};
}
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a;}
function step(a,d){const S=new Set(a);return a.find(x=>S.has(x+d));}
function gcdCentral(menus){
 const a=menus.map(stats),H=Math.max(0,...a.map(x=>x.span)),r=H+1;
 if(!H||a.length<r||a.some(x=>x.A.reduce((g,v)=>gcd(g,v-x.d),0)!==1||(step(x.A,1)===undefined&&step(x.A,2)===undefined)))return null;
 const seed=a.slice(0,r);let l=0,u=0;
 if(seed.some(x=>step(x.A,1)!==undefined)){
   for(const x of seed){const d=step(x.A,1)!==undefined?1:2,p=step(x.A,d);l+=p;u+=p+d;}
 }else{
   for(const x of seed.slice(0,H)){const p=step(x.A,2);l+=p;u+=p+2;}
   const x=seed[H],lo=x.A[0],hi=x.A.find(v=>(v-lo)%2===1);
   if(hi===undefined)throw Error('odd difference');l+=hi;u+=lo;
 }
 for(const x of a.slice(r)){l+=x.d;u+=x.p;}
 const d=a.reduce((s,x)=>s+x.d,0),p=a.reduce((s,x)=>s+x.p,0);
 return {H,r,d,p,l,u,lossL:l-d,lossR:p-u,E0:r*H};
}
// Normalize each bounded menu at one fixed extremum. To decide any
// deviation <=K, copies of each type beyond K are redundant.
function signature(menus,side,K){
 const counts=new Map();
 for(const A of menus){
   const a=stats(A),D=sort(new Set(a.A.map(x=>side==="min"?x-a.d:a.p-x)));
   const key=D.join(","),old=counts.get(key)??0;
   counts.set(key,Math.min(K,old+1));
 }
 return {side,K,types:[...counts].sort((a,b)=>a[0].localeCompare(b[0])).map(([key,c])=>({D:key.split(",").map(Number),count:c}))}
}
function reachable(sig){
 let S=new Set([0]);for(const {D,count} of sig.types)for(let i=0;i<count;i++){
   const next=new Set(S);
   for(const x of S)for(const v of D)if(x+v<=sig.K)next.add(x+v);
   S=next;
 }
 return S;
}
function slack(S,c){let r=0,s=0;while(S.has(c-r-1))r++;while(S.has(c+s+1))s++;return {r,s}}
function blockers(S,A,fixed=0){
 const aa=sort(A),out=[];
 for(let b=aa[0]+1;b<aa.at(-1);b++)if(!A.has(b)){
   for(const c of S)if(dyadic(b+c+fixed)){out.push(b);break}
 }
 return out
}
function check(){
 const assert=(v,msg)=>{if(!v)throw Error(msg)};
 let seed=979,rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>9)%n};
 let centralRows=0,centralSkipped=0,gapRows=0,thinRows=0,signatureRows=0,capHits=0,
 directionalRows=0,directionalShifts=0,fringeRows=0,fringeBlocked=0;
 function make(H,baseRange=4){
   const span=1+rand(H),A=new Set([0,span]);
   for(let p=1;p<span;p++)if(rand(3)===0)A.add(p);
   const p=rand(span);A.add(p);A.add(p+1);
   const shift=1+rand(baseRange);return new Set([...A].map(x=>x+shift))
 }
 for(let it=0;it<2600;it++){
   const H=1+rand(12),m=1+rand(32),menus=Array.from({length:m},()=>make(H));
   const S=fullSum(menus),R=central(menus);
   if(!R){centralSkipped++;continue}
   centralRows++;
   assert(R.lossL>=0&&R.lossR>=0&&R.lossL+R.lossR<=R.E0,"total loss");
   assert(R.u-R.l>=m,"central width");
   for(let x=R.l;x<=R.u;x++)assert(S.has(x),"central interval");
   const g=2+rand(Math.min(20,m+1));if(m>=g-1){
     gapRows++;
     for(const c of S){
       const {r,s}=slack(S,c);
       if(r+s>=g-1)continue;thinRows++;
       assert(c<R.l||c>R.u,"thin inside strong central");
       assert(c-R.d<R.E0||R.p-c<R.E0,"extremal thinness");
     }
     const A=new Set([1,1+g]);for(let i=2;i<g;i++)if(rand(4)===0)A.add(i);
     // Choose only if old crossing cycle choices all avoid dyadic.
     const fixed=60+rand(300),old=[...S].every(c=>[...A].every(a=>!dyadic(a+c+fixed)));
     if(old){
       fringeRows++;const F=[...S].filter(x=>x<R.l||x>R.u);
       assert(F.length<=R.E0,"fringe count");
       const bs=blockers(S,A,fixed),diam=Math.max(...A)-Math.min(...A),bound=R.E0*(1+Math.floor(Math.log2(diam+1)));
       assert(bs.length<=bound,"forbidden price count");
       for(const b of bs)assert(F.some(c=>dyadic(b+c+fixed)),"fringe witness");
       fringeBlocked+=bs.length;
     }
   }
   for(const side of ["min","max"]){
     const K=1+rand(28),sig=signature(menus,side,K),got=reachable(sig);
     const exact=new Set([...S].map(x=>side==="min"?x-R.d:R.p-x).filter(x=>x<=K));
     assert(eq(got,exact),"signature");
     signatureRows++;if(sig.types.some(x=>x.count===K))capHits++;
   }
 }
 // Deliberately repeat one type beyond the signature cap; zeros fill
 // all surplus terms exactly. Also exercise the choice of extrema.
 let repeatedRows=0;
 for(let H=1;H<=10;H++)for(let K=1;K<=12;K++){
   const A=new Set([3,3+H,4]),m=K+5,menus=Array(m).fill(A);
   const S=fullSum(menus),d=3*m,p=(3+H)*m;
   for(const side of ["min","max"]){
     const sig=signature(menus,side,K),got=reachable(sig),exact=new Set([...S].map(x=>side==="min"?x-d:p-x).filter(x=>x<=K));
     assert(sig.types[0].count===K&&eq(got,exact),"capped repeated type");
     repeatedRows++;
   }
 }
 // For a given same-direction pair type p,p+1, use any q<=N terms.
 // This yields [p(p-1),N(p+1)] for N>=p-1 (p=0 is [0,N]).
 let semigroupRows=0;
 for(let p=0;p<=24;p++)for(let N=Math.max(0,p-1);N<=Math.max(0,p-1)+24;N++){
   const S=fullSum(Array(N).fill(new Set([0,p,p+1]))),l=p===0?0:p*(p-1),u=N*(p+1);
   for(let x=l;x<=u;x++)assert(S.has(x),"consecutive pair coverage");
   semigroupRows++;
 }
 // Construct actual selected small-menu choices near min or max with
 // enough other terms at that extremum for all deep-hole shifts.
 for(let it=0;it<500;it++){
   const H=1+rand(7),g=2+rand(28),E0=(H-1)*(H-1),m=E0+H*(g-1)+2;
   const menus=Array.from({length:m},()=>make(H,2)),S=fullSum(menus),R=central(menus);
   assert(R!==null&&R.E0<=E0,"reserve");
   const F=(H-1)*Math.max(0,H-2);
   for(const side of ["min","max"]){
     let E=rand(E0+1);
     // Attain a true selected total within the extremal budget.
     while(E>0&&!S.has(side==="min"?R.d+E:R.p-E))E--;
     const c=side==="min"?R.d+E:R.p-E;
     assert(S.has(c),"actual price");
     for(let delta=Math.max(1,F);delta<=g-1;delta++){
       assert(S.has(c+(side==="min"?delta:-delta)),"deep hole direction");
       directionalShifts++;
     }
     directionalRows++;
   }
 }
 // Targeted actual thin fringe prices at both extremes of bounded
 // spectra, which really forbid new crossing prices while all old
 // crossing prices avoid dyadics (no full ordinary graph claim).
 let targetedFringe=0,targetedBlocked=0;
 for(let H=3;H<=16;H++)for(let g=2;g<=H;g++)for(let side of ["min","max"]){
   const A=new Set([2,2+g]),m=H+g,menus=Array(m).fill(new Set(side==="min"?[1,H,H+1]:[1,2,H+1]));
   const R=central(menus),S=fullSum(menus),c=side==="min"?R.d:R.p;
   const b=side==="min"?3:1+g;
   let D=1;while(D<=4*(R.p+2+g))D*=2;
   const fixed=D-b-c;
   assert(![...S].some(x=>[...A].some(a=>dyadic(a+x+fixed))),"targeted old safe");
   const F=[...S].filter(x=>x<R.l||x>R.u),bs=blockers(S,A,fixed);
   assert(bs.includes(b)&&F.includes(c),"targeted actual blocker");
   assert(bs.length<=R.E0*(1+Math.floor(Math.log2(g+1))),"targeted fringe count");
   targetedFringe++;targetedBlocked+=bs.length;
 }
 let gcdCentralRows=0,gcdNoUnitRows=0,conductorRows=0,gcdThinRows=0;
 for(let it=0;it<900;it++){
   const H=5+rand(7),m=H+1+rand(15),menus=[];
   for(let i=0;i<m;i++){
     const D=new Set([0,2,5]);for(let x=1;x<=H;x++)if(rand(6)===0)D.add(x);
     menus.push(new Set([...D].map(x=>x+rand(1)+1)));
   }
   const R=gcdCentral(menus),S=fullSum(menus);assert(R!==null,"gcd reserve");
   assert(R.lossL+R.lossR<=R.E0&&R.u-R.l>=m-1,"gcd loss");
   for(let x=R.l;x<=R.u;x++)assert(S.has(x),"gcd central");
   if(menus.slice(0,R.r).every(A=>step(sort(A),1)===undefined))gcdNoUnitRows++;
   gcdCentralRows++;
   const g=2+rand(m-1);
   for(const c of S){const {r,s}=slack(S,c);if(r+s>=g-1)continue;
     assert(c-R.d<R.E0||R.p-c<R.E0,"gcd thin");gcdThinRows++;}
 }
 for(let H=1;H<=10;H++)for(let mask=1;mask<2**H;mask++){
   const D=[];for(let p=1;p<=H;p++)if((mask>>(p-1))&1)D.push(p);
   if(D.reduce(gcd,0)!==1)continue;
   const max=H*(H-1)+2*H,ok=Array(max+1).fill(false);ok[0]=true;
   for(let i=1;i<=max;i++)ok[i]=D.some(p=>p<=i&&ok[i-p]);
   for(let i=H*(H-1);i<=max;i++)assert(ok[i],"gcd conductor");
   conductorRows++;
 }
 // Explicit reserve fixture with no unit pairs in any of the selected
 // menus; verifies the parity construction rather than relying on chance.
 const noUnit=Array.from({length:14},()=>new Set([1,3,6]));
 const gr=gcdCentral(noUnit),gs=fullSum(noUnit);for(let x=gr.l;x<=gr.u;x++)assert(gs.has(x),"all step2 reserve");
 gcdNoUnitRows++;gcdCentralRows++;
 return {centralRows,centralSkipped,gapRows,thinRows,signatureRows,capHits,repeatedRows,semigroupRows,directionalRows,directionalShifts,fringeRows,fringeBlocked,targetedFringe,targetedBlocked,gcdCentralRows,gcdNoUnitRows,gcdThinRows,conductorRows};
}
if(typeof module!=="undefined"&&module.exports&&require.main!==module){
 module.exports={stats,fullSum,central,gcdCentral,signature,reachable,slack,blockers,check};
}else console.log(JSON.stringify(check(),null,2));
