// Independent synthetic checks, run with Node.js. No repository imports.
const result=(function() {
let state=579;
const rand=n=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state%n};
const assert=(x,m)=>{if(!x)throw Error(m)};
const stats={graphs:0,windowPairs:0,overlaps:0,variableWindows:0,exactWindows:0,privateStems:0,nonlowExits:0,longPrefixes:0,shortLowStems:0,prefixFamilies:0,arithmetic:0,pendantBudgets:0};
function graph(d) {
  const adj=Array.from({length:d+1},()=>new Set()), lev=Array.from({length:d+1},(_,i)=>i);
  function edge(a,b){adj[a].add(b);adj[b].add(a)}
  function node(l){lev.push(l);adj.push(new Set());return adj.length-1}
  for(let i=0;i<d;i++)edge(i,i+1);
  let prev=0;
  for(let i=1;i<d;i++){let v=node(i);edge(prev,v);prev=v}
  edge(prev,d);
  // Add square-free equal-path or longer proper ears between distinct existing sites.
  let trials=1+rand(8);
  while(trials--){
    let a=rand(adj.length),b=rand(adj.length);if(a===b)continue;
    if(lev[a]>lev[b])[a,b]=[b,a];
    let delta=lev[b]-lev[a];if(delta>7)continue;
    let len=Math.max(4,delta)+(rand(3)===0?1:0);
    prev=a;
    for(let j=1;j<len;j++){let v=node(Math.min(lev[a]+j,lev[b]));edge(prev,v);prev=v}
    edge(prev,b);
  }
  // Cross edges without any square. Same- or neighboring-layer only.
  for(let t=0;t<5;t++){
    let a=rand(adj.length),b=rand(adj.length);
    if(a===b||adj[a].has(b)||Math.abs(lev[a]-lev[b])>1)continue;
    let square=false;for(let u of adj[a])for(let v of adj[u])if(v!==a&&adj[v].has(b))square=true;
    if(!square)edge(a,b);
  }
  return {adj,lev,d};
}
function paths(g,a,b,allow){
 const results=[];const seen=new Set([a]),p=[a];
 function dfs(v){
   if(v===b){results.push(p.slice());return}
   for(let u of g.adj[v]) if(!seen.has(u)&&allow(u)){seen.add(u);p.push(u);dfs(u);p.pop();seen.delete(u)}
 }
 dfs(a);return results;
}
function hull(g,a,b){
 let ps=paths(g,a,b,v=>v>g.d||(a<=v&&v<=b));
 let max=Math.max(...ps.map(p=>p.length-1));
 let V=new Set(),adj=new Map();
 for(let p of ps){for(let i=0;i<p.length;i++){let v=p[i];V.add(v);if(!adj.has(v))adj.set(v,new Set());if(i){adj.get(v).add(p[i-1]);adj.get(p[i-1]).add(v)}}}
 return {a,b,s:b-a,gain:max-b+a,V,adj};
}
function stems(g,h){
 const rail=v=>v<=g.d;
 const roots=Array.from({length:h.s-1},(_,i)=>h.a+i+1);
 const D=new Set([...h.V].filter(v=>v!==h.a&&v!==h.b&&h.adj.get(v).size===2));
 let opts=roots.map(x=>{
   if(D.has(x))return [[x]];
   let out=[],p=[x],seen=new Set(p);
   function dfs(v){if(D.has(v)){out.push(p.slice());return}for(let w of h.adj.get(v))if(!rail(w)&&!seen.has(w)){seen.add(w);p.push(w);dfs(w);p.pop();seen.delete(w)}}
   dfs(x);return out;
 });
 let selected=[],used=new Set();
 function solve(i){if(i===roots.length)return true;for(let p of opts[i]){if(p.some(x=>used.has(x)))continue;p.forEach(x=>used.add(x));selected.push(p);if(solve(i+1))return true;selected.pop();p.forEach(x=>used.delete(x))}return false}
 assert(solve(0),"stem disjointness");
 return selected;
}
function exit(g,h,p) {
 let gate=p.at(-1);if(g.adj[gate].size===2)return {p,low:true};
 let q=[[gate]],seen=new Set([gate]);
 for(let i=0;i<q.length;i++){let path=q[i],v=path.at(-1);if(v<=g.d&&(v<h.a||v>h.b))return {p:p.concat(path.slice(1)),low:false};for(let u of g.adj[v])if(!seen.has(u)&&!h.V.has(u)){seen.add(u);q.push(path.concat(u))}}
 throw Error("no physical exit");
}
for(let i=0;i<450;i++){
 let d=10+rand(13),g=graph(d),full=paths(g,0,d,_=>true),W=Math.max(...full.map(p=>p.length-1))-d;
 assert(full.every(p=>p.length-1>=d),"geodesic");
 let s=2+rand(Math.min(9,d-1)),hs=[];
 for(let a=0;a+s<=d;a+=s+1)hs.push(hull(g,a,a+s));
 let exact=hs.filter(h=>!h.gain),variable=hs.filter(h=>h.gain);
 stats.graphs++;stats.exactWindows+=exact.length;stats.variableWindows+=variable.length;
 assert(variable.length*s<=3*(s+1)*W,"packing");
 for(let a=0;a<hs.length;a++)for(let b=a+1;b<hs.length;b++){
   let x=hs[a],y=hs[b];stats.windowPairs++;
   if([...x.V].some(v=>y.V.has(v))){stats.overlaps++;assert(2*(y.a-x.b)<=x.gain+y.gain,"overlap")}
 }
 let usedPrefixes=new Set();
 for(let h of exact){
   let ps=stems(g,h),allExits=ps.map(p=>exit(g,h,p)),seen=new Set();
   stats.privateStems+=ps.length;
   for(let e of allExits){
     if(!e.low)stats.nonlowExits++;
     let p=e.p;for(let j=0;j<p.length-(e.low?0:1);j++){assert(!seen.has(p[j]),"shared within-window arm");seen.add(p[j])}
     let r=Math.floor(s/4),x=p[0];if(r<1||x<=h.a+r||x>=h.b-r)continue;
     if(e.low&&p.length-1<r){stats.shortLowStems++;assert(!usedPrefixes.has(p.at(-1)),"charge overlap");continue}
     assert(p.length>r,"prefix too short");let prefix=p.slice(0,r+1);stats.longPrefixes++;
     for(let v of prefix){assert(!usedPrefixes.has(v),"prefix overlap");usedPrefixes.add(v);assert(g.lev[v]>h.a&&g.lev[v]<h.b,"prefix coordinate escaped")}
   }
 }
 if(usedPrefixes.size)stats.prefixFamilies++;
}
for(let i=0;i<100000;i++){
 let W=rand(2000),d=128*(W+1)+rand(1000000),s=Math.floor(d/(16*(W+1))),r=Math.floor(s/4);
 let m=Math.floor((d+1)/(s+1)),v=Math.floor(3*(s+1)*W/s),c=Math.max(0,m-v)*(s-2*r-1);
 assert(5*c>=d,"central count");assert(128*(W+1)*(r+1)>=d,"prefix lower bound");stats.arithmetic++;
}
for(let i=0;i<30000;i++){
 let W=1+rand(1000),H=2048*W+rand(1000000),F=Math.floor(H/4)+1+rand(H);
 let n=1+rand(Math.min(W,10)),remW=W,remF=F,items=[];
 for(let j=0;j<n;j++){let w=j===n-1?remW:1+rand(remW-(n-j-1));let d=j===n-1?remF:1+rand(remF-(n-j-1));remW-=w;remF-=d;items.push({w,d})}
 let keep=items.filter(b=>b.w*H<=8*W*b.d);
 assert(8*keep.reduce((s,b)=>s+b.d,0)>H,"retained mass");
 for(let b of keep){assert(b.d>=128*(b.w+1),"block guard");let s=Math.floor(b.d/(16*(b.w+1))),r=Math.floor(s/4);assert(2048*W*(r+1)>=H,"common prefix");}
 stats.pendantBudgets++;
}
stats.allPendantBudgets=0;
for(let i=0;i<50000;i++){
 const k=3+rand(10),W=1+rand(100),H=2048*W+rand(100000);
 let totalC=0,totalZ=0,totalStarts=0,totalPrefix=0;
 for(let j=0;j<k-1;j++){
   let C=rand(H),F=Math.max(0,Math.ceil(H/2-6*W-1-C))+rand(H);
   totalC+=C;let n=Math.min(W,F,1+rand(6)),remW=W,remF=F,items=[];
   for(let a=0;a<n;a++){
     let w=a===n-1?remW:1+rand(remW-(n-a-1)),d=a===n-1?remF:1+rand(remF-(n-a-1));
     remW-=w;remF-=d;items.push({d,w});
   }
   let kept=items.filter(b=>b.w*H<=8*W*b.d);
   assert(kept.reduce((s,b)=>s+b.d,0)>=H/4-C,"all-pendant mass");
   for(let b of kept){
     let s=Math.floor(b.d/(16*(b.w+1))),r=Math.floor(s/4),m=Math.floor((b.d+1)/(s+1)),v=Math.floor(3*(s+1)*b.w/s);
     let starts=Math.max(0,m-v)*(s-2*r-1),z=rand(starts+1);
     totalZ+=z;totalStarts+=starts;totalPrefix+=(starts-z)*(r+1);
   }
 }
 assert(totalStarts>=((k-1)*H/4-totalC)/5,"all starts");
 assert(totalPrefix>=H/(2048*W)*Math.max(0,(k-1)*H/20-totalC-totalZ),"whole bank");
 stats.allPendantBudgets++;
}
return stats;
})();
console.log(JSON.stringify(result,null,2));
