// Pass 385: three-zone fixed-price coordinates, wide path arithmetic,
// and a complete finite-state projection control. Node.js, no dependencies.
function check(){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const add=(...xs)=>[xs.reduce((s,x)=>s+x[0],0),xs.reduce((s,x)=>s+x[1],0)];
 const hit=([l,u])=>{for(let d=4;d<=u;d*=2)if(d>=l)return true;return false};
 const pow=x=>x>0&&(x&(x-1))===0;
 let seed=891,rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 let fixedRows=0,smallSafe=0,nearSafe=0,wideRows=0,wideSafe=0;
 const P=65536,Q=P/2,k=12,a0=20,E=10*(k+12+1);
 // Sample arbitrary weighted prefixes/suffixes with the signed bounds, not
 // an assumption of a single large slot. Some rows target all three zones.
 const arm=()=>{
   const s=1+rand(4),delta=1+rand(k-2*s),w=2*s+delta;
   const len=P+s,up=2*P-delta;
   let x;
   if(rand(3)===0)x=1+rand(len-1);
   else x=Math.max(1,Math.min(len-1,rand(3)*Q+rand(81)-40));
   const lo=Math.max(-k,w-k),hi=Math.min(k,w+k),wp=lo+rand(hi-lo+1);
   const X=2*x-wp,Y=up-X;
   return {s,delta,x,P0:[x,X],P1:[len-x,Y],valid:X>=x&&Y>=len-x};
 };
 for(let i=0;i<600000;i++){
   const A=arm(),C=arm();if(!A.valid||!C.valid)continue;
   const st=1+rand(4),dt=1+rand(k-2*st),T=[P+st,2*P-dt];
   const rows=[add(A.P0,C.P0),add(A.P1,C.P1),add(A.P0,C.P1,T),add(A.P1,C.P0,T)];
   for(const q of [1+rand(a0),P+rand(2*a0+1)-a0]){
     fixedRows++;
     if(rows.some(I=>hit(add(I,[q,q]))))continue;
     const zones=x=>[0,1,2].filter(j=>Math.abs(x-j*Q)<=a0+5*k);
     const zz=zones(A.x),yy=zones(C.x);
     assert(zz.length===1&&yy.length===1,"fixed zones");
     if(q<=a0){assert(zz[0]===yy[0],"cheap same-zone");smallSafe++}
     else{assert(zz[0]+yy[0]===2&&zz[0]!==yy[0],"fixed P opposite ends");nearSafe++}
   }
   // Bounded-signed weak ear interval; center test independently checks the
   // seven-phase consequence without asserting these numerical rows real.
   const c=Math.max(1,[0,P,2*P][rand(3)]+rand(81)-40),w=rand(25)-12,U=2*c-w;
   if(U<c)continue;wideRows++;
   if(rows.some(I=>hit(add(I,[c,U]))))continue;
   wideSafe++;
   const z=x=>[0,1,2].find(j=>Math.abs(x-j*Q)<=3*E);
   const za=z(A.x),zb=z(C.x);
   assert(za!==undefined&&zb!==undefined,"weak prefix zones");
   if(c<2*E){assert(za===zb,"weak cheap same zone");}
   else if(Math.abs(c-P)<=E){assert(za+zb===2&&za!==zb,"weak P phase")}
   else if(Math.abs(c-2*P)<=E){assert(za===zb&&za!==1,"weak 2P phase")}
   else throw Error("weak unexpected phase "+c);
 }
 // Exact base table for all endpoint zones; all powers can occur only
 // for the three small cases. For r>=5 at least one base is nonpower.
 const bases=(a,b)=>[a+b,4-a-b,4+a-b,4-a+b];
 let baseRows=0;
 for(let a=0;a<=2;a++)for(let b=0;b<=2;b++)for(let r=5;r<=100;r++){
   assert(bases(a,b).some(x=>!pow(r+x)),"wide base separation");baseRows++;
 }
 const strict=(l,u)=>{for(let p=1;p<u;p*=2)if(l<p)return p;return null};
 const forbid=(h,t,a,b)=>bases(a,b).some(v=>strict(2*h+t+v,2*h+2*t+2*v)!==null);
 // State: cumulative number h of exact-P ears, cumulative turn mass t,
 // current zone z, all prior ear-start triples (h0,t0,z0).
 // Closure is exact: refuse every transition with a strict-power witness;
 // if an accepting transition ever reaches mass >4, abort, not truncate.
 const states=[],seen=new Set();
 const push=x=>{
   assert(2*x.h+x.t<=4,"accepted total mass >4");
   const key=JSON.stringify(x);if(!seen.has(key)){seen.add(key);states.push(x)}
 };
 let initReject=0,transitions=0,rejected=0;
 for(let z=0;z<=2;z++)for(let e of [0,1])if(!e||z!==1){
   const end=e?2-z:z;
   if(forbid(e,0,z,end)){initReject++;continue;}
   push({h:e,t:0,z:end,s:[[0,0,z]]})
 }
 for(let i=0;i<states.length;i++){
   const x=states[i];
   for(let z=0;z<=2;z++)for(let e of [0,1]){
     if(e&&z===1)continue;
     const h=x.h+e,t=x.t+Math.abs(x.z-z),end=e?2-z:z;
     const s=x.s.concat([[x.h,t,z]]).filter((v,j,arr)=>!j||v.some((u,r)=>u!==arr[j-1][r]));
     transitions++;
     if(s.some(([h0,t0,a])=>forbid(h-h0,t-t0,a,end))){rejected++;continue;}
     push({h,t,z:end,s});
   }
 }
 assert(states.length===23,"closure state count");
 const massCounts={};for(const x of states){const m=2*x.h+x.t;massCounts[m]=(massCounts[m]??0)+1;}
 // Explicit integer margins for path segments with at most 66B ears.
 let wideCorners=0,fixedCorners=0;
 for(const B of [4,10,50,512]){
   let Q=1;while(2*Q<=1000*B*B)Q*=2;
   const errL=132*B*B+11*B,errU=11*B;assert(Q>errL&&Q>errU,"error reserve");
   for(let a=0;a<=2;a++)for(let b=0;b<=2;b++)for(let r=5;r<=10;r++){
     const v=bases(a,b).find(v=>!pow(r+v)),n=r+v,p=strict(n,2*n);
     assert(p&&n*Q+errL<=p*Q&&2*n*Q-errU>=p*Q,"wide margin");wideCorners++;
   }
   for(let a=0;a<=2;a++)for(let b=0;b<=2;b++)for(let h=0;h<=4;h++)for(let t=0;t<=8;t++){
     if(2*h+t>8||!forbid(h,t,a,b))continue;
     const v=bases(a,b).find(v=>strict(2*h+t+v,2*h+2*t+2*v)),l=2*h+t+v,u=2*h+2*t+2*v,p=strict(l,u);
     assert(l*Q+errL<=p*Q&&u*Q-errU>=p*Q,"fixed margin");fixedCorners++;
   }
 }
 return {fixedRows,smallSafe,nearSafe,wideRows,wideSafe,baseRows,states:states.length,massCounts,initReject,transitions,rejected,wideCorners,fixedCorners,closure:states};
}
console.log(JSON.stringify(check(),null,2));
