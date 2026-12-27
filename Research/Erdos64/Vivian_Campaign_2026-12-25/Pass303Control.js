"use strict";let seed=7381;function r(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let cases=0,points=0,loss=0;for(let z=0;z<500;z++){
 let H=4+r(16),n=H+r(25),E=[];for(let i=0;i<n;i++){let a=r(H-1),q=new Set([a,a+1]);for(let j=0;j<2+r(4);j++)q.add(r(H+1));E.push([...q].sort((a,b)=>a-b))}
 let S=new Set([0]),L=0,U=0,W=0;for(let i=0;i<n;i++){let A=E[i],N=new Set;for(let x of S)for(let y of A)N.add(x+y);S=N;W+=A.at(-1)-A[0];if(i<H){let a=A.find(x=>A.includes(x+1));L+=a;U+=a+1}else{L+=A[0];U+=A.at(-1)}}
 for(let v=L;v<=U;v++){if(!S.has(v))throw Error("gap");points++}
 if(W-(U-L)>H*H)throw Error("loss");loss=Math.max(loss,W-(U-L));cases++;
}console.log(JSON.stringify({cases,points,maximumLoss:loss}));