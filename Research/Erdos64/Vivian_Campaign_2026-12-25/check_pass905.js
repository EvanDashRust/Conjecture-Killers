"use strict";
const ck=(x,m)=>{if(!x)throw Error(m||"check")}; const S= x=>x.reduce((a,b)=>a+b,0);
let parityCases=0;
for(let mask=0;mask<1<<15;mask++){
let tau=Array.from({length:5},(_,i)=>(mask>>i)&1),A=Array.from({length:5},(_,i)=>(mask>>(5+i))&1),B=Array.from({length:5},(_,i)=>(mask>>(10+i))&1);let P=[0];for(let x of tau)P.push(P.at(-1)^x);
let match=false;for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)if(A[i]===B[j])match=true;
if(match)continue;let alpha=A[0],beta=B[4];ck((alpha^beta)===1);for(let i=0;i<4;i++)ck(A[i]===alpha);for(let i=1;i<5;i++)ck(B[i]===beta);
for(let u=1;u<=3;u++)for(let v=u;v<=3;v++){let left=alpha^P[u],right=beta^P[v+1];for(let j=u;j<=v;j++){ck((left^P[u]^B[j])===1);ck((right^P[v+1]^A[j])===1);}ck((left^right^P[u]^P[v+1])===1);parityCases++}}
let windows=0,exact=0;
for(let K=4;K<=20;K++)for(let P of [256,512,1024])for(let seed=0;seed<15;seed++){
let C=2*K,D=C+8*K,W=C+24*K;if(P-D<20*K)continue;let U=Array.from({length:2*P+30*K},(_,i)=>1+((i*7+seed*5)%K)),S0=[0];for(let u of U)S0.push(S0.at(-1)+u);
let anchors=[0];for(let d=1;d<=2;d++)anchors.push(S0.findIndex(x=>x>=d*(P-D)));
let co=Array.from({length:3},(_,j)=>(seed+j*j)%2),i0=co[0]===co[1]?0:co[0]===co[2]?0:1,j0=co[0]===co[1]?1:2,d=j0-i0;
let i=anchors[i0]+1+(seed%5),j=anchors[j0]+1+((seed*3)%5);
let l=1+seed%(K-1),r=1+(seed*5)%(K-1),B=S0[j-1]-S0[i]+r+l+2;if(B%2)continue;
let x=d*P-B;ck(x>=C&&x<=C+W&&!(x&1));ck(Math.abs(B-d*(P-D))<=8*K);windows++;exact++}
let seeds=0;function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
for(let K=4;K<=16;K++)for(let a=1;a<K;a++)for(let b=a+1;b<=K;b++)for(let c=b+1;c<=K;c++){
let ds=[b-a,c-a],g=ds.reduce(gcd);if(g!==2)continue;let d=ds.map(x=>x/2),ok=[true],n=0;for(let x=1;x<1000;x++){ok[x]=d.some(y=>x>=y&&ok[x-y]);if(x>3*K&&ok.slice(x-3*K,x+1).every(Boolean)){n=x;break}}ck(n>0);seeds++}
console.log(JSON.stringify({parityCases,windows,exact,seeds,status:"PASS",scope:"finite parity-window algebra, power-window spacing and exact step-two seeds; physical closure assumptions in proof"}));