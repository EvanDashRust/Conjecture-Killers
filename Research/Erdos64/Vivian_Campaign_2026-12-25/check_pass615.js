// Pass 615 independent controls: cross-edge linkage and block-chain geometry.
// No graph is asserted dyadic-free; this checks the topological step.
let rndState=0x615ab17;function rnd(n){rndState=(Math.imul(rndState,1664525)+1013904223)>>>0;return rndState%n}
const add=(G,a,b)=>{G[a].add(b);G[b].add(a)},assert=(v,m)=>{if(!v)throw Error(m)};
function V(G){return G.map((_,i)=>i)}
function comps(G,S){let seen=new Set(),res=[];for(let u of S)if(!seen.has(u)){let Q=[u],A=new Set(Q);seen.add(u);while(Q.length){let v=Q.pop();for(let w of G[v])if(S.has(w)&&!seen.has(w)){seen.add(w);A.add(w);Q.push(w)}}res.push(A)}return res}
function path(G,S,a,b){if(!S.has(a)||!S.has(b))return null;let q=[a],p=new Map([[a,-1]]);for(let i=0;i<q.length;i++){let u=q[i];if(u===b)break;for(let v of G[u])if(S.has(v)&&!p.has(v)){p.set(v,u);q.push(v)}}if(!p.has(b))return null;let P=[];for(let v=b;v>=0;v=p.get(v))P.push(v);return P.reverse()}
function blocks(G,S){let d=new Map(),low=new Map(),stack=[],B=[],time=0;function dfs(u,p){d.set(u,time);low.set(u,time++);for(let v of G[u])if(S.has(v)){if(!d.has(v)){stack.push([u,v]);dfs(v,u);low.set(u,Math.min(low.get(u),low.get(v)));if(low.get(v)>=d.get(u)){let E=[];while(stack.length){let z=stack.pop();E.push(z);if(z[0]===u&&z[1]===v)break;}B.push({E,vs:new Set(E.flat())})}}else if(v!==p&&d.get(v)<d.get(u)){stack.push([u,v]);low.set(u,Math.min(low.get(u),d.get(v)))}}}for(let u of S)if(!d.has(u))dfs(u,-1);return B}
function conn3(G){let n=G.length,S=V(G);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(comps(G,new Set(S.filter(x=>x!==i&&x!==j))).length!==1)return false;return true}
function containsEdge(P,E){for(let i=1;i<P.length;i++)if(E.some(([x,y])=>(x===P[i-1]&&y===P[i])||(x===P[i]&&y===P[i-1])))return true;return false}
let configurations=0,nonbridge=0,on=0,offSame=0,offSplit=0,offEndpoint=0,pendant=0,blockContactChecks=0;
function check(G,a,b,c,d){
 configurations++;const S=new Set(V(G).filter(x=>x!==b&&x!==c)),P=path(G,S,a,d);assert(P,"F disconnected");const BB=blocks(G,S);
 for(let B of BB){if(B.E.length<=1)continue;nonbridge++;
   const rest=new Set([...S].filter(x=>!B.vs.has(x))),branch=comps(G,rest);let att=new Set(),count=0;
   for(let W of branch){let X=new Set();for(let u of W)for(let v of G[u])if(B.vs.has(v))X.add(v);assert(X.size===1,"block outside >1 contact");att.add([...X][0]);assert([...W].some(x=>G[x].has(b))&&[...W].some(x=>G[x].has(c)),"off block not attached both holes");count++;blockContactChecks++}
   assert(att.size<=Math.min(G[b].size,G[c].size),"block incidence charge");
   if(containsEdge(P,B.E)){on++;continue}
   let v,W;outer:for(let x of S){for(let C of comps(G,new Set([...S].filter(z=>z!==x))))if(!C.has(a)&&!C.has(d)&&[...B.vs].every(z=>z===x||C.has(z))){v=x;W=C;break outer}}
   assert(W,"no off-chain component");const Fv=new Set([...S].filter(x=>x!==v)),same=a!==v&&d!==v&&!!path(G,Fv,a,d);
   let s,t,labels,external=[];
   if(same){s=b;t=c;labels=[b,c,v];external=[path(G,Fv,a,d)];assert(!external[0].some(x=>W.has(x)),"same rail meets W");offSame++}
   else if(v===a){s=c;t=v;labels=[c,v];external=[path(G,new Set([...Fv,b]),d,b)];offEndpoint++}
   else {s=b;t=v;labels=[b,v];external=[path(G,new Set([...Fv,c]),a,c),v===d?[v]:path(G,new Set([...Fv,v]),v,d)]; // fix v-d in d component
     // A c-path must stay in the a-side; v omitted, choose its path to c in that component.
     let CA=comps(G,Fv).find(z=>z.has(a));assert(CA,"missing a side");external[0]=path(G,new Set([...CA,c]),a,c);
     if(v!==d){let CD=comps(G,Fv).find(z=>z.has(d));assert(CD,"missing d side");external[1]=path(G,new Set([...CD,v]),v,d)}
     if(v===d)offEndpoint++;else offSplit++;
   }
   if(!same&&v===a){let CD=comps(G,Fv).find(z=>z.has(d));external[0]=path(G,new Set([...CD,b]),d,b)}
   assert(external.every(Boolean),"fixed rail absent");for(let Q of external)for(let x of Q)assert(!W.has(x),"fixed rail meets W");
   const H=G.map(()=>new Set()),HS=new Set([...W,...labels]);for(let x of W)for(let y of G[x])if(HS.has(y))add(H,x,y);
   if(same&&H[v].size===1){HS.delete(v);pendant++}
   let Q=path(H,HS,s,t);assert(Q,"variable rail disconnected");
   for(let A of blocks(H,HS))assert(containsEdge(Q,A.E),"untraversed H block");
   assert([...B.vs].every(x=>HS.has(x)),"large block lost");
   // Fixed paths touch variable rail only at the intended joining pole v, in the split case.
   for(let P0 of external)for(let x of P0)assert(!HS.has(x)||(!same&&x===v),"fixed path intersects variable graph");
 }
}
// all 5-site 3-connected graphs, all relevant ordered marked configurations
for(let n=5;n<=5;n++){let es=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)es.push([i,j]);for(let m=0;m<(1<<es.length);m++){let G=Array.from({length:n},()=>new Set());for(let i=0;i<es.length;i++)if(m>>i&1)add(G,...es[i]);if(!conn3(G))continue;
 for(let b=0;b<n;b++)for(let c of G[b])for(let a of G[b])if(a!==c)for(let d of G[c])if(d!==a&&d!==b)check(G,a,b,c,d)}}
// 3-connected graphs with arbitrary branching base: add two universal adjacent vertices b,c
for(let test=0;test<1500;test++){let n=3+rnd(13),G=Array.from({length:n+2},()=>new Set()),i=1;
 while(i<n){let root=rnd(i),k=Math.min(n-i,1+rnd(4)),B=[root];for(let j=0;j<k;j++)B.push(i++);for(let j=1;j<B.length;j++)add(G,B[j-1],B[j]);if(B.length>2)add(G,B[B.length-1],root)}
 let b=n,c=n+1;add(G,b,c);for(let j=0;j<n;j++){add(G,j,b);add(G,j,c)}let a=rnd(n),d=rnd(n-1);if(d>=a)d++;check(G,a,b,c,d)}
console.log(JSON.stringify({configurations,nonbridge,on,offSame,offSplit,offEndpoint,pendant,blockContactChecks}));