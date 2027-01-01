// Pass 794: physical BFS hull path bank, block-chain and shared-separator geometry.
// These fixtures test structural accounting, not dyadic avoidance or the deep input theorems.
let seed=7942027;function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;}
function ok(x,m){if(!x)throw Error(m);}
let stats={hosts:0,regions:0,vertices:0,marks:0,hull:0,bank:0,paths:0,trimmedPaths:0,blockSegments:0,discardedSites:0,blocks:0,special:0,chains:0,multiChains:0,chainBlocks:0,bypasses:0,interiorStars:0,families:0};
function graph(n){return Array.from({length:n},()=>new Set())}
function add(g,a,b){g[a].add(b);g[b].add(a);}
const ek=(a,b)=>Math.min(a,b)+","+Math.max(a,b);
function components(g,A){let seen=new Set(),ans=[];for(let a of A)if(!seen.has(a)){let q=[a];seen.add(a);for(let v of q)for(let w of g[v])if(A.has(w)&&!seen.has(w)){seen.add(w);q.push(w);}ans.push(q)}return ans;}
function blockList(g,A){let n=g.length,disc=Array(n).fill(-1),low=Array(n).fill(-1),clock=0,stack=[],ans=[];function dfs(v,p){disc[v]=low[v]=clock++;for(let w of g[v])if(A.has(w)&&w!==p){if(disc[w]<0){stack.push([v,w]);dfs(w,v);low[v]=Math.min(low[v],low[w]);if(low[w]>=disc[v]){let e=[],x;do{x=stack.pop();e.push(x)}while(x[0]!==v||x[1]!==w);ans.push({edges:e,vs:[...new Set(e.flat())]})}}else if(disc[w]<disc[v]){stack.push([v,w]);low[v]=Math.min(low[v],disc[w]);}}}dfs([...A][0],-1);ok(clock===A.size,"connected W");ok(stack.length===0,"block stack");return ans;}
function analyze(g,vs,Z){
 let n=g.length,A=new Set(vs),z=Z.size;ok(z>=1,"nonempty boundary");stats.regions++;stats.vertices+=A.size;stats.marks+=z;
 for(let v of A)if([...g[v]].some(w=>!A.has(w)))ok(Z.has(v),"actual boundary");
 // BFS parent tree and exact dominators on the shortest-path DAG.
 let o=vs[Math.floor(rand()*vs.length)],d=Array(n).fill(-1),p=Array(n).fill(-1),q=[o];d[o]=0;
 for(let x of q)for(let y of g[x])if(A.has(y)&&d[y]<0){d[y]=d[x]+1;p[y]=x;q.push(y);}
 let dom=[];dom[o]=new Set([o]);for(let x of q.slice(1)){let ps=[...g[x]].filter(y=>A.has(y)&&d[y]===d[x]-1);dom[x]=new Set([...dom[ps[0]]].filter(a=>ps.every(y=>dom[y].has(a))));dom[x].add(x);}
 let M=new Set(Z);M.add(o);for(let v of vs)if(rand()<.11)M.add(v);
 let H=new Set(),K=new Set(),children=new Map();for(let v of M){for(let a of dom[v])H.add(a);for(let a=v;a!==-1;a=p[a])K.add(a);}
 for(let v of H)ok(K.has(v),"hull inside actual geodesic union");
 for(let v of K)if(p[v]>=0){let a=p[v];ok(K.has(a),"rooted K");(children.get(a)??(children.set(a,[]),children.get(a))).push(v);}
 let paths=[];function take(v){let P=[v];for(let a=v;;){let c=children.get(a)||[];for(let j=1;j<c.length;j++)take(c[j]);if(!c.length)break;a=c[0];P.push(a);}paths.push(P);}
 take(o);let covered=paths.flat();ok(covered.length===K.size&&new Set(covered).size===K.size,"physical path partition");ok(paths.length<=M.size,"leaf path count");
 let trimmed=[];for(let P of paths){let cur=[];for(let v of P){if(Z.has(v)){if(cur.length)trimmed.push(cur);cur=[];}else cur.push(v);}if(cur.length)trimmed.push(cur);}
 ok(trimmed.length<=paths.length+z,"separator splitting");
 stats.hull+=H.size;stats.bank+=K.size;stats.paths+=paths.length;stats.trimmedPaths+=trimmed.length;
 // Block-cut/site tree and block-path splits.
 let B=blockList(g,A),nb=B.length,edgeBlock=new Map();for(let i=0;i<nb;i++)for(let [a,b] of B[i].edges){ok(!edgeBlock.has(ek(a,b)),"unique block edge");edgeBlock.set(ek(a,b),i);}
 stats.blocks+=nb;
 let remaining=0,discarded=0,segments=0,transitions=new Set();
 for(let P of paths){if(P.length===1){discarded++;continue;}let seq=[];for(let j=0;j+1<P.length;j++)seq.push(edgeBlock.get(ek(P[j],P[j+1])));seq.push(seq.at(-1));
 let start=0,seen=new Set();for(let j=1;j<=P.length;j++)if(j===P.length||seq[j]!==seq[start]){
  let b=seq[start];ok(!seen.has(b),"no old block return");seen.add(b);
  if(j<P.length){ok(!transitions.has(P[j]),"unique transition");transitions.add(P[j]);}
  let sub=P.slice(start,j);ok(sub.every(v=>B[b].vs.includes(v)),"block-contained split");
  if(B[b].vs.length===2)discarded+=sub.length;else{segments++;remaining+=sub.length;}start=j;
 }}
 ok(nb===0||transitions.size<=nb-1,"block transition ceiling");ok(segments<=paths.length+nb,"path count in blocks");ok(discarded<=paths.length+2*nb&&remaining+discarded===K.size,"bridge/singleton bill");stats.blockSegments+=segments;stats.discardedSites+=discarded;
 if(!nb)return {open:new Set(),edges:new Set(),privateBank:new Set(trimmed.flat())};
 let tree=graph(n+nb);for(let i=0;i<nb;i++)for(let v of B[i].vs)add(tree,v,n+i);
 let alive=new Set([...vs,...B.map((_,i)=>n+i)]),deg=tree.map((x,v)=>[...x].filter(y=>alive.has(y)).length),peel=[...alive].filter(x=>deg[x]<=1&&!Z.has(x));
 for(let x of peel){if(!alive.has(x)||deg[x]>1||Z.has(x))continue;alive.delete(x);for(let y of tree[x])if(alive.has(y)){deg[y]--;if(deg[y]<=1&&!Z.has(y))peel.push(y);}}
 for(let i=0;i<nb;i++)ok(alive.has(n+i),"all block centers retained");for(let v of vs)if(tree[v].size>=2)ok(alive.has(v),"all cut sites retained");
 let special=new Set();for(let i=0;i<nb;i++){let x=n+i,ns=[...tree[x]].filter(y=>alive.has(y));if(ns.length!==2||ns.some(y=>Z.has(y)||deg[y]!==2))special.add(i);}
 ok(special.size<=8*z,"special budget");stats.special+=special.size;
 let visited=new Set(),open=new Set(),edges=new Set(),chains=0;
 for(let i=0;i<nb;i++)if(!special.has(i)&&!visited.has(i)){
  let chain=[i];visited.add(i);for(let b of chain)for(let v of tree[n+b])if(alive.has(v))for(let a of tree[v]){let j=a-n;if(j!==b&&!special.has(j)&&!visited.has(j)){visited.add(j);chain.push(j);}}
  chains++;let set=new Set(chain),ends=[];for(let b of chain)for(let v of tree[n+b])if(alive.has(v)&&[...tree[v]].some(a=>!set.has(a-n)))ends.push(v);
  ok(ends.length===2&&ends[0]!==ends[1],"two chain ends");let U=new Set(chain.flatMap(b=>B[b].vs)),E=new Set(chain.flatMap(b=>B[b].edges.map(([a,b])=>ek(a,b))));
  if(chain.length<2)continue;
  stats.multiChains++;stats.chainBlocks+=chain.length;
  for(let v of U){ok(!Z.has(v),"chain mark exclusion");if(!ends.includes(v)){ok(!open.has(v),"private chain interiors");open.add(v);for(let w of g[v])ok(E.has(ek(v,w)),"full original star in chain");stats.interiorStars++;}}
  for(let e of E){ok(!edges.has(e),"chain edge disjoint");edges.add(e);}
  let [s,t]=ends,reach=new Set([s]),r=[s];for(let v of r)for(let w of g[v])if((!U.has(w)||ends.includes(w))&&!E.has(ek(v,w))&&!reach.has(w)){reach.add(w);r.push(w);}
  ok(reach.has(t),"exterior bypass");stats.bypasses++;
 }
 ok(chains<=12*z,"chain count budget");stats.chains+=chains;
 return {open,edges,privateBank:new Set(trimmed.flat())};
}
function family(g,sets){let Zs=sets.map(A=>new Set([...A].filter(v=>[...g[v]].some(w=>!A.has(w))||sets.some(B=>B!==A&&B.has(v)))));
 let open=new Set(),edges=new Set(),bank=new Set();
 for(let i=0;i<sets.length;i++)for(let vs of components(g,sets[i])){let Z=new Set(vs.filter(v=>Zs[i].has(v)));if(vs.length===g.length)continue;let r=analyze(g,vs,Z);for(let v of r.open){ok(!open.has(v),"cross-bank chain interiors");open.add(v);}for(let e of r.edges){ok(!edges.has(e),"cross-bank edges");edges.add(e);}for(let v of r.privateBank){ok(!bank.has(v),"cross-bank bank paths");bank.add(v);}}
 stats.families++;
}
for(let i=0;i<300;i++){
 let n=12+Math.floor(rand()*55),g=graph(n);for(let v=0;v<n;v++)add(g,v,(v+1)%n);for(let j=0;j<n/2;j++){let a=Math.floor(rand()*n),b=Math.floor(rand()*n);if(a!==b)add(g,a,b);}
 let A=new Set([...Array(n).keys()].filter(()=>rand()<.28));if(!A.size||A.size===n)continue;
 let Y=new Set();for(let v of A)for(let w of g[v])if(!A.has(w))Y.add(w);
 family(g,[new Set([...A,...Y]),new Set([...Array(n).keys()].filter(v=>!A.has(v)))]);stats.hosts++;
}
for(let i=3;i<=60;i++){
 let g=graph(4*i);for(let k=0;k<i;k++){for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)add(g,4*k+a,4*k+b);add(g,4*k+1,4*((k+1)%i));}
 let A=new Set(Array.from({length:4*(i-1)},(_,j)=>j));family(g,[A]);stats.hosts++;
}
console.log(JSON.stringify(stats,null,2));

