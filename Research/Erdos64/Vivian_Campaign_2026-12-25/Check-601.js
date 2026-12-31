// Pass 601 independent finite controls. Node 22+, standard JS only.
"use strict";
const ok=(x,s)=>{if(!x)throw Error(s);};
let seed=601219;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function edges(n){return Array.from({length:n},()=>new Set());}
function edge(adj,a,b){adj[a].add(b);adj[b].add(a);}
function boundary(adj,S){let W=new Set();for(let v of S)for(let w of adj[v])if(!S.has(w))W.add(w);return W;}
function expand(adj){let n=adj.length,min=1;for(let mask=1;mask<(1<<n);mask++){
 let S=new Set();for(let i=0;i<n;i++)if(mask>>>i&1)S.add(i);
 if(S.size>n/2)continue;min=Math.min(min,boundary(adj,S).size/S.size);
 }return min;}
function newLogical(n){let adj=edges(n);for(let i=1;i<n;i++)edge(adj,i,rand(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(5)===0)edge(adj,i,j);return adj;}
let ext={trials:0,subsets:0,smallCore:0,bigCore:0,noCore:0,exactChecks:0};
for(let z=0;z<1600;z++){
 let n=3+rand(8),h=rand(Math.floor(n/2)+1),J=newLogical(n),alpha=expand(J),H=edges(n+h);
 for(let i=0;i<n;i++)for(let j of J[i])edge(H,i,j);
 for(let i=n;i<n+h;i++){edge(H,i,rand(n));for(let j=0;j<n;j++)if(rand(5)===0)edge(H,i,j);}
 let beta=1/(6/alpha+h),actual=expand(H);
 ok(actual+1e-10>=beta,"logical extension expansion");
 for(let m=0;m<60;m++){
   let S=new Set();while(!S.size||S.size>H.length/2){S=new Set(Array.from({length:H.length},(_,i)=>i).filter(()=>rand(3)===0));}
   let R=[...S].filter(v=>v<n).length,w=boundary(H,S).size;
   ok(w+1e-10>=beta*S.size,"extension cut");
   if(!R)ext.noCore++;else if(R<=n/2)ext.smallCore++;else ext.bigCore++;
   ext.subsets++;
 }
 ext.trials++;ext.exactChecks++;
}
let phys={trials:0,slots:0,disconnectedSlotInteriors:0,physicalSites:0,cuts:0,badSlots:0,zeroAnchorSides:0,extraChecks:0};
for(let trial=0;trial<1600;trial++){
 let n=3+rand(8),H=newLogical(n),beta=expand(H),A=edges(n),slots=[],nv=n,B=0,maxdeg=Math.max(...H.map(x=>x.size));
 function vertex(){A.push(new Set());return nv++;}
 for(let i=0;i<n;i++)for(let j of H[i])if(j>i){
   let type=rand(5),inside=[];
   function branch(k){let p=i;for(let a=0;a<k;a++){let w=vertex();inside.push(w);edge(A,p,w);p=w;}edge(A,p,j);}
   if(type===0)branch(0);else if(type===1)branch(1);else if(type===2)branch(2);
   else if(type===3){branch(1);branch(2);phys.disconnectedSlotInteriors++;}
   else{branch(2);branch(2);edge(A,inside[0],inside[3]);}
   slots.push({i,j,inside});B=Math.max(B,inside.length);
 }
 const q=Math.max(1,maxdeg/2),D=1+B+q*B,M=nv;phys.slots+=slots.length;phys.physicalSites+=M;
 for(let k=0;k<220;k++){
   let U;
   if(M<=22&&k<60){let v=1+rand((1<<Math.min(M,20))-1);U=new Set(Array.from({length:M},(_,i)=>i).filter(i=>i<20&&(v>>>i&1)));}
   else U=new Set(Array.from({length:M},(_,i)=>i).filter(()=>rand(2)===0));
   if(U.size>M/2)U=new Set(Array.from({length:M},(_,i)=>i).filter(i=>!U.has(i)));
   if(!U.size)U=new Set([rand(M)]);
   let W=boundary(A,U),V=new Set(Array.from({length:M},(_,i)=>i).filter(i=>!U.has(i)&&!W.has(i)));
   let bad=slots.filter(s=>s.inside.some(v=>W.has(v))),K=new Set([...W].filter(i=>i<n));
   for(let s of bad){K.add(s.i);K.add(s.j);}
   ok(K.size<=3*W.size&&bad.length<=W.size,"boundary labels");
   let AU=new Set([...U].filter(i=>i<n&&!K.has(i))),AV=new Set([...V].filter(i=>i<n&&!K.has(i)));
   ok(AU.size+AV.size+K.size===n,"anchor partition");
   for(let i of AU)for(let j of H[i])ok(!AV.has(j),"no logical cross edge");
   for(let s of slots)if(!s.inside.some(v=>W.has(v))){
     if(s.inside.some(v=>U.has(v)))ok((AU.has(s.i)||K.has(s.i))&&(AU.has(s.j)||K.has(s.j)),"open U component attaches both poles");
     if(s.inside.some(v=>V.has(v)))ok((AV.has(s.i)||K.has(s.i))&&(AV.has(s.j)||K.has(s.j)),"open V component attaches both poles");
   }
   ok(U.size<=D*(AU.size+4*W.size)+1e-10,"U mass");
   ok(V.size<=D*(AV.size+4*W.size)+1e-10,"V mass");
   ok(beta*Math.min(AU.size,AV.size)<=K.size+1e-10,"logical separation");
   ok(W.size+1e-10>=beta*U.size/(8*D),"physical expansion");
   phys.cuts++;phys.badSlots+=bad.length;if(!AU.size||!AV.size)phys.zeroAnchorSides++;phys.extraChecks+=6;
 }
 phys.trials++;
}
// Algebraic pruning/deficit guard and slot volume values (symbolic logs
// for enormous raw order caps; no assertion that actual examples are dyadic-free).
let inequalities=0,examples=[];
for(let i=0;i<5000;i++){
 let gn=.001,lnn=12000+rand(1000000),p=2+rand(4),r=1+Math.floor(Math.log2(p));
 let B=(3*p+3)*3**(2*p),D=1+B+3*r*B;
 let lna=-rand(2),lnF=lna+gn*(lnn-Math.log(2))-Math.log(120*D);
 if(lnF<0)continue;
 let lnf=lnF-rand(5);if(lnf<0)continue;
 ok(lnf-2*lna-lnn<= (2*gn-1)*lnn-2*Math.log(120*D)+1e-8,"pruning exponent");
 let lnH=Math.log(3)+lnf-lna;
 ok(lnH<=gn*(lnn-Math.log(2))-Math.log(40*D)+1e-9,"label count");
 let lnaStar=lna-Math.log(120*D)-lnf;
 ok(lnaStar>=-gn*(lnn-Math.log(2))-1e-9,"expansion threshold");
 ok(lnH<=Math.log(1e-5)+(1-gn)*(lnn-Math.log(2)),"low count threshold");
 inequalities++;
}
console.log(JSON.stringify({ext,phys,inequalities},null,2));
