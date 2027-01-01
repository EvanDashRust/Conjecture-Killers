// Pass 752: finite controls of two-and-two periodic crossing constraints.
"use strict";const ok=(x,m)=>{if(!x)throw Error(m)};
let seed=752;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
let even=0,odd=0,conflicts=0,desc=0,splits=0,comparisons=0;
for(let z=0;z<1800;z++){
 const hA=2+rnd(8),hB=2+rnd(8)+(z%2),H=hA+hB,L=2+rnd(5);
 let D=4;while(D<2*H+12)D*=2;
 const mode=H%2,k=mode?(D-2*H-2)/4:(D-2*H)/4;
 ok(Number.isInteger(k)&&k>=1,"shift");
 const T=8*L+8*k+32,rows=Array.from({length:4},()=>Array.from({length:T},()=>rnd(3)));
 switch(z%5){
 case 1: rows[0].fill(0);rows[1].fill(0);break;
 case 2: for(let t=0;t<T;t++){rows[0][t]=rows[2][t]=t%2;rows[1][t]=rows[3][t]=t%2}break;
 case 3: for(let t=0;t<T;t++){rows[0][t]=rows[2][t]=0;rows[1][t]=rows[3][t]=1}break;
 case 4: for(let t=0;t<T;t++){rows[0][t]=rows[1][t]=Math.floor(t/L)%2;rows[2][t]=rows[3][t]=Math.floor(t/L)%2}break;
 }
 const short=mode?1:2,long=D-2*H-short;
 function records(d){let R=[];for(let a=0;a<4*T-d;a++){const b=a+d,ca=a%4<2,cb=b%4<2;if(ca===cb)continue;const x=ca?a:b,y=ca?b:a;R.push({l:a,r:b,x:rows[x%4][Math.floor(x/4)],y:rows[y%4][Math.floor(y/4)]})}return R}
 function conflict(A,B){for(const f of A)for(const g of B){comparisons++;if((f.r<g.l||g.r<f.l)&&f.x!==g.x&&f.y!==g.y)return true}return false}
 let fail=conflict(records(short),records(long));if(mode&&!fail)fail=conflict(records(3),records(D-2*H-3));
 if(fail)conflicts++;else{
   let d=false,p=false;
   for(let i=0;i+L<=T;i++){
     const x=rows.map(R=>R.slice(i,i+L));if(x[0].every(v=>v===x[0][0])&&x[1].every(v=>v===x[0][0])||x[2].every(v=>v===x[2][0])&&x[3].every(v=>v===x[2][0]))d=true;
     if(x.every(R=>R.every(v=>v===R[0]))&&x[0][0]!==x[1][0]&&x[2][0]!==x[3][0])p=true;
   }
   ok(d||p,"descent or split");if(d)desc++;else splits++;
 }
 if(mode)odd++;else even++;
}
console.log(JSON.stringify({even,odd,conflicts,desc,splits,comparisons,scope:"synthetic crossing-condition controls, not a graph-order census"}));