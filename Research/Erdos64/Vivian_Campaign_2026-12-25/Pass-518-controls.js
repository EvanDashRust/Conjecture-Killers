// Synthetic exact two-port supports and actual max-flow paths. No
// synthetic body below is asserted dyadic-free or below the true minimum.
let seed=0x518bada5;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
function ok(x,s){if(!x)throw Error(s)}
function allPaths(A,s,t,allowed){let out=[],P=[s],Z=new Set(P);function dfs(u){if(u===t){out.push(P.slice());return}for(let v of A[u])if(allowed.has(v)&&!Z.has(v)){Z.add(v);P.push(v);dfs(v);P.pop();Z.delete(v)}}dfs(s);return out}
let fixtures=0,paths=0,cross=0,full=0,menus=0,highMenus=0,holes=0;
for(let test=0;test<1000;test++){
 let k=4+rnd(12),n=5*k+10,A=Array.from({length:n},()=>new Set),owner=new Map,ports=new Set,Q=[],W=new Set,low=[];
 function edge(a,b){if(a!==b){A[a].add(b);A[b].add(a)}}
 for(let i=0;i<k;i++){
   let [a,b,c,d]=[5*i,5*i+1,5*i+2,5*i+3],V=new Set([a,b,c,d]);ports.add(a);ports.add(b);for(let v of V)owner.set(v,i);edge(a,c);edge(a,d);edge(b,c);edge(b,d);edge(c,d);
   let r=rnd(4),L=[a,b,c,d],contacts=[];
   for(let j=0;j<r;j++){let v=L.splice(rnd(L.length),1)[0];W.add(v);contacts.push(v)}
   Q.push({V,a,b,contacts});if(r<2)low.push(i)
 }
 for(let v=5*k;v<n;v++)W.add(v);
 for(let u of ports){for(let v of ports)if(u<v&&owner.get(u)!==owner.get(v)&&rnd(10)===0)edge(u,v);
   if(rnd(2))edge(u,5*k+rnd(10))}
 // only ports have exterior edges
 for(let [v,i] of owner)if(!ports.has(v))ok([...A[v]].every(w=>owner.get(w)===i),"full interior");
 let removed=new Set(low.flatMap(i=>Q[i].contacts)),target=new Set([...W].filter(v=>!removed.has(v)));
 let sz=2*n+low.length+2,S=sz-2,T=sz-1,F=Array.from({length:sz},()=>[]);
 function arc(a,b,c,type,data){let e={v:b,rev:F[b].length,cap:c,orig:c,type,data},f={v:a,rev:F[a].length,cap:0,orig:0};F[a].push(e);F[b].push(f)}
 for(let u=0;u<n;u++)if(!removed.has(u)){arc(2*u,2*u+1,1,"site",u);if(!target.has(u))for(let v of A[u])if(!removed.has(v))arc(2*u+1,2*v,n+1);if(target.has(u))arc(2*u+1,T,n+1)}
 low.forEach((i,j)=>{let q=2*n+j;arc(S,q,2-Q[i].contacts.length,"source",i);for(let v of Q[i].V)if(!removed.has(v))arc(q,2*v,n+1)})
 function bfs(pos){let P=[S],pr=new Map([[S,null]]);for(let i=0;i<P.length;i++){let u=P[i];for(let j=0;j<F[u].length;j++){let e=F[u][j];if((pos?e.orig-e.cap>0:e.cap>0)&&e.orig>=0&&!pr.has(e.v)){if(pos&&!e.orig)continue;P.push(e.v);pr.set(e.v,[u,j])}}}return pr}
 let flow=0,p;
 while((p=bfs(false)).has(T)){for(let v=T;v!==S;){let [u,j]=p.get(v),e=F[u][j];e.cap--;F[v][e.rev].cap++;v=u}flow++}
 let bank=[],served=new Map,occupied=new Set;
 for(let j=0;j<flow;j++){let pr=bfs(true);ok(pr.has(T),"positive flow path");let V=[],i=-1;
   for(let v=T;v!==S;){let [u,j]=pr.get(v),e=F[u][j];e.cap++;if(e.type==="site")V.push(e.data);if(e.type==="source")i=e.data;v=u}
   V.reverse();ok(i>=0&&owner.get(V[0])===i&&target.has(V.at(-1)),"body access ends");V.forEach(v=>{ok(!occupied.has(v),"globally private");occupied.add(v)});
   served.set(i,(served.get(i)||0)+1);bank.push({i,V});paths++;
 }
 let lows=new Set(low),conf=Array.from({length:k},()=>new Set),incoming=new Map,directs=new Map;
 let unserved=low.filter(i=>(served.get(i)||0)<2-Q[i].contacts.length).length;
 let Fserved=new Set(low.filter(i=>(served.get(i)||0)===2-Q[i].contacts.length));
 for(let {i,V} of bank){
   let last=0;for(let j=0;j<V.length;j++)if(owner.get(V[j])===i)last=j;
   let P=V.slice(last);ok(ports.has(P[0])&&owner.get(P[0])===i,"actual exit port");
   if(!directs.has(i))directs.set(i,[]);directs.get(i).push(P);
   if(!Fserved.has(i))continue;
   let other=new Set(P.map(v=>owner.get(v)).filter(j=>j!==undefined&&j!==i&&Fserved.has(j)));
   for(let j of other){ok(Q[j].contacts.length===1,"zero contact fully served has both ports");ok(!incoming.has(j),"one remaining port of served singleton");incoming.set(j,i);conf[i].add(j);conf[j].add(i);cross++}
 }
 let U=new Set(Fserved),order=[];while(U.size){let v=[...U].find(v=>[...conf[v]].filter(w=>U.has(w)).length<=2);ok(v!==undefined,"pseudoforest 2-degenerate");order.push(v);U.delete(v)}
 let colors=new Map;for(let v of order.reverse()){let a=new Set([...conf[v]].filter(w=>colors.has(w)).map(w=>colors.get(w)));colors.set(v,[0,1,2].find(c=>!a.has(c)))}
 let chosen=[0,1,2].map(c=>[...Fserved].filter(i=>colors.get(i)===c)).sort((a,b)=>b.length-a.length)[0];
 ok(chosen.length*3>=Fserved.size,"one third private bodies");
 let bankMenu=[];
 function pair(i,a,b){let P=allPaths(A,a,b,Q[i].V);for(let x of P)for(let y of P)if(Math.abs(x.length-y.length)===1||Math.abs(x.length-y.length)===2)return [x,y];throw Error("small synthetic unit change")}
 function cat(...a){let P=[];for(let w of a){if(P.length){ok(P.at(-1)===w[0],"join");P.push(...w.slice(1))}else P=w.slice()}return P}
 for(let i of chosen){
   let P=directs.get(i),out=[];
   if(P.length===2){let [a,b]=P;for(let r of pair(i,a[0],b[0]))out.push(cat(a.slice().reverse(),r,b))}
   else{let a=P[0],w=Q[i].contacts[0];ok(w!==a[0],"reserved old contact");for(let r of pair(i,w,a[0]))out.push(cat(r,a))}
   bankMenu.push(out);full++;menus++;
 }
 for(let choose=0;choose<2;choose++){let U=new Set;for(let pair of bankMenu){let P=pair[choose];ok(W.has(P[0])&&W.has(P.at(-1)),"rim tips");
 for(let [j,v] of P.entries()){ok(!U.has(v),"clean simultaneous paths");U.add(v);if(j>0&&j+1<P.length)ok(!W.has(v),"no hidden rim");if(j+1<P.length)ok(A[v].has(P[j+1]),"true edge")}}}
 // Separate high-contact bank. Mark only contacts actually in the pair.
 let high=Q.map((q,i)=>q.contacts.length>=2?i:-1).filter(i=>i>=0),HM=[],remove=new Set;
 for(let i of high){let [u,v]=Q[i].contacts,P=pair(i,u,v);HM.push(P);for(let path of P)for(let w of path.slice(1,-1))if(W.has(w))remove.add(w);highMenus++}
 for(let j=0;j<2;j++){let Z=new Set;for(let P of HM){let C=P[j];for(let [k,v] of C.entries()){ok(!Z.has(v),"high bank private");Z.add(v);if(k>0&&k+1<C.length)ok(!W.has(v)||remove.has(v),"exact holes");if(k+1<C.length)ok(A[v].has(C[k+1]),"actual route")}}}
 holes+=remove.size;fixtures++;
}
console.log("Full two-port synthetic flow fixtures "+fixtures+"; "+paths+" original accesses, "+cross+" crossed paths; "+full+" directly served bodies and "+menus+" genuine 1/2-change menus.");
console.log("Separate high-contact support menus "+highMenus+"; marked actual nonendpoint contact holes "+holes+".");
// Independent intrinsic census of the density shortcut counterexamples.
function countCycles(A){let lengths=new Set,ct={};for(let s=0;s<A.length;s++){let P=[s],Z=new Set(P);function rec(u){for(let v of A[u]){if(v===s){if(P.length>=3&&P[1]<P.at(-1)){lengths.add(P.length);ct[P.length]=(ct[P.length]||0)+1}}else if(v>s&&!Z.has(v)){Z.add(v);P.push(v);rec(v);P.pop();Z.delete(v)}}}rec(s)}return {lengths:[...lengths].sort((a,b)=>a-b),ct}}
function graph(n,es){let A=Array.from({length:n},()=>new Set);for(let [a,b] of es){A[a].add(b);A[b].add(a)}return A}
function eight(type){let E=[[0,1],[1,2],[2,0],[3,4],[4,0],[3,5],[5,1],[3,6],[6,2],[6,7],[7,type==="z"?3:2]];return graph(8,E)}
for(let type of ["z","c"]){let A=eight(type),c=countCycles(A);ok(c.lengths.join()==="3,5,6,7","eight cycles");ok(A.reduce((s,a)=>s+a.size,0)-3*(A.length-1)===1,"eight surplus")}
for(let k of [4,6,9]){let E=[];for(let j=0;j<k;j++){let [q,p,a,b,c,r,s]=Array.from({length:7},(_,i)=>2+7*j+i);E.push([0,q],[q,p],[p,1],[a,b],[b,c],[c,a],[p,a],[1,r],[r,b],[1,s],[s,c])}
 let A=graph(7*k+2,E),C=countCycles(A);ok(C.lengths.join()==="3,5,6,9,10,12,13,14","bouquet cycles");ok(2*E.length-3*(A.length-1)===k-3,"bouquet surplus");ok(A[0].size===k&&A[1].size===3*k&&!A[0].has(1),"separate highs");
}
console.log("Density countermodel independent cycle/edge replay: both 8-site cases and k=4,6,9 two-hub families.");
