// Pass 329 finite arithmetic, neighborhood-charge and power-pair controls.
let seed=32920261228>>>0;function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
function assert(x,m){if(!x)throw Error(m)}
let c={parameterChoices:0,mediumBad:0,largeBad:0,smallBad:0,subsetSplits:0,pairCharges:0,degreeCharges:0,recordBounds:0};
for(let i=0;i<3000;i++){
 let s=65536+Math.floor(rand()*1e6), J=s**8,D=20*(s*s+4)*J*J, C0=1+s*s*Math.ceil(Math.log2(D)), theta=s**-5;
 assert(4*theta*C0<=1/4000,"mark ratio");
 // Moderate log L is still far below the symbolic cutoff; test arithmetic slack.
 let logL=200+rand()*40,L=2**logL,ell=3*logL, h=2**(logL/2);
 assert(4000*h*logL<L/4,"middle exceptional volume");
 assert(655*ell<L/4 && 403*ell<L/4,"polynomial exceptional volume"); 
 assert(4000*s*ell/L<.5,"anchor lower bound");
 assert(40000*s*ell*C0/L<1/4000,"bad link proportion");
 assert(Math.log2(1000*s*ell)<75*ell,"large exception pay");
 assert(h/(1000*s*ell)>4,"large piece excess");
 assert(Math.log2(240000*s*s*ell*C0)+902*ell<L-2,"matching budget");
 c.parameterChoices++;
 let p=s*s+Math.floor(rand()*(Math.min(h-s*s,1e13)))+1;
 let y=p/(s*Math.log2(6*p*p));assert(y>=9,"middle threshold");let x=y-4;
 assert(x>=.5+p/(2000*s*s*ell),"medium excess");c.mediumBad++;
 p=h*(1+rand()*1000);y=p/(1000*s*ell);x=y-2;
 assert(x>=.5+p/(2000*s*s*ell),"large excess");c.largeBad++;
 p=Math.floor(rand()*s*s);x=1-theta*p;assert(x>=.5+p/(2000*s*s*ell),"small excess");c.smallBad++;
 p=2+Math.floor(rand()*50);let q=1+Math.floor(rand()*2*p), labels=Array.from({length:p},()=>Array.from({length:q},(_,j)=>j));
 assert(new Set(labels.flat()).size<=2*p,"same-set boundary cost");c.pairCharges++;
 let Dsmall=2+Math.floor(rand()*1e6),R=1e8,qlog=325*Math.log2(R);
 assert(Math.log2(4)+qlog+3*Math.log2(Dsmall)<329*Math.log2(R),"record budget");
 assert(2*Dsmall+55*Math.log2(R)+10 < 2**30,"period fits hypothetical exponent window");c.recordBounds++;
}
for(let i=0;i<4000;i++){
 let n=5+Math.floor(rand()*22),a=Array.from({length:n},()=>new Set());for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(rand()<.2){a[u].add(v);a[v].add(u)}
 let Z=new Set(Array.from({length:n},(_,v)=>v).filter(()=>rand()<.2)),W=new Set(Array.from({length:n},(_,v)=>v).filter(()=>rand()<.8));if(W.size<2)continue;
 let S=new Set([...W].filter(()=>rand()<.5));if(!S.size||S.size===W.size)continue;
 let Y=new Set([...S].flatMap(u=>[...a[u]].filter(v=>W.has(v)&&!S.has(v))));
 let X=new Set([...S,...Y]),B=new Set([...W].filter(v=>!S.has(v)));
 function charge(U){return [...U].filter(v=>Z.has(v)||[...a[v]].some(w=>!U.has(w))).length}
 assert(charge(X)+charge(B)<=charge(W)+2*Y.size,"star charge split");c.subsetSplits++;
 let na=2+Math.floor(rand()*20),nq=2+Math.floor(rand()*25),ls=Array.from({length:na},()=>new Set()),pairs=new Set(),edge=0;
 for(let j=0;j<500;j++){let u=Math.floor(rand()*na),v=Math.floor(rand()*nq);if(ls[u].has(v))continue;let k=[...ls[u]].map(w=>[v,w].sort((a,b)=>a-b).join(","));if(k.some(x=>pairs.has(x)))continue;ls[u].add(v);for(let x of k)pairs.add(x);edge++}
 assert(edge<=na+nq*(nq-1)/2,"square-free anchor-to-label bound");c.degreeCharges++;
}
console.log(JSON.stringify({seed:32920261228,counts:c,status:"PASS",scope:"synthetic finite inequalities and star/pair accounting only; not a replay of stable routing or a numerical search"}));