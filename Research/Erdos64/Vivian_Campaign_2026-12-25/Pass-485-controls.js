// Pass 485: independent graph accounting and exact cycle-menu controls.
// Generic arm fixture has internal forbidden cycles; it tests identities, NOT minimality.
const assert=(x,m)=>{if(!x)throw Error(m)};
const eq=(a,b)=>JSON.stringify([...a].sort((x,y)=>x-y))===JSON.stringify([...b].sort((x,y)=>x-y));
function graph(){return {adj:[],vertex(){this.adj.push(new Set());return this.adj.length-1},edge(a,b){assert(a!==b&&!this.adj[a].has(b),"simple edge");this.adj[a].add(b);this.adj[b].add(a)}}}
function arm(g,w,v){const [a,b,c,d]=Array.from({length:4},()=>g.vertex());for(const [u,t] of [[w,a],[a,c],[a,d],[b,c],[b,d],[c,d],[b,v]])g.edge(u,t);}
function cycles(g){const A=g.adj,seen=Array(A.length).fill(false),out=new Set();function dfs(s,u,d){for(const t of A[u])if(t===s){if(d>=3)out.add(d)}else if(t>s&&!seen[t]){seen[t]=true;dfs(s,t,d+1);seen[t]=false}}for(let s=0;s<A.length;s++){seen[s]=true;dfs(s,s,1);seen[s]=false}return out;}
function paths(g,s,t){const A=g.adj,seen=Array(A.length).fill(false),out=new Set();function dfs(u,d){if(u===t){out.add(d);return}for(const x of A[u])if(!seen[x]){seen[x]=true;dfs(x,d+1);seen[x]=false}}seen[s]=true;dfs(s,0);return out;}
const sum=(A,B)=>new Set([...A].flatMap(a=>[...B].map(b=>a+b)));
const shift=(A,b)=>new Set([...A].map(a=>a+b));const union=(...A)=>new Set(A.flatMap(a=>[...a]));
let gg=graph(),s=gg.vertex(),t=gg.vertex();arm(gg,s,t);const A=paths(gg,s,t),C=cycles(gg);assert(eq(A,new Set([4,5])),"arm menu");assert(eq(C,new Set([3,4])),"arm cycles");
const T=union(A,new Set([1])),TC=union(C,shift(A,1));let count=0;
for(let m=1;m<=5;m++)for(let mask=0;mask<(1<<(m-1));mask++){const g=graph(),w1=g.vertex(),w2=g.vertex(),v=g.vertex();arm(g,w1,v);arm(g,w2,v);let left=w1,b=0;
 for(let i=0;i<m;i++){let right=i===m-1?w2:g.vertex();arm(g,left,right);g.edge(left,right);if(i<m-1){if(mask&(1<<i)){left=g.vertex();g.edge(right,left);b++}else left=right}}
 let menu=new Set([0]);for(let i=0;i<m;i++)menu=sum(menu,T);menu=shift(menu,b);let expected=union(C,TC,sum(sum(A,A),menu));assert(eq(cycles(g),expected),"chain cycles");assert(g.adj.length===6*(m+2)-(m+2-b),"physical order");assert(g.adj.filter(x=>x.size===2).length===1&&g.adj[v].size===2&&g.adj.every(x=>x.size>=2),"degree ledger");count++;}
let g=graph();let w=g.vertex(),v=g.vertex();arm(g,w,v);arm(g,w,v);g.edge(w,v);assert(eq(cycles(g),union(C,shift(A,1),sum(A,A))),"pair fold");assert(g.adj.every(x=>x.size>=3),"pair degree");
g=graph();v=g.vertex();const ws=[g.vertex(),g.vertex(),g.vertex()];for(const w of ws)arm(g,w,v);for(let i=0;i<3;i++)g.edge(ws[i],ws[(i+1)%3]);assert(eq(cycles(g),union(C,new Set([3]),shift(sum(A,A),1),shift(sum(A,A),2))),"triangle cycle menu");assert(g.adj.every(x=>x.size>=3),"triangle degree");
// All pair compatibility graphs on up to six arms: triple coverage => Mantel bound.
// Check odd-boundary carrier sets as vertex covers against those graphs.
let graphs=0,covers=0;
for(let n=3;n<=6;n++){const E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);
for(let mask=0;mask<(1<<E.length);mask++){let adj=Array(n).fill(0),e=0;for(let r=0;r<E.length;r++)if(mask&(1<<r)){const [i,j]=E[r];adj[i]|=1<<j;adj[j]|=1<<i;e++}let ok=true;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)if(!(adj[i]&(1<<j))&&!(adj[i]&(1<<k))&&!(adj[j]&(1<<k)))ok=false;if(!ok)continue;graphs++;assert(e>=n*(n-1)/2-Math.floor(n*n/4),"Mantel edge count");for(let S=0;S<(1<<n);S++){if(E.some(([i,j],r)=>(mask&(1<<r))&&!(S&(1<<i))&&!(S&(1<<j))))continue;covers++;let pop=S.toString(2).replace(/0/g,"").length;assert(pop>=n-2,"carrier count")}}}
console.log(JSON.stringify({chain_cases:count,pair_fold:1,triangle:1,compatibility_graphs:graphs,carrier_covers:covers,fixture_arm_menu:[...A],fixture_arm_cycles:[...C]},null,2));