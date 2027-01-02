// Pass 1022 deterministic finite checks. Node.js, no dependencies.
const assert=require('node:assert/strict');
const adj=Array.from({length:10},()=>new Set());
function e(a,b){adj[a].add(b);adj[b].add(a)}
for(let i=0;i<5;i++){e(i,(i+1)%5);e(i,5+i);e(5+i,5+(i+2)%5)}
function connected(dead){const root=adj.findIndex((_,i)=>!dead.has(i));const seen=new Set([root]),stack=[root];while(stack.length){for(const w of adj[stack.pop()])if(!dead.has(w)&&!seen.has(w)){seen.add(w);stack.push(w)}}return seen.size===10-dead.size}
let deletes=0;for(let i=0;i<10;i++){assert(connected(new Set([i])));deletes++;for(let j=i+1;j<10;j++){assert(connected(new Set([i,j])));deletes++;}}
const hist={},paths=[];function dfs(v,t,seen,p){if(v===t){hist[p.length-1]=(hist[p.length-1]||0)+1;paths.push(p);return}for(const w of adj[v])if(!seen.has(w)&&w!==0){dfs(w,t,new Set([...seen,w]),[...p,w])}}
dfs(1,5,new Set([1]),[1]);assert.deepEqual(hist,{3:2,4:2,6:4,7:6});
function path(p){assert(new Set(p).size===p.length);for(let i=1;i<p.length;i++)assert(adj[p[i-1]].has(p[i]));}
for(const [p,omit,port] of [[[1,2,3,4,9,6,8,5],7,5],[[1,2,7,9,4,3,8,5],6,1]]){path(p);assert(!p.includes(omit));assert(adj[omit].has(port))}
const cycle=[1,2,3,8,5,7,9,6];path(cycle);assert(adj[cycle.at(-1)].has(cycle[0]));
console.log(JSON.stringify({deletes,hist,cycle,maximum:7,checkedPaths:paths.length}));
