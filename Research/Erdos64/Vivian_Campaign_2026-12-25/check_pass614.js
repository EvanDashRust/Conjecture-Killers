// Independent finite geometry controls for the block restoration and Steiner-word reduction.
let rng=0x614a7c;const rnd=n=>{rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng%n}
const assert=(b,msg)=>{if(!b)throw Error(msg)}
function seteq(a,b){return a.size===b.size&&[...a].every(v=>b.has(v))}
function connected(adj,S){if(!S.size)return true;let q=[[...S][0]],seen=new Set(q);while(q.length){let x=q.pop();for(let y of adj[x])if(S.has(y)&&!seen.has(y)){seen.add(y);q.push(y)}}return seen.size===S.size}
let graphs=0,blocksChecked=0,groupsChecked=0,decorations=0,tiles=0,words=0,coreBounds=0,stars=0;
for(let test=0;test<2000;test++){
 let adj=[new Set()],blocks=[],N=1;const add=(u,v)=>{adj[u].add(v);adj[v].add(u)};
 for(let i=0,B=2+rnd(65);i<B;i++){
   let x=rnd(N),s=2+rnd(4),v=[x];for(let j=1;j<s;j++){v.push(N++);adj.push(new Set())}
   if(s===2)add(...v);else{for(let j=0;j<s;j++)add(v[j],v[(j+1)%s]);for(let j=0;j<s;j++)for(let h=j+2;h<s;h++)if(rnd(4)===0)add(v[j],v[h]);}
   blocks.push(v)
 }
 let at=Array.from({length:N},()=>[]);for(let i=0;i<blocks.length;i++)for(let v of blocks[i])at[v].push(i);
 let cuts=at.map((a,i)=>a.length>1?i:-1).filter(x=>x>=0),b=blocks.length,T=Array.from({length:b+cuts.length},()=>[]),ci=new Map();
 for(let i=0;i<cuts.length;i++){let v=cuts[i],z=b+i;ci.set(v,z);for(let j of at[v]){T[z].push(j);T[j].push(z)}}
 const home=v=>ci.get(v)??at[v][0];
 let Y=new Set();for(let i=0,j=1+rnd(Math.max(1,Math.floor(N/6)));i<j;i++)Y.add(rnd(N));
 // DFS on each chosen block. Extended children restore every off-block component attached to their base.
 for(let B=0;B<b;B++){const S=new Set(blocks[B]),root=blocks[B][rnd(S.size)],parent=new Map(),ch=new Map(),anc=new Map(),seen=new Set();
  function dfs(v,path){seen.add(v);anc.set(v,path);ch.set(v,[]);for(let w of adj[v])if(S.has(w)&&!seen.has(w)){parent.set(w,v);ch.get(v).push(w);dfs(w,[...path,v])}}
  dfs(root,[]);assert(seen.size===S.size,'DFS block disconnected');blocksChecked++;
  function subtree(v){const a=new Set([v]);for(let w of ch.get(v))for(let z of subtree(w))a.add(z);return a}
  for(let v of S){let prev=new Set();for(let w of ch.get(v)){const U=subtree(w),ext=new Set(U),q=[...U];while(q.length){let t=q.pop();for(let z of adj[t])if(!S.has(z)&&!ext.has(z)){ext.add(z);q.push(z)}}const stack=new Set([...anc.get(v),v]);assert(connected(adj,ext),'restoration disconnected');for(let t of ext){assert(!prev.has(t),'restored child overlap');prev.add(t);for(let z of adj[t])assert(ext.has(z)||stack.has(z),'new boundary outside stack')}groupsChecked++;}}
 }
 // Steiner core from marked homes, pruning unmarked leaves.
 const marked=new Set([...Y].map(home)),alive=new Set(T.map((_,i)=>i)),deg=T.map(v=>v.length),q=T.map((_,i)=>i).filter(i=>deg[i]<=1&&!marked.has(i));
 while(q.length){let u=q.pop();if(!alive.has(u)||marked.has(u)||deg[u]>1)continue;alive.delete(u);for(let v of T[u])if(alive.has(v)){deg[v]--;if(deg[v]<=1&&!marked.has(v))q.push(v)}}
 assert([...marked].every(x=>alive.has(x)),'lost marked home');
 let special=new Set([...alive].filter(x=>marked.has(x)||T[x].filter(y=>alive.has(y)).length!==2));assert(special.size<=2*Y.size,'too many special nodes');coreBounds++;
 // Graph of a tree component attached to a node, with the unique articulation interface included.
 const support=(u)=>u<b?blocks[u]:[cuts[u-b]];
 function branch(u,x){let V=new Set(),seenT=new Set([x]),p=[u];while(p.length){let z=p.pop();if(seenT.has(z))continue;seenT.add(z);for(let t of support(z))V.add(t);for(let y of T[z])if(!seenT.has(y))p.push(y)}return V}
 function attachment(a,z){return a>=b?cuts[a-b]:cuts[z-b]}
 function deco(a,z){let V=branch(z,a),x=attachment(a,z);V.add(x);assert(connected(adj,V),'decoration disconnected');for(let t of V)if(t!==x){assert(!Y.has(t),'decoration hits Y off joint');for(let w of adj[t])assert(V.has(w),'decoration not full off joint')}decorations++;return V}
 for(let a of alive)for(let z of T[a])if(!alive.has(z))deco(a,z);
 // Trace paths between special nodes in the core and verify full stars after assembling the block word.
 let edgeSeen=new Set(),key=(a,b)=>a<b?a+','+b:b+','+a;
 for(let a of special)for(let v of T[a])if(alive.has(v)&&!edgeSeen.has(key(a,v))){let path=[a,v],u=a;edgeSeen.add(key(a,v));while(!special.has(v)){let w=T[v].find(x=>x!==u&&alive.has(x));assert(w!==undefined,'chain missing successor');edgeSeen.add(key(v,w));path.push(w);u=v;v=w}
   let seq=[];for(let j=1;j+1<path.length;j++)if(path[j]<b){let B=path[j],left=path[j-1],right=path[j+1];assert(left>=b&&right>=b,'block chain not bipartite');let V=new Set(blocks[B]);for(let z of T[B])if(!alive.has(z))for(let w of deco(B,z))V.add(w);
     // At an internal left cut node, attach all off-core branches to this tile.
     if(!special.has(left))for(let z of T[left])if(!alive.has(z))for(let w of deco(left,z))V.add(w);
     let s=cuts[left-b],t=cuts[right-b];assert(s!==t&&V.has(s)&&V.has(t),'tile poles');for(let x of V)if(x!==s&&x!==t){for(let y of adj[x])assert(V.has(y),'tile loses physical interior edge');stars++}tiles++;seq.push({s,t,V})}
   if(seq.length){let V=new Set(seq[0].V);for(let j=1;j<seq.length;j++){let a=seq[j-1],c=seq[j];assert(a.t===c.s,'tile sequence not joined');assert(seteq(new Set([...c.V].filter(x=>V.has(x))),new Set([c.s])),'word extra overlap');for(let x of c.V)V.add(x)}
     for(let x of V)if(x!==seq[0].s&&x!==seq[seq.length-1].t){for(let y of adj[x])assert(V.has(y),'word loses complete internal star');stars++}words++;}
 }
 assert(edgeSeen.size===alive.size-1,'Steiner paths missed edges');graphs++;
}
console.log(JSON.stringify({graphs,blocksChecked,groupsChecked,decorations,tiles,words,coreBounds,stars}));
