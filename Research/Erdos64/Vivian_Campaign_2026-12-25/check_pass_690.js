// Pass 690. Complete row 7 and preliminary rank-supported row 6 only.
function run(r,maxP,nodeLimit){
 let frontier=[],adj=[],lev=[],counts=Array(maxP+1).fill(0),nodes=0,stop=false,witness=null,largest=0;
 let add=(h)=>{let v=lev.length;lev.push(h);adj.push([]);return v},edge=(a,b)=>{adj[a].push(b);adj[b].push(a)},unedge=(a,b)=>{if(adj[a].pop()!==b||adj[b].pop()!==a)throw Error("stack")}
 let root=add(r),last=root;for(let h=r-1;h>=0;h--){let v=add(h);edge(last,v);last=v}
 let leaves=[last],maxD=64;
 function visit(prev,p){
  if(stop)return;if(++nodes>nodeLimit){stop=true;return}counts[p]++;if(p>largest){largest=p;witness={lev:lev.slice(),edges:adj.flatMap((a,u)=>a.filter(v=>u<v).map(v=>[u,v])),leaves:leaves.slice()}}
  if(p>=6){frontier.push({p,lev:lev.slice(),edges:adj.flatMap((a,u)=>a.filter(v=>u<v).map(v=>[u,v])),leaves:leaves.slice()});}if(p===maxP)return;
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

const {canon,checkFast}=(()=>{const pc=new Uint8Array(1<<14);for(let i=1;i<pc.length;i++)pc[i]=pc[i>>1]+(i&1);let dm=new Uint16Array(64);for(let l=0;l<64;l++)for(let D of [4,8,16,32,64])if(D-l>0&&D-l<14)dm[l]|=1<<(D-l);
function canon(g){let a=Array.from({length:g.lev.length},()=>[]);for(let [u,v] of g.edges){a[u].push(v);a[v].push(u)}let paths=g.leaves.map(v=>{let p=[v];while(g.lev[v]<6){v=a[v].find(u=>g.lev[u]===g.lev[v]+1);p.push(v)}return p});
 function sig(L){let ans=[];for(let h=1;h<=6;h++){let m=new Map(),s=[];for(let v of L){let x=v[h];if(!m.has(x))m.set(x,m.size);s.push(m.get(x))}ans.push(s.join(","))}return ans.join(";")}
 let s=sig(paths),t=sig(paths.slice().reverse());return s<t?s:t}
function checkFast(g,p){
 let a=Array.from({length:g.lev.length},()=>[]);for(const [u,v] of g.edges){a[u].push(v);a[v].push(u)}let attempts=0,visits=0,totalOptions=0,badCycle=0,badLonger=0,minSurvive=1e9,chosen=null;
 let candidates=g.lev.map((_,i)=>i).filter(i=>i&&a[i].length<3).sort((i,j)=>g.lev[i]-g.lev[j]||a[i].length-a[j].length||i-j);
 for(const x of candidates){attempts++;let allowed=new Uint16Array(a.length),count=0;
 for(let y=0;y<a.length;y++)if(y!==x){let A=g.lev[x],B=g.lev[y];for(let l=Math.max(1,Math.abs(A-B));l<=A+B+1;l++){
 if(l===1&&a[x].includes(y))continue;totalOptions++;
 if((A===0&&(x===g.leaves[0]||x===g.leaves.at(-1))&&B>0&&l===B+1)||(B===0&&(y===g.leaves[0]||y===g.leaves.at(-1))&&A>0&&l===A+1)){badLonger++;continue}
 allowed[y]|=1<<l;count++;
 }}
 let seen=new Uint8Array(a.length);seen[x]=1;
 function dfs(u,L){visits++;let h=allowed[u]&dm[L];if(h){let z=pc[h];count-=z;badCycle+=z;allowed[u]^=h}if(!count||L>=63)return;let adj=a[u];for(let j=0;j<adj.length;j++){let v=adj[j];if(!seen[v]){seen[v]=1;dfs(v,L+1);seen[v]=0;if(!count)break}}}
 dfs(x,0);if(count<minSurvive){minSurvive=count;chosen=x}if(!count)return{closed:true,chosen,attempts,visits,totalOptions,badCycle,badLonger,minSurvive}
 }
 return{closed:false,chosen,attempts,visits,totalOptions,badCycle,badLonger,minSurvive}
};return {canon,checkFast}})();
const allRecur=(()=>{const pc=new Uint8Array(1<<14);for(let i=1;i<pc.length;i++)pc[i]=pc[i>>1]+(i&1);let dm=new Uint16Array(64);for(let l=0;l<64;l++)for(let D of [4,8,16,32,64])if(D-l>0&&D-l<14)dm[l]|=1<<(D-l);
function closeSeed(g,p,{limit=1000,maxDepth=30,maxOrder=150}={}){
 let a=Array.from({length:g.lev.length},()=>[]),lev=g.lev.slice();for(const [u,v] of g.edges){a[u].push(v);a[v].push(u)}
 let stats={nodes:0,visits:0,attempts:0,options:0,badCycle:0,badLonger:0,children:0,maxOrder:0,maxDepth:0},fail=null;
 function edge(u,v){a[u].push(v);a[v].push(u)}
 function unedge(u,v){if(a[u].pop()!==v||a[v].pop()!==u)throw Error("edge stack")}
 function longFrom(x,size){let seen=new Uint8Array(a.length);seen[x]=1;function f(u,d){if(d===size)return true;for(const v of a[u])if(lev[v]===0&&!seen[v]){seen[v]=1;let z=f(v,d+1);seen[v]=0;if(z)return true}return false}return f(x,1)}
 function hasLong(size){for(let i=1;i<a.length;i++)if(lev[i]===0&&longFrom(i,size))return true;return false}
 function longer(x,y,l,endCache){
  let A=lev[x],B=lev[y];if(A===0&&B===0&&l===1){edge(x,y);let b=hasLong(p+1);unedge(x,y);return b}
  if(A===0&&B>0&&l===B+1){if(!endCache.has(x))endCache.set(x,longFrom(x,p));return endCache.get(x)}
  if(B===0&&A>0&&l===A+1){if(!endCache.has(y))endCache.set(y,longFrom(y,p));return endCache.get(y)}
  if(p===1&&A>0&&B>0&&l===A+B+1)return true;
  return false
 }
 function site(x,endCache){
  stats.attempts++;let allowed=new Uint16Array(a.length),count=0;
  for(let y=0;y<a.length;y++)if(y!==x){let A=lev[x],B=lev[y];for(let l=Math.max(1,Math.abs(A-B));l<=A+B+1;l++){
   if(l===1&&a[x].includes(y))continue;stats.options++;if(longer(x,y,l,endCache)){stats.badLonger++;continue}
   allowed[y]|=1<<l;count++
  }}
  let seen=new Uint8Array(a.length);seen[x]=1;
  function dfs(u,L){stats.visits++;let h=allowed[u]&dm[L];if(h){let z=pc[h];count-=z;stats.badCycle+=z;allowed[u]^=h}if(!count||L>=63)return;let adj=a[u];for(let i=0;i<adj.length;i++){let v=adj[i];if(!seen[v]){seen[v]=1;dfs(v,L+1);seen[v]=0;if(!count)break}}}
  dfs(x,0);let opts=[];for(let y=0;y<a.length;y++)for(let l=1;l<14;l++)if(allowed[y]&(1<<l))opts.push([y,l]);if(opts.length!==count)throw Error("option count");
  return opts
 }
 function extend(x,y,l){let n=a.length,u=x,aa=lev[x],bb=lev[y];for(let j=1;j<l;j++){let v=a.length;a.push([]);lev.push(Math.max(aa-j,bb-l+j));edge(u,v);u=v}edge(u,y);return [u,n]}
 function undo(u,n,y){unedge(u,y);while(a.length>n){let v=a.length-1,w=a[v][0];unedge(w,v);a.pop();lev.pop()}}
 function recur(depth){
  if(++stats.nodes>limit||depth>maxDepth||a.length>maxOrder){fail={reason:"guard",depth,order:a.length};return false}
  stats.maxDepth=Math.max(stats.maxDepth,depth);stats.maxOrder=Math.max(stats.maxOrder,a.length);
  let candidates=lev.map((_,i)=>i).filter(i=>i>0&&a[i].length<3);
  if(!candidates.length){fail={reason:"full",depth,order:a.length};return false}
  let best=null,xBest=-1,cache=new Map();for(const x of candidates){let opts=site(x,cache);if(!best||opts.length<best.length){best=opts;xBest=x}if(!opts.length)return true;}
  for(const [y,l] of best){let [u,n]=extend(xBest,y,l);stats.children++;let ok=recur(depth+1);undo(u,n,y);if(!ok)return false}
  return true
 }
 let closed=recur(0);return{closed,stats,fail}
};return closeSeed})();
const rankedRecur=(()=>{const pc=new Uint8Array(1<<14);for(let i=1;i<pc.length;i++)pc[i]=pc[i>>1]+(i&1);let dm=new Uint16Array(64);for(let l=0;l<64;l++)for(let D of [4,8,16,32,64])if(D-l>0&&D-l<14)dm[l]|=1<<(D-l);
function closeSeed(g,p,{limit=1000,maxDepth=30,maxOrder=150}={}){
 let a=Array.from({length:g.lev.length},()=>[]),lev=g.lev.slice();for(const [u,v] of g.edges){a[u].push(v);a[v].push(u)}
 let stats={nodes:0,visits:0,attempts:0,options:0,badCycle:0,badLonger:0,children:0,maxOrder:0,maxDepth:0,rankRefusals:0},fail=null;
 function keyOf(path,mode){let cur=path.slice(),out=[];for(let h=1;h<=6;h++){let U=[...new Set(cur)],opts=new Map(U.map(u=>[u,a[u].filter(v=>lev[v]===h)])),used=[],sel=new Map();
 for(let i=0;i<U.length;i++){let u=U[i],vlist=opts.get(u);if(!vlist.length)throw Error("no represented ascent");let z=vlist.filter(x=>used.includes(x)).sort((x,y)=>used.indexOf(x)-used.indexOf(y))[0];if(z===undefined){if(mode===0)z=vlist[0];else if(mode===1)z=vlist.at(-1);else{let best=-1;for(let v of vlist){let score=0;for(let j=i+1;j<U.length;j++)if(opts.get(U[j]).includes(v))score++;if(score>best||(score===best&&v<z)){best=score;z=v}}}used.push(z)}sel.set(u,z)}
 cur=cur.map(u=>sel.get(u));let m=new Map(),s=[];for(let x of cur){if(!m.has(x))m.set(x,m.size);s.push(m.get(x))}out.push(s.join(","))}return out.join(";")}
 let fkey=keyOf(g.leaves,0),rkey=keyOf(g.leaves.slice().reverse(),0),seedKey=fkey<rkey?fkey:rkey;
 function rankLower(){if(p<=1)return false;let seen=new Uint8Array(a.length),path=[];function walk(u){if(path.length===p){for(let mode=0;mode<3;mode++)if(keyOf(path,mode)<seedKey)return true;return false}for(const v of a[u])if(lev[v]===0&&!seen[v]){seen[v]=1;path.push(v);let z=walk(v);path.pop();seen[v]=0;if(z)return true}return false}
 for(let i=1;i<a.length;i++)if(lev[i]===0){seen[i]=1;path=[i];let z=walk(i);seen[i]=0;if(z)return true}return false}
function edge(u,v){a[u].push(v);a[v].push(u)}
 function unedge(u,v){if(a[u].pop()!==v||a[v].pop()!==u)throw Error("edge stack")}
 function longFrom(x,size){let seen=new Uint8Array(a.length);seen[x]=1;function f(u,d){if(d===size)return true;for(const v of a[u])if(lev[v]===0&&!seen[v]){seen[v]=1;let z=f(v,d+1);seen[v]=0;if(z)return true}return false}return f(x,1)}
 function hasLong(size){for(let i=1;i<a.length;i++)if(lev[i]===0&&longFrom(i,size))return true;return false}
 function longer(x,y,l,endCache){
  let A=lev[x],B=lev[y];if(A===0&&B===0&&l===1){edge(x,y);let b=hasLong(p+1);unedge(x,y);return b}
  if(A===0&&B>0&&l===B+1){if(!endCache.has(x))endCache.set(x,longFrom(x,p));return endCache.get(x)}
  if(B===0&&A>0&&l===A+1){if(!endCache.has(y))endCache.set(y,longFrom(y,p));return endCache.get(y)}
  if(p===1&&A>0&&B>0&&l===A+B+1)return true;
  return false
 }
 function site(x,endCache){
  stats.attempts++;let allowed=new Uint16Array(a.length),count=0;
  for(let y=0;y<a.length;y++)if(y!==x){let A=lev[x],B=lev[y];for(let l=Math.max(1,Math.abs(A-B));l<=A+B+1;l++){
   if(l===1&&a[x].includes(y))continue;stats.options++;if(longer(x,y,l,endCache)){stats.badLonger++;continue}
   allowed[y]|=1<<l;count++
  }}
  let seen=new Uint8Array(a.length);seen[x]=1;
  function dfs(u,L){stats.visits++;let h=allowed[u]&dm[L];if(h){let z=pc[h];count-=z;stats.badCycle+=z;allowed[u]^=h}if(!count||L>=63)return;let adj=a[u];for(let i=0;i<adj.length;i++){let v=adj[i];if(!seen[v]){seen[v]=1;dfs(v,L+1);seen[v]=0;if(!count)break}}}
  dfs(x,0);let opts=[];for(let y=0;y<a.length;y++)for(let l=1;l<14;l++)if(allowed[y]&(1<<l))opts.push([y,l]);if(opts.length!==count)throw Error("option count");
  return opts
 }
 function extend(x,y,l){let n=a.length,u=x,aa=lev[x],bb=lev[y];for(let j=1;j<l;j++){let v=a.length;a.push([]);lev.push(Math.max(aa-j,bb-l+j));edge(u,v);u=v}edge(u,y);return [u,n]}
 function undo(u,n,y){unedge(u,y);while(a.length>n){let v=a.length-1,w=a[v][0];unedge(w,v);a.pop();lev.pop()}}
 function recur(depth){
  if(++stats.nodes>limit||depth>maxDepth||a.length>maxOrder){fail={reason:"guard",depth,order:a.length};return false}
  stats.maxDepth=Math.max(stats.maxDepth,depth);stats.maxOrder=Math.max(stats.maxOrder,a.length);if(rankLower()){stats.rankRefusals++;return true}
  let candidates=lev.map((_,i)=>i).filter(i=>i>0&&a[i].length<3);
  if(!candidates.length){fail={reason:"full",depth,order:a.length};return false}
  let best=null,xBest=-1,cache=new Map();for(const x of candidates){let opts=site(x,cache);if(!best||opts.length<best.length){best=opts;xBest=x}if(!opts.length)return true;}
  for(const [y,l] of best){let [u,n]=extend(xBest,y,l);stats.children++;let ok=recur(depth+1);undo(u,n,y);if(!ok)return false}
  return true
 }
 let closed=recur(0);return{closed,stats,fail}
};return closeSeed})();
let u=run(6,7,100000);if(u.stop||u.counts[7]!==12463||u.counts[6]!==6268)throw Error("incomplete seed roster");
for(let p=7;p>=6;p--){let F=u.frontier.filter(g=>g.p===p),map=new Map();for(let g of F){let key=canon(g);if(!map.has(key))map.set(key,g)}let reps=[...map.values()],sum={p,all:F.length,reps:reps.length,closed:0,attempts:0,visits:0,options:0,badCycle:0,badLonger:0},open=[];for(let g of reps){let r=checkFast(g,p);sum.closed+=Number(r.closed);for(let k of ["attempts","visits","badCycle","badLonger"])sum[k]+=r[k];sum.options+=r.totalOptions;if(!r.closed)open.push(g)}
let end=p===7?open.length:100,deep={count:end,closed:0,nodes:0,visits:0,children:0,maxDepth:0,maxOrder:0,rankRefusals:0};
for(let i=0;i<end;i++){let s=(p===7?allRecur:rankedRecur)(open[i],p,p===7?{limit:5000,maxDepth:50,maxOrder:190}:{limit:12000,maxDepth:70,maxOrder:220});if(!s.closed)throw Error("UNRESOLVED row "+p+" seed "+i+" "+JSON.stringify(s.fail));deep.closed++;for(let k of ["nodes","visits","children"])deep[k]+=s.stats[k];for(let k of ["maxDepth","maxOrder"])deep[k]=Math.max(deep[k],s.stats[k]);deep.rankRefusals+=s.stats.rankRefusals||0}
console.log(JSON.stringify({p,sum,deep,complete:p===7}));}
