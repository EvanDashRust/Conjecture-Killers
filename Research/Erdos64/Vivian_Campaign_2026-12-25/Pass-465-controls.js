// Pass 465 independent small exact-block and normalized-leaf controls.
// Run: node Pass-465-controls.js
function check(x,m){if(!x)throw Error(m)}
function pop(x){let n=0;while(x){x&=x-1;n++}return n}
function flood(g,mask){if(!mask)return 0;let seen=mask&-mask,front=seen;while(front){const u=31-Math.clz32(front&-front);front&=front-1;const a=g[u]&mask&~seen;seen|=a;front|=a}return seen}
let graphTotal=0,squareFree2conn=0,exact=0,exactPaths=0,parallelBranchChecks=0,leafPaths=0,branchArms=0;
for(let n=3;n<=7;n++){
 const pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 const full=(1<<n)-1;
 for(let mask=0;mask<1<<pairs.length;mask++){
  graphTotal++;
  if(pop(mask)<n)continue;
  const g=Array(n).fill(0);
  for(let t=0;t<pairs.length;t++)if(mask>>t&1){const [i,j]=pairs[t];g[i]|=1<<j;g[j]|=1<<i}
  if(g.some(x=>pop(x)<2))continue;
  let ok=true;
  for(let i=0;i<n&&ok;i++)for(let j=i+1;j<n;j++)if(pop(g[i]&g[j])>=2){ok=false;break}
  if(!ok)continue;
  for(let i=0;i<n;i++){const rem=full^(1<<i);if(flood(g,rem)!==rem){ok=false;break}}
  if(!ok)continue;squareFree2conn++;
  let lengths=new Set(),paths=[];
  function walk(v,seen,P){if(v===1){lengths.add(P.length-1);paths.push(P.slice());return}
   for(let a=g[v]&~seen;a;a&=a-1){const w=31-Math.clz32(a&-a);walk(w,seen|1<<w,[...P,w]);if(lengths.size>1)return}
  }
  walk(0,1,[0]);if(lengths.size!==1)continue;
  exact++;const d=paths[0].length-1;check(d>=3,"exact block short");
  const comp=g[0]&~3;check(comp!==0,"interior missing");
  let rem=full&~3,num=0;while(rem){const f=flood(g,rem);rem^=f;num++}
  check(num>=2,"exact block is not parallel");
  for(const p of paths){
   exactPaths++;
   const inner=p.slice(1,-1),b=inner.filter(v=>pop(g[v])===2);check(b.length>=2,"two bivalent starts on every path");
   const ins=inner.reduce((m,v)=>m|1<<v,0);
   const q=paths.find(q=>q.slice(1,-1).every(v=>!(ins>>v&1)));
   check(q,"no disjoint alternate");
   const bv=q.slice(1,-1).filter(v=>pop(g[v])===2);
   check(bv.length>=2&&new Set([...b,...bv]).size===b.length+bv.length,"four distinct starts");
   parallelBranchChecks++;
   for(const u of b)for(const v of bv){
    const uid=p.indexOf(u),vid=q.indexOf(v);
    for(let r=1;r<=5;r++){
     const a=uid+r+d-vid,c=vid+r+d-uid;
     check(a+c===2*d+2*r&&Math.max(a,c)>d,"cross-ear price");branchArms++;
    }
   }
  }
 }
}
function* words(n,w=[],counts=Array(n).fill(0),used=0){
 if(w.length===2*n){yield w;return}
 for(let i=0;i<Math.min(n,used+1);i++)if(counts[i]<2){
  const b=counts.slice();b[i]++;yield*words(n,[...w,i],b,Math.max(used,i+1));
 }
}
let diagrams=0,treeEdgeChecks=0,leafChecks=0;
for(let n=2;n<=6;n++)for(const w of words(n)){
 const at=Array.from({length:n},()=>[]);w.forEach((x,i)=>at[x].push(i));
 let noncross=true;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){const[a,b]=at[i],[c,d]=at[j];if((a<c&&c<b)!==(a<d&&d<b))noncross=false}
 if(!noncross)continue;diagrams++;
 const p=Array.from({length:4*n},(_,i)=>i);function root(i){while(p[i]!==i)i=p[i];return i}function join(a,b){p[root(a)]=root(b)}
 for(let i=0;i<2*n;i++)join(2*i+1,2*((i+1)%(2*n)));
 for(let i=0;i<n;i++){const [a,b]=at[i];join(2*a,2*b+1);join(2*b,2*a+1)}
 const roots=[...new Set(p.map((_,i)=>root(i)))];check(roots.length===n+1,"normal form circuit count");
 const adj=new Map(roots.map(r=>[r,[]]));
 for(let i=0;i<n;i++){const [a,b]=at[i],r=root(2*a),s=root(2*b);check(r!==s,"tree loop");adj.get(r).push([s,i]);adj.get(s).push([r,i]);treeEdgeChecks++}
 const seen=new Set([roots[0]]),todo=[roots[0]];while(todo.length){for(const [s] of adj.get(todo.pop()))if(!seen.has(s)){seen.add(s);todo.push(s)}}check(seen.size===n+1,"touch forest disconnected");
 const used=new Set();
 for(const r of roots)if(adj.get(r).length===1){
  const site=adj.get(r)[0][1];check(!used.has(site),"one piece used twice");used.add(site);
  const connectors=[];for(let i=0;i<2*n;i++)if(root(2*i+1)===r)connectors.push(i);
  check(connectors.length===1,"leaf not one connector");
  const index=connectors[0];check(w[index]===site&&w[(index+1)%(2*n)]===site,"leaf connector not adjacent old visits");leafChecks++;
 }
}
// Independent six-high projection controls from Mabel's new auxiliary result.
const pairs6=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)pairs6.push([i,j]);
function edgeBit(a,b){if(a>b)[a,b]=[b,a];return 1<<pairs6.findIndex(([x,y])=>x===a&&y===b)}
function squareFree(mask){const g=Array(6).fill(0);for(let t=0;t<pairs6.length;t++)if(mask>>t&1){const [i,j]=pairs6[t];g[i]|=1<<j;g[j]|=1<<i}for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)if(pop(g[i]&g[j])>1)return false;return true}
let maxSquareFreeEdges=0, projectionFamilies=0, freeChoices=0, survivingFamilies=0;
for(let m=0;m<1<<15;m++)if(squareFree(m))maxSquareFreeEdges=Math.max(maxSquareFreeEdges,pop(m));
check(maxSquareFreeEdges===7,"six-label maximum");
const tris=[];for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)for(let d=b+1;d<6;d++)tris.push([edgeBit(a,b),edgeBit(a,d),edgeBit(b,d)]);
for(let i=0;i<tris.length;i++)for(let j=i+1;j<tris.length;j++){
 const t=tris[i],u=tris[j],mt=t.reduce((a,b)=>a|b,0),mu=u.reduce((a,b)=>a|b,0);if(mt&mu)continue;
 const available=((1<<15)-1)^(mt|mu);
 for(let m=available;m;m=(m-1)&available)if(pop(m)===5){projectionFamilies++;let all=true;
  for(const e of t)for(const f of u){freeChoices++;if(!squareFree(m|e|f))all=false}
  if(all)survivingFamilies++;
 }
}
check(survivingFamilies===0,"two free triangles survive");
console.log(JSON.stringify({labelled_graphs:graphTotal,square_free_2connected:squareFree2conn,exact_fixed_terminal_blocks:exact,exact_paths:exactPaths,disjoint_alternate_checks:parallelBranchChecks,cross_ear_cost_checks:branchArms,noninterlacing_words:diagrams,touch_tree_edges:treeEdgeChecks,leaf_interval_checks:leafChecks,six_label_square_free_max:maxSquareFreeEdges,two_free_triangle_families:projectionFamilies,two_free_triangle_choices:freeChoices,surviving_triangle_families:survivingFamilies},null,2));
