// Pass 381 — exact dyadic phase classification and synthetic interval controls.
// The numerical examples are not asserted to be realizable private slots.
'use strict';
function ck(ok,msg){if(!ok)throw Error(msg);}
let state=38164;function rnd(n){state=(1664525*state+1013904223)>>>0;return(state>>>8)%n;}
const abs=Math.abs;
function pred(L,U){
 if(L<3||U<L)return null;
 let d=4;while(d<L)d*=2;
 if(d<=U)return null;
 return d/2;
}
function exact(){
 // all normalized powers >=1/8 up to 2^8; numerator units of eighths
 let P=8,A=[];for(let i=0;i<=11;i++)A.push(2**i);let rows=0,patterns=[];
 for(const a of A)for(const b of A)for(const c of A)for(const d of A){
  if(c<P||d<P||a+b<2*P||c+d!==a+b+2*P||abs(a-b)+abs(c-d)>2*P)continue;
  rows++;const C=(a+b-2*P)/2,x=(a-b+2*P+c-d)/4,y=(a-b+2*P-c+d)/4;
  ck((C===0&&x===P/2&&y===P/2)||(C===P&&((x===0&&y===P)||(y===0&&x===P)))||(C===2*P&&((x===0&&y===0)||(x===P&&y===P))),'exact table');
  patterns.push([a/P,b/P,c/P,d/P,C/P,x/P,y/P]);
 }return{rows,patterns};
}
function type(P,sA,sB,sD,x,y,c,w1,w2,w3,w4,wD,wC,k,t){
 let E=10*(k+t+1),H=3*k+t;
 const L=[x+y+c,2*P+sA+sB-x-y+c,2*P+sB+sD+x-y+c,2*P+sA+sD+y-x+c];
 const W=[w1+w3+wC,w2+w4+wC,w1+w4+wD+wC,w2+w3+wD+wC];
 const Pow=L.map((l,i)=>pred(l,2*l-W[i]));
 if(Pow.some(p=>p===null))return null;
 const [a,b,cc,d]=Pow;
 ck(cc>=P&&d>=P,'mixed powers');
 ck(abs(cc+d-a-b-2*P)<E,'power identity tolerance');
 ck(abs(a-b)+abs(cc-d)<=2*P+E,'rail feasibility');
 if(a<P/8||b<P/8){
   if(a<P/8){ck(a<E&&x<=2*E&&y<=2*E&&c<=2*E,'start tiny corner');ck(b===2*P&&cc===2*P&&d===2*P,'tiny-start exact other powers');return'tiny-start';}
   ck(b<E&&abs(x-P)<=3*E&&abs(y-P)<=3*E&&c<=2*E,'end tiny corner');ck(a===2*P&&cc===2*P&&d===2*P,'tiny-end exact other powers');return'tiny-end';
 }
 ck(cc+d===a+b+2*P,'exact rounded identity');
 ck(a+b>=2*P&&abs(a-b)+abs(cc-d)<=2*P,'exact rounded feasibility');
 const C=(a+b-2*P)/2,X=(a-b+2*P+cc-d)/4,Y=(a-b+2*P-cc+d)/4;
 ck(abs(c-C)<=E&&abs(x-X)<=3*E&&abs(y-Y)<=3*E,'phase geometry');
 const dA=w1+w2-2*sA,dB=w3+w4-2*sB;
 ck(c>=C+1-(sA+sB)/2 && 2*c-wC<=2*C+(dA+dB-2)/2,'sharp lower/upper ear constraints');
 ck(w1+w2+w3+w4+2*wC>=6,'signed requirement');
 if(dA===1&&dB===1)ck(C!==0,'tight midpoint impossible');
 if(C===0&&X===P/2&&Y===P/2)return'midpoint';
 if(C===P&&((X===0&&Y===P)||(Y===0&&X===P)))return'opposite';
 if(C===2*P&&((X===0&&Y===0)||(X===P&&Y===P)))return'expensive-corner';
 throw Error('unknown phase table '+[a,b,cc,d,C,X,Y]);
}
function sample(){
 const cnt={};let cases=0,avoiding=0,far=0;
 // Sample deliberately close to every candidate phase and also arbitrarily far.
 for(let i=0;i<220000;i++){
  const k=5+rnd(12),t=1+rnd(10),E=10*(k+t+1);
  let P=1;while(P<=64*E)P*=2;
  P*=1<<rnd(3);
  const sA=1+rnd(Math.floor((k-1)/2)),sB=1+rnd(Math.floor((k-1)/2)),sD=1+rnd(Math.floor((k-1)/2));
  const wA=2*sA+1+rnd(k-2*sA),wB=2*sB+1+rnd(k-2*sB),wD=2*sD+1+rnd(k-2*sD);
  const w1=wA-k+rnd(2*k-wA+1),w2=wA-w1,w3=wB-k+rnd(2*k-wB+1),w4=wB-w3,wC=t-rnd(t+5);
  const templates=[[0,0,0],[P,P,0],[P/2,P/2,0],[0,P,P],[P,0,P],[0,0,2*P],[P,P,2*P]];
  let x,y,c;
  if(i%4===0){x=1+rnd(P+sA-1);y=1+rnd(P+sB-1);c=1+rnd(16*P);far++;}
  else {const v=templates[i%templates.length],jitter=3*k+2*t;
   x=Math.max(1,Math.min(P+sA-1,v[0]+rnd(2*jitter+1)-jitter));
   y=Math.max(1,Math.min(P+sB-1,v[1]+rnd(2*jitter+1)-jitter));
   c=Math.max(1,v[2]+rnd(2*jitter+1)-jitter);
  }
  // Ensure all component intervals nonempty.
  if(w1>x||w2>P+sA-x||w3>y||w4>P+sB-y||wC>c)continue;
  cases++;
  const ty=type(P,sA,sB,sD,x,y,c,w1,w2,w3,w4,wD,wC,k,t);
  if(ty!==null){avoiding++;cnt[ty]=(cnt[ty]||0)+1;}
 }
 return{cases,far,avoiding,types:cnt};
}
function priceGap(){
 let cases=0,forbidden=0;
 for(let k=3;k<=20;k++)for(let s=1;2*s<k;s++)for(let r=2*s+1;r<=k;r++){
  let P=64;while(P<=16*k)P*=2;const l=P+s,u=2*l-r;
  for(let q=1;q<=2*P+20;q++){
   let D=2*P,hit=l+q<=D&&u+q>=D;
   ck(hit===(q>=r-2*s&&q<=P-s),'alternate route forbidden range');
   cases++;if(hit)forbidden++;
  }
 }
 return{cases,forbidden};
}
function targeted(){
 let rows=0,avoiding=0,bare=0,active=0,looseMidpoint=0;
 let p=16384;
 ck(type(p,1,1,1,p/2,p/2,1,5,5,5,5,10,1,10,1)==='midpoint','loose midpoint example');
 looseMidpoint++;
 // Tight paths with chosen weak interval [P+1,2P-1], arbitrary signed splits,
 // and a bare or positive-excess direct edge.
 const k=8,t=1;
 const positions=[1,2,3,4,5,6,7,8,p/2-2,p/2-1,p/2,p/2+1,p/2+2,p-7,p-6,p-5,p-4,p-3,p-2,p-1,p];
 for(let x of positions)for(let y of positions)for(let w1=-4;w1<=7;w1++)for(let w3=-4;w3<=7;w3++)for(let c of [1,2,3,4,8,p,p+1,2*p]){
  let w2=3-w1,w4=3-w3,wC=c===1?1:-1;
  if(w2>k||w4>k||w1>x||w2>p+1-x||w3>y||w4>p+1-y)continue;
  rows++;
  const ty=type(p,1,1,1,x,y,c,w1,w2,w3,w4,3,wC,k,t);
  if(ty===null)continue;
  avoiding++;
  ck(ty==='tiny-start'||ty==='tiny-end','tight direct edge confined to corner');
  if(c===1){bare++;ck((x===1&&y===1)||(x===p&&y===p),'bare first-neighbor triangle');}
  else active++;
 }
 return{rows,avoiding,bare,active,looseMidpoint};
}
function fiveSlot(){
 const chords=[];for(let i=0;i<6;i++)for(let j=i+2;j<6;j++)chords.push([i,j]);
 let cases=0,allowed=0,full=0;
 for(let a=0;a<5;a++)for(let mask=0;mask<1<<chords.length;mask++)for(let flags=0;flags<4;flags++){
  cases++;let E=Array.from({length:6},()=>Array(6).fill(false));
  for(let i=0;i<5;i++)E[i][i+1]=E[i+1][i]=true;
  chords.forEach(([u,v],i)=>{if(mask>>i&1)E[u][v]=E[v][u]=true;});
  if((flags&1)&&a===0||(flags&2)&&a===4)continue;
  let bad=false;
  for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){let common=0;for(let h=0;h<6;h++)if(E[i][h]&&E[j][h])common++;if(common>1)bad=true;}
  for(let h=0;h<6;h++)if(E[a][h]&&E[a+1][h])bad=true;
  for(let h=2;h<6;h++)if((flags&1)&&E[0][h]&&E[1][h])bad=true;
  for(let h=0;h<4;h++)if((flags&2)&&E[4][h]&&E[5][h])bad=true;
  if(bad)continue;allowed++;
  if([1,2,3,4].every(v=>E[v].filter(Boolean).length+((v===1&&flags&1)||(v===4&&flags&2)?1:0)>=3))full++;
 }
 ck(full===0,'five-slot external incidence');return{cases,allowed,full};
}
const result={exact:exact(),sample:sample(),priceGap:priceGap(),targeted:targeted(),fiveSlot:fiveSlot()};
console.log(JSON.stringify(result,null,2));
