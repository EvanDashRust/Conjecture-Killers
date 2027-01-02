"use strict";const ck=(x,m)=>{if(!x)throw Error(m||"check")};function gcd(a,b){while(b)[a,b]=[b,a%b];return a}const menus=[[2,5],[3,8],[5,12],[2,9],[4,7],[3,7,8],[7,12]];const ds=menus.map(M=>M.slice(1).reduce((g,x)=>gcd(g,x-M[0]),0));let seeds=0,Q=0;const K=12;
for(let mask=1;mask<1<<menus.length;mask++){
let D=[];for(let i=0;i<menus.length;i++)if(mask&(1<<i))for(let x of menus[i])if(x>menus[i][0])D.push([x-menus[i][0],i]);
if(D.reduce((g,x)=>gcd(g,x[0]),0)!==1)continue;
let can=[[]];for(let n=1;n<3000;n++){let p=D.find(([d])=>d<=n&&can[n-d]);can[n]=p?can[n-p[0]].concat(p[1]):null;if(n>=2*K&&can.slice(n-2*K,n+1).every(Boolean)){for(let w=n-2*K;w<=n;w++){let cnt=Array(menus.length).fill(0);for(let t of can[w])cnt[t]++;Q=Math.max(Q,...cnt)}seeds++;break}}
}
let cases=0,zones=0,exc=0,hit=0;
function complete(cnt){let g=0;for(let i=0;i<cnt.length;i++)if(cnt[i]>=Q)g=gcd(g,ds[i]);return g===1}
for(let seed=0;seed<500;seed++){let word=Array.from({length:500},(_,i)=>((seed*31+i*7+i*i*(seed%7+1))%menus.length)),cnt=Array(menus.length).fill(0),start=0,parts=[],pivots=[];
for(let i=0;i<word.length;i++){cnt[word[i]]++;if(complete(cnt)){parts.push([start,i]);pivots.push(i);start=i+1;cnt.fill(0)}}parts.push([start,word.length]);let exceptions=pivots.length;
for(let [s,t] of parts){let C=Array(menus.length).fill(0);for(let k=s;k<t;k++)C[word[k]]++;let g=0;for(let i=0;i<C.length;i++)if(C[i]>=Q)g=gcd(g,ds[i]);else exceptions+=C[i];ck(g!==1);zones++}
ck(exceptions<=pivots.length+parts.length*menus.length*(Q-1));exc+=exceptions;hit+=pivots.length;cases++}
let extension=0;for(let K=2;K<300;K++)for(let L=1;L<100;L++){let R=8*K+5,available=Math.floor((R-1)/2)*L-1,need=K*(L+2)+K;ck(available>=need);extension++}
console.log(JSON.stringify({seeds,Q,cases,zones,exc,hit,extension,status:"PASS",scope:"finite coin seed, modular-zone partition and extension arithmetic; not actual minimum census"}));