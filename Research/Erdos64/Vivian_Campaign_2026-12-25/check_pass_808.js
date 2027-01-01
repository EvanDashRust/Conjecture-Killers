// Pass 808: synthetic adaptive-radius and literal active/delayed chain controls.
let seed=0x3a1276fd;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function assert(x,m){if(!x)throw Error(m)}
function blocks(G){let timer=0,disc=Array(G.length).fill(-1),low=Array(G.length),st=[],B=[],map=new Map;function key(a,b){return Math.min(a,b)+","+Math.max(a,b)}function dfs(v,p){disc[v]=low[v]=timer++;for(let w of G[v])if(w!==p){if(disc[w]<0){st.push([v,w]);dfs(w,v);low[v]=Math.min(low[v],low[w]);if(low[w]>=disc[v]){let E=[];while(st.length){let e=st.pop();E.push(e);if(e[0]===v&&e[1]===w)break}let id=B.length;B.push(E);for(let [a,b] of E)map.set(key(a,b),id);}}else if(disc[w]<disc[v]){st.push([v,w]);low[v]=Math.min(low[v],disc[w]);}}}dfs(0,-1);assert(disc.every(x=>x>=0)&&st.length===0,"invalid block DFS");return {B,map,key};}

const stats={hosts:0,vertices:0,balls:0,ballSites:0,exposure:0,blocks:0,chains:0,chainBlocks:0,active:0,delayed:0,activeBlocks:0,delayedBlocks:0,physicalCycles:0,openPathSites:0,actualBypasses:0,adaptiveGap:0};
for(let tr=0;tr<360;tr++){
 let r=22+rnd(80),G=Array.from({length:r},()=>new Set);function edge(a,b){if(a!==b){G[a].add(b);G[b].add(a)}}function v(){G.push(new Set);return G.length-1}
 // A two-connected ring with alternate paths inside each cell and a few optional shortcuts.
 for(let i=0;i<r;i++){let j=(i+1)%r,a=v(),b=v();edge(i,j);edge(i,a);edge(a,b);edge(b,j);if(rnd(2))edge(a,j)}
 if(tr%3===0)for(let i=0;i<r/4;i++){let a=rnd(r),b=(a+2+rnd(5))%r;edge(a,b)}
 const n=G.length,root=rnd(n),dist=Array(n).fill(-1),Q=[root];dist[root]=0;for(let u of Q)for(let w of G[u])if(dist[w]<0){dist[w]=dist[u]+1;Q.push(w)}let ecc=Math.max(...dist),R=ecc;if(R<12)continue;let layer=Array.from({length:R+1},()=>[]);dist.forEach((d,v)=>layer[d].push(v));
 function minLayer(a,b){let k=a;for(let i=a+1;i<=b;i++)if(layer[i].length<layer[k].length)k=i;return k}
 let b=minLayer(Math.ceil(R/4),Math.floor(R/2)),c=minLayer(Math.ceil(3*R/4),Math.floor(7*R/8));assert(c>b&&c<R,"bad cut gap");let W=G.map((_,i)=>i).filter(v=>dist[v]<=b),ix=new Map(W.map((v,i)=>[v,i])),H=W.map(v=>new Set([...G[v]].filter(u=>ix.has(u)).map(u=>ix.get(u)))),Z=new Set(W.filter(v=>[...G[v]].some(w=>!ix.has(w))).map(v=>ix.get(v)));
 let BB=blocks(H),B=BB.B.map(E=>[...new Set(E.flat())]),w=W.length,A=Array.from({length:w+B.length},()=>new Set);
 function add(a,b){A[a].add(b);A[b].add(a)}for(let j=0;j<B.length;j++)for(let u of B[j])add(u,w+j);
 let alive=new Set(A.map((_,i)=>i)),deg=A.map(a=>a.size),L=A.map((_,i)=>i).filter(i=>deg[i]<=1&&!Z.has(i));for(let u of L){if(!alive.has(u)||deg[u]>1||Z.has(u))continue;alive.delete(u);for(let z of A[u])if(alive.has(z)&&--deg[z]<=1&&!Z.has(z))L.push(z);}
 assert(B.every((_,j)=>alive.has(w+j)),"block pruned");let special=new Set;for(let j=0;j<B.length;j++){let d=w+j,vs=[...A[d]].filter(x=>alive.has(x));if(deg[d]!==2||vs.some(x=>Z.has(x)||deg[x]!==2))special.add(j);}
 let ne=B.map(()=>[]);for(let u=0;u<w;u++)if(alive.has(u)&&!Z.has(u)&&deg[u]===2){let rs=[...A[u]].filter(v=>alive.has(v)).map(v=>v-w);if(rs.every(j=>!special.has(j))){ne[rs[0]].push(rs[1]);ne[rs[1]].push(rs[0]);}}
 let seen=new Set,openUsed=new Set;
 for(let j=0;j<B.length;j++)if(!special.has(j)&&!seen.has(j)){let seq=[j];seen.add(j);for(let k of seq)for(let z of ne[k])if(!seen.has(z)){seen.add(z);seq.push(z);}if(seq.length<2)continue;
 let count=new Map,edgeQ=new Set,vertices=new Set;function key(a,b){return Math.min(a,b)+","+Math.max(a,b)}
 for(let k of seq){for(let u of B[k])vertices.add(u);for(let u of [...A[w+k]].filter(v=>alive.has(v)))count.set(u,(count.get(u)??0)+1);for(let [u,v] of BB.B[k])edgeQ.add(key(W[u],W[v]));}
 let ends=[...count].filter(([_,v])=>v===1).map(([u])=>W[u]);assert(ends.length===2,"wrong endpoints");let [s,t]=ends,open=new Set([...vertices].map(u=>W[u]).filter(v=>v!==s&&v!==t));
 for(let u of open){assert([...G[u]].every(v=>edgeQ.has(key(u,v))),"open full star");}
 function path(s,t,permit,cut){let p=new Map([[s,-1]]),Q=[s];for(let u of Q){if(u===t)break;for(let v of G[u])if(permit(u,v)&&!p.has(v)){p.set(v,u);Q.push(v)}}if(!p.has(t))return null;let L=[];for(let v=t;v>=0;v=p.get(v))L.push(v);return L.reverse();}
 let P=path(s,t,(u,v)=>edgeQ.has(key(u,v)));assert(P&&P.length>=seq.length+1,"short chain path");for(let v of P.slice(1,-1)){assert(!openUsed.has(v),"private path overlap");openUsed.add(v);stats.openPathSites++}
 let outside=(u,v)=>!open.has(v)&&!edgeQ.has(key(u,v)),R0=path(s,t,outside);assert(R0,"no exterior bypass");let R1=path(s,t,(u,v)=>outside(u,v)&&dist[v]<=c);
 if(R1){let all=P.concat(R1.slice(0,-1).reverse());assert(all[0]===all.at(-1)&&new Set(all.slice(0,-1)).size===all.length-1,"non-simple literal cycle");stats.active++;stats.activeBlocks+=seq.length;stats.physicalCycles++;}else{assert(Math.max(...R0.map(v=>dist[v]))>c,"bad delayed label");assert(R0.length-1>=2*(c+1-b),"distance gap");stats.delayed++;stats.delayedBlocks+=seq.length;}
 stats.chains++;stats.chainBlocks+=seq.length;stats.actualBypasses++;
 }
 stats.hosts++;stats.vertices+=n;stats.balls++;stats.ballSites+=w;stats.exposure+=Z.size;stats.blocks+=B.length;stats.adaptiveGap+=c-b;
}
console.log(JSON.stringify(stats));
