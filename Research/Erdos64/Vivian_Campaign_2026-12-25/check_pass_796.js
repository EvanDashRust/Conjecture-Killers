// Pass 796: literal root screens and local carving-fragment checks.
// No dependencies.  Actual fixture construction rejects C4,C8,C16.
let sd=7962027;function rand(){sd=(Math.imul(1664525,sd)+1013904223)>>>0;return sd/4294967296;}
function ok(a,m){if(!a)throw Error(m)}
function graph(n){return Array.from({length:n},()=>new Set())}
function add(g,a,b){g[a].add(b);g[b].add(a)}
function rem(g,a,b){g[a].delete(b);g[b].delete(a)}
function path(g,a,b,l){let seen=new Set([a]);function dfs(x,k){if(!k)return x===b;if(x===b)return false;for(let y of g[x])if(!seen.has(y)){seen.add(y);if(dfs(y,k-1))return true;seen.delete(y);}return false;}return dfs(a,l)}
function rootScreen(triple){
 let groups=[0,0,1,1,2,2],opts=[];for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)if(groups[a]!==groups[b])for(let l=1;l<=2;l++)opts.push([a,b,l]);
 let cap=triple?[1,2,1,2,1,2]:Array(6).fill(2),pc=[0,0,0],target=triple?[1,1,2]:[2,2,2],g=graph(triple?11:10);
 for(let i=1;i<=3;i++)add(g,0,i);for(let x=0;x<6;x++)add(g,1+groups[x],4+x);if(triple)for(let x of [4,6,8])add(g,10,x);
 let calls=0,attempts=0,reject=0,full=0;
 function rec(start){calls++;if(pc.every((v,i)=>v===target[i])){full++;return;}
 for(let i=start;i<opts.length;i++){let [a,b,l]=opts[i],k=groups[a]+groups[b]-1,u=a+4,v=b+4;if(!cap[a]||!cap[b]||pc[k]===target[k])continue;attempts++;
 if([4,8,16].some(D=>path(g,u,v,D-l))){reject++;continue;}
 cap[a]--;cap[b]--;pc[k]++;if(l===1)add(g,u,v);else{let w=g.length;g.push(new Set);add(g,u,w);add(g,v,w);}
 rec(i+1);
 if(l===1)rem(g,u,v);else{let w=g.length-1;rem(g,u,w);rem(g,v,w);g.pop();}cap[a]++;cap[b]++;pc[k]--;
 }}
 rec(0);ok(full===0,"exceptional root pattern survives");return {triple,calls,attempts,reject,full};
}
let screens=[rootScreen(false),rootScreen(true)];
function bfs(g,o){let d=Array(g.length).fill(-1),q=[o];d[o]=0;for(let x of q)for(let y of g[x])if(d[y]<0){d[y]=d[x]+1;q.push(y);}return {q,d};}
let stats={fixtures:0,triangles:0,long:0,deep:0,baseEdges:0,cutChecks:0,localQuotients:0,atomPairs:0,refinements:0,rootTriple:0,rootNoTriple:0,isolatedLong:0,maxCut:0,maxLocal:0};
function check(G,o){let n=G.length,{q,d}=bfs(G,o),ps=G.map((g,x)=>[...g].filter(y=>d[y]<d[x])),dom=[],p=Array(n).fill(-1),j=Array(n).fill(0);dom[o]=new Set([o]);
 for(let x of q.slice(1)){let a=new Set([...dom[ps[x][0]]].filter(y=>ps[x].every(w=>dom[w].has(y))));p[x]=[...a].sort((u,v)=>d[v]-d[u])[0];j[x]=d[x]-d[p[x]];a.add(x);dom[x]=a;}
 function lca(a,b){return [...dom[a]].filter(v=>dom[b].has(v)).sort((u,v)=>d[v]-d[u])[0]}
 let F=graph(n);for(let x=0;x<n;x++)for(let y of G[x])if(x<y){
 if(d[x]===d[y]){let h=d[x]-d[lca(x,y)];if(h>2){stats.deep++;continue;}}
 else {let v=d[x]>d[y]?x:y;if(j[v]>=5){stats.long++;continue;}}
 add(F,x,y);stats.baseEdges++;
 }
 for(let x=0;x<n;x++)for(let y of G[x])if(x<y)for(let w of G[y])if(y<w&&G[x].has(w))stats.triangles++;
 let subtree=Array.from({length:n},(_,a)=>new Set(q.filter(x=>dom[x].has(a))));
 function cut(A){let m=0;for(let v of A)for(let w of F[v])if(!A.has(w))m++;return m;}
 for(let x of q.slice(1)){let c=cut(subtree[x]);stats.maxCut=Math.max(stats.maxCut,c);stats.cutChecks++;if(j[x]>=5)ok(c===0,"long atom isolated");else if(j[x]===3)ok(c===ps[x].length,"short cut");else ok(c<=(p[x]===o?5:4),"ordinary cut");}
 for(let a of q){
 let nodes=q.filter(v=>p[v]===a),U=nodes.filter(v=>j[v]===1),short=nodes.filter(v=>j[v]===3),L=nodes.filter(v=>j[v]>=5);
 let atoms=[new Set([a]),...U.map(v=>new Set(subtree[v]))],names=[a,...U],O=a===o?-1:atoms.length;
 if(O>=0){atoms.push(new Set(q.filter(v=>!subtree[a].has(v))));names.push(-1);}
 let triple=-1;for(let v of short){if(ps[v].length===3){ok(a===o&&triple<0,"sole root triple");triple=atoms.length;atoms.push(new Set(subtree[v]));names.push(v);continue;}
 let sites=ps[v];let ind=U.findIndex(u=>subtree[u].has(sites[0]))+1,ind2=U.findIndex(u=>subtree[u].has(sites[1]))+1;
 ok(ind>0&&ind2>0&&ind!==ind2,"pair quotient attachments");ok(cut(subtree[v])===2,"pair atom cut");for(let x of subtree[v])atoms[ind].add(x);ok(cut(atoms[ind])<=(a===o?5:4),"pair absorption");stats.atomPairs++;}
 for(let v of L){ok(cut(subtree[v])===0,"isolate");stats.isolatedLong++;for(let x of subtree[v])atoms[0].add(x);}
 let flat=atoms.flatMap(x=>[...x]);ok(flat.length===n&&new Set(flat).size===n,"full local atoms");
 let cuts=atoms.map(cut);for(let k of cuts)ok(k<=5,"local atom width");
 function pair(i,j){let u=new Set([...atoms[i],...atoms[j]]),c=cut(u);ok(c<=5,"binary refinement");stats.refinements++;stats.maxLocal=Math.max(stats.maxLocal,c);}
 if(a!==o){if(U.length===2)pair(0,1);}
 else if(triple<0){stats.rootNoTriple++;if(U.length===3){let x=[1,2,3].find(i=>cuts[i]<=4);ok(x!==undefined,"root nontriple screening");pair(0,x);}}
 else {stats.rootTriple++;ok(U.length===3,"three U");let low=[1,2,3].filter(i=>cuts[i]<=4);ok(low.length>0,"parity");if(low.length>=2){pair(0,low[0]);pair(triple,low[1]);}
 else{let x=low[0],other=[1,2,3].filter(i=>i!==x);pair(0,x);pair(other[0],other[1]);}}
 stats.localQuotients++;
 }
 stats.fixtures++;
}
function make(n,bi){let G=graph(n),parts=[0];for(let i=1;i<n;i++){let choices=Array.from({length:i},(_,a)=>a).filter(a=>G[a].size<3);let a=choices[Math.floor(rand()*choices.length)];parts[i]=1-parts[a];add(G,a,i);}
 for(let i=0;i<7*n;i++){let a=Math.floor(rand()*n),b=Math.floor(rand()*n);if(a===b||G[a].has(b)||G[a].size===3||G[b].size===3||(bi&&parts[a]===parts[b]))continue;if(![3,7,15].some(l=>path(G,a,b,l)))add(G,a,b);}
 return G;}
for(let i=0;i<1600;i++){let n=9+Math.floor(rand()*47),G=make(n,i%4===0);check(G,Math.floor(rand()*n));}
let triple=graph(11);for(let i=1;i<=3;i++)add(triple,0,i);for(let x=0;x<6;x++)add(triple,1+(x>>1),4+x);for(let x of [4,6,8])add(triple,10,x); // an actual triple short interval
check(triple,0);
console.log(JSON.stringify({screens,stats},null,2));

