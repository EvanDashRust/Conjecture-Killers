function portKit(max=4,target=[4,8,16,32]){
 const K=p=>p.map(([i,j])=>[Math.min(i,j),Math.max(i,j)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";"),patterns=[],indices=[],perms=[],remap=[];
 for(let d=0;d<=max;d++){let P=[];for(let m=0;m<1<<d;m++){let S=Array.from({length:d},(_,i)=>i).filter(i=>m>>i&1);if(S.length%2)continue;function match(L,p){if(!L.length){P.push(p);return}let u=L[0];for(let j=1;j<L.length;j++)match(L.slice(1).filter((_,i)=>i!==j-1),[...p,[u,L[j]]])}match(S,[])}P.sort((a,b)=>a.length-b.length||K(a).localeCompare(K(b)));patterns[d]=P;indices[d]=new Map(P.map((p,i)=>[K(p),i]));let Q=[];function rec(p,left){if(!left.length){Q.push(p);return}for(let v of left)rec([...p,v],left.filter(x=>x!==v))}rec([],Array.from({length:d},(_,i)=>i));perms[d]=Q;remap[d]=Q.map(p=>P.map(M=>indices[d].get(K(M.map(([i,j])=>[p[i],p[j]])))))}
 function norm(g){let M=new Map;return g.map(x=>{if(!M.has(x))M.set(x,M.size);return M.get(x)})}

 const sigCache=Array.from({length:max+1},()=>new Map);function sigMask(m,r){if(!r)return 1;let C=sigCache[r],v=C.get(m);if(v!==undefined)return v;v=0;for(let l=0;l<32;l++)if(m>>>l&1)for(let t of target){let x=t-l-2*r;if(x>=0&&x<32)v|=1<<x}v>>>=0;C.set(m,v);return v}
 function signature(o){return o.W||o.V.map((m,i)=>sigMask(m,patterns[o.g.length][i].length))}
 function permute(o,i){let d=o.g.length,p=perms[d][i],W=signature(o);return{g:norm(p.map(j=>o.g[j])),V:remap[d][i].map(j=>o.V[j]),W:remap[d][i].map(j=>W[j]),p}}
 function key(o){return o.g.join(",")+"|"+signature(o).join(",")}
 function canon(o){let best=null;for(let i=0;i<perms[o.g.length].length;i++){let q=permute(o,i),k=key(q);if(!best||k<best.key)best={...q,key:k}}return best}
 function fromCatalogue(o){let g=o.caps.flatMap((c,i)=>Array(c).fill(i)),d=g.length,V=patterns[d].map(p=>p.length===0?1:p.length===1?o.masks[g[p[0][0]]][g[p[0][1]]]:o.four[indices[4].get(K(p))-7]);return {g,V,id:o.id,n:o.min}}
 function variants(o,a,mode){let d=o.g.length,M=new Map;for(let i=0;i<perms[d].length;i++){let p=perms[d][i];if(mode==="A"&&p.slice(0,a).some((v,j)=>j&&p[j-1]>v)||p.slice(a).some((v,j)=>j&&p[a+j-1]>v))continue;let q=permute(o,i),k=key(q);if(!M.has(k))M.set(k,q)}return [...M.values()]}
 const limit=Math.max(...target),limitMask=limit===32?0xffffffff:(1<<limit)-1;let T=new Map;function tables(d,e,a){let k=[d,e,a].join(","),q=T.get(k);if(q)return q;let p=d+e-2*a;if(p>max||p<0)throw Error("bad parent");let comp=[],cycles=[];
 for(let i=0;i<patterns[d].length;i++)for(let j=0;j<patterns[e].length;j++){let X=patterns[d][i],Y=patterns[e][j],A=X.flat().filter(u=>u<a),B=Y.flat().filter(u=>u<a);if(A.length!==B.length||A.some(u=>!B.includes(u)))continue;
 let G=Array.from({length:d+e},()=>[]);for(let [u,v] of [...X,...Y.map(([u,v])=>[d+u,d+v]),...A.map(u=>[u,d+u])]){G[u].push(v);G[v].push(u)}let seen=new Set,ended=[],cyc=0,components=0;function parent(u){return u<d?u-a:d-a+u-d-a}
 for(let u=0;u<G.length;u++)if(G[u].length&&!seen.has(u)){let Q=[u],ends=[];seen.add(u);components++;for(let k=0;k<Q.length;k++){let v=Q[k];if(G[v].length===1)ends.push(v);for(let w of G[v])if(!seen.has(w)){seen.add(w);Q.push(w)}}if(!ends.length)cyc++;else if(ends.length===2)ended.push(ends.map(parent));else throw Error("bad degree")}
 if(cyc){if(cyc===1&&components===1)cycles.push({i,j,edges:A.length});continue}
 let k=indices[p].get(K(ended));if(k===undefined)throw Error("bad matching");comp.push({i,j,k,edges:A.length})
 }q={comp,cycles,p};T.set(k,q);return q}
 let badCache=new Map;function bad(x,k){let key=x*(max+1)+k,t=badCache.get(key);if(t!==undefined)return t;t=0;for(let i=0;i<32;i++)if(x>>>i&1)for(let d of target){let j=d-k-i;if(j>=0&&j<32)t|=1<<j}badCache.set(key,t);return t}
 function sum(x,y,k){let t=0;for(let i=0;i<32;i++)if((x>>>i&1)&&i+k<32)t|=y<<(i+k);return (t&limitMask)>>>0}
 function join(A,B,a){let d=A.g.length,e=B.g.length,Q=tables(d,e,a);for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if(A.g[i]===A.g[j]&&B.g[i]===B.g[j])return {kind:"duplicate"};
 for(let r of Q.cycles)if(bad(A.V[r.i],r.edges)&B.V[r.j])return{kind:"cycle"};
 let g=norm([...A.g.slice(a),...B.g.slice(a).map(u=>100+u)]),V=Array(patterns[Q.p].length).fill(0);for(let r of Q.comp)V[r.k]=(V[r.k]|sum(A.V[r.i],B.V[r.j],r.edges))>>>0;
 return {kind:"profile",g,V}
 }
 function subset(Q,P){if(Q.g.length!==P.g.length)return false;for(let i=0;i<Q.g.length;i++)for(let j=i+1;j<Q.g.length;j++)if(Q.g[i]===Q.g[j]&&P.g[i]!==P.g[j])return false;return signature(Q).every((m,i)=>(m&~signature(P)[i])===0)}
 return {patterns,perms,remap,canon,permute,variants,key,fromCatalogue,tables,join,subset,signature}
}
function makeCoverIndex(K,max,opts={}){
 const data=Array.from({length:max+1},(_,d)=>{let order=K.patterns[d].map((p,i)=>({p,i})).filter(x=>x.p.length===1||x.p.length===2&&x.i%3===0).map(x=>x.i);return{order,maps:order.map(()=>new Map),ids:[],perms:[],weights:[],roots:[]}}),stateMap=new Map,
 pc=x=>{let n=0;for(;x;x&=x-1)n++;return n},weight=o=>K.signature(o).reduce((a,m)=>a+pc(m),0),roots=o=>new Set(o.g).size,stats={queries:0,postings:0,variantChecks:0,indexedVariants:0,indexedStates:0};
 function add(o){let d=o.g.length,L=data[d],M=new Set,W=K.signature(o),w=weight(o),r=roots(o);stateMap.set(o.id,o);
 for(let pi=0;pi<K.perms[d].length;pi++){let q=K.permute(o,pi),key=K.key(q);if(M.has(key))continue;M.add(key);let id=L.ids.length;L.ids.push(o.id);L.perms.push(pi);L.weights.push(w);L.roots.push(r);L.order.forEach((i,j)=>{let m=W[K.remap[d][pi][i]],a=L.maps[j].get(m);if(!a){a=[];L.maps[j].set(m,a)}a.push(id)})}
 stats.indexedStates++;stats.indexedVariants+=M.size;
 }
 function allowed(map,m,countOnly=false,bound=Infinity){let out=[],n=0,bits=pc(m),keys=map.size;if(2**bits<keys){let s=m>>>0;for(;;){let a=map.get(s);if(a){n+=a.length;if(!countOnly)out.push(a);if(n>=bound&&countOnly)return n}if(!s)break;s=((s-1)&m)>>>0}}else{for(let [u,a] of map)if((u&~m)===0){n+=a.length;if(!countOnly)out.push(a);if(n>=bound&&countOnly)return n}}return countOnly?n:out}
 function cover(o,ignore=null){stats.queries++;let d=o.g.length,L=data[d];if(!L.ids.length)return null;let W=K.signature(o),w=weight(o),r=roots(o),best=Infinity,jbest=-1;
 for(let j=0;j<L.order.length;j++){let n=allowed(L.maps[j],W[L.order[j]],true,best);if(n<best){best=n;jbest=j;if(!best)return null}}
 let order=Array.from({length:W.length-1},(_,i)=>i+1).sort((a,b)=>pc(W[a])-pc(W[b]));
 for(let list of allowed(L.maps[jbest],W[L.order[jbest]]))for(let id of list){stats.postings++;if(L.ids[id]===ignore||L.weights[id]>w||L.roots[id]<r)continue;stats.variantChecks++;let q=stateMap.get(L.ids[id]),pi=L.perms[id],R=K.remap[d][pi],P=K.perms[d][pi],U=K.signature(q),ok=true;for(let i of order)if(U[R[i]]&~W[i]){ok=false;break}if(!ok)continue;for(let i=0;i<d&&ok;i++)for(let j=i+1;j<d;j++)if(q.g[P[i]]===q.g[P[j]]&&o.g[i]!==o.g[j])ok=false;if(ok)return{id:q.id,p:P}}
 return null}
 return{add,cover,stats,weight,roots}
}
function signatureInvariant(K,target,mins){
 const subset=(a,b)=>(a&~b)===0,pc=x=>{let n=0;for(;x;x&=x-1)n++;return n},cache=new Map;
 function fit(A,B,compat=subset){let mask=0;function visit(i){if(i===A.length)return true;for(let j=0;j<B.length;j++)if(!(mask>>j&1)&&compat(A[i],B[j])){mask|=1<<j;if(visit(i+1))return true;mask&=~(1<<j)}return false}return visit(0)}
 const PIndex=[];for(let d=0;d<=5;d++){let P=Array.from({length:d},()=>Array(d));K.patterns[d].forEach((p,i)=>{if(p.length===1){let[u,v]=p[0];P[u][v]=P[v][u]=i}});PIndex[d]=P}
 function vectors(o,raw=false){let d=o.g.length,a=d===5?3:2,P=PIndex[d],V=raw?o.V:K.signature(o),L=[];
 for(let m=0;m<1<<d;m++)if(pc(m)===a){let q=[];for(let i=0;i<d;i++)if(m>>i&1)for(let j=i+1;j<d;j++)if(m>>j&1)q.push(V[P[i][j]]);L.push(q.sort((a,b)=>a-b))}return L}
 function pairsRaw(o){let d=o.g.length,P=PIndex[d],L=[];for(let i=0;i<d;i++)for(let j=i+1;j<d;j++)L.push(o.V[P[i][j]]);return L}
 function classify(o){let d=o.g.length;if(![3,4,5].includes(d))return{valid:false,terminal:false,reason:"cut size"};let P=vectors(o),raw=d===5?vectors(o,true):null,pr=d===5?pairsRaw(o):null,key=d+"|"+P.map(q=>q.join(",")).sort().join(";")+"|"+(raw?raw.map(q=>q.join(",")).sort().join(";")+"|"+pr.slice().sort((a,b)=>a-b).join(","):"");let z=cache.get(key);if(z)return z;
 if(d<=4){let valid=P.every(([m])=>mins[d].some(q=>subset(q,m)));z={valid,terminal:false};cache.set(key,z);return z}
 let valid=P.every(q=>mins[5].some(x=>fit(x,q)));if(!valid){z={valid:false,terminal:false};cache.set(key,z);return z}
 let term=pr.every(m=>[...mins[3],...mins[4]].every(y=>!!(m&y)))&&raw.every(t=>mins[5].every(q=>!fit(t,q,(x,y)=>!(x&y))));
 z={valid:true,terminal:term};cache.set(key,z);return z
 }

 function extend(o){let d=o.g.length;if(![3,4,5].includes(d))return{changed:false,added:[]};let added=[];for(let q of vectors(o)){if(d<5){let x=q[0];if(mins[d].some(y=>subset(y,x)))continue;mins[d]=mins[d].filter(y=>!subset(x,y));mins[d].push(x);added.push({d,q:x})}else{if(mins[5].some(y=>fit(y,q)))continue;mins[5]=mins[5].filter(y=>!fit(q,y));mins[5].push(q);added.push({d,q})}}if(added.length)cache.clear();return{changed:!!added.length,added}}
 const rawCache=new Map;function blocksAddition(o,add){let key=o.key||o.id,q=rawCache.get(key);if(!q){q={pairs:pairsRaw(o),triples:vectors(o,true)};rawCache.set(key,q)}if(add.d<5)return q.pairs.every(m=>!!(m&add.q));return q.triples.every(t=>!fit(t,add.q,(x,y)=>!(x&y)))}

 return{classify,extend,blocksAddition,mins,cache}
}
function terminalFirstClosure(k,target,opts={},prefix=null,mins=null,safePrefix=0,resumeCursor=safePrefix){
 let K=portKit(k,target),ix=makeCoverIndex(K,k),Q=[],seen=new Map,covered=new Map,variantCache=new Map,metaCache=new Map,deadline=Date.now()+(opts.timeMs||60000);
 let terminalSet=new Set,inv=signatureInvariant(K,target,mins),restartAt=Infinity,cursor=safePrefix,done=new Uint8Array(Math.ceil((opts.cap||15000)*((opts.cap||15000)+1)/16));function pairBit(i,j){return i*(i+1)/2+j}function isDone(i,j){if(i<safePrefix)return true;let b=pairBit(i,j);return !!(done[b>>3]>>(b&7)&1)}function markDone(i,j){let b=pairBit(i,j);done[b>>3]|=1<<(b&7)}
 let stats={deltaChecks:0,pairCutHits:0,pairCutMisses:0,extensions:0,activated:0,restarts:0,terminalRows:0,terminalPairs:0,doneSkips:0,processedPairs:0,terminalDirect:0,extensionLog:[],k,target,prefixStates:prefix?.states.length||0,startExpanded:resumeCursor,expanded:resumeCursor,states:0,pairs:0,pairCuts:0,countRejected:0,allHallRejected:0,variantPairs:0,screenedVariantGroups:0,duplicate:0,cycle:0,accepted:0,new:0,dominated:0,byCut:{},stopped:null,complete:false,zero:null,hallHits:0,hallMisses:0};
 if(prefix){for(let o of prefix.states){Q.push(o);seen.set(o.key,o.id);stats.byCut[o.g.length]=(stats.byCut[o.g.length]||0)+1;let z=inv.classify(o);if(!z.valid)throw Error("prefix invariant mismatch");if(z.terminal)terminalSet.add(o.id);else ix.add(o)}}

 function add(o,origin){let rk=K.key(o),c=covered.get(rk);if(c!==undefined){stats.dominated++;return c}
 let z=inv.classify(o);if(!z.terminal){let old=ix.cover(o);if(old){stats.dominated++;if(covered.size>=150000)covered.clear();covered.set(rk,old.id);return old.id}}
 let p=K.canon(o);if(seen.has(p.key)){stats.dominated++;return seen.get(p.key)}
 let id=Q.length,q={...p,id,tag:"q"+id,origin};Q.push(q);seen.set(p.key,id);stats.byCut[q.g.length]=(stats.byCut[q.g.length]||0)+1;
 z=inv.classify(q);if(!z.valid){if(![3,4,5].includes(q.g.length)){stats.stopped="new smaller-cut profile";stats.violation={id,cut:q.g.length};return id}let oldSizes=Object.values(mins).map(x=>x.length);let delta=inv.extend(q);if(!delta.changed)throw Error("cover extension failed");stats.extensions++;let loss=[];for(let t of terminalSet){stats.deltaChecks++;if(delta.added.some(x=>!inv.blocksAddition(Q[t],x))){terminalSet.delete(t);ix.add(Q[t]);loss.push(t);restartAt=Math.min(restartAt,Math.max(safePrefix,t))}}stats.activated+=loss.length;stats.extensionLog.push({id,oldSizes,newSizes:Object.values(mins).map(x=>x.length),activated:loss.length,first:loss[0]??null});z=inv.classify(q);if(!z.valid)throw Error("invariant not restored")}
 if(z.terminal){terminalSet.add(id);stats.terminalDirect++}else ix.add(q);return id}

 if(!prefix)for(let d=3;d<=k;d++)add({g:Array(d).fill(0),V:K.patterns[d].map(p=>p.length<=1?1:0)},{leaf:d});
 const badCache=new Map;function bad(m){let t=badCache.get(m);if(t!==undefined)return t;t=0;for(let x=0;x<32;x++)if(m>>>x&1)for(let d of target){let y=d-2-x;if(y>=0&&y<32)t|=1<<y}badCache.set(m,t);return t}
 const pairIndex=[];for(let d=0;d<=k;d++){let P=Array.from({length:d},()=>Array(d));K.patterns[d].forEach((p,i)=>{if(p.length===1){let [a,b]=p[0];P[a][b]=P[b][a]=i}});pairIndex[d]=P}
 function rows(o,S){let d=o.g.length,R=[];for(let i=0;i<S.length;i++)for(let j=i+1;j<S.length;j++){let u=S[i],v=S[j];R.push({m:o.V[pairIndex[d][u][v]],same:o.g[u]===o.g[v]})}return R}
 const signatures=[],sigMap=new Map,hallCache=new Map,metaIds=new Map,pairCutCache=new Map;function signature(R){let key=R.map(x=>(bad(x.m)>>>0)*2+Number(x.same)).sort((a,b)=>a-b).join(",");let id=sigMap.get(key);if(id===undefined){id=signatures.length;sigMap.set(key,id);signatures.push(R)}return id}
 function hall(idA,idB){let key=Math.min(idA,idB)*67108864+Math.max(idA,idB),old=hallCache.get(key);if(old!==undefined){stats.hallHits++;return old}stats.hallMisses++;let A=signatures[idA],B=signatures[idB],P=A.map(x=>B.reduce((m,y,j)=>m|(!(x.same&&y.same)&&!(bad(x.m)&y.m)?1<<j:0),0)),ok=!P.some(t=>!t);
 if(ok){let match=new Int8Array(B.length).fill(-1);for(let i=0;i<A.length;i++){let seen=0;function aug(u){for(let m=P[u];m;m&=m-1){let bit=m&-m,j=31-Math.clz32(bit);if(seen&bit)continue;seen|=bit;if(match[j]<0||aug(match[j])){match[j]=u;return true}}return false}if(!aug(i)){ok=false;break}}}
 if(hallCache.size>=1000000)hallCache.clear();hallCache.set(key,ok);return ok}
 let constraints=target.flatMap(t=>Array.from({length:t-1},(_,x)=>[x,t-2-x])).sort((a,b)=>Math.abs(a[0]-a[1])-Math.abs(b[0]-b[1]));
 function meta(o,a){let key=o.id+":"+a,z=metaCache.get(key);if(z)return z;let d=o.g.length,M=new Set,min=new Uint8Array(32).fill(255),minW=new Uint8Array(32).fill(255);
 for(let m=0;m<1<<d;m++)if(m.toString(2).replace(/0/g,"").length===a){let S=Array.from({length:d},(_,i)=>i).filter(i=>m>>i&1),R=rows(o,S),h=new Uint8Array(32),w=new Uint8Array(32);for(let q of R){let z=bad(q.m);for(let l=0;l<32;l++){if(q.m>>>l&1)h[l]++;if(z>>>l&1)w[l]++}}for(let l=0;l<32;l++){min[l]=Math.min(min[l],h[l]);minW[l]=Math.min(minW[l],w[l])}M.add(signature(R))}
 let ids=[...M].sort((a,b)=>a-b),ik=a+":"+ids.join(","),mid=metaIds.get(ik);if(mid===undefined){mid=metaIds.size;metaIds.set(ik,mid)}z={min,minW,ids,mid,order:Array.from({length:32},(_,i)=>i).sort((a,b)=>Math.max(min[b],minW[b])-Math.max(min[a],minW[a]))};metaCache.set(key,z);return z}
 function variants(o,a,mode){let key=o.id+":"+a+":"+mode,z=variantCache.get(key);if(z)return z;let groups=new Map;for(let v of K.variants(o,a,mode)){let id=signature(rows(v,Array.from({length:a},(_,i)=>i))),L=groups.get(id);if(!L){L=[];groups.set(id,L)}L.push(v)}variantCache.set(key,groups);return groups}
 if(prefix&&resumeCursor>safePrefix){for(let i=safePrefix;i<resumeCursor;i++)if(!terminalSet.has(i))for(let j=0;j<=i;j++)if(!terminalSet.has(j))markDone(i,j)}
 outer:for(let i=resumeCursor;i<Q.length;i++){cursor=i;if(Date.now()>deadline){stats.stopped="time cap";break}if(terminalSet.has(i)){stats.terminalRows++;cursor=i+1;continue}let A=Q[i],d=A.g.length;for(let j=0;j<=i;j++){if(Date.now()>deadline){stats.stopped="time cap";break outer}if(terminalSet.has(j)){stats.terminalPairs++;continue}if(isDone(i,j)){stats.doneSkips++;continue}stats.pairs++;let B=Q[j],e=B.g.length;
 for(let a=Math.max(0,Math.ceil((d+e-k)/2));a<=Math.min(d,e);a++){stats.pairCuts++;let MA=meta(A,a),MB=meta(B,a),T=a*(a-1)/2;let reject=false;for(let l of MA.order)if(MA.min[l]+MB.minW[l]>T||MA.minW[l]+MB.min[l]>T){reject=true;break}if(reject){stats.countRejected++;continue}let compat=[];for(let x of MA.ids)for(let y of MB.ids)if(hall(x,y))compat.push([x,y]);if(!compat.length){stats.allHallRejected++;continue}
 let X=variants(A,a,"A"),Y=variants(B,a,"B");for(let [u,v] of compat){let L=X.get(u),M=Y.get(v);if(!L||!M)continue;for(let x of L)for(let z of M){stats.variantPairs++;let p=K.join(x,z,a);if(p.kind==="duplicate"){stats.duplicate++;continue}if(p.kind==="cycle"){stats.cycle++;continue}stats.accepted++;if(!p.g.length){stats.zero={A:i,B:j,a,pA:x.p,pB:z.p};stats.stopped="complete target-free graph";break outer}
 let sz=Q.length;add(p,{A:i,B:j,a,pA:x.p,pB:z.p});if(stats.stopped)break outer;if(Q.length>sz){stats.new++;if(Q.length>(opts.cap||20000)||Q.length-terminalSet.size>(opts.activeCap||8000)){stats.stopped="state cap";break outer}}}}
 if(Date.now()>deadline){stats.stopped="time cap";break outer}
 }
 markDone(i,j);stats.processedPairs++}cursor=i+1;if(restartAt<=i){i=restartAt-1;cursor=restartAt;restartAt=Infinity;stats.restarts++}else if(i+1===Q.length)stats.complete=true
 }if(!stats.stopped&&cursor>=Q.length&&restartAt===Infinity)stats.complete=true;stats.expanded=Math.min(cursor,restartAt);stats.states=Q.length;stats.terminal=terminalSet.size;stats.active=Q.length-terminalSet.size;stats.finalCoverSizes=Object.values(mins).map(x=>x.length);stats.index=ix.stats;stats.internedSignatures=signatures.length;stats.internedMeta=metaIds.size;return{stats,states:Q,terminals:[...terminalSet],mins}
}
function pairCoverInvariant(run){
 let K=portKit(run.stats.k,run.stats.target),target=run.stats.target,byD={3:new Set(),4:new Set()},tri=new Map,stats={d3:0,d4:0,d5:0};
 function pairM(o){let d=o.g.length,P=Array.from({length:d},()=>Array(d).fill(0)),W=K.signature(o);K.patterns[d].forEach((p,i)=>{if(p.length===1){let[u,v]=p[0];P[u][v]=P[v][u]=W[i]}});return P}
 function subsets(o,a,raw=false){let d=o.g.length,P=pairM(o),out=[];if(raw)K.patterns[d].forEach((p,i)=>{if(p.length===1){let[u,v]=p[0];P[u][v]=P[v][u]=o.V[i]}});for(let m=0;m<1<<d;m++)if(m.toString(2).replace(/0/g,"").length===a){let R=[];for(let i=0;i<d;i++)if(m>>i&1)for(let j=i+1;j<d;j++)if(m>>j&1)R.push(P[i][j]);out.push(R.sort((a,b)=>(a>>>0)-(b>>>0)))}return out}
 let pc=x=>{let n=0;for(;x;x&=x-1)n++;return n},subset=(a,b)=>(a&~b)===0,weight=a=>a.reduce((n,x)=>n+pc(x),0);
 function fits(A,B,compat=subset){let used=0;function go(i){if(i===A.length)return true;for(let j=0;j<B.length;j++)if(!(used>>j&1)&&compat(A[i],B[j])){used|=1<<j;if(go(i+1))return true;used&=~(1<<j)}return false}return go(0)}
 for(let o of run.states){let d=o.g.length;if(d===3||d===4){for(let [m] of subsets(o,2))byD[d].add(m)}else if(d===5){for(let q of subsets(o,3))tri.set(q.join(","),q)}}
 let mins={};for(let d of [3,4]){let L=[...byD[d]].sort((a,b)=>pc(a)-pc(b)||a-b),M=[];for(let x of L)if(!M.some(y=>subset(y,x)))M.push(x);mins[d]=M}
 let T=[...tri.values()].sort((a,b)=>weight(a)-weight(b)||a.join(",").localeCompare(b.join(","))),M=[];for(let x of T)if(!M.some(y=>fits(y,x)))M.push(x);mins[5]=M;
 let badCache=new Map;function bad(m){let q=badCache.get(m);if(q!==undefined)return q;q=0;for(let i=0;i<32;i++)if(m>>>i&1)for(let d of target){let j=d-2-i;if(j>=0&&j<32)q|=1<<j}badCache.set(m,q);return q}
 const terminal=[];for(let o of run.states)if(o.g.length===5){let ok=true;for(let [m] of subsets(o,2,true))if([...mins[3],...mins[4]].some(y=>!(m&y))){ok=false;break}if(ok){for(let q of subsets(o,3,true)){if(M.some(v=>fits(q,v,(x,y)=>!(x&y)))){ok=false;break}}}if(ok)terminal.push(o.id)}
 return{allPairMasks:{3:byD[3].size,4:byD[4].size},allTriples:tri.size,mins,terminal,stats:{numTerminal:terminal.length,total:run.states.length}}
}
function hashText(s){let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619)>>>0;return h.toString(16).padStart(8,"0")}
function targetCheckpoint(run){return{stats:run.stats,parents:run.states.map(o=>{let x=o.origin,key=hashText(o.key),w=hashText(o.V.join(","));return x.leaf?["L",x.leaf,key,w]:[x.A,x.B,x.a,x.pA.join(""),x.pB.join(""),key,w]})}}
function restoreTargetCheckpoint(ck){let K=portKit(ck.stats.k,ck.stats.target),Q=[];for(let r of ck.parents){let p,origin;if(r[0]==="L"){let d=r[1];p={g:Array(d).fill(0),V:K.patterns[d].map(p=>p.length<=1?1:0)};origin={leaf:d}}else{let [A,B,a,u,v]=r,pA=[...u].map(Number),pB=[...v].map(Number),i=K.perms[Q[A].g.length].findIndex(q=>q.join("")===u),j=K.perms[Q[B].g.length].findIndex(q=>q.join("")===v);p=K.join(K.permute(Q[A],i),K.permute(Q[B],j),a);if(p.kind!=="profile")throw Error("checkpoint join not a profile");origin={A,B,a,pA,pB}}
 let z=K.canon(p);if(hashText(z.key)!==r.at(-2)||hashText(z.V.join(","))!==r.at(-1))throw Error("checkpoint hash mismatch "+Q.length);let id=Q.length;Q.push({...z,id,tag:"q"+id,origin})}return{stats:ck.stats,states:Q}}

function literalKit(target=[4,8,16,32],max=4){
 const pat=[],pIndex=[],perms=[];
 function keyPairs(p){let A=p.map(q=>q.slice().sort((a,b)=>a-b)).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);return JSON.stringify(A)}
 for(let d=0;d<=max;d++){
 let P=[];for(let k=0;k<=d;k+=2){for(let S=0;S<1<<d;S++)if(S.toString(2).replace(/0/g,"").length===k){let R=Array.from({length:d},(_,i)=>i).filter(i=>S>>i&1);function match(L,p){if(!L.length){P.push(p);return}let u=L[0];for(let j=1;j<L.length;j++)match(L.slice(1).filter((_,i)=>i!==j-1),[...p,[u,L[j]]])}match(R,[])}}
 // Explicit standard vector order: empty, singles lex, doubles lex by pair tuple.
 P.sort((a,b)=>a.length-b.length||keyPairs(a).localeCompare(keyPairs(b)));pat[d]=P;pIndex[d]=new Map(P.map((p,i)=>[keyPairs(p),i]));
 let Q=[],p=Array.from({length:d},(_,i)=>i);for(;;){Q.push(p.slice());let i=d-2;while(i>=0&&p[i]>p[i+1])i--;if(i<0)break;let j=d-1;while(p[j]<p[i])j--;[p[i],p[j]]=[p[j],p[i]];for(let l=i+1,r=d-1;l<r;l++,r--)[p[l],p[r]]=[p[r],p[l]]}perms[d]=Q
 }
 function remap(o,p){let d=o.g.length,raw=p.map(i=>o.g[i]),g=raw.map((u,i)=>[...new Set(raw.slice(0,i+1))].indexOf(u)),V=pat[d].map(q=>o.V[pIndex[d].get(keyPairs(q.map(([i,j])=>[p[i],p[j]])))]);
 return {g,V,p}}
 function key(o){return o.g.join(",")+"|"+o.V.join(",")}
 function canon(o){let A=perms[o.g.length].map(p=>remap(o,p));A.sort((a,b)=>key(a)<key(b)?-1:key(a)>key(b)?1:0);return {...A[0],key:key(A[0])}}
 function variants(o,a,side){let M=new Map;for(let p of perms[o.g.length]){if(side==="A"&&p.slice(0,a).some((x,i)=>i&&p[i-1]>x)||p.slice(a).some((x,i)=>i&&p[a+i-1]>x))continue;let q=remap(o,p);M.set(key(q),q)}return [...M.values()]}
 let cache=new Map,lists=new Map;function lengths(m){let a=lists.get(m);if(!a){a=Array.from({length:32},(_,i)=>i).filter(i=>m>>>i&1);lists.set(m,a)}return a}
 function targetSum(A,B,k){let tag=A+":"+B+":"+k,v=cache.get(tag);if(v!==undefined)return v;v=lengths(A).some(x=>lengths(B).some(y=>target.includes(x+y+k)));cache.set(tag,v);return v}
 function combineSum(A,B,k){let v=0;for(let x of lengths(A))for(let y of lengths(B))if(x+y+k<32)v|=1<<(x+y+k);return v>>>0}
 // Build a table by explicit external-endpoint tracing. For each selected local matching,
 // follow alternating local and crossing edges, consuming each used abstract vertex.
 let tables=new Map;function table(d,e,a){let id=[d,e,a].join(","),cached=tables.get(id);if(cached)return cached;let p=d+e-2*a,cyc=[],out=[];
 for(let i=0;i<pat[d].length;i++)for(let j=0;j<pat[e].length;j++){let X=pat[d][i],Y=pat[e][j],L=Array(d+e).fill(-1),cross=Array(d+e).fill(-1);for(let [u,v] of X){L[u]=v;L[v]=u}for(let [u,v] of Y){L[d+u]=d+v;L[d+v]=d+u}
 let used=0,ok=true;for(let k=0;k<a;k++){if((L[k]>=0)!==(L[d+k]>=0))ok=false;if(L[k]>=0){cross[k]=d+k;cross[d+k]=k;used++}}if(!ok)continue;
 let external=[];for(let u=a;u<d;u++)if(L[u]>=0)external.push(u);for(let u=d+a;u<d+e;u++)if(L[u]>=0)external.push(u);
 if(!external.length){if(!used){out.push({i,j,m:0,k:0});continue}let start=L.findIndex(x=>x>=0),x=start,vis=new Set;do{vis.add(x);x=L[x];vis.add(x);x=cross[x];if(x<0)throw Error("bad closed trace")}while(x!==start&&!vis.has(x));if(x===start&&vis.size===2*used)cyc.push({i,j,k:used});continue}
 let seen=new Set,M=[];function parent(u){return u<d?u-a:u-2*a}
 for(let u of external){if(seen.has(u))continue;let x=u;for(;;){if(seen.has(x))throw Error("path trace cycle");seen.add(x);x=L[x];seen.add(x);if(cross[x]<0){M.push([parent(u),parent(x)]);break}x=cross[x]}}
 if(seen.size!==external.length+2*used)continue;let m=pIndex[p].get(keyPairs(M));if(m===undefined)throw Error("pairing trace");out.push({i,j,m,k:used})
 }cached={p,cyc,out};tables.set(id,cached);return cached}
 function join(A,B,a){let d=A.g.length,e=B.g.length,seen=new Set;for(let i=0;i<a;i++){let k=A.g[i]+":"+B.g[i];if(seen.has(k))return{kind:"duplicate"};seen.add(k)}
 let T=table(d,e,a);for(let q of T.cyc)if(targetSum(A.V[q.i],B.V[q.j],q.k))return{kind:"cycle"};
 let raw=[...A.g.slice(a),...B.g.slice(a).map(i=>i+100)],g=raw.map((u,i)=>[...new Set(raw.slice(0,i+1))].indexOf(u)),V=Array(pat[T.p].length).fill(0);for(let q of T.out)V[q.m]=(V[q.m]|combineSum(A.V[q.i],B.V[q.j],q.k))>>>0;return{kind:"profile",g,V}
 }
 return {pat,perms,key,canon,variants,join,remap}
}
function verifyWidthFive(run,opts={}){
 const K=literalKit(run.stats.target,5),target=run.stats.target,Q=run.states,term=new Set(run.terminals),active=Q.filter(o=>!term.has(o.id)),deadline=Date.now()+(opts.timeMs||300000),
 pc=x=>{let n=0;for(;x;x&=x-1)n++;return n},sigCache=Array.from({length:3},()=>new Map),pMaps=[];
 function sigMask(m,r){if(!r)return 1;let C=sigCache[r],w=C.get(m);if(w!==undefined)return w;let S=new Set;for(let l=0;l<32;l++)if(m>>>l&1)for(let t of target)if(t-l>=2*r)S.add(t-l-2*r);w=0;for(let v of S)w|=1<<v;w>>>=0;C.set(m,w);return w}
 function signature(o){return o.V.map((m,i)=>sigMask(m,K.pat[o.g.length][i].length))}
 for(let d=0;d<=5;d++){let dummy={g:Array.from({length:d},(_,i)=>i),V:K.pat[d].map((q,i)=>i)};pMaps[d]=K.perms[d].map(p=>K.remap(dummy,p).V)}
 function norm(g){let M=new Map;return g.map(x=>{if(!M.has(x))M.set(x,M.size);return M.get(x)})}
 function remapW(o,pi){let d=o.g.length,p=K.perms[d][pi],M=pMaps[d][pi],W=o.W||signature(o);return{g:norm(p.map(i=>o.g[i])),W:M.map(i=>W[i]),V:M.map(i=>o.V[i]),p}}
 function key(o){return o.g.join(",")+"|"+o.W.join(",")}
 function canon(o){let best=null;for(let pi=0;pi<K.perms[o.g.length].length;pi++){let q=remapW(o,pi),k=key(q);if(best===null||k<best.key)best={...q,key:k}}return best}
 let stats={states:Q.length,active:active.length,terminal:term.size,derivations:0,leaves:0,pairs:0,pairCuts:0,countRejected:0,hallRejected:0,variantPairs:0,duplicate:0,cycle:0,accepted:0,exact:0,covered:0,newTerminal:0,missing:[],zero:[],stopped:null,rows:0};
 for(let o of Q){let W=signature(o);if(JSON.stringify(W)!==JSON.stringify(o.W))throw Error("independent signature mismatch "+o.id);let x=o.origin,p;if(x.leaf){p={g:Array(x.leaf).fill(0),V:K.pat[x.leaf].map(q=>q.length<=1?1:0)};stats.leaves++}else{if(x.A>=o.id||x.B>=o.id)throw Error("parent order");p=K.join(K.remap(Q[x.A],x.pA),K.remap(Q[x.B],x.pB),x.a);if(p.kind!=="profile")throw Error("independent derivation rejection "+o.id);stats.derivations++}
 let q=K.remap(p,o.p);if(JSON.stringify(q.g)!==JSON.stringify(o.g)||JSON.stringify(q.V)!==JSON.stringify(o.V)||canon({...p,W:signature(p)}).key!==o.key)throw Error("independent derivation mismatch "+o.id)
 }
 const facade={patterns:K.pat,perms:K.perms,remap:pMaps,signature:o=>o.W||signature(o),permute:remapW,key};
 const index=makeCoverIndex(facade,5),known=new Set(Q.map(o=>o.key));for(let o of active)index.add(o);
 const pairIdx=[];for(let d=0;d<=5;d++){let P=Array.from({length:d},()=>Array(d));K.pat[d].forEach((p,i)=>{if(p.length===1){let[u,v]=p[0];P[u][v]=P[v][u]=i}});pairIdx[d]=P}
 function rowPairs(o,S){let d=o.g.length,P=pairIdx[d],R=[];for(let i=0;i<S.length;i++)for(let j=i+1;j<S.length;j++){let u=S[i],v=S[j],ix=P[u][v];R.push({raw:o.V[ix],w:o.W[ix],same:o.g[u]===o.g[v]})}return R}
 function fit(A,B,cmp){let used=0;function rec(i){if(i===A.length)return true;for(let j=0;j<B.length;j++)if(!(used>>j&1)&&cmp(A[i],B[j])){used|=1<<j;if(rec(i+1))return true;used&=~(1<<j)}return false}return rec(0)}
 function sub(a,b){return (a&~b)===0}
 function terminal(o){if(o.g.length!==5)return false;let pairs=rowPairs(o,[0,1,2,3,4]);for(let x of pairs)for(let y of [...run.mins[3],...run.mins[4]])if(!(x.raw&y))return false;for(let u=0;u<5;u++)for(let v=u+1;v<5;v++)for(let w=v+1;w<5;w++){let T=rowPairs(o,[u,v,w]);if(!run.mins[5].some(m=>fit(m,T,(x,y)=>sub(x,y.w))))return false;for(let m of run.mins[5])if(fit(T,m,(x,y)=>!(x.raw&y)))return false}return true}
 let signatures=[],sigMap=new Map,hallCache=new Map;function sig(R){let k=R.map(x=>x.w*2+Number(x.same)).sort((a,b)=>a-b).join(","),z=sigMap.get(k);if(z===undefined){z=signatures.length;sigMap.set(k,z);signatures.push(R)}return z}
 function hall(x,y){let k=Math.min(x,y)*67108864+Math.max(x,y),v=hallCache.get(k);if(v!==undefined)return v;
 let A=signatures[x],B=signatures[y],n=A.length,adj=A.map(u=>B.flatMap((v,j)=>!(u.same&&v.same)&&!(u.raw&v.w)?[j]:[])),L=Array(n).fill(-1),R=Array(n).fill(-1),ok=true;
 for(let i=0;i<n;i++){let queue=[i],seenL=new Set([i]),parent=Array(n).fill(-1),free=-1;for(let h=0;h<queue.length&&free<0;h++){let u=queue[h];for(let j of adj[u])if(parent[j]<0){parent[j]=u;if(R[j]<0){free=j;break}let w=R[j];if(!seenL.has(w)){seenL.add(w);queue.push(w)}}}if(free<0){ok=false;break}
 for(let r=free;r>=0;){let l=parent[r],old=L[l];L[l]=r;R[r]=l;r=old}}
 if(hallCache.size>1000000)hallCache.clear();hallCache.set(k,ok);return ok
 }
 let metaCache=new Map,variantCache=new Map;function meta(o,a){let key=o.id+":"+a,z=metaCache.get(key);if(z)return z;let d=o.g.length,raw=Array(32).fill(255),w=Array(32).fill(255),ids=new Set;for(let m=0;m<1<<d;m++)if(pc(m)===a){let S=Array.from({length:d},(_,i)=>i).filter(i=>m>>i&1),R=rowPairs(o,S),x=Array(32).fill(0),y=Array(32).fill(0);for(let r of R)for(let l=0;l<32;l++){if(r.raw>>>l&1)x[l]++;if(r.w>>>l&1)y[l]++}for(let l=0;l<32;l++){raw[l]=Math.min(raw[l],x[l]);w[l]=Math.min(w[l],y[l])}ids.add(sig(R))}z={raw,w,ids:[...ids]};metaCache.set(key,z);return z}
 function variants(o,a,mode){let k=o.id+":"+a+":"+mode,M=variantCache.get(k);if(M)return M;M=new Map;let seen=new Set,d=o.g.length;for(let pi=0;pi<K.perms[d].length;pi++){let p=K.perms[d][pi];if(mode==="A"&&p.slice(0,a).some((x,i)=>i&&p[i-1]>x)||p.slice(a).some((x,i)=>i&&p[a+i-1]>x))continue;let q=remapW(o,pi),k=key(q);if(seen.has(k))continue;seen.add(k);let id=sig(rowPairs(q,Array.from({length:a},(_,i)=>i))),L=M.get(id);if(!L){L=[];M.set(id,L)}L.push(q)}variantCache.set(k,M);return M}
 let buckets=[[],[],[],[],[],[]];for(let o of active)buckets[o.g.length].push(o);
 let thresholds=new Map;function threshold(e,a){let k=e+":"+a,Z=thresholds.get(k);if(Z)return Z;let B=buckets[e],n=B.length,words=Math.ceil(n/32),T=a*(a-1)/2,raw=Array.from({length:32},()=>Array.from({length:T},()=>new Uint32Array(words))),w=Array.from({length:32},()=>Array.from({length:T},()=>new Uint32Array(words))),nr=Array.from({length:32},()=>Array(T).fill(0)),nw=Array.from({length:32},()=>Array(T).fill(0));
 for(let i=0;i<n;i++){let m=meta(B[i],a),j=i>>5,bit=1<<(i&31);for(let l=0;l<32;l++){for(let t=m.raw[l];t<T;t++){raw[l][t][j]|=bit;nr[l][t]++}for(let t=m.w[l];t<T;t++){w[l][t][j]|=bit;nw[l][t]++}}}
 Z={B,n,words,T,raw,w,nr,nw};thresholds.set(k,Z);return Z}
 function upper(B,id){let l=0,h=B.length;while(l<h){let m=(l+h)>>1;if(B[m].id<=id)l=m+1;else h=m}return l}
 let memo=new Map;
 outer:for(let ai=0;ai<active.length;ai++){let A=active[ai],d=A.g.length;stats.pairs+=ai+1;
 for(let e=3;e<=5;e++)for(let a=Math.max(0,Math.ceil((d+e-5)/2));a<=Math.min(d,e);a++){let Z=threshold(e,a),MA=meta(A,a),limit=upper(Z.B,A.id);stats.pairCuts+=limit;if(!limit)continue;let C=[];for(let l=0;l<32;l++){let u=Z.T-MA.w[l],v=Z.T-MA.raw[l];if(u<Z.T)C.push({bits:Z.raw[l][u],count:Z.nr[l][u]});if(v<Z.T)C.push({bits:Z.w[l][v],count:Z.nw[l][v]})}C.sort((a,b)=>a.count-b.count);let candidates=0;
 for(let word=0;word<Math.ceil(limit/32);word++){let n=Math.min(32,limit-word*32),mask=n===32?0xffffffff:(1<<n)-1;for(let c of C){mask&=c.bits[word];if(!mask)break}for(let z=mask;z;z&=z-1){let j=word*32+31-Math.clz32(z&-z),B=Z.B[j],MB=meta(B,a),compat=[];candidates++;
 for(let x of MA.ids)for(let y of MB.ids)if(hall(x,y))compat.push([x,y]);if(!compat.length){stats.hallRejected++;continue}
 let X=variants(A,a,"A"),Y=variants(B,a,"B");for(let [x,y] of compat){let L=X.get(x),M=Y.get(y);if(!L||!M)continue;for(let l of L)for(let r of M){stats.variantPairs++;let p=K.join(l,r,a);if(p.kind==="duplicate"){stats.duplicate++;continue}if(p.kind==="cycle"){stats.cycle++;continue}stats.accepted++;if(!p.g.length){stats.zero.push({A:A.id,B:B.id,a});continue}
 p.W=signature(p);let v=canon(p),why=memo.get(v.key);if(!why){if(known.has(v.key))why="exact";else if(index.cover(v))why="covered";else if(terminal(v))why="newTerminal";else why="missing";memo.set(v.key,why)}if(why==="missing"){stats.missing.push({A:A.id,B:B.id,a,p});if(stats.missing.length>=5){stats.stopped="missing";break outer}}else stats[why]++
 }}
 }if(Date.now()>deadline){stats.stopped="time cap";break outer}}
 stats.countRejected+=limit-candidates
 }stats.rows=ai+1; if(Date.now()>deadline){stats.stopped="time cap";break}
 }stats.index=index.stats;stats.internedSignatures=signatures.length;return stats
}
const fs=require("fs"),get=(name,def)=>process.argv.find(x=>x.startsWith("--"+name+"="))?.split("=")[1]||def,
arg=get("checkpoint",process.argv.includes("--continue")?"WidthFiveFullTargets9367.json":"WidthFiveFullTargets10238.json"),ck=JSON.parse(fs.readFileSync(arg,"utf8")),prefix=restoreTargetCheckpoint(ck),run={...prefix,mins:ck.mins,terminals:ck.terminals};
if(process.argv.includes("--continue")){const result=terminalFirstClosure(5,[4,8,16,32],{cap:30000,activeCap:10000,timeMs:Number(get("time","180000"))},run,run.mins,ck.safePrefix,ck.stats.expanded);console.log(JSON.stringify({...targetCheckpoint(result),mins:result.mins,terminals:result.terminals,safePrefix:ck.safePrefix}));process.exit(0)}
const cover=pairCoverInvariant(run),key=a=>JSON.stringify(a.map(q=>JSON.stringify(q)).sort());
if(![3,4,5].every(d=>key(cover.mins[d])===key(ck.mins[d]))||JSON.stringify(cover.terminal.slice().sort((a,b)=>a-b))!==JSON.stringify(ck.terminals.slice().sort((a,b)=>a-b)))throw Error("terminal invariant mismatch");
const independent=verifyWidthFive(run,{timeMs:Number(get("time","600000"))});if(independent.stopped||independent.missing.length||independent.zero.length||independent.rows!==independent.active)throw Error("independent closure incomplete: "+JSON.stringify(independent));console.log(JSON.stringify({cover,independent},null,2))
