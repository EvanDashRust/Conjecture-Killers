// Pass 538 addendum: monotone zigzag and disjoint cell cycles.
let seed=538538;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
function ck(b,m){if(!b)throw Error(m)}
let perms=0,zigs=0,tailCases=0,partitions=0,cycles=0,cycleVertices=0;
function shuffle(n){let a=Array.from({length:n},(_,i)=>i);for(let i=n-1;i>0;i--){let v=rand(i+1);[a[i],a[v]]=[a[v],a[i]]}return a}
function mono(a,s){let best=0,ix=0,dp=new Array(a.length).fill(1),pre=new Array(a.length).fill(-1);for(let i=0;i<a.length;i++){for(let j=0;j<i;j++)if(s*a[j]<s*a[i]&&dp[j]+1>dp[i]){dp[i]=dp[j]+1;pre[i]=j}if(dp[i]>best){best=dp[i];ix=i}}let z=[];if(a.length)while(ix>=0){z.push(ix);ix=pre[ix]}return z.reverse()}
function rail(r,a,b){const xs=[];for(let v=a;v!==b;v+=Math.sign(b-a))xs.push(r+v);xs.push(r+b);return xs}
function assertSimple(x){ck(new Set(x).size===x.length,"repeated logical vertex")}
function partition(w,B){let b=[[0]],cost=[0],cuts=[];for(let i=0;i<w.length;i++){if(cost.at(-1)+w[i]>B){cuts.push(i);b.push([i+1]);cost.push(0)}else{b.at(-1).push(i+1);cost[cost.length-1]+=w[i]}}const total=w.reduce((s,v)=>s+v,0);ck(b.length<=1+total/B,"block count");for(let i=0;i<b.length;i++)ck(cost[i]<=B&&b[i].length<=B+1,"block bounds");let map=[];for(let i=0;i<b.length;i++)for(let v of b[i]){ck(map[v]===undefined,"partition overlap");map[v]=i}ck(map.length===w.length+1&&map.every(x=>x!==undefined),"partition coverage");return {b,cost,map,cuts}}
for(let tr=0;tr<1000;tr++){
 const n=2+rand(90),a=shuffle(n);perms++;
 const eWeights=a.map(()=>1+rand(500)),wp=Array.from({length:n-1},()=>1+rand(100)),wq=Array.from({length:n-1},()=>1+rand(100));
 const cap=1+rand(400),heavy=a.map((_,i)=>i).filter(i=>eWeights[i]>cap),permH=heavy.map(i=>a[i]);
 let x=mono(permH,1),y=mono(permH,-1),long=(x.length>=y.length?x:y).map(v=>heavy[v]);
 ck(long.length**2>=heavy.length,"monotone subsequence");
 if(long.length){
  let path=[];for(let i=0;i<long.length;i++){let v=long[i],tip=a[v],seg=i%2===0?["P"+v,"E"+v,"Q"+tip]:["Q"+tip,"E"+v,"P"+v];
   if(i>0){let last=long[i-1],conn=i%2===1?rail("Q",a[last],tip):rail("P",last,v);path.push(...conn.slice(1,-1))}
   path.push(...seg)}
   assertSimple(path);zigs++;
  let j=rand(6),cost=long.map(i=>eWeights[i]).sort((a,b)=>b-a).slice(j).reduce((s,v)=>s+v,0);
  ck(heavy.length<=(j+cost/cap+1)**2,"tail lower");
  tailCases++;
 }
 let B=1+rand(2500),p=partition(wp,B),q=partition(wq,B);partitions+=2;
 let cells=new Map;for(let i=0;i<n;i++){let k=p.map[i]+","+q.map[a[i]];if(!cells.has(k))cells.set(k,[]);cells.get(k).push(i)}
 let records=[...cells].filter(([k,v])=>v.length>=2),N=records.reduce((s,[k,v])=>s+v.length,0);let usedP=new Set,usedQ=new Set,usedV=new Set,sz=0;
 for(let [k,v] of records){let [i,j]=k.split(",").map(Number);if(usedP.has(i)||usedQ.has(j))continue;
  const f=v[0],g=v[1],c=["P"+f,"E"+f,...rail("Q",a[f],a[g]),"E"+g,...rail("P",g,f).slice(0,-1)];assertSimple(c);
  for(let w of c){ck(!usedV.has(w),"cycles intersect");usedV.add(w)}cycleVertices+=c.length;cycles++;sz++;
  usedP.add(i);usedQ.add(j);
  const cost=wp.slice(Math.min(f,g),Math.max(f,g)).reduce((s,v)=>s+v,0)+wq.slice(Math.min(a[f],a[g]),Math.max(a[f],a[g])).reduce((s,v)=>s+v,0)+eWeights[f]+eWeights[g];
  ck(cost<=2*B+eWeights[f]+eWeights[g],"cycle prices");
 }
 ck(N<=2*(B+1)*sz,"matching charge");
}
console.log(JSON.stringify({perms,zigs,tailCases,partitions,cycles,cycleVertices,result:"PASS"}));