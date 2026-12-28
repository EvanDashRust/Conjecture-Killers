// Pass 324 controls: exact chord deletion parity and linear-seed price intervals.
function assert(x,m){if(!x)throw Error(m);}
function bits(x){let a=[];while(x){let b=31-Math.clz32(x&-x);a.push(b);x&=x-1;}return a;}
function pop(x){return bits(x).length;}
let seed=324;function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;seed>>>=0;return seed%n;}
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rand(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
let rims=0,evenSets=0,pureCycles=0,deleteTests=0,safeTests=0,improvements=0,newCounter=null,strictRankGain=null;
function gfRank(arr){const basis=new Map();let rank=0;for(let a of arr){while(a){let b=31-Math.clz32(a);if(basis.has(b))a^=basis.get(b);else{basis.set(b,a);rank++;break;}}}return rank;}
for(let it=0;it<1500;it++){
 const c=9+rand(9),m=1+rand(Math.floor((c-1)/2)),p=shuffle(Array.from({length:c},(_,i)=>i)),ch=[];for(let j=0;j<m;j++)ch.push(p.splice(0,2));if(ch.some(([a,b])=>((a-b+c)%c===1)||((b-a+c)%c===1)))continue;
 let B=p.filter(()=>rand(3)!==0);if(!B.length)B=[p[0]];const T=p.filter(v=>!B.includes(v)),Bset=new Set(B),chAt=new Map();ch.forEach((L,i)=>L.forEach(v=>chAt.set(v,i)));
 let start=B[0],gaps=[],g=[];for(let j=1;j<=c;j++){let v=(start+j)%c;if(Bset.has(v)){if(g.length)gaps.push(g);g=[];}else g.push(v);}
 let gapOf=new Map();gaps.forEach((g,i)=>g.forEach(v=>gapOf.set(v,i)));
 let protectedMask=0;for(let j=0;j<m;j++)if(ch[j].every(v=>{let tips=gaps[gapOf.get(v)].filter(w=>chAt.has(w));return tips[0]===v||tips[tips.length-1]===v;}))protectedMask|=1<<j;
 const pure=[],allEven=[];
 for(let S=0;S<(1<<m);S++){
 let chosen=new Set(bits(S).flatMap(j=>ch[j]));if(gaps.some(g=>g.filter(v=>chosen.has(v)).length%2))continue;evenSets++;allEven.push(S);
 const missing=new Set();for(let g of gaps){let a=g.filter(v=>chosen.has(v));for(let j=0;j<a.length;j+=2){let v=a[j];while(v!==a[j+1]){missing.add(v);v=(v+1)%c;}}}
 let adj=Array.from({length:c},()=>[]);function add(a,b){adj[a].push(b);adj[b].push(a);}
 for(let i=0;i<c;i++)if(!missing.has(i))add(i,(i+1)%c);for(let j of bits(S))add(...ch[j]);assert(adj.every(a=>a.length===0||a.length===2),"rim 2regular");
 let q=[B[0]],seen=new Set(q);while(q.length){let v=q.pop();for(let w of adj[v])if(!seen.has(w)){seen.add(w);q.push(w);}}
 if(adj.some((a,i)=>a.length&&!seen.has(i)))continue;
 assert(B.every(v=>seen.has(v)),"compulsory B");let O=0;ch.forEach((a,j)=>{if(a.some(v=>!seen.has(v)))O|=1<<j;});assert(!(O&S),"used vs omitted");
 pure.push({S,O,missing:[...missing],omit:Array.from({length:c},(_,v)=>v).filter(v=>!seen.has(v))});pureCycles++;
 }
 const beta=gfRank(allEven),rankBound=Math.max(0,beta-1);rims++;let min=Infinity,chosenR=-1;
 for(let R=0;R<(1<<m);R++){
 let fam=pure.filter(a=>!(a.S&R)&&!(a.O&~R)),xor=0;for(let a of fam)xor^=a.S;
 let par=fam.length%2,vec=Boolean(par||xor),odd=false;
 for(let i=0;i<c;i++)if(fam.filter(a=>!a.missing.includes(i)).length%2){odd=true;break;}
 if(!odd)for(let j=0;j<m;j++)if(fam.filter(a=>a.S>>j&1).length%2){odd=true;break;}
 assert(vec===odd,"exact edge parity vector");
 if(vec&&pop(R)<min){min=pop(R);chosenR=R;}
 if(!(R&~protectedMask)){let old=pure.filter(a=>a.O===0&&!(a.S&R));assert(fam.length===old.length&&fam.every(a=>old.includes(a)),"safe deletion");safeTests++;}
 if(!newCounter&&fam.some(a=>a.O&&R)){newCounter={c,ch,B,T,R,fam,old:pure.filter(a=>a.O===0&&!(a.S&R))};}
 deleteTests++;
 }
 assert(min<=rankBound,"rank theorem upper");if(min<rankBound){improvements++;if(!strictRankGain)strictRankGain={c,ch,B,T,beta,rankBound,min,chosenR};}
}
// Support moment lemma on all H containing zero in F_2^4.
let momentCases=0,flatCases=0;for(let Hmask=1;Hmask<(1<<16);Hmask+=2){let H=bits(Hmask),d=5;for(let D=0;D<16;D++)if(H.filter(x=>(x&D)===D).length%2)d=Math.min(d,pop(D));assert(d<=4&&H.length>=1<<d,"minimum support");
 if(H.length===1<<d){let S=new Set(H);assert(H.every(a=>H.every(b=>S.has(a^b))),"equality flat");flatCases++;}momentCases++;}
// Price seed: bounded span B, choose a short pair at k>=B, unit if available;
// otherwise reserve a menu for parity, seed B−1 even steps and group odd maxima.
let menuCases=0,unitCases=0,evenCases=0,points=0,maxLoss=0;
for(let it=0;it<9000;it++){
 let B=2+rand(13),k=B+rand(4),A=[];for(let i=0;i<k;i++){let s=new Set([0]);if(it%3===0){for(let x=2;x<=B;x+=2)if(rand(3)===0)s.add(x);s.add(2);}else if(it%3===1&&B>=5){if(rand(2)){s.add(3);s.add(5);}else{s.add(2);if(B>=4)s.add(4);}}else{let j=rand(B-1),b=1+rand(2);s.add(j);s.add(j+b);for(let x=1;x<=B;x++)if(rand(5)===0)s.add(x);}A.push([...s].sort((a,b)=>a-b));}
 const pairs=A.map(a=>{for(let j=0;j<a.length-1;j++)if(a[j+1]-a[j]===1)return [a[j],1];for(let x of a)if(a.includes(x+2))return [x,2];throw Error("pair");});
 let unit=pairs.findIndex(a=>a[1]===1),targetParity=rand(2),seedI=[],fixed=-1,fixedPrice=0,step=unit>=0?1:2;
 let candidates=Array.from({length:k},(_,i)=>i);if(unit>=0){seedI=[unit];candidates=candidates.filter(i=>i!==unit);}else {let odd=A.findIndex(a=>a.some(x=>x%2));if(odd>=0){fixed=odd;candidates=candidates.filter(i=>i!==odd);}}
 while(seedI.length<B-1)seedI.push(candidates.shift());
 let lo=seedI.reduce((s,i)=>s+pairs[i][0],0),width=seedI.reduce((s,i)=>s+pairs[i][1],0);
 let rest=A.map((_,i)=>i).filter(i=>!seedI.includes(i));
 if(step===2&&lo%2!==targetParity){if(fixed<0)continue;fixedPrice=A[fixed].find(x=>x%2);lo+=fixedPrice;rest=rest.filter(i=>i!==fixed);}
 let hi=lo+width;let oddMax=[];
 for(let i of rest){let w=A[i][A[i].length-1];if(step===1||w%2===0){assert(w<=hi-lo+step,"overlap");hi+=w;}else oddMax.push(w);}
 for(let i=0;i+1<oddMax.length;i+=2){let w=oddMax[i]+oddMax[i+1];assert(w<=hi-lo+2,"paired jump");hi+=w;}
 let exact=1n;for(let a of A){let n=0n;for(let x of a)n|=exact<<BigInt(x);exact=n;}
 for(let x=lo;x<=hi;x+=step){assert(exact>>BigInt(x)&1n,"claimed actual sum");points++;}
 let V=A.reduce((s,a)=>s+a[a.length-1],0);maxLoss=Math.max(maxLoss,lo,V-hi);assert(lo<=B*B&&V-hi<=B*B,"loss bound");menuCases++;if(step===1)unitCases++;else evenCases++;
}
console.log(JSON.stringify({rims,evenSets,pureCycles,deleteTests,safeTests,improvements,strictRankGain,newCounter,momentCases,flatCases,menuCases,unitCases,evenCases,points,maxLoss},null,2));