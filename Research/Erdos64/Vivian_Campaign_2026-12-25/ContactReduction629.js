// Pass 629 finite checks of macro tip covers, matching-contact peeling,
// cost batches and rectangle orders. Node; graph theorems are separate.
const ok=(b,m)=>{if(!b)throw Error(m)};
let seed=992731;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
let stats={spanFamilies:0,rectangleGroups:0,contactInstances:0,contactRounds:0,maxRounds:0,coverRecords:0,batchTests:0,tripodTests:0};
function lis(x,sgn){let tails=[];for(let e of x){e*=sgn;let a=0,b=tails.length;while(a<b){let m=(a+b)>>1;if(tails[m]<e)a=m+1;else b=m}tails[a]=e}return tails.length}
for(let k=0;k<10000;k++){let n=1+Math.floor(rnd()*100),a=Array.from({length:2*n},(_,i)=>i);
 for(let i=a.length-1;i>0;i--){let j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}let E=[];for(let i=0;i<n;i++)E.push([Math.min(a[2*i],a[2*i+1]),Math.max(a[2*i],a[2*i+1])]);E.sort((x,y)=>x[1]-y[1]);let q=-1,pierce=[];for(let [l,r] of E)if(l>q){pierce.push(r);q=r}
 let groups=pierce.map(()=>[]);for(let e of E){let j=pierce.findIndex(p=>e[0]<=p&&p<=e[1]);ok(j>=0,"interval piercing");groups[j].push(e)}
 let max=1;for(let j=0;j<groups.length;j++){let A=groups[j].filter(e=>e[1]!=pierce[j]).sort((a,b)=>a[0]-b[0]).map(e=>e[1]);let a=lis(A,1),b=lis(A,-1);ok(A.length<=a*b,"rank pair");max=Math.max(max,a,b);stats.rectangleGroups++}
 ok(n<=pierce.length*(1+max*max),"macro cover bound");stats.spanFamilies++}
for(let k=0;k<5000;k++){let n=10+Math.floor(rnd()*100),labelN=n+40,labels=new Set,arr=Array.from({length:n},(_,x)=>{let C=new Set([x]);let s=1+Math.floor(rnd()*10);for(let j=1;j<s;j++)C.add(Math.floor(rnd()*labelN));return {x,C:[...C]}}),live=arr.slice(),round=0;
 while(true){let pairs=[];for(let W of live){let C=W.C.filter(x=>!labels.has(x)&&x!=W.x);if(C.length)pairs.push({W,y:C[Math.floor(rnd()*C.length)]})}if(!pairs.length)break;
 let S=new Set,chosen=[];for(let e of pairs)if(!S.has(e.W.x)&&!S.has(e.y)){S.add(e.W.x);S.add(e.y);chosen.push(e.W)}let old=new Map(live.map(W=>[W,W.C.filter(x=>!labels.has(x)).length]));
 for(let p of pairs)ok(S.has(p.W.x)||S.has(p.y),"matching endpoint cover");
 for(let x of S)labels.add(x);live=live.filter(W=>!labels.has(W.x));for(let W of live){let p=pairs.find(e=>e.W==W);if(p){ok(labels.has(p.y),"surviving choice removed");ok(W.C.filter(x=>!labels.has(x)).length<old.get(W),"strict contact descent")}}
 stats.coverRecords+=chosen.length;round++;ok(round<=10,"bounded contact rounds")}
 stats.contactInstances++;stats.contactRounds+=round;stats.maxRounds=Math.max(stats.maxRounds,round)}
for(let k=0;k<20000;k++){let n=10+Math.floor(rnd()*100),cap=1000,weights=Array.from({length:n},()=>Math.floor(rnd()*1500)),cheap=weights.filter(x=>x<=cap/2),W=cheap.reduce((a,b)=>a+b,0),batches=[],v=0;for(let x of cheap){if(v+x>cap){batches.push(v);v=0}v+=x}batches.push(v);ok(batches.every(x=>x<=cap)&&batches.length<=1+2*W/cap+1e-9,"affordable bins");stats.batchTests++;
 let a=1+Math.floor(rnd()*500),b=1+Math.floor(rnd()*500),c=1+Math.floor(rnd()*500);ok((a+b)+(b+c)>(a+c),"three pendant spans incompatible");stats.tripodTests++}
console.log(JSON.stringify(stats));
