// Pass 791: deterministic literal geometry and rooted-fringe tests.
// No external libraries.  Tests only; the theorem depends on the written argument and Pass 154.
let seed=7912027;
function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;}
function pick(a){return a[Math.floor(rand()*a.length)];}
function ok(t,msg){if(!t)throw Error(msg);}
function graph(n){return Array.from({length:n},()=>new Set());}
function add(g,x,y){g[x].add(y);g[y].add(x);}
function path(g,a,b,len){let used=new Set([a]);function go(x,k){if(k===0)return x===b;if(x===b)return false;for(let y of g[x])if(!used.has(y)){used.add(y);if(go(y,k-1))return true;used.delete(y);}return false;}return go(a,len);}
function bfs(g,o){let d=Array(g.length).fill(-1),q=[o];d[o]=0;for(let i=0;i<q.length;i++)for(let y of g[q[i]])if(d[y]<0){d[y]=d[q[i]]+1;q.push(y);}return {q,d};}
function induced(g,vs){let mp=new Map(vs.map((v,i)=>[v,i])),h=graph(vs.length);for(let v of vs)for(let w of g[v])if(v<w&&mp.has(w))add(h,mp.get(v),mp.get(w));return h;}
let stats={fixtures:0,balls:0,vertices:0,edges:0,long:0,deep:0,triangles:0,high:0,fringes:0,fringe_vertices:0,max_fringe_union:0,max_fringe_indices:0,max_hull_distance:0,bag_tests:0,edge_tests:0,low_defect_tests:0,fringe_triangle_tests:0,bipartite_controls:0};
function check(g,o,ball=false){
 let n=g.length,{q,d}=bfs(g,o);ok(q.length===n,'connected');
 let R=Math.max(...d),inward=g.map((a,x)=>[...a].filter(y=>d[y]<d[x])),dom=[],p=Array(n).fill(-1),jump=Array(n).fill(0);
 dom[o]=new Set([o]);
 for(let v of q.slice(1)){let a=inward[v];let s=new Set([...dom[a[0]]].filter(x=>a.every(y=>dom[y].has(x))));p[v]=[...s].sort((x,y)=>d[y]-d[x])[0];jump[v]=d[v]-d[p[v]];s.add(v);dom[v]=s;ok((a.length===1)===(jump[v]===1),'jump one');if(a.length>1)ok(jump[v]>=3&&jump[v]!==4&&jump[v]!==8,'forbidden jump');}
 let B=Array.from({length:n},(_,i)=>new Set([i]));
 function lca(a,b){return [...dom[a]].filter(v=>dom[b].has(v)).sort((i,j)=>d[j]-d[i])[0];}
 function route(a,b,label){let c=lca(a,b);for(let x=a;x!==c;x=p[x])B[x].add(label);for(let x=b;x!==c;x=p[x])B[x].add(label);B[c].add(label);}
 let X=[],E=[],H1=[],tr=[],triEdge=new Set(),marks=new Set([o]),hi=g.map((a,x)=>x).filter(x=>g[x].size>3),bad=new Set();
 let S=g.reduce((s,a)=>s+Math.max(a.size-3,0),0),z=g.filter(a=>a.size<3).length;
 // High-degree two-step neighborhood, independently by BFS.
 for(let x of hi){let b=bfs(g,x);for(let y of b.q)if(b.d[y]<=2)bad.add(y);}
 ok(bad.size<=13*S,'high neighborhood');
 for(let x of q)if(g[x].size<3||bad.has(x))marks.add(x);
 let horiz=[];
 for(let v of q.slice(1)){
   if(jump[v]===1)B[v].add(p[v]);
   else if(jump[v]===3){for(let w of inward[v]){ok(inward[w].length===1,'short W');let u=inward[w][0];ok(inward[u].length===1&&inward[u][0]===p[v],'short U');route(v,w,v);}}
   else {X.push(v);marks.add(v);for(let w of inward[v])marks.add(w);}
 }
 for(let x=0;x<n;x++)for(let y of g[x])if(x<y&&d[x]===d[y]){let h=d[x]-d[lca(x,y)];horiz.push([x,y,h]);if(h===2)route(x,y,y);else if(h===1)H1.push([x,y]);else{E.push([x,y]);marks.add(x);marks.add(y);}}
 const key=(x,y)=>Math.min(x,y)+','+Math.max(x,y);
 let hs=new Set(H1.map(([x,y])=>key(x,y)));
 for(let x=0;x<n;x++)for(let y of g[x])if(x<y)for(let w of g[y])if(y<w&&g[x].has(w)){let edges=[[x,y],[y,w],[x,w]];for(let [a,b] of edges){ok(!triEdge.has(key(a,b)),'triangle edge shared');triEdge.add(key(a,b));}let special=edges.filter(([a,b])=>hs.has(key(a,b)));ok(special.length<=1,'multiple height-one edges');let [a,b]=special[0]||edges[0];marks.add(a);marks.add(b);tr.push([a,b]);}
 for(let [x,y] of H1)ok(triEdge.has(key(x,y)),'h1 lacks triangle');
 for(let x=0;x<n;x++)if(!bad.has(x)){ok(B[x].size<=7,'base width');if(x!==o)ok(B[x].size<=6,'nonroot base width');}
 for(let v of X)for(let w of inward[v])route(v,w,v);
 for(let [x,y] of [...H1,...E])route(x,y,y);
 let H=new Set();for(let v of marks)for(let x of dom[v])H.add(x);
 let h=H.size,b=[...H].filter(x=>bad.has(x)).length;
 let maxH=1+R*(14*S+z+4*X.length+2*E.length+2*tr.length);
 ok(h<=maxH,'hull size');
 let weighted=1+[...bad].reduce((s,x)=>s+d[x],0)+q.filter(x=>g[x].size<3).reduce((s,x)=>s+d[x],0)
   +X.reduce((s,v)=>s+d[v]+(inward[v].length-1)*(jump[v]-1),0)
   +E.reduce((s,[x,y])=>s+d[x]+d[x]-d[lca(x,y)],0)
   +tr.reduce((s,[x,y])=>s+d[x]+d[y]-d[lca(x,y)],0);
 ok(h<=weighted,'weighted hull');
 let tree=graph(n);for(let x of q.slice(1))add(tree,x,p[x]);
 for(let x=0;x<n;x++){ok(H.has(x)||B[x].size<=7,'fringe bag');stats.bag_tests++;}
 let nodes=Array.from({length:n},(_,x)=>x);
 for(let v of nodes){let contain=nodes.filter(x=>B[x].has(v)),allowed=new Set(contain),seen=new Set([v]),todo=[v];for(let x of todo)for(let y of tree[x])if(allowed.has(y)&&!seen.has(y)){seen.add(y);todo.push(y);}ok(seen.size===contain.length,'running intersection');}
 for(let x of nodes)for(let y of g[x])if(x<y){ok(B.some(a=>a.has(x)&&a.has(y)),'edge cover');stats.edge_tests++;stats.edges++;}
 let roots=q.filter(x=>!H.has(x)&&H.has(p[x]));
 let maxC=3*h+4+2*b+4.5*S+X.length;
 ok(roots.length<=maxC,'child charge');if(S===0)ok(roots.length<=3*h+4+X.length,'cubic child charge');
 let total=h;
 for(let c of roots){
   let I=[c];for(let x of I)for(let y of tree[x])if(y!==p[x]){ok(!H.has(y),'descendant hull');I.push(y);}
   let union=new Set();for(let x of I)for(let v of B[x])union.add(v);
   let rootBag=B[c];total+=I.length;
   for(let v of union){if(H.has(v))ok(rootBag.has(v),'hull label not boundary');if(!rootBag.has(v)){ok(g[v].size>=3&&[...g[v]].every(y=>union.has(y)),'interior degree');stats.low_defect_tests++;}}
   for(let x of union)for(let y of g[x])if(x<y&&union.has(y)&&!(rootBag.has(x)&&rootBag.has(y))){ok(I.some(i=>B[i].has(x)&&B[i].has(y)),'fringe cover');for(let w of g[y])if(y<w&&union.has(w)&&g[x].has(w)){ok((rootBag.has(y)&&rootBag.has(w))||(rootBag.has(x)&&rootBag.has(w)),'triangle survives');stats.fringe_triangle_tests++;}}
   ok(union.size-rootBag.size<=18,'root partial interior');ok(union.size<=25,'root partial size');ok(I.length<=union.size,'index subset');if(jump[c]===1){ok(rootBag.has(p[c])&&rootBag.size<=6&&I.length<=23,'ordinary fringe index');}else {ok(jump[c]===3&&rootBag.size===1&&I.length<=19,'short fringe index');}for(let v of I){ok(d[v]-d[c]<=I.length-1,'physical interval stays in fringe');ok(d[v]-d[p[c]]<=23,'hull distance');stats.max_hull_distance=Math.max(stats.max_hull_distance,d[v]-d[p[c]]);}stats.max_fringe_indices=Math.max(stats.max_fringe_indices,I.length);stats.fringes++;stats.fringe_vertices+=I.length;stats.max_fringe_union=Math.max(stats.max_fringe_union,union.size);
 }
 ok(total===n,'index partition');let md=Math.max(...[...marks].map(x=>d[x]));ok(R<=md+23,'radial reach');for(let i=0;i<=R;i++){let shell=q.filter(x=>d[x]===i).length;ok(shell<=2117*marks.size+69+46*b+103.5*S,'uniform sphere charge');}ok(n<=70*h+92+46*b+103.5*S+23*X.length,'main ledger');
 ok(n<=162+70*R*(14*S+z+4*X.length+2*E.length+2*tr.length)+702*S+23*X.length,'coarse');
 stats.fixtures++;if(ball)stats.balls++;stats.vertices+=n;stats.long+=X.length;stats.deep+=E.length;stats.triangles+=tr.length;stats.high+=hi.length;
 if(!horiz.length)stats.bipartite_controls++;
}
function make(n,cap,bi){let g=graph(n),parts=[0];for(let i=1;i<n;i++){let eligible=Array.from({length:i},(_,x)=>x).filter(x=>g[x].size<cap);let x=pick(eligible);add(g,x,i);parts[i]=1-parts[x];}
 let tries=6*n;for(let j=0;j<tries;j++){let a=Math.floor(rand()*n),b=Math.floor(rand()*n);if(a===b||g[a].has(b)||g[a].size>=cap||g[b].size>=cap||(bi&&parts[a]===parts[b]))continue;if(path(g,a,b,3)||path(g,a,b,7)||path(g,a,b,15))continue;add(g,a,b);}
 return g;}
for(let i=0;i<900;i++){let n=8+Math.floor(rand()*43),cap=3+(i%3),bi=i%4===0,g=make(n,cap,bi);let o=Math.floor(rand()*n);check(g,o);let {d}=bfs(g,o);let max=Math.max(...d);let radius=Math.floor(rand()*(max+1));let vs=d.map((x,v)=>v).filter(v=>d[v]<=radius);check(induced(g,vs),vs.indexOf(o),true);}
console.log(JSON.stringify(stats,null,2));
