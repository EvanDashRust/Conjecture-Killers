function run(r,maxP,nodeLimit){
 let frontier=[],adj=[],lev=[],counts=Array(maxP+1).fill(0),nodes=0,stop=false,witness=null,largest=0;
 let add=(h)=>{let v=lev.length;lev.push(h);adj.push([]);return v},edge=(a,b)=>{adj[a].push(b);adj[b].push(a)},unedge=(a,b)=>{if(adj[a].pop()!==b||adj[b].pop()!==a)throw Error("stack")}
 let root=add(r),last=root;for(let h=r-1;h>=0;h--){let v=add(h);edge(last,v);last=v}
 let leaves=[last],maxD=64;
 function visit(prev,p){
  if(stop)return;if(++nodes>nodeLimit){stop=true;return}counts[p]++;if(p>largest){largest=p;witness={lev:lev.slice(),edges:adj.flatMap((a,u)=>a.filter(v=>u<v).map(v=>[u,v])),leaves:leaves.slice()}}
  if(p===maxP){frontier.push({lev:lev.slice(),edges:adj.flatMap((a,u)=>a.filter(v=>u<v).map(v=>[u,v])),leaves:leaves.slice()});return;}
  let valid=lev.map(x=>x>0),remaining=valid.filter(Boolean).length,seen=new Uint8Array(lev.length);seen[prev]=1;
  // Parent-tree-distance pruning: old leaf i -> new leaf through the tree and spine.
  let ancestor=new Int16Array(lev.length),ancs=new Set();
  for(let a=0;a<lev.length;a++)if(valid[a]){ancs.clear();let c=a;while(true){ancs.add(c);let par=adj[c].find(v=>lev[v]===lev[c]+1);if(par===undefined)break;c=par}
   for(let i=0;i<leaves.length;i++){let w=leaves[i];while(!ancs.has(w)){let par=adj[w].find(v=>lev[v]===lev[w]+1);if(par===undefined)throw Error("parent");w=par}
    if([4,8,16,32,64].includes(p-i+2*lev[w])){valid[a]=false;remaining--;break}}}
  function scan(u,len){if(valid[u]&&[4,8,16,32,64].includes(len+lev[u]+1)){valid[u]=false;remaining--}if(len>=maxD-2||!remaining)return;
   for(const v of adj[u])if(!seen[v]){seen[v]=1;scan(v,len+1);seen[v]=0;if(!remaining)break}}
  scan(prev,0);
  let n0=lev.length;
  for(let a=0;a<n0&&!stop;a++)if(valid[a]){
   let v=a;for(let h=lev[a]-1;h>=0;h--){let u=add(h);edge(v,u);v=u}edge(prev,v);leaves.push(v);visit(v,p+1);leaves.pop();unedge(prev,v);
   while(lev.length>n0){let u=lev.length-1,pr=adj[u][0];unedge(pr,u);adj.pop();lev.pop()}
  }
 }
 visit(last,1);return{r,largest,nodes,stop,counts,witness,frontier}
}
let u=run(6,17,100000);if(u.stop||u.frontier.length!==16)throw Error("incomplete frontier");console.log(JSON.stringify({r:u.r,largest:u.largest,nodes:u.nodes,counts:u.counts,frontier:u.frontier.length}));
const F=u.frontier;let results=[],paths=0,options=0,badCycle=0,badLonger=0;
for(const g of F){const a=Array.from({length:g.lev.length},()=>[]);for(const [u,v] of g.edges){a[u].push(v);a[v].push(u)}let closed=false,minSurvive=Infinity,chosen=null;
for(let x=1;x<a.length;x++)if(a[x].length<3){let masks=a.map(()=>0n),seen=new Uint8Array(a.length);seen[x]=1;function dfs(u,l){paths++;masks[u]|=1n<<BigInt(l);if(l>=63)return;for(const z of a[u])if(!seen[z]){seen[z]=1;dfs(z,l+1);seen[z]=0}}dfs(x,0);let survive=0;
for(let y=0;y<a.length;y++)if(y!==x){const A=g.lev[x],B=g.lev[y];for(let l=Math.max(1,Math.abs(A-B));l<=A+B+1;l++){if(l===1&&a[x].includes(y))continue;options++;
if([4,8,16,32,64].some(d=>d>l&&((masks[y]>>BigInt(d-l))&1n))){badCycle++;continue}
let inner=Array.from({length:l-1},(_,k)=>Math.max(A-k-1,B-l+k+1));
if((A===0&&(x===g.leaves[0]||x===g.leaves.at(-1))&&inner[0]===0)||(B===0&&(y===g.leaves[0]||y===g.leaves.at(-1))&&inner.at(-1)===0)){badLonger++;continue}survive++;}}
if(survive<minSurvive){minSurvive=survive;chosen=x}if(!survive){closed=true;break}}
results.push({order:a.length,closed,minSurvive,chosen})}
if(results.some(x=>!x.closed))throw Error("open frontier");
console.log(JSON.stringify({results,paths,options,badCycle,badLonger,closed:results.filter(x=>x.closed).length}));
