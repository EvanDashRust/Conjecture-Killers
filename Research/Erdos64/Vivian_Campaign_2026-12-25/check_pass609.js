// Synthetic arithmetic tests of Pass 609. These do not generate candidate physical graphs.
let seed=609;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function menu(){let m=8+rnd(20),l=2+rnd(Math.floor((m-2)/2)-1);let A=new Set([l,l+1,m]);for(let a=l+2;a<m;a++)if(rnd(3)===0)A.add(a);return [...A].sort((a,b)=>a-b)}
let checks=0,nonempty=0,slots=0,tails=0;
for(let iter=0;iter<300;iter++){
 let cat=Array.from({length:1+rnd(6)},menu);
 let gamma=Math.min(...cat.map(a=>(a.at(-1)-2*a[0])/a.at(-1))),F=Math.max(...cat.map(a=>a.at(-1)/(a.length-1))),H=Math.max(...cat.map(a=>a.at(-1)-a[0])),E=Math.ceil(12*H*F),Jstar=Math.ceil((6*E+2)/gamma)+1;
 let count=1+rnd(160),arr=Array.from({length:count},()=>cat[rnd(cat.length)]);
 let S=arr.reduce((s,a)=>s+a.at(-1),0),L=arr.reduce((s,a)=>s+a[0],0);
 let W=S-L,K=arr.reduce((s,a)=>s+a.length-1,0),exact=Math.ceil(12*H*W/K);
 if(exact>E)throw Error("ceil");
 let mask=1n;for(let A of arr){let b=0n;for(let v of A)b|=mask<<BigInt(v);mask=b}
 if(L+E<=S-E){nonempty++;for(let t=L+E;t<=S-E;t++){if(!((mask>>BigInt(t))&1n))throw Error("interval");checks++;}}
 if(S+1>Jstar){slots++;if(L+E>S-E||S-E-2*(L+E)-1+1e-9<gamma*(S+1)/4)throw Error("slot");}
 let j=2+rnd(30),c=j-rnd(j+count+1);
 if(L+E>S-E){if(S>4*E+1e-9)throw Error("empty");}
 else{let excess=S-E+c-2*(L+E+c);if(excess<=-3 && S>(j+4*E)/gamma+1e-9)throw Error("cycle");}tails++;
}
console.log(JSON.stringify({checks,nonempty,slots,tails,seed}));
let denseChecks=0,denseSlots=0;
for(let m=8;m<=64;m*=2){
 const A=Array.from({length:m-1},(_,i)=>i+2);
 const gamma=(m-4)/m,F=m/(A.length-1),H=m-2,E=Math.ceil(12*H*F),Jstar=Math.ceil((6*E+2)/gamma)+1;
 const q=Math.ceil(Jstar/m)+2,S=m*q,L=2*q;let mask=1n;
 for(let i=0;i<q;i++){let b=0n;for(let v of A)b|=mask<<BigInt(v);mask=b}
 if(S+1<=Jstar)throw Error("slot threshold");
 for(let t=L+E;t<=S-E;t++){if(!((mask>>BigInt(t))&1n))throw Error("interval");denseChecks++;}
 if(!(S-E-2*(L+E)-1+1e-9>=gamma*(S+1)/4))throw Error("slot");denseSlots++;
}
console.log(JSON.stringify({checks:denseChecks,slots:denseSlots}));
