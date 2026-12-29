// Pass 432: finite topology/menu controls for the first-event grammar.
// Deliberately uses small bodies not certified dyadic-free; checks structural
// and arithmetic identities only. No repository or arbitrary code executed.
const assert=(b,m)=>{if(!b)throw Error(m)};
const key=(a,b)=>a<b?a+','+b:b+','+a;
function mk(n,edges){let adj=Array.from({length:n},()=>[]);let se=new Set();for(let [a,b] of edges){assert(a!==b&&!se.has(key(a,b)),'non-simple');se.add(key(a,b));adj[a].push(b);adj[b].push(a)}return {n,edges,adj}}
function comps(G,del){let vis=new Set(del),out=[];for(let x=0;x<G.n;x++)if(!vis.has(x)){let a=[x];vis.add(x);for(let j=0;j<a.length;j++)for(let y of G.adj[a[j]])if(!vis.has(y)){vis.add(y);a.push(y)}out.push(a)}return out}
function connected(G,del=[]){return comps(G,new Set(del)).length===1}
function allpaths(G,s,t){let a=new Set(),vis=new Set([s]);function f(x,d){if(x===t){a.add(d);return}for(let y of G.adj[x])if(!vis.has(y)){vis.add(y);f(y,d+1);vis.delete(y)}}f(s,0);return [...a].sort((a,b)=>a-b)}
function allcycles(G){let a=new Set();for(let s=0;s<G.n;s++){let vis=new Set([s]);function f(x,d){for(let y of G.adj[x]){if(y===s&&d>=2)a.add(d+1);else if(y>s&&!vis.has(y)){vis.add(y);f(y,d+1);vis.delete(y)}}}f(s,0)}return [...a].sort((a,b)=>a-b)}
function sum(A,B){return [...new Set(A.flatMap(a=>B.map(b=>a+b)))].sort((a,b)=>a-b)}
function eq(A,B){return A.join(',')===B.join(',')}
const diamond=mk(4,[[0,2],[0,3],[1,2],[1,3],[2,3]]); // K4 minus port edge
const prism=mk(6,[[0,2],[1,2],[3,4],[4,5],[5,3],[0,3],[1,4],[2,5]]); // prism minus port edge
const mods=[diamond,prism];
const roots=[mk(4,[[0,2],[0,3],[1,2],[1,3],[2,3]]),prism,mk(6,[[0,2],[2,3],[3,4],[4,1],[0,5],[1,5],[2,5],[3,5],[4,5]])]; // wheel minus port edge
function physical(root,slots){let next=root.n,edges=[],I=[],menus=[],inner=[];
for(let k=0;k<root.edges.length;k++){let [u,v]=root.edges[k],{cs,joins}=slots[k],start=next,menu=[0],z=0;
if(!cs.length){edges.push([u,v]);menus.push([1]);I.push([]);continue}
let maps=cs.map(c=>Array.from({length:c.n},()=>next++));let par=Array.from({length:next},(_,i)=>i);
function find(x){while(par[x]!==x)x=par[x];return x}
let links=[[u,maps[0][0]]];for(let i=1;i<cs.length;i++)links.push([maps[i-1][1],maps[i][0]]);links.push([maps[cs.length-1][1],v]);
for(let i=0;i<links.length;i++){if(joins[i])menu=sum(menu,[1]);else{z++;let [a,b]=links[i].map(find);par[Math.max(a,b)]=Math.min(a,b)}}
for(let i=0;i<cs.length;i++){menu=sum(menu,allpaths(cs[i],0,1));for(let [a,b] of cs[i].edges)edges.push([find(maps[i][a]),find(maps[i][b])]);inner.push(...allcycles(cs[i]))}
for(let i=0;i<links.length;i++)if(joins[i])edges.push(links[i].map(find));
let X=[...new Set(maps.flat().map(find))].filter(x=>x>=root.n);
assert(X.length===cs.reduce((a,c)=>a+c.n,0)-z,'wrong order');
I.push(X);menus.push(menu)}
let ids=[...new Set(edges.flat())].sort((a,b)=>a-b),mp=new Map(ids.map((x,i)=>[x,i]));return {G:mk(ids.length,edges.map(e=>e.map(x=>mp.get(x)))),I:I.filter(x=>x.length).map(a=>a.map(x=>mp.get(x)).sort((a,b)=>a-b)),menus,inner}}
function maximal(G){let all=new Map();let n=G.n;for(let a=-1;a<n;a++)for(let b=a+1;b<n;b++){let L=b===-1?[]:a===-1?[b]:[a,b];let X=comps(G,new Set(L)).filter(c=>!c.includes(0)&&!c.includes(1)).flat().sort((a,b)=>a-b);if(X.length&&X.length<n-2)all.set(X.join(','),X)}
let V=[...all.values()];return V.filter(x=>!V.some(y=>y.length>x.length&&x.every(a=>y.includes(a)))).map(a=>a.join(',')).sort()}
function weightedRoutes(root,menus,cycles){let M=new Map(root.edges.map((e,i)=>[key(...e),menus[i]]));let a=new Set(),vis=new Set();for(let s of (cycles?Array.from({length:root.n},(_,i)=>i):[0])){vis.add(s);function f(x,m,d){if(!cycles&&x===1){m.forEach(y=>a.add(y));return}for(let y of root.adj[x]){let p=M.get(key(x,y));if(cycles&&y===s&&d>=2)sum(m,p).forEach(z=>a.add(z));else if(!vis.has(y)&&(!cycles||y>s)){vis.add(y);f(y,sum(m,p),d+1);vis.delete(y)}}}f(s,[0],0);vis.delete(s)}return [...a].sort((a,b)=>a-b)}
let rand=123456789;function rnd(n){rand^=rand<<13;rand^=rand>>>17;rand^=rand<<5;return (rand>>>0)%n}
let cases=0,expanded=0,ident=0,paths=0,cycs=0;
for(let r of roots){let complete=mk(r.n,[...r.edges,[0,1]]);assert(complete.adj[0].length===3&&complete.adj[1].length===3,'ports');for(let a=0;a<r.n;a++)for(let b=a+1;b<r.n;b++)assert(connected(complete,[a,b]),'3 connectivity');for(let trial=0;trial<220;trial++){
let slots=r.edges.map(()=>({cs:[],joins:[]}));let n=r.n;
for(let k=0;k<r.edges.length;k++){let [u,v]=r.edges[k];if(rnd(4)!==0||n>16)continue;let count=1+rnd(2),cs=Array.from({length:count},()=>mods[rnd(mods.length)]);let joins=Array.from({length:count+1},()=>rnd(2));if(u<2)joins[0]=1;if(v<2)joins[count]=1;slots[k]={cs,joins};n+=cs.reduce((a,c)=>a+c.n,0);expanded++;ident+=joins.filter(a=>!a).length}
let {G,I,menus,inner}=physical(r,slots);assert(G.adj[0].length===2&&G.adj[1].length===2&&G.adj.slice(2).every(a=>a.length>=3),'degree');assert(connected(G,[0,1]),'internal connectivity');for(let x=0;x<G.n;x++)assert(connected(G,[x]),'2-connectivity');
assert(eq(maximal(G),I.map(x=>x.join(',')).sort()),'canonical interiors');
let p=allpaths(G,0,1);assert(eq(p,weightedRoutes(r,menus,false)),'path sums');paths+=p.length;
let c=allcycles(G),want=[...new Set([...weightedRoutes(r,menus,true),...inner])].sort((a,b)=>a-b);assert(eq(c,want),'cycle sums');cycs+=c.length;cases++;
}}
// Sentinel arithmetic, with the exact strict/non-strict distinction at F,N.
let comparisons=0;for(let N of [2,3,4,5,Infinity])for(let F of [2,3,4,5,Infinity])for(let c of [2,3,4,5,Infinity]){let exists=c<Infinity&&c<N&&c<=F;let stop=c===Infinity||c>=N||c>F;assert(stop===!exists,'sentinel ties');comparisons++}
// Min-plus representative check on a synthetic menu alphabet, deliberately
// not a claim that these menus are realized by dyadic-free graphs.
const pool=[{A:[3,4,8],n:9},{A:[3,4,8],n:11},{A:[4,6,7],n:10},{A:[4,6,7],n:12},{A:[2,5,6],n:8},{A:[2,5,6],n:9}];
function minimumRows(alphabet){let m=new Map();function go(word,k){if(word.length===k){for(let mask=0;mask<(1<<(k+1));mask++){let z=0;for(let j=0;j<=k;j++)if((mask>>j)&1)z++;let A=[k+1-z],n=-z;for(let e of word){A=sum(A,e.A);n+=e.n}let a=A.join(',')+'|'+(mask&1)+'|'+((mask>>k)&1);if(!m.has(a)||m.get(a)>n)m.set(a,n)}return}for(let x of alphabet)go([...word,x],k)}for(let k=1;k<=4;k++)go([],k);return m}
const mraw=minimumRows(pool);const unique=pool.filter((x,i)=>!pool.some((y,j)=>j!==i&&eq(x.A,y.A)&&(y.n<x.n||y.n===x.n&&j<i)));const mmin=minimumRows(unique);
assert(mraw.size===mmin.size&&[...mraw].every(([a,n])=>mmin.get(a)===n),'menu compression');
const result={cases,expanded,ident,paths,cycs,comparisons,minimumMenuRows:mraw.size,scope:'synthetic topology/menu and sentinel identities; no dyadic-free census or theorem certification'};
if(typeof text==='function')text(result);else console.log(JSON.stringify(result));