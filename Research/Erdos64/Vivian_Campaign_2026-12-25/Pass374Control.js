// Pass374: exact finite stopped-block and signed-return controls.
"use strict";
function ok(x,m){if(!x)throw Error(m);}
let seed=374;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
function C(k){return Math.floor(3*k/2);}
function hit(l,u){for(let p=4;p<=u;p*=2)if(p>=l)return true;return false;}
function mergeSum(S,A){let out=new Set;for(let s of S)for(let a of A)out.add(s+a);return out;}
let cases=0,qualifying=0,avoiding=0,raised=0,stuckCases=0,maxF=0,smoothedCases=0,smoothedMax=-Infinity,exactValues=0;
for(let rep=0;rep<18000;rep++){
 let k=1+rnd(3),A=1+rnd(4),rho=Array(A).fill(0),used=0;
 for(let q=0;q<k;q++)if(rnd(4)!==0){rho[rnd(A)]++;used++;}
 let e=rnd(k-used+1),J=rnd(A+e),c0=rnd(3),l0=3+rnd(40),u0=2*l0+c0,W=u0-l0;
 let blocks=rho.map(r=>{
  if(r===0){let l=2+rnd(12);return {r,d:l,M:2*l+3,raw:Array.from({length:l+4},(_,i)=>l+i),lo:l,hi:2*l+3,q:3};}
  let d=2+rnd(24),q=1-C(r),M=Math.max(d,2*d+q)+rnd(4),raw=[d];
  for(let p=d+1;p<M;p++)if(rnd(8)===0)raw.push(p);
  if(M>d)raw.push(M);
  return {r,d,M,raw,q};
 });
 let d=J+blocks.reduce((s,b)=>s+b.d,0),M=J+blocks.reduce((s,b)=>s+b.M,0);
 cases++;if(M<2*d-2-c0||used===0)continue;qualifying++;
 let all=new Set(Array.from({length:u0-l0+1},(_,i)=>l0+J+i));
 for(let b of blocks)all=mergeSum(all,b.raw);
 if([...all].some(v=>hit(v,v)))continue;avoiding++;
 let score=c0-J+blocks.reduce((s,b)=>s+b.q,0);
 if(score<-2){ok(score===-3&&c0===0&&blocks.every(b=>b.r>0),"exception baseline");
  let b=blocks.find(b=>b.M-2*b.d>b.q);ok(!!b,"one higher gain");b.q++;raised++;
 }
 let l=l0+J,u=u0+J,baseAll=new Set(Array.from({length:u-l+1},(_,i)=>l+i)),F=[];
 for(let b of blocks)if(b.r===0){l+=b.lo;u+=b.hi;baseAll=mergeSum(baseAll,b.raw);}else{
  let idx=b.raw.findIndex(x=>x>=2*b.d+b.q);ok(idx>=0,"threshold");b.prefix=b.raw.slice(0,idx+1);F.push(b);
 }
 function fits(b){return !b.prefix.some((v,i)=>i&&v-b.prefix[i-1]>u-l+1);}
 while(true){let idx=F.findIndex(fits);if(idx<0)break;let b=F.splice(idx,1)[0];l+=b.d;u+=b.prefix.at(-1);baseAll=mergeSum(baseAll,b.raw);}
 ok(F.length>0,"some block must stick");stuckCases++;maxF=Math.max(maxF,F.length);
 let b=F.reduce((a,b)=>a.d>=b.d?a:b);
 let lret=l,uRet=u;
 for(let f of F)if(f!==b){lret+=f.d;uRet+=f.d;baseAll=mergeSum(baseAll,[f.d]);}
 for(let p=lret;p<=uRet;p++){ok(baseAll.has(p),"real-sum interval");exactValues++;}
 let width=uRet-lret,sg=2*lret-uRet;
 let gap=b.prefix.findIndex((v,i)=>i&&v-b.prefix[i-1]>width+1);
 ok(gap>0&&b.prefix[gap-1]<2*b.d+b.q,"early gap retained");
 ok(sg<=-c0+F.length-1+C(k-F.length)+(F.length-1)*b.d,"signed return bound");
 // Construct hypothetical shorter-lift menus for the other residual blocks.
 let sl=l,su=u,good=true;
 for(let f of F)if(f!==b){
  let lq=2+rnd(20),V=[];
  for(let q=lq;q<=2*lq+3;q++)V.push(q+rnd(2*f.r+1));
  V=[...new Set(V)].sort((a,b)=>a-b);
  ok(V.at(-1)-2*V[0]>=3-4*f.r,"smoothed gain");
  ok(V.every((v,i)=>!i||v-V[i-1]<=2*f.r+1),"smoothed gaps");
  if(V.some((v,i)=>i&&v-V[i-1]>su-sl+1)){good=false;break;}
  sl+=V[0];su+=V.at(-1);
 }
 if(good){ok(2*sl-su<=6,"constant signed alternate");smoothedCases++;smoothedMax=Math.max(smoothedMax,2*sl-su);}
}
let ledgerChecks=0,nonhardChecks=0;
for(let k=0;k<=3;k++)for(let A=1;A<=10;A++){
 function dfs(rho,left){if(rho.length<A){for(let j=0;j<=left;j++)dfs([...rho,j],left-j);return;}
  let o=rho.filter(x=>x===0).length,x=rho.reduce((s,x)=>s+x,0);
  for(let e=0;e<=k-x;e++)for(let J=0;J<=A-1+e;J++)for(let c0=0;c0<=2;c0++){
   let E=c0-J+rho.reduce((s,r)=>s+(r===0?3:1-C(r)),0);
   ok(E>=c0+2*o+1-C(k),"baseline charge");
   if(E<-2)ok(E===-3&&c0===0&&o===0&&k===3,"only extreme row");ledgerChecks++;
   let Q=c0-J+rho.reduce((s,r)=>s+3-2*r,0);
   if(Q<-2)ok(A===1&&rho[0]===3&&c0===0&&e===0,"nonhard concentration");nonhardChecks++;
  }
 }
 dfs([],k);
}
console.log(JSON.stringify({cases,qualifying,avoiding,raised,stuckCases,maxF,exactValues,smoothedCases,smoothedMax,ledgerChecks,nonhardChecks},null,2));
