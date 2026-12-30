// Pass 515: independent finite topology and grouped Menger controls.
// Synthetic inputs need not be dyadic-free and do not verify inherited pricing.
let seed=0xc515cafe;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>7)%n}
function ok(x,s){if(!x)throw Error(s)}
function graph(n){return Array.from({length:n},()=>new Set())}
function add(A,u,v){if(u!==v){A[u].add(v);A[v].add(u)}}
function key(u,v){return u<v?u+","+v:v+","+u}
function route(A,s,t,del=new Set()){
 if(del.has(s)||del.has(t))return null;
 let Q=[s],prev=new Map([[s,-1]]);
 for(let i=0;i<Q.length;i++){let u=Q[i];if(u===t){let P=[];for(let v=u;v!==-1;v=prev.get(v))P.push(v);return P.reverse()}
 for(let v of A[u])if(!del.has(v)&&!prev.has(v)){prev.set(v,u);Q.push(v)}}
 return null
}
function blocks(A,H){
 let n=A.length,disc=Array(n).fill(0),low=Array(n).fill(0),E=[],B=[],tm=0;
 function rec(u,p){disc[u]=low[u]=++tm;for(let v of A[u]){
 if(H.has(v)||v===p)continue;if(!disc[v]){E.push([u,v]);rec(v,u);low[u]=Math.min(low[u],low[v]);if(low[v]>=disc[u]){let z=new Set;while(true){let [a,b]=E.pop();z.add(a);z.add(b);if(a===u&&b===v)break}B.push([...z])}}
 else if(disc[v]<disc[u]){low[u]=Math.min(low[u],disc[v]);E.push([u,v])}}}
 for(let i=0;i<n;i++)if(!H.has(i)&&!disc[i])rec(i,-1);
 let T=graph(n+B.length);B.forEach((bs,j)=>bs.forEach(i=>add(T,i,n+j)));return {T,B}
}
let localN=0,chains=0,rep=0,branch=0;
for(let trial=0;trial<1600;trial++){
 let sizes=[12+rnd(19),8+rnd(13)],n=sizes[0]+sizes[1]+10,A=graph(n),cycs=[],base=0;
 for(let z of sizes){let C=Array.from({length:z},(_,i)=>base+i);cycs.push(C);for(let j=0;j<z;j++)add(A,C[j],C[(j+1)%z]);
 // local chords yield nonbridge blocks separated by long unit chains
 for(let j=0;j+2<z;j++)if(rnd(5)===0)add(A,C[j],C[j+2]);base+=z}
 for(let i=base;i<n;i++){let u=rnd(base);add(A,i,u);if(rnd(2))add(A,i,(u+1)%base);if(rnd(4)===0)add(A,i,rnd(base))}
 if(rnd(2)){add(A,rnd(sizes[0]),sizes[0]+rnd(sizes[1]));if(rnd(2))add(A,rnd(sizes[0]),sizes[0]+rnd(sizes[1]))}
 let H=new Set;for(let C of cycs){H.add(C[rnd(C.length)]);if(rnd(3)===0)H.add(C[rnd(C.length)])}for(let i=base;i<n;i++)if(rnd(6)===0)H.add(i);
 let segs=[];
 for(let [ci,C] of cycs.entries()){
 let s=C.findIndex(v=>H.has(v)),P=[];for(let j=1;j<=C.length;j++){let v=C[(s+j)%C.length];if(H.has(v)){if(P.length)segs.push({ci,P});P=[]}else P.push(v)}
 }
 let {T,B}=blocks(A,H),filled=graph(T.length),ends=new Set,owner=new Map;
 for(let [pi,o] of segs.entries()){let P=o.P,s=P[0],t=P.at(-1);ends.add(s);ends.add(t);let I=route(T,s,t);ok(I,"incidence route");
 for(let j=0;j+1<I.length;j++)add(filled,I[j],I[j+1]);for(let u of I)if(u>=n){if(!owner.has(u))owner.set(u,new Set);owner.get(u).add(pi)}
 }
 let marks=[...ends]; // fill each touched tree to the minimal subtree containing endpoints
 for(let i=0;i<marks.length;i++)for(let j=i+1;j<marks.length;j++){let P=route(T,marks[i],marks[j]);if(P)for(let k=0;k+1<P.length;k++)add(filled,P[k],P[k+1])}
 let U=new Set([...H,...ends]);
 for(let i=0;i<n;i++)if(filled[i].size>0&&filled[i].size!==2)U.add(i);
 for(let i=n;i<T.length;i++)if(filled[i].size>=3){branch++;for(let v of filled[i])U.add(v)}
 ok(U.size<=H.size+20*segs.length,"mark budget");
 let seen=new Set,mid=[],Cset=new Set(cycs.flat());
 for(let v of U){if(v>=n||H.has(v))continue;for(let u of filled[v]){if(u<n||filled[u].size!==2||seen.has(key(v,u)))continue;
 let chain=[v,u],last=v,at=u;
 while(!U.has(at)){let V=[...filled[at]].filter(w=>w!==last);ok(V.length===1,"degree two tract");last=at;at=V[0];chain.push(at)}
 for(let j=0;j+1<chain.length;j++)seen.add(key(chain[j],chain[j+1]));
 let centers=chain.filter(i=>i>=n),active=centers.filter(i=>owner.has(i));
 if(!active.length)continue;
 let pi=[...owner.get(active[0])][0];ok(active.length===centers.length&&active.every(c=>owner.get(c).size===1&&owner.get(c).has(pi)),"entire tract owner");
 if(centers.length<3)continue;
 let s=chain[2],t=chain.at(-3),P=segs[pi].P,a=P.indexOf(s),b=P.indexOf(t);
 ok(a>=0&&b>=0&&a!==b&&!U.has(s)&&!U.has(t),"actual middle contacts");
 if(a>b){[a,b]=[b,a];[s,t]=[t,s]}
 let old=P.slice(a,b+1),q=route(A,s,t,U);ok(q,"new real middle");
 let oldSet=new Set(old);ok(q.every(v=>!Cset.has(v)||oldSet.has(v)),"replacement misses other source cycle sites");
 // the other retained middle must lie in a distinct component of G-U
 for(let m of mid)ok(!route(A,s,m.s,U),"different middle components");
 mid.push({s,t,ci:segs[pi].ci,old,q});chains++;rep++;
 }
 }
 let newC=cycs.map(C=>C.slice());
 // rotate each cycle to a protected vertex, then replace without wrap ambiguity
 for(let [ci,C] of newC.entries()){let k=C.findIndex(v=>H.has(v));newC[ci]=C.slice(k).concat(C.slice(0,k))}
 for(let m of mid){let C=newC[m.ci],i=C.indexOf(m.s),j=C.indexOf(m.t);ok(i>=0&&j>i,"ordered cycle transit");C.splice(i,j-i+1,...m.q)}
 let union=newC.flat();ok(new Set(union).size===union.length,"simultaneous simple disjoint source cycles");
 for(let C of newC)for(let j=0;j<C.length;j++)ok(A[C[j]].has(C[(j+1)%C.length]),"real edge");
 localN++;
}
// Grouped vertex-capacitated Menger theorem and real separator translation.
let flows=0,paths=0,cutBins=0,overlap=0;
for(let trial=0;trial<1600;trial++){
 let n=10+rnd(24),A=graph(n);
 for(let i=0;i<n-1;i++)if(rnd(5)!==0)add(A,i,i+1);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(12)===0)add(A,i,j);
 let X=new Set,C=[],W=[];
 for(let i=0;i<n;i++){if(rnd(9)===0)X.add(i);else{if(rnd(3)===0)C.push(i);if(rnd(3)===0)W.push(i)}}
 let U=1+rnd(5),groups=(P)=>{let ans=[];for(let i=0;i<P.length;i+=U)ans.push(P.slice(i,i+U));return ans};
 let cg=groups(C),wg=groups(W),CS=new Set(C),WS=new Set(W);
 let sz=2*n+cg.length+wg.length+2,src=sz-2,snk=sz-1,adj=Array.from({length:sz},()=>[]),record=[],INF=n+1;
 function arc(a,b,c,type,data){let e={v:b,rev:adj[b].length,cap:c,orig:c,type,data},f={v:a,rev:adj[a].length,cap:0,orig:0};adj[a].push(e);adj[b].push(f);if(type)record.push({a,e})}
 for(let v=0;v<n;v++)if(!X.has(v)){arc(2*v,2*v+1,1,"v",v);
 for(let w of A[v])if(!X.has(w)&&!WS.has(v)&&!CS.has(w))arc(2*v+1,2*w,INF)}
 cg.forEach((G,i)=>{let q=2*n+i;arc(src,q,1,"c",G);for(let v of G)arc(q,2*v,INF)})
 wg.forEach((G,i)=>{let q=2*n+cg.length+i;arc(q,snk,1,"w",G);for(let v of G)arc(2*v+1,q,INF)})
 function search(){let Q=[src],pr=new Map([[src,null]]);for(let i=0;i<Q.length;i++){let a=Q[i];for(let j=0;j<adj[a].length;j++){let e=adj[a][j];if(e.cap&&!pr.has(e.v)){pr.set(e.v,[a,j]);Q.push(e.v)}}}return pr}
 let f=0,pr;while((pr=search()).has(snk)){for(let v=snk;v!==src;){let [a,j]=pr.get(v),e=adj[a][j];e.cap--;adj[v][e.rev].cap++;v=a}f++}
 let H=new Set(X),cut=0;
 for(let a of pr.keys())for(let e of adj[a])if(e.orig>0&&!pr.has(e.v)){ok(e.orig===1&&e.type,"finite cut arc");cut++;if(e.type==="v")H.add(e.data);else {cutBins++;for(let v of e.data)H.add(v)}}
 ok(cut===f&&H.size<=X.size+U*f,"translated cut size");
 for(let a of C)if(!H.has(a))for(let b of W)if(!H.has(b))ok(!route(A,a,b,H),"actual component separates all surviving tips");
 let occupied=new Set(),usedC=new Set(),usedW=new Set(),qpaths=0;
 // Extract positive-flow paths, with cycles ignored by first reached path.
 for(let it=0;it<f;it++){
 let Q=[src],par=new Map([[src,null]]);
 for(let i=0;i<Q.length&&!par.has(snk);i++){let a=Q[i];for(let j=0;j<adj[a].length;j++){let e=adj[a][j];if(e.orig>0&&e.orig-e.cap>0&&!par.has(e.v)){Q.push(e.v);par.set(e.v,[a,j])}}}
 ok(par.has(snk),"positive path");let vs=[];
 for(let v=snk;v!==src;){let [a,j]=par.get(v),e=adj[a][j];e.cap++;if(e.type==="v")vs.push(e.data);if(e.type==="c"){ok(!usedC.has(e.data),"source capacity");usedC.add(e.data)}if(e.type==="w"){ok(!usedW.has(e.data),"target capacity");usedW.add(e.data)}v=a}
 vs.reverse();ok(vs.length>0&&CS.has(vs[0])&&WS.has(vs.at(-1)),"actual terminal path");
 if(vs.length===1)overlap++;
 for(let j=0;j<vs.length;j++){let v=vs[j];ok(!occupied.has(v)&&!X.has(v),"private physical vertices");occupied.add(v);if(j>0)ok(A[vs[j-1]].has(v),"actual edge");if(j>0&&j+1<vs.length)ok(!CS.has(v)&&!WS.has(v),"first/last hit")}
 qpaths++;
 }
 ok(qpaths===f,"all paths extracted");paths+=f;flows++;
}
console.log("Local cycle-forest fixtures "+localN+"; priced private middles "+chains+"; simultaneous replacements "+rep+"; branching centers "+branch+".");
console.log("Grouped Menger fixtures "+flows+"; extracted vertex-disjoint paths "+paths+"; cut bins "+cutBins+"; trivial intersections "+overlap+".");

let quotaFlows=0,quotaPaths=0,omittedGroups=0,quotaIntersect=0;
for(let trial=0;trial<1000;trial++){
 let n=10+rnd(24),A=graph(n);
 for(let i=0;i<n-1;i++)if(rnd(5)!==0)add(A,i,i+1);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(12)===0)add(A,i,j);
 let X=new Set,C=[],W=[];
 for(let i=0;i<n;i++){if(rnd(9)===0)X.add(i);else{if(rnd(3)===0)C.push(i);if(rnd(3)===0)W.push(i)}}
 let U=1+rnd(5),groups=(P)=>{let ans=[];for(let i=0;i<P.length;i+=U)ans.push(P.slice(i,i+U));return ans};
 let cg=groups(C),wg=groups(W),CS=new Set(C),WS=new Set(W);
 let sz=2*n+cg.length+wg.length+2,src=sz-2,snk=sz-1,adj=Array.from({length:sz},()=>[]),record=[],INF=n+1;
 function arc(a,b,c,type,data){let e={v:b,rev:adj[b].length,cap:c,orig:c,type,data},f={v:a,rev:adj[a].length,cap:0,orig:0};adj[a].push(e);adj[b].push(f);if(type)record.push({a,e})}
 for(let v=0;v<n;v++)if(!X.has(v)){arc(2*v,2*v+1,1,"v",v);
 for(let w of A[v])if(!X.has(w)&&!WS.has(v))arc(2*v+1,2*w,INF)}
 cg.forEach((G,i)=>{let q=2*n+i;arc(src,q,2,"c",G);for(let v of G)arc(q,2*v,INF)})
 wg.forEach((G,i)=>{let q=2*n+cg.length+i;arc(q,snk,1,"w",G);for(let v of G)arc(2*v+1,q,INF)})
 function search(){let Q=[src],pr=new Map([[src,null]]);for(let i=0;i<Q.length;i++){let a=Q[i];for(let j=0;j<adj[a].length;j++){let e=adj[a][j];if(e.cap&&!pr.has(e.v)){pr.set(e.v,[a,j]);Q.push(e.v)}}}return pr}
 let f=0,pr;while((pr=search()).has(snk)){for(let v=snk;v!==src;){let [a,j]=pr.get(v),e=adj[a][j];e.cap--;adj[v][e.rev].cap++;v=a}f++}
 let H=new Set(X),cut=0,k0=0,removedC=new Set;
 for(let a of pr.keys())for(let e of adj[a])if(e.orig>0&&!pr.has(e.v)){ok(e.type&&e.orig===(e.type==="c"?2:1),"quota finite arc");cut+=e.orig;if(e.type==="v")H.add(e.data);else if(e.type==="c"){k0++;for(let v of e.data)removedC.add(v)}else for(let v of e.data)H.add(v)}
 ok(cut===f&&H.size<=X.size+U*(f-2*k0),"translated cut size");
 for(let a of C)if(!H.has(a)&&!removedC.has(a))for(let b of W)if(!H.has(b))ok(!route(A,a,b,H),"actual component separates all surviving tips");
 omittedGroups+=k0;let occupied=new Set(),usedC=new Map(),usedW=new Set(),qpaths=0;
 // Extract positive-flow paths, with cycles ignored by first reached path.
 for(let it=0;it<f;it++){
 let Q=[src],par=new Map([[src,null]]);
 for(let i=0;i<Q.length&&!par.has(snk);i++){let a=Q[i];for(let j=0;j<adj[a].length;j++){let e=adj[a][j];if(e.orig>0&&e.orig-e.cap>0&&!par.has(e.v)){Q.push(e.v);par.set(e.v,[a,j])}}}
 ok(par.has(snk),"positive path");let vs=[];
 for(let v=snk;v!==src;){let [a,j]=par.get(v),e=adj[a][j];e.cap++;if(e.type==="v")vs.push(e.data);if(e.type==="c"){usedC.set(e.data,(usedC.get(e.data)||0)+1);ok(usedC.get(e.data)<=2,"quota source capacity")}if(e.type==="w"){ok(!usedW.has(e.data),"target capacity");usedW.add(e.data)}v=a}
 vs.reverse();ok(vs.length>0&&CS.has(vs[0])&&WS.has(vs.at(-1)),"actual terminal path");
 if(vs.length===1)quotaIntersect++;
 for(let j=0;j<vs.length;j++){let v=vs[j];ok(!occupied.has(v)&&!X.has(v),"private physical vertices");occupied.add(v);if(j>0)ok(A[vs[j-1]].has(v),"actual edge");if(j>0&&j+1<vs.length)ok(!WS.has(v),"first target hit")}
 qpaths++;
 }
 ok(qpaths===f,"all paths extracted");quotaPaths+=f;quotaFlows++;
}

console.log("Whole-source quota flow fixtures "+quotaFlows+"; extracted paths "+quotaPaths+"; omitted source groups "+omittedGroups+"; trivial target contacts "+quotaIntersect+".");
