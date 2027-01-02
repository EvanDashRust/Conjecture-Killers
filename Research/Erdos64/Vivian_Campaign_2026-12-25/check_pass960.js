// Pass960: actual tree repair grouping with disjoint supports, bounded group size and large-hub arms.
const assert=(x,s)=>{if(!x)throw Error(s)};let seed=960,rnd=()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/4294967296;
let trees=0,parts=0,groups=0,branches=0,edges=0,pairChecks=0,large=0,merges=0,strict=0;
function prune(adj,W,L){let rem=new Set(W),deg=new Map([...W].map(v=>[v,adj[v].filter(w=>W.has(w)).length])),q=[...W].filter(v=>!L.has(v)&&deg.get(v)<=1);for(let v of q)if(rem.has(v)&&!L.has(v)&&deg.get(v)<=1){rem.delete(v);for(let w of adj[v])if(rem.has(w)){deg.set(w,deg.get(w)-1);if(!L.has(w)&&deg.get(w)<=1)q.push(w)}}return rem}
function path(adj,x,y,W){let q=[x],par=new Map([[x,null]]);for(let v of q)for(let w of adj[v])if(W.has(w)&&!par.has(w)){par.set(w,v);q.push(w)}if(!par.has(y))return null;let P=[];for(let v=y;v!==null;v=par.get(v))P.push(v);return P.reverse()}
function groupTree(adj,L,p,D){let all=new Set(adj.map((_,i)=>i)),active=prune(adj,all,L),out=[],last=null,Delta=Math.max(...adj.map(v=>v.length));let initial=new Set(active);
 while([...L].filter(v=>active.has(v)).length>=p){let root=[...active].find(v=>!L.has(v)),q=[root],pa=new Map([[root,null]]),chs=new Map();for(let v of q){let c=adj[v].filter(w=>active.has(w)&&w!==pa.get(v));chs.set(v,c);for(let w of c){pa.set(w,v);q.push(w)}}
 let cnt=new Map();for(let v of q.slice().reverse())cnt.set(v,(L.has(v)?1:0)+chs.get(v).reduce((s,w)=>s+cnt.get(w),0));let x=q.slice().reverse().find(v=>cnt.get(v)>=p);
 assert(x!==undefined&&chs.get(x).every(w=>cnt.get(w)<p),"minimal leaf subtree");
 let G=new Set([x]),qq=[x];for(let v of qq)for(let w of chs.get(v)){G.add(w);qq.push(w)}
 let ls=[...G].filter(v=>L.has(v)),rep=[];for(let w of chs.get(x))if(cnt.get(w)){let t=q.find(v=>L.has(v)&&G.has(v)&&path(adj,x,v,G)[1]===w);rep.push(t)}
 assert(ls.length>=p&&ls.length<=(p-1)*adj[x].length,"group upper size");last={before:new Set(active),x,rep};
 out.push({G:prune(adj,G,L),x,rep});for(let v of G)active.delete(v);active=prune(adj,active,L);
 }
 let tail=[...L].filter(v=>active.has(v));if(tail.length){assert(last&&tail.length<p,"last merge");out.pop();out.push({G:prune(adj,last.before,L),x:last.x,rep:last.rep});merges++}
 let seen=new Set(),leafSet=new Set(),newVertices=0;for(let o of out){let ls=[...o.G].filter(v=>L.has(v));assert(ls.length>=p&&ls.length<=(p-1)*(Delta+1),"final group bound");groups++;
 for(let v of o.G){assert(!seen.has(v),"disjoint group interiors");seen.add(v);if(L.has(v)){assert(!leafSet.has(v),"leaf once");leafSet.add(v)}}
 let branch=[...o.G].filter(v=>!L.has(v)&&adj[v].filter(w=>o.G.has(w)).length>=3);assert(branch.length<=ls.length-2,"small skeleton");newVertices+=branch.length;branches+=branch.length;
 let roots=new Set([...ls,...branch]),used=new Set();for(let v of roots)for(let w of adj[v])if(o.G.has(w)){let P=[v,w],pr=v,cur=w;while(!roots.has(cur)){let z=adj[cur].find(x=>o.G.has(x)&&x!==pr);assert(z!==undefined,"ordinary suppressed chain");P.push(z);pr=cur;cur=z}if(v<cur){assert(!(L.has(v)&&L.has(cur)),"no direct leaf-leaf edge");let k=v+":"+cur;assert(!used.has(k),"simple skeleton");used.add(k);edges++}}
 if(o.rep.length>=2){let paths=o.rep.map(v=>path(adj,o.x,v,o.G));assert(paths.every(Boolean),"actual private arms");for(let i=0;i<paths.length;i++)for(let j=i+1;j<paths.length;j++){assert(paths[i].slice(1).every(v=>!paths[j].slice(1).includes(v)),"private hub branches");assert(paths[i].length+paths[j].length-2>=D,"pair price separation");pairChecks++}
 assert(o.rep.length>=Math.ceil(ls.length/(p-1))-1,"actual high branch count");if(ls.length>10)large++}
 }
 assert(leafSet.size===L.size&&newVertices<L.size,"cover all locks and strictly smaller");strict++;parts++;
}
for(let t=0;t<220;t++){let k=3+t%29,p=3+t%4;if(k<p)continue;let adj=[[]],node=()=>{adj.push([]);return adj.length-1},edge=(x,y)=>{adj[x].push(y);adj[y].push(x)},inner=2+t%12;
 for(let i=1;i<inner;i++){let v=node();edge(v,t%3===0?0:Math.floor(rnd()*v))}
 let L=new Set(),D=6;for(let i=0;i<k;i++){let x=t%4===0?0:Math.floor(rnd()*inner);for(let j=0;j<3+t%3;j++){let v=node();edge(x,v);x=v}L.add(x)}
 trees++;groupTree(adj,L,p,D)}
console.log(JSON.stringify({trees,parts,groups,branches,edges,pairChecks,large,merges,strict}));
