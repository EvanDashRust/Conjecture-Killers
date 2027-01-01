// Pass 754: finite synthetic three-and-one crossing controls, including split cases.
"use strict";const ok=(x,m)=>{if(!x)throw Error(m)};
let seed=754;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n};
let even=0,odd=0,conflicts=0,desc=0,splits=0,comparisons=0,constructedSplit=0,ancestorShift=0,parityClose=0;
for(let z=0;z<500;z++){
 const hA=2+rnd(8),hB=2+rnd(8)+(z%2),H=hA+hB,L=2+rnd(4);
 let D=4;while(D<2*H+12)D*=2;
 const oddH=H%2,short=1,long=D-2*H-1,M=oddH?(D-2*H-2)/4:(D-2*H)/4;
 ok(Number.isInteger(M)&&M>=1,"shift");
 const T=16*(L+M+5),A=Array.from({length:T},()=>rnd(3)),C=Array.from({length:T},()=>rnd(3)),B=Array.from({length:T},()=>rnd(3));
 if(z%5===1){A.fill(0);C.fill(0)}
 if(z%5===2){for(let i=0;i<T;i++){A[i]=1-i%2;C[i]=B[i]=i%2}}
 if(z%5===3){B.fill(0)}
 const row={0:A,2:C,3:B};
 function records(d){let R=[];for(let a=0;a<4*T-d;a++){const b=a+d;if(a%4===1||b%4===1)continue;const ca=a%4!==3,cb=b%4!==3;if(ca===cb)continue;const x=ca?a:b,y=ca?b:a;R.push({l:a,r:b,x:row[x%4][Math.floor(x/4)],y:B[Math.floor(y/4)]})}return R}
 function conflict(X,Y){for(const f of X)for(const g of Y){comparisons++;if((f.r<g.l||g.r<f.l)&&f.x!==g.x&&f.y!==g.y)return true}return false}
 const fail=conflict(records(1),records(long))||conflict(records(3),records(D-2*H-3));
 if(fail)conflicts++;else{
  let d=false,p=false;
  for(let i=0;i+L<=T;i++){
   if(A.slice(i,i+L).every(x=>x===A[i])&&C.slice(i,i+L).every(x=>x===A[i])||B.slice(i,i+L).every(x=>x===B[i]))d=true;
  }
  for(let i=0;i+2*L<=T;i++){
   let check=true;for(let j=0;j<L;j++)if(A[i+2*j]!==A[i]||C[i+2*j]!==C[i]||B[i+2*j]!==B[i]||B[i+2*j+1]!==B[i+1])check=false;
   if(check&&A[i]!==C[i]&&B[i]!==B[i+1])p=true
  }
  // A/B are originally incomparable, so distinct names between A and B
  // are automatic even when the synthetic integer labels overlap.
  ok(d||(!oddH&&p),"descent or complete-gap split");if(d)desc++;else{splits++;if(z%5===2)constructedSplit++; let DA=8;while(DA<=2*hA)DA*=2;let DB=8;while(DB<=2*hB)DB*=2;const da=(DA-2*hA)%8,db=(DB-2*hB)%8;const Ares=[0,2,4,6],Alabel={0:1,2:0,4:0,6:1};if(da!==0){ok(Ares.some(x=>Alabel[x]!==Alabel[(x+da)%8]),'A shift contradiction');ancestorShift++}else if(db===4){ancestorShift++}else{ok(M%2===0,'even m');parityClose++}}
 }
 if(oddH)odd++;else even++;
}
console.log(JSON.stringify({even,odd,conflicts,desc,splits,constructedSplit,ancestorShift,parityClose,comparisons,scope:"finite periodic-track crossing controls, not an unrestricted graph census"}));