// Pass 570: independent physical projection and min-order serial DP controls.
// Run with node check_pass_570.js. All graphs are synthetic; no dyadic avoidance claim.
let rngState=570;
function rnd(n){rngState=(Math.imul(rngState,1664525)+1013904223)>>>0;return rngState%n;}
function uniq(a){return [...new Set(a)].sort((x,y)=>x-y);}
function sum(A,B,c=0){return uniq(A.flatMap(a=>B.map(b=>a+b+c)));}
function eq(A,B){return A.length===B.length&&A.every((x,i)=>x===B[i]);}
function graph(n,edges){let a=Array.from({length:n},()=>[]),seen=new Set();for(let [x,y] of edges){if(x===y)throw Error("loop");let k=[Math.min(x,y),Math.max(x,y)].join(",");if(seen.has(k))throw Error("duplicate");seen.add(k);a[x].push(y);a[y].push(x);}return a;}
function paths(a,s,t){let ans=new Set();function dfs(v,seen,l){if(v===t){ans.add(l);return;}for(let w of a[v])if(!(seen&(1n<<BigInt(w))))dfs(w,seen|(1n<<BigInt(w)),l+1);}dfs(s,1n<<BigInt(s),0);return uniq([...ans]);}
function cycles(a){let ans=new Set();for(let s=0;s<a.length;s++){function dfs(v,seen,l){for(let w of a[v]){if(w===s){if(l>=2)ans.add(l+1);}else if(w>s&&!(seen&(1n<<BigInt(w))))dfs(w,seen|(1n<<BigInt(w)),l+1);}}dfs(s,1n<<BigInt(s),0);}return uniq([...ans]);}
function connectedAfter(a,del=-1){let v=a.findIndex((_,i)=>i!==del),seen=new Set([v]),q=[v];for(let x of q)for(let w of a[x])if(w!==del&&!seen.has(w)){seen.add(w);q.push(w);}return seen.size===a.length-(del>=0?1:0);}
const raw=[
 {n:4,e:[[0,2],[0,3],[1,2],[1,3],[2,3]]},
 {n:6,e:[[0,1],[0,2],[1,3],...[2,3,4,5].flatMap(a=>[2,3,4,5].filter(b=>b>a).map(b=>[a,b]))]},
 {n:6,e:[[0,2],[0,3],[1,4],[1,5],...[2,3,4,5].flatMap(a=>[2,3,4,5].filter(b=>b>a).map(b=>[a,b]))]}
].map(g=>({...g,L:paths(graph(g.n,g.e),0,1),C:cycles(graph(g.n,g.e))}));
const Sk=[
 {n:4,e:[[0,2],[0,3],[1,2],[1,3],[2,3]]},
 {n:6,e:[[0,2],[1,2],[3,4],[4,5],[3,5],[0,3],[1,4],[2,5]]},
 {n:2,e:[[0,1],[0,1]]}
];
function skeletonMenus(n,edges,L){const a=Array.from({length:n},()=>[]);edges.forEach(([x,y],i)=>{a[x].push([y,i]);a[y].push([x,i]);});let P=new Set(),C=new Set();
function walk(v,s,t,seen,used,M,cycle){for(let [w,i]of a[v]){if(used.has(i))continue;const X=sum(M,L[i]);if(!cycle&&w===t){for(let x of X)P.add(x);continue;}if(cycle&&w===s){if(used.size>=1)for(let x of X)C.add(x);continue;}if(seen.has(w)||(cycle&&w<s))continue;walk(w,s,t,new Set([...seen,w]),new Set([...used,i]),X,cycle);}}
walk(0,0,1,new Set([0]),new Set(),[0],false);for(let s=0;s<n;s++)walk(s,s,-1,new Set([s]),new Set(),[0],true);return {P:uniq([...P]),C:uniq([...C])};}
let count=0,par=0,joins=0,ids=0,ports=0,depth2=0;
for(let test=0;test<900;test++){let S=Sk[test%3],n=S.n,edges=[],parents=Array.from({length:n},(_,i)=>i),expectedN=n,slotMenus=[],oldCycles=[],remaining=3,any=false;
function root(i){while(parents[i]!==i)i=parents[i];return i;}
function join(x,y,unit){if(unit){edges.push([x,y]);joins++;}else{let a=root(x),b=root(y);if(a===b)throw Error("identity repeated");parents[b]=a;expectedN--;ids++;}}
for(let z=0;z<S.e.length;z++){let [s,t]=S.e[z];let k=remaining>0&&rnd(3)===0?1+rnd(Math.min(2,remaining)):0;
 if(S.n===2&&z===1&&!any)k=Math.max(k,1);
 if(!k){slotMenus.push([1]);edges.push([s,t]);continue;}any=true;remaining-=k;if(k===2)depth2++;
 let end=s,L=[0];for(let i=0;i<k;i++){let body=raw[rnd(raw.length)],offset=n;n+=body.n;expectedN+=body.n;for(let x=offset;x<n;x++)parents[x]=x;for(let [a,b] of body.e)edges.push([offset+a,offset+b]);oldCycles.push(...body.C);
 let unit=(i===0&&(s===0||s===1||S.n===2))?1:rnd(2);if(i===0&&unit)ports++;join(end,offset,unit);L=sum(L,body.L,unit);end=offset+1;}
 let unit=(t===0||t===1||S.n===2)?1:rnd(2);if(unit)ports++;join(end,t,unit);slotMenus.push(L.map(x=>x+unit));}
let roots=uniq(parents.map((_,i)=>root(i))),index=new Map(roots.map((x,i)=>[x,i]));let a=graph(roots.length,edges.map(([x,y])=>[index.get(root(x)),index.get(root(y))]));let s=index.get(root(0)),t=index.get(root(1));
if(a.length!==expectedN||a[s].length!==2||a[t].length!==2||a.some((v,i)=>i!==s&&i!==t&&v.length<3))throw Error("order/degree");
if(!a.every((_,v)=>connectedAfter(a,v)))throw Error("not biconnected");let predicted=skeletonMenus(S.n,S.e,slotMenus);
if(!eq(paths(a,s,t),predicted.P)||!eq(cycles(a),uniq([...predicted.C,...oldCycles])))throw Error("projection mismatch");
count++;if(S.n===2)par++;
}
// One exact min-order state per core menu; compare with exhaustive raw words.
let reps=raw.map(x=>({L:x.L,n:x.n}));reps.push({L:[2,3],n:8});let dpStates=0,bruteWords=0;
for(let cap=4;cap<=13;cap++){
 let brute=new Map(),dp=new Map(),buckets=Array.from({length:cap+1},()=>new Map());
 function put(map,L,n){let k=L.join(",");if(!map.has(k)||map.get(k)>n)map.set(k,n);}
 function rec(L,n){if(L.at(-1)>cap)return;put(brute,L,n);bruteWords++;for(let c=0;c<=1;c++)for(let b of reps){rec(sum(L,b.L,c),n+b.n-(1-c));}}
 for(let b of reps){rec(b.L,b.n);if(b.L.at(-1)<=cap)put(buckets[b.L.at(-1)],b.L,b.n);}
 for(let m=1;m<=cap;m++)for(let [k,n] of buckets[m]){let L=k.split(",").map(Number);put(dp,L,n);for(let c=0;c<=1;c++)for(let b of reps){let T=sum(L,b.L,c);if(T.at(-1)<=cap)put(buckets[T.at(-1)],T,n+b.n-(1-c));}}
 if(brute.size!==dp.size||[...brute].some(([k,n])=>dp.get(k)!==n))throw Error("series mismatch");dpStates+=dp.size;
}
console.log(JSON.stringify({syntheticExpansions:count,parallel:par,twoBodySlots:depth2,unitJoins:joins,identifications:ids,outerLeads:ports,dpStates,bruteWords,raw:raw.map(x=>({n:x.n,L:x.L,C:x.C}))}));