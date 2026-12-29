// Pass 486. Independent finite checks of the tree matching comparison and abstract price control.
// The arm fixture contains a 4-cycle intentionally; these checks test identities, not counterexample existence.
const assert=(p,m)=>{if(!p)throw Error(m)};
const eq=(a,b)=>JSON.stringify([...a].sort((x,y)=>x-y))===JSON.stringify([...b].sort((x,y)=>x-y));
function graph(){return {adj:[],vertex(){this.adj.push(new Set());return this.adj.length-1},edge(a,b){assert(a!==b&&!this.adj[a].has(b),"simple edge");this.adj[a].add(b);this.adj[b].add(a)}}}
function copy(g){let h=graph();for(let i=0;i<g.adj.length;i++)h.vertex();for(let i=0;i<g.adj.length;i++)for(const j of g.adj[i])if(i<j)h.edge(i,j);return h}
function paths(g,s,t){let out=new Set(),seen=new Set([s]);function dfs(u,d){if(u===t){out.add(d);return}for(const x of g.adj[u])if(!seen.has(x)){seen.add(x);dfs(x,d+1);seen.delete(x)}}dfs(s,0);return out}
function cycles(g){const out=new Set(),A=g.adj,seen=new Set();function dfs(s,u,d){for(const t of A[u])if(t===s){if(d>=3)out.add(d)}else if(t>s&&!seen.has(t)){seen.add(t);dfs(s,t,d+1);seen.delete(t)}}for(let s=0;s<A.length;s++){seen.add(s);dfs(s,s,1);seen.delete(s)}return out}
function addArm(g,w,v){const [a,b,c,d]=Array.from({length:4},()=>g.vertex());for(const [x,y] of [[w,a],[a,c],[a,d],[b,c],[b,d],[c,d],[b,v]])g.edge(x,y)}
function fullCycleCheck(K,G,marks){const h=copy(G),v=h.vertex();for(const w of marks)addArm(h,w,v);assert(h.adj.every(a=>a.size>=2)&&h.adj.filter(a=>a.size===2).length<=1,"degree ledger");let want=new Set([3,4,...cycles(G)]);for(let i=0;i<marks.length;i++)for(let j=i+1;j<marks.length;j++)for(const d of paths(G,marks[i],marks[j]))for(const a of [4,5])for(const b of [4,5])want.add(a+b+d);assert(eq(cycles(h),want),"complete comparison cycle identity");}
let fixtures=0,pathChecks=0,fullChecks=0;
function audit(K,marks,pairs,full){const G=copy(K),paired=new Map();for(const [a,b] of pairs){assert(K.adj[a].size===1&&K.adj[b].size===1&&[...K.adj[a]][0]===[...K.adj[b]][0],"sibling leaves");G.edge(a,b);paired.set(a,b);paired.set(b,a)}assert(eq(cycles(G),new Set(pairs.length?[3]:[])),"external triangle only");
for(let i=0;i<marks.length;i++)for(let j=i+1;j<marks.length;j++){const u=marks[i],v=marks[j],base=paths(K,u,v);assert(base.size===1,"tree path");let t=[...base][0],h=Number(paired.has(u))+Number(paired.has(v));let target=paired.get(u)===v?new Set([1,2]):new Set(Array.from({length:h+1},(_,k)=>t+k));assert(eq(paths(G,u,v),target),"route formula");assert(t%2===0,"midpoint parity");pathChecks++}fixtures++;if(full){fullCycleCheck(K,G,marks);fullChecks++}}
function make(n,E,skipVertex=-1,skipConnector=-1){let K=graph();for(let i=0;i<n;i++)K.vertex();let marks=[],pairs=[],deg=Array(n).fill(0);for(let i=0;i<E.length;i++){const [a,b]=E[i],m=K.vertex();K.edge(a,m);K.edge(m,b);deg[a]++;deg[b]++;if(i!==skipConnector)marks.push(m)}for(let i=0;i<n;i++)if(deg[i]<=2&&i!==skipVertex){let x=K.vertex(),y=K.vertex();K.edge(i,x);K.edge(i,y);marks.push(x,y);pairs.push([x,y])}return [K,marks,pairs]}
let K=graph(),z=K.vertex(),ws=[K.vertex(),K.vertex(),K.vertex()];for(let w of ws)K.edge(z,w);audit(K,ws,[[ws[0],ws[1]]],true);
// actual connecting strand midpoint omitted, or one low central skeleton site.
audit(...make(2,[[0,1]],-1,0),true);
audit(...make(3,[[0,1],[1,2]],1,-1),true);
audit(...make(4,[[0,1],[0,2],[0,3]]),true);
audit(...make(5,[[0,1],[1,2],[2,3],[3,4]]),true);
function tree(n,seq){let d=Array(n).fill(1);for(const x of seq)d[x]++;let E=[];for(const x of seq){let a=d.findIndex(v=>v===1);E.push([a,x]);d[a]--;d[x]--}let ends=[];for(let i=0;i<n;i++)if(d[i]===1)ends.push(i);E.push(ends);return E}
for(let n=2;n<=6;n++){const count=n**(n-2);for(let index=0;index<count;index++){let q=index,seq=[];for(let j=0;j<n-2;j++){seq.push(q%n);q=Math.floor(q/n)}const E=tree(n,seq);audit(...make(n,E),false)}}
// General edge-disjoint leaf-path pairing, with possibly long odd cycles.
function edgeId(a,b){return Math.min(a,b)+":"+Math.max(a,b)}
function pathEdges(K,s,t){let seen=new Set([s]),found=null;function dfs(u,e){if(u===t){found=e;return}for(const w of K.adj[u])if(!seen.has(w)&&found===null){seen.add(w);dfs(w,[...e,edgeId(u,w)]);seen.delete(w)}}dfs(s,[]);assert(found!==null,"tree connected");return found}
function makeParity(n,E){let K=graph();for(let i=0;i<n;i++)K.vertex();let marks=[],leaves=[],deg=Array(n).fill(0);for(const [a,b] of E){const m=K.vertex();K.edge(a,m);K.edge(m,b);marks.push(m);deg[a]++;deg[b]++}for(let i=0;i<n;i++)for(let j=deg[i];j<3;j++){const w=K.vertex();K.edge(i,w);marks.push(w);leaves.push(w)}return [K,marks,leaves]}
function matchTree(K,leaves,unmatched,reverse=false){const chosen=new Set(leaves.filter(w=>w!==unmatched)),pairs=[];function dfs(v,p){let tokens=[];if(chosen.has(v))tokens.push(v);let ns=[...K.adj[v]].filter(w=>w!==p);if(reverse)ns.reverse();for(const w of ns){let r=dfs(w,v);if(r!==null)tokens.push(r)}while(tokens.length>=2)pairs.push([tokens.pop(),tokens.pop()]);return tokens.length?tokens[0]:null}assert(dfs(0,-1)===null,"even paired leaf set");return pairs}
let cactusFixtures=0,cactusPathChecks=0,longCycles=0,cactusFull=0,parityEdgeChecks=0;
function cactusAudit(K,marks,leaves,unmatched,reverse,full){const pairs=matchTree(K,leaves,unmatched,reverse),G=copy(K),used=new Set();let P=[];for(const [a,b] of pairs){let path=pathEdges(K,a,b);assert(path.length%2===0,"even matched path");for(const e of path){assert(!used.has(e),"edge-disjoint match");used.add(e)}P.push(new Set(path));G.edge(a,b);if(path.length>2)longCycles++}assert(eq(cycles(G),new Set(P.map(p=>p.size+1))),"odd cactus cycles");
const paired=leaves.filter(w=>w!==unmatched);
for(let i=0;i<K.adj.length;i++)for(const j of K.adj[i])if(i<j){let e=edgeId(i,j),side=paired.filter(w=>pathEdges(K,i,w).includes(e)).length;assert(used.has(e)===(side%2===1),"parity ledger");parityEdgeChecks++}
for(let i=0;i<marks.length;i++)for(let j=i+1;j<marks.length;j++){let a=marks[i],b=marks[j],Q=pathEdges(K,a,b),want=new Set([Q.length]);for(const p of P){let r=Q.filter(e=>p.has(e)).length;if(r){const delta=p.size+1-2*r;assert(Math.abs(delta)%2===1,"odd signed shift");want=new Set([...want,...[...want].map(x=>x+delta)])}}assert(eq(paths(G,a,b),want),"general cactus path formula");cactusPathChecks++}cactusFixtures++;if(full){fullCycleCheck(K,G,marks);cactusFull++}}
for(let n=2;n<=5;n++){let count=n**(n-2);for(let index=0;index<count;index++){let q=index,seq=[];for(let j=0;j<n-2;j++){seq.push(q%n);q=Math.floor(q/n)}let [K,marks,leaves]=makeParity(n,tree(n,seq));let omits=leaves.length%2?leaves:[null];for(const w of omits)for(const rev of [false,true])cactusAudit(K,marks,leaves,w,rev,index===0&&w===omits[0]&&!rev);}}

// Exhaust pointed C1/C3 pair constraints through five arms.
let compatCases=0,dichotomyChecks=0;for(let n=3;n<=5;n++){let E=[],index=Array.from({length:n},()=>Array(n).fill(-1));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){index[i][j]=index[j][i]=E.length;E.push([i,j])}const U=1<<E.length,has=(x,i,j)=>!!(x&(1<<index[i][j]));for(let a=0;a<U;a++)for(let b=0;b<U;b++){let ok=true;for(let i=0;i<n&&ok;i++)for(let j=i+1;j<n&&ok;j++)for(let k=j+1;k<n;k++){let x=has(a,i,j),y=has(a,i,k),z=has(a,j,k),p=has(b,i,j),q=has(b,i,k),r=has(b,j,k);if(!(x||y||z)||!(x||q||r)||!(y||p||r)||!(z||p||q)){ok=false;break}}if(!ok)continue;compatCases++;for(let i=0;i<n;i++){let B=[];for(let j=0;j<n;j++)if(i!==j&&!has(a,i,j))B.push(j);let D=B.filter(j=>has(b,i,j));if(2*D.length<B.length){let H=B.filter(j=>!has(b,i,j));assert(2*H.length>B.length,"dual clique size");for(let j=0;j<H.length;j++)for(let k=j+1;k<H.length;k++)assert(has(a,H[j],H[k])&&has(b,H[j],H[k]),"dual clique");}dichotomyChecks++}}}
// Abstract finite price menu: no actual ordinary graph is asserted.
const A=[13,14,18,20,32,33,43],T=[1,...A],isPow=x=>x>0&&(x&(x-1))===0;
assert(A.every(a=>!isPow(a+1)),"critical negative one absent");
for(const off of [-2,-3,0,1,2])assert(A.some(a=>isPow(a-off)),"required single tickets");
const hasPair=t=>A.some(a=>A.some(b=>isPow(a+b+t)));
for(const off of [0,1,3,4])assert(hasPair(off),"pair ticket");
assert(!hasPair(2),"actual star exclusion");
let sums=new Set(A.flatMap(a=>A.map(b=>a+b))),small=0;
for(let m=1;m<=31;m++){sums=new Set([...sums].flatMap(x=>T.map(t=>x+t)));for(let b=0;b<m;b++){assert([...sums].some(x=>isPow(x+b)),"fixed pair chain");small++}}
for(let m=32;m<=100;m++)for(let b=0;b<m;b++){let lo=m+170+b,hi=13*m+38+b;assert(hi>=2*lo-1,"all large chain interval inequality")}
console.log(JSON.stringify({tree_fixtures:fixtures,path_menu_checks:pathChecks,full_degree_and_cycle_checks:fullChecks,cactus_fixtures:cactusFixtures,cactus_route_checks:cactusPathChecks,cactus_long_cycles:longCycles,cactus_full_checks:cactusFull,parity_edge_checks:parityEdgeChecks,compatibility_states:compatCases,pointed_dichotomy_checks:dichotomyChecks,abstract_menu:A,abstract_chain_cases_through31:small},null,2));