// Pass 797 geometry audit; the 45-vertex fragment is the exact grammar witness.
const WITNESS={"n":45,"E":[[0,1],[2,3],[1,2],[1,3],[4,5],[4,6],[2,5],[3,6],[7,8],[9,10],[8,9],[8,10],[11,12],[11,13],[7,12],[7,11],[0,10],[4,13],[6,13],[14,15],[14,16],[17,18],[16,17],[16,18],[19,20],[21,22],[20,21],[20,22],[17,19],[18,22],[12,15],[9,15],[23,24],[23,25],[24,25],[26,27],[26,28],[27,28],[25,28],[29,30],[29,31],[32,33],[31,32],[31,33],[27,30],[24,30],[34,35],[34,36],[37,38],[37,39],[35,38],[35,37],[36,39],[40,41],[40,42],[43,44],[42,43],[42,44],[36,41],[39,41],[29,44],[32,38],[33,43],[14,26],[21,23]],"stub":[0,40,19,34,5]};
// Physical off-hull port/carving checks in arbitrary-degree local geometry.
// Fixtures reject C4/8/16, not all longer powers; these are geometry tests.
let sd=7972027;function rand(){sd=(Math.imul(1664525,sd)+1013904223)>>>0;return sd/4294967296;}
function ok(x,m){if(!x)throw Error(m)}
function graph(n){return Array.from({length:n},()=>new Set())}
function add(g,a,b){g[a].add(b);g[b].add(a)}
function path(g,a,b,l){let used=new Set([a]);function dfs(v,k){if(!k)return v===b;if(v===b)return false;for(let w of g[v])if(!used.has(w)){used.add(w);if(dfs(w,k-1))return true;used.delete(w);}return false;}return dfs(a,l)}
function bfs(g,o){let d=Array(g.length).fill(-1),q=[o];d[o]=0;for(let x of q)for(let y of g[x])if(d[y]<0){d[y]=d[x]+1;q.push(y)}return {q,d}}
function make(n,cap){let g=graph(n);for(let i=1;i<n;i++){let L=Array.from({length:i},(_,j)=>j).filter(j=>g[j].size<cap);add(g,i,L[Math.floor(rand()*L.length)]);}
 for(let z=0;z<4*n;z++){let a=Math.floor(rand()*n),b=Math.floor(rand()*n);if(a===b||g[a].has(b)||g[a].size>=cap||g[b].size>=cap)continue;if(![3,7,15].some(l=>path(g,a,b,l)))add(g,a,b);}return g;}
let stats={fixtures:0,hull:0,vertices:0,high:0,triangles:0,fringes:0,fringeSites:0,fringeTriangles:0,portCounts:{},refinements:0,ordinary:0,short:0,maxFringe:0};
function check(g,o){let n=g.length,{q,d}=bfs(g,o),ps=g.map((v,x)=>[...v].filter(y=>d[y]<d[x])),dom=[],p=Array(n).fill(-1),j=Array(n).fill(0);dom[o]=new Set([o]);
 for(let x of q.slice(1)){let a=new Set([...dom[ps[x][0]]].filter(y=>ps[x].every(w=>dom[w].has(y))));p[x]=[...a].sort((u,v)=>d[v]-d[u])[0];j[x]=d[x]-d[p[x]];a.add(x);dom[x]=a;}
 let subtree=q.map(()=>null);for(let a of q)subtree[a]=new Set(q.filter(x=>dom[x].has(a)));
 function lca(a,b){return [...dom[a]].filter(v=>dom[b].has(v)).sort((u,v)=>d[v]-d[u])[0]}
 let Q=new Set(),S=0,z=0,x=0,e=0,M=new Set([o]);
 for(let a of q){if(g[a].size>3){S+=g[a].size-3;stats.high++;let b=bfs(g,a);for(let v of b.q)if(b.d[v]<=3)Q.add(v);}if(g[a].size<3){z++;M.add(a);}if(j[a]>=5){x++;M.add(a);ps[a].forEach(v=>M.add(v))}}
 ok(Q.size<=29*S,"high neighbor envelope");for(let v of Q)M.add(v);
 for(let a of q)for(let b of g[a])if(a<b){if(d[a]===d[b]&&d[a]-d[lca(a,b)]>2){e++;M.add(a);M.add(b);}for(let c of g[b])if(b<c&&g[a].has(c))stats.triangles++;}
 ok(M.size<=1+z+30*S+4*x+2*e,"triangle-free marks bill");
 let H=new Set;for(let a of M)for(let b of dom[a])H.add(b);
 stats.fixtures++;stats.hull+=H.size;stats.vertices+=n;
 function cut(A){let m=0;for(let v of A)for(let w of g[v])if(!A.has(w))m++;return m;}
 let roots=q.filter(v=>!H.has(v)&&H.has(p[v]));
 for(let c of roots){let I=subtree[c],ports=cut(I);stats.fringes++;stats.fringeSites+=I.size;stats.maxFringe=Math.max(stats.maxFringe,I.size);stats.portCounts[ports]=(stats.portCounts[ports]||0)+1;
 for(let a of I){ok(g[a].size===3&&!Q.has(a)&&!M.has(a)&&j[a]<5,"full cubic off hull");for(let b of g[a])if(I.has(b)&&a<b)for(let k of g[b])if(I.has(k)&&b<k&&g[a].has(k))stats.fringeTriangles++;}
 ok(ports<=5,"root port count");
 for(let a of I){let U=q.filter(v=>p[v]===a&&j[v]===1),short=q.filter(v=>p[v]===a&&j[v]===3),atoms=[new Set([a]),...U.map(v=>new Set(subtree[v])),new Set(q.filter(v=>!subtree[a].has(v)))];
 for(let v of short){ok(ps[v].length===2&&cut(subtree[v])===2,"short child atom");let i=U.findIndex(u=>subtree[u].has(ps[v][0]))+1,k=U.findIndex(u=>subtree[u].has(ps[v][1]))+1;ok(i>0&&k>0&&i!==k,"pair child physical incidence");for(let t of subtree[v])atoms[i].add(t);ok(cut(atoms[i])<=4,"absorb");}
 let all=atoms.flatMap(a=>[...a]);ok(all.length===n&&new Set(all).size===n,"local quotient partition");ok(atoms.every(A=>cut(A)<=5),"local port widths");if(U.length===2){let A=new Set([...atoms[0],...atoms[1]]);ok(cut(A)<=5,"binary refinement");stats.refinements++;}
 }
 if(j[c]===1){stats.ordinary++;ok(ports<=(p[c]===o?5:4),"ordinary port");}else{stats.short++;ok(j[c]===3&&ports===ps[c].length,"short port");}
 }
}
for(let i=0;i<1800;i++){let n=12+Math.floor(rand()*64),g=make(n,3+i%3);check(g,Math.floor(rand()*n));}
let W=WITNESS;
let g=graph(W.n+W.stub.length);for(let [a,b] of W.E)add(g,a,b);for(let i=0;i<W.stub.length;i++)add(g,W.stub[i],W.n+i);for(let o=0;o<g.length;o++)check(g,o);
console.log(JSON.stringify(stats,null,2));

