// Pass 798: carving-hull corridor partition and physical pathwidth descent geometry.
// Synthetic graphs need not avoid dyadics; rooted order45 is a separate theorem.
let sd=7982027;function rand(){sd=(Math.imul(1664525,sd)+1013904223)>>>0;return sd/4294967296;}
function ok(x,m){if(!x)throw Error(m)}
function graph(n){return Array.from({length:n},()=>new Set())}
function add(g,a,b){g[a].add(b);g[b].add(a);}
function comps(g,A){let seen=new Set,ans=[];for(let a of A)if(!seen.has(a)){let q=[a];seen.add(a);for(let x of q)for(let y of g[x])if(A.has(y)&&!seen.has(y)){seen.add(y);q.push(y)}ans.push(q);}return ans;}
function cut(g,A){let c=0;for(let v of A)for(let w of g[v])if(!A.has(w))c++;return c;}
let stats={hosts:0,vertices:0,treeEdges:0,badCuts:0,noncubic:0,extraMarks:0,offBranches:0,offLeaves:0,maxOff:0,special:0,corridors:0,corridorSites:0,exposure:0,removed:0,bags:0,width:0,descents:0,paths:0,pathSites:0,components:0};
function pathwidthCheck(g,W,bags){let pos=new Map;for(let i=0;i<bags.length;i++)for(let x of bags[i]){ok(W.has(x),"bag outside");let s=pos.get(x)||[];s.push(i);pos.set(x,s);}
 for(let v of W){let a=pos.get(v);ok(a&&a.length&&a.at(-1)-a[0]+1===a.length,"bag interval");for(let u of g[v])if(v<u&&W.has(u))ok(a.some(i=>bags[i].has(u)),"edge bag");}
 return Math.max(0,...bags.map(b=>b.size-1));
}
function check(g,T,extra=[]){
 let n=g.length,N=T.length,root=N-1,q=[root],p=Array(N).fill(-1);for(let u of q)for(let v of T[u])if(v!==p[u]){p[v]=u;q.push(v)}ok(q.length===N,"tree connected");let sub=Array.from({length:N},()=>new Set);for(let v of q.slice().reverse()){if(v<n)sub[v].add(v);for(let w of T[v])if(p[w]===v)for(let x of sub[w])sub[v].add(x);}
 let bad=new Set,B=new Set(extra);for(let v=0;v<n;v++)if(g[v].size!==3){B.add(v);stats.noncubic++;}
 for(let v of q.slice(1)){let c=cut(g,sub[v]);stats.treeEdges++;if(c>5){bad.add(v);B.add(v);B.add(p[v]);stats.badCuts++;}}
 if(!B.size){B.add(root);stats.extraMarks++;}stats.extraMarks+=extra.length;
 // Test fixtures not assumed dyadic-free: to exercise the geometry even when
 // an off-hull branch exceeds 45 leaves, add its root as an extra mark.
 function hull(){let H=new Set();for(let v of B)for(let u=v;u!==-1;u=p[u])H.add(u); // prune ancestor chain above all branch marks
  let deg=Array(N).fill(0);for(let a of H)deg[a]=[...T[a]].filter(v=>H.has(v)).length;let Q=[...H].filter(v=>deg[v]<=1&&!B.has(v));for(let x of Q){if(!H.has(x)||deg[x]>1||B.has(x))continue;H.delete(x);for(let v of T[x])if(H.has(v)){deg[v]--;if(deg[v]<=1&&!B.has(v))Q.push(v);}}
  return H;}
 function branch(start,from){let q=[start],par=new Map([[start,from]]);for(let x of q)for(let y of T[x])if(y!==par.get(x)){par.set(y,x);q.push(y);}return {nodes:q,leaves:q.filter(x=>x<n)};}
 let H=hull();for(;;){let change=false;for(let a of H)for(let b of T[a])if(!H.has(b)){let s=branch(b,a);if(s.leaves.length>45){B.add(b);stats.extraMarks++;change=true;}}if(!change)break;H=hull();}
 let special=new Set([...H].filter(a=>B.has(a)||[...T[a]].filter(b=>H.has(b)).length!==2));
 ok(special.size<=2*B.size,"special count");stats.special+=special.size;
 let slab=new Map(),deleted=new Set(),used=new Set();
 for(let a of H){if(a<n){ok(special.has(a),"real hull leaves marked");deleted.add(a);}
 let L=[];for(let b of T[a])if(!H.has(b)){let s=branch(b,a);ok(s.leaves.length<=45,"off branch cap");for(let v of s.leaves){ok(g[v].size===3&&!used.has(v),"cubic private good arm");used.add(v);}ok(cut(g,new Set(s.leaves))<=5,"root port good");for(let v of s.nodes){if(v===b)continue;let child=p[v]!==undefined&&s.nodes.includes(p[v])?v:null;if(child!==null)ok(!bad.has(child),"good internal cut");}stats.offBranches++;stats.offLeaves+=s.leaves.length;stats.maxOff=Math.max(stats.maxOff,s.leaves.length);L.push(...s.leaves);}
 if(special.has(a))for(let v of L)deleted.add(v);else{ok(L.length<=45,"one good arm on corridor");slab.set(a,L);}
 }
 let corridors=[],passed=new Set();
 for(let a of H)if(!special.has(a)&&!passed.has(a)){
 let corridor=[a];passed.add(a);for(let v of corridor)for(let u of T[v])if(H.has(u)&&!special.has(u)&&!passed.has(u)){passed.add(u);corridor.push(u);}
 let CS=new Set(corridor),ends=corridor.filter(v=>[...T[v]].filter(u=>CS.has(u)).length<=1);ok(ends.length===(corridor.length===1?1:2),"nonbranch corridor");
 let seq=[ends[0]];for(let v of seq)for(let u of T[v])if(CS.has(u)&&u!==seq[seq.indexOf(v)-1])seq.push(u);ok(seq.length===corridor.length,"linear corridor");
 let W=new Set(seq.flatMap(v=>slab.get(v))),bags=[],earlier=new Set;
 for(let v of seq){let later=new Set(W);for(let x of earlier)later.delete(x);let B=new Set(slab.get(v));let frontier=[...earlier].filter(x=>[...g[x]].some(y=>later.has(y)));ok(frontier.length<=5,"good cut frontier");for(let x of frontier)B.add(x);bags.push(B);for(let x of slab.get(v))earlier.add(x);}
 let width=pathwidthCheck(g,W,bags);ok(width<=49,"corridor pathwidth");stats.width=Math.max(width,stats.width);stats.bags+=bags.length;
 let Z=[...W].filter(x=>[...g[x]].some(y=>!W.has(y)));ok(Z.length<=10&&cut(g,W)<=10,"two end cuts");for(let x of Z)deleted.add(x);stats.exposure+=Z.length;stats.corridors++;stats.corridorSites+=W.size;corridors.push({W,bags});}
 ok(corridors.length<=2*B.size,"corridor count");ok(deleted.size<=300*B.size,"deletion count");stats.removed+=deleted.size;
 let rem=new Set(Array.from({length:n},(_,i)=>i).filter(x=>!deleted.has(x)));
 for(let C of comps(g,rem))ok(corridors.some(a=>C.every(x=>a.W.has(x))),"surviving component private");
 let active=[];for(let a of corridors){let R=new Set([...a.W].filter(v=>!deleted.has(v)));for(let c of comps(g,R)){let S=new Set(c);active.push({W:S,bags:a.bags.map(b=>new Set([...b].filter(v=>S.has(v))))});}}
 // Descend by one bag-hitting path per active component.
 for(let stage=0;active.length;stage++){
  ok(stage<=49+1,"finite pathwidth descent");let next=[],removed=new Set;for(let a of active){let B=a.bags.filter(b=>b.size),start=[...B[0]][0],end=[...B.at(-1)][0],pr=new Map([[start,-1]]),q=[start];for(let x of q)for(let y of g[x])if(a.W.has(y)&&!pr.has(y)){pr.set(y,x);q.push(y);}
   let P=new Set;for(let x=end;x!==-1;x=pr.get(x))P.add(x);
   ok(B.every(b=>[...P].some(x=>b.has(x))),"path hits all bags");for(let x of P){ok(!removed.has(x),"disjoint descent paths");removed.add(x);}
   let w0=pathwidthCheck(g,a.W,a.bags),R=new Set([...a.W].filter(x=>!P.has(x)));
   for(let c of comps(g,R)){let S=new Set(c),bags=a.bags.map(b=>new Set([...b].filter(x=>S.has(x))));ok(pathwidthCheck(g,S,bags)<=w0-1,"drop one");next.push({W:S,bags});}
   stats.paths++;stats.pathSites+=P.size;
  }stats.components+=active.length;stats.descents++;active=next;
 }
 stats.hosts++;stats.vertices+=n;
}
function caterpillar(n){let T=graph(2*n-2);for(let j=0;j<n-3;j++)add(T,n+j,n+j+1);add(T,0,n);add(T,1,n);for(let j=1;j<n-3;j++)add(T,j+1,n+j);add(T,n-2,2*n-3);add(T,n-1,2*n-3);return T}
for(let m=4;m<=125;m++){let n=2*m,g=graph(n);for(let i=0;i<m;i++){add(g,2*i,2*i+1);add(g,2*i,2*((i+1)%m));add(g,2*i+1,2*((i+1)%m)+1);}let T=caterpillar(n),a=n+Math.floor((n-3)*.20),b=n+Math.floor((n-3)*.80);check(g,T,[a,b]);}
for(let i=0;i<200;i++){let n=10+Math.floor(rand()*70),g=graph(n);for(let j=0;j<n;j++)add(g,j,(j+1)%n);for(let z=0;z<n;z++){let a=Math.floor(rand()*n),b=Math.floor(rand()*n);if(a!==b&&!g[a].has(b)&&g[a].size<4&&g[b].size<4)add(g,a,b);}check(g,caterpillar(n),[]);}
console.log(JSON.stringify(stats,null,2));

