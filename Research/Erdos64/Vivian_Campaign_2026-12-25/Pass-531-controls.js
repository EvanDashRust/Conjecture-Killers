// Pass 531 controls: true-label fold openings, minimal failed prefixes and weighted quota ledger.
// Small synthetic branch geometries need not meet the minimum-degree comparisons.
let seed=531;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
const assert=(x,s)=>{if(!x)throw Error(s)};
const pow=x=>x>=2&&(x&(x-1))===0;
function graph(n){return Array.from({length:n},()=>new Set())}
function add(g,a,b){if(a!==b){g[a].add(b);g[b].add(a)}}
function dyadicCycle(g,subset){let set=new Set(subset);
 for(let s of subset){let used=new Set([s]),P=[s];function dfs(x){
  if(P.length>=4&&pow(P.length)&&g[x].has(s))return P.slice();
  for(let y of g[x])if(set.has(y)&&y>=s&&!used.has(y)){used.add(y);P.push(y);let ans=dfs(y);if(ans)return ans;used.delete(y);P.pop()}return null
 }let C=dfs(s);if(C)return C}return null}
let counts={fixtures:0,successfulWindows:0,failedWindows:0,duplicateOpenings:0,cycleOpenings:0,nontrivialSpokeFixtures:0};
for(let trial=0;trial<1800;trial++){
 let h=2+Math.floor(rnd()*3),t=3+Math.floor(rnd()*5),next=h+t,branches=[];
 for(let i=0;i<t;i++){let a=h+i,n=Math.floor(rnd()*3),b=[a];for(let j=0;j<n;j++)b.push(next++);let lab=Math.floor(rnd()*h), labs=[lab];if(rnd()<0.16)labs.push((lab+1+Math.floor(rnd()*(h-1)))%h);branches.push({b,labs})}
 let G=graph(next);
 for(let i=1;i<t;i++)add(G,h+i-1,h+i);
 for(let {b,labs} of branches){for(let j=1;j<b.length;j++)add(G,b[j-1],b[j]);for(let y of labs)add(G,b.at(-1),y)}
 let V=Array.from({length:next},(_,i)=>i);
 if(dyadicCycle(G,V))continue;
 counts.fixtures++;if(branches.some(x=>x.b.length>1))counts.nontrivialSpokeFixtures++;
 function fold(l,r){
  let S=new Set(),z=next, F=graph(next+1);
  for(let i=l;i<=r;i++)for(let x of branches[i].b)S.add(x);
  for(let x of S){for(let y of G[x])if(S.has(y))add(F,x,y);let labs=[...G[x]].filter(y=>y<h);
   if(labs.length>=2){
    assert(labs[0]!==labs[1]&&G[labs[0]].has(x)&&G[x].has(labs[1]),"duplicate opens");
    return {kind:"duplicate",P:[labs[0],x,labs[1]]}
   }
   if(labs.length)add(F,x,z);
  }
  let C=dyadicCycle(F,[...S,z]);if(!C)return null;
  assert(C.includes(z),"fold cycle must use apex");let i=C.indexOf(z),P=C.slice(i+1).concat(C.slice(0,i));
  let L=[...G[P[0]]].filter(x=>x<h),R=[...G[P.at(-1)]].filter(x=>x<h);
  assert(L.length===1&&R.length===1&&L[0]!==R[0],"distinct labels");
  P=[L[0],...P,R[0]];assert(pow(P.length-1)&&new Set(P).size===P.length,"actual power path");
  for(let j=1;j<P.length;j++)assert(G[P[j-1]].has(P[j]),"every edge actual");
  return {kind:"cycle",P}
 }
 let start=1,used=new Set();
 while(start<t){let end=start,fail=null;for(;end<t;end++){fail=fold(start,end);if(fail)break}
  if(!fail){counts.successfulWindows++;break}
  if(end>start)assert(!fold(start,end-1),"preceding prefix success");
  counts.failedWindows++;counts[fail.kind==="cycle"?"cycleOpenings":"duplicateOpenings"]++;
  for(let x of fail.P.slice(1,-1)){assert(!used.has(x),"window witnesses private");used.add(x)}
  start=end+1;
 }
}
assert(counts.duplicateOpenings>0&&counts.cycleOpenings>0,"both fold failures covered");
console.log(JSON.stringify(counts));
let ledger={instances:0,longWindows:0,shortLow:0,shortHigh:0,shortSuffixes:0};
for(let it=0;it<2500;it++){
 let T=4+Math.floor(rnd()*40),W=256*T,r=1+Math.floor(rnd()*8),t=0,lowMass=0,lowCount=0,M=0,k=0,tailMass=0;
 for(let run=0;run<r;run++){
  t++; // reserved site
  let windows=1+Math.floor(rnd()*6);
  for(let j=0;j<windows;j++){
   let v=1+Math.floor(rnd()*W*1.7);t+=v;
   if(v>W){let s=v-1,f=Math.ceil(3*s/40),pairs=Math.floor(f/2);assert(pairs>=s/40&&80*pairs>=v,"long prefix weight");M+=pairs;k+=pairs;ledger.longWindows++}
   else if(rnd()<0.5){lowMass+=v;lowCount++;ledger.shortLow++}else{M+=v;k++;ledger.shortHigh++}
  }
  let tail=Math.floor(rnd()*W*1.4);t+=tail;
  if(tail>=W){let pairs=Math.floor(Math.ceil(3*tail/40)/2);assert(80*pairs>=tail,"long suffix weight");M+=pairs;k+=pairs;ledger.longWindows++}
  else{tailMass+=tail;ledger.shortSuffixes++}
 }
 assert(lowMass<=W*lowCount&&tailMass<=r*W&&k<=M,"coverage budgets");
 assert(t<=r+tailMass+lowMass+80*M,"adaptive mass ledger");ledger.instances++;
}
console.log(JSON.stringify(ledger));
let checked=0,quotaInstances=0;
for(let it=0;it<1800;it++){
 let n=1+Math.floor(rnd()*10),inv=4+Math.floor(rnd()*24),W=10+Math.floor(rnd()*120),h=1+Math.floor(rnd()*6),
 w=Array.from({length:n},()=>1+Math.floor(rnd()*W)),d=w.map(a=>Math.floor(a*inv/2)),D=d.reduce((a,b)=>a+b,0),
 E=Math.floor(rnd()*w.reduce((a,b)=>a+b,0));
 for(let mask=0;mask<(1<<n);mask++){
  let m=0,excluded=0;
  for(let j=0;j<n;j++){if(mask&(1<<j))m+=w[j];else excluded+=d[j]}
  let f=Math.max(0,(m-E)*inv);
  assert(excluded+f>=D-E*inv,"weighted mincut algebra");checked++
 }
 // Simulate arbitrary losses within the theorem's deficiency budget.
 let losses=d.map(()=>0),budget=E*inv;
 for(let j=0;j<n;j++){let take=Math.min(budget,Math.floor(rnd()*(d[j]+1)));losses[j]=take;budget-=take}
 let underserved=0;
 for(let j=0;j<n;j++)if(d[j]-losses[j]<d[j]/2){assert(losses[j]>=w[j]*inv/8,"per group weighted loss");underserved+=w[j]}
 assert(underserved<=8*E,"weighted exception bound");quotaInstances++;
}
console.log(JSON.stringify({cuts:checked,quotaInstances,claim:"cut >= D - E/alpha; under-served weight <= 8E"}));