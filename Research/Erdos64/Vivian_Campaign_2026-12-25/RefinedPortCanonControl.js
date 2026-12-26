function portKit(max=4,target=[4,8,16,32]){
 const K=p=>p.map(([i,j])=>[Math.min(i,j),Math.max(i,j)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";"),patterns=[],indices=[],perms=[],remap=[];
 for(let d=0;d<=max;d++){let P=[];for(let m=0;m<1<<d;m++){let S=Array.from({length:d},(_,i)=>i).filter(i=>m>>i&1);if(S.length%2)continue;function match(L,p){if(!L.length){P.push(p);return}let u=L[0];for(let j=1;j<L.length;j++)match(L.slice(1).filter((_,i)=>i!==j-1),[...p,[u,L[j]]])}match(S,[])}P.sort((a,b)=>a.length-b.length||K(a).localeCompare(K(b)));patterns[d]=P;indices[d]=new Map(P.map((p,i)=>[K(p),i]));let Q=[];function rec(p,left){if(!left.length){Q.push(p);return}for(let v of left)rec([...p,v],left.filter(x=>x!==v))}rec([],Array.from({length:d},(_,i)=>i));perms[d]=Q;remap[d]=Q.map(p=>P.map(M=>indices[d].get(K(M.map(([i,j])=>[p[i],p[j]])))))}
 function norm(g){let M=new Map;return g.map(x=>{if(!M.has(x))M.set(x,M.size);return M.get(x)})}

 const sigCache=Array.from({length:max+1},()=>new Map);function sigMask(m,r){if(!r)return 1;let C=sigCache[r],v=C.get(m);if(v!==undefined)return v;v=0;for(let l=0;l<32;l++)if(m>>>l&1)for(let t of target){let x=t-l-2*r;if(x>=0&&x<32)v|=1<<x}v>>>=0;C.set(m,v);return v}
 function signature(o){return o.W||o.V.map((m,i)=>sigMask(m,patterns[o.g.length][i].length))}
 function permute(o,i){let d=o.g.length,p=perms[d][i],W=signature(o);return{g:norm(p.map(j=>o.g[j])),V:remap[d][i].map(j=>o.V[j]),W:remap[d][i].map(j=>W[j]),p}}
 function key(o){return o.g.join(",")+"|"+signature(o).join(",")}

 const permIndex=perms.map(Q=>new Map(Q.map((p,i)=>[p.join(","),i])));let canonStats={calls:0,permutations:0,full:0};
 function canon(o){
 let d=o.g.length,W=signature(o),colors=Array(d).fill(0),sizes=o.g.map(g=>o.g.filter(x=>x===g).length),classes=Array.from({length:d},(_,i)=>i);canonStats.calls++;canonStats.full+=perms[d].length;
 for(let round=0;round<=d;round++){
 let keys=Array.from({length:d},(_,u)=>{let L=[];for(let j=1;j<patterns[d].length;j++){let M=patterns[d][j];if(!M.some(p=>p.includes(u)))continue;let desc=M.map(([x,y])=>[x===u?"*":colors[x],y===u?"*":colors[y]].map(String).sort().join(":")).sort().join(";");L.push(W[j]+":"+desc)}
 return colors[u]+"|"+sizes[u]+"|"+L.sort().join(",")});
 let uniq=[...new Set(keys)].sort(),next=keys.map(k=>uniq.indexOf(k)),same=next.every((x,i)=>x===colors[i]);colors=next;if(same)break;
 // Refinement only splits previous color classes. Stop when no split, even if integer color IDs change.
 if(uniq.length===new Set(keys.map(k=>k.split("|")[0])).size)break;
 }
 let groups=[...new Set(colors)].sort((a,b)=>a-b).map(c=>Array.from({length:d},(_,i)=>i).filter(i=>colors[i]===c)),best=null;
 function recGroup(j,p){if(j===groups.length){let i=permIndex[d].get(p.join(",")),q=permute(o,i),k=key(q);canonStats.permutations++;if(!best||k<best.key)best={...q,key:k};return}function choose(L,z){if(!L.length){recGroup(j+1,[...p,...z]);return}for(let u of L)choose(L.filter(v=>v!==u),[...z,u])}choose(groups[j],[])}recGroup(0,[]);return best
 }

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
 return {patterns,perms,remap,canon,permute,variants,key,fromCatalogue,tables,join,subset,signature,canonStats}
}
function rebaseRun(oldRun){
 let K=portKit(oldRun.stats.k,oldRun.stats.target),Q=[],map=[];
 for(let o of oldRun.states){let expected=K.canon(o),x=o.origin,p,origin;
 if(x.leaf){p={g:Array(x.leaf).fill(0),V:K.patterns[x.leaf].map(q=>q.length<=1?1:0)};origin={leaf:x.leaf}}
 else{let a=x.pA.map(u=>map[x.A].indexOf(u)),b=x.pB.map(u=>map[x.B].indexOf(u)),i=K.perms[Q[x.A].g.length].findIndex(q=>q.join(",")===a.join(",")),j=K.perms[Q[x.B].g.length].findIndex(q=>q.join(",")===b.join(","));p=K.join(K.permute(Q[x.A],i),K.permute(Q[x.B],j),x.a);if(p.kind!=="profile")throw Error("rebase join mismatch");origin={A:x.A,B:x.B,a:x.a,pA:a,pB:b}}
 let q=K.canon(p);if(q.key!==expected.key)throw Error("rebase key mismatch "+o.id);map.push(expected.p);Q.push({...q,id:o.id,tag:o.tag,origin})}
 return{stats:oldRun.stats,states:Q,canonStats:K.canonStats}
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
function fastIndexedTargetClosure(k,target,opts={},prefix=null){
 let K=portKit(k,target),ix=makeCoverIndex(K,k),Q=[],seen=new Map,covered=new Map,variantCache=new Map,metaCache=new Map,deadline=Date.now()+(opts.timeMs||60000);
 let stats={k,target,prefixStates:prefix?.states.length||0,startExpanded:prefix?.stats.expanded||0,expanded:prefix?.stats.expanded||0,states:0,pairs:0,pairCuts:0,countRejected:0,allHallRejected:0,variantPairs:0,screenedVariantGroups:0,duplicate:0,cycle:0,accepted:0,new:0,dominated:0,byCut:{},stopped:null,complete:false,zero:null,hallHits:0,hallMisses:0};
 if(prefix){for(let o of prefix.states){Q.push(o);seen.set(o.key,o.id);stats.byCut[o.g.length]=(stats.byCut[o.g.length]||0)+1;ix.add(o)}}
 function add(o,origin){let rk=K.key(o),c=covered.get(rk);if(c!==undefined){stats.dominated++;return c}let old=ix.cover(o);if(old){stats.dominated++;if(covered.size>=150000)covered.clear();covered.set(rk,old.id);return old.id}
 let p=K.canon(o);if(seen.has(p.key)){stats.dominated++;return seen.get(p.key)}let id=Q.length,q={...p,id,tag:"q"+id,origin};Q.push(q);seen.set(p.key,id);stats.byCut[q.g.length]=(stats.byCut[q.g.length]||0)+1;ix.add(q);return id}
 if(!prefix)for(let d=3;d<=k;d++)add({g:Array(d).fill(0),V:K.patterns[d].map(p=>p.length<=1?1:0)},{leaf:d});
 const badCache=new Map;function bad(m){let t=badCache.get(m);if(t!==undefined)return t;t=0;for(let x=0;x<32;x++)if(m>>>x&1)for(let d of target){let y=d-2-x;if(y>=0&&y<32)t|=1<<y}badCache.set(m,t);return t}
 const pairIndex=[];for(let d=0;d<=k;d++){let P=Array.from({length:d},()=>Array(d));K.patterns[d].forEach((p,i)=>{if(p.length===1){let [a,b]=p[0];P[a][b]=P[b][a]=i}});pairIndex[d]=P}
 function rows(o,S){let d=o.g.length,R=[];for(let i=0;i<S.length;i++)for(let j=i+1;j<S.length;j++){let u=S[i],v=S[j];R.push({m:o.V[pairIndex[d][u][v]],same:o.g[u]===o.g[v]})}return R}
 const signatures=[],sigMap=new Map,hallCache=new Map;function signature(R){let key=R.map(x=>(bad(x.m)>>>0)*2+Number(x.same)).sort((a,b)=>a-b).join(",");let id=sigMap.get(key);if(id===undefined){id=signatures.length;sigMap.set(key,id);signatures.push(R)}return id}
 function hall(idA,idB){let key=Math.min(idA,idB)*67108864+Math.max(idA,idB),old=hallCache.get(key);if(old!==undefined){stats.hallHits++;return old}stats.hallMisses++;let A=signatures[idA],B=signatures[idB],P=A.map(x=>B.reduce((m,y,j)=>m|(!(x.same&&y.same)&&!(bad(x.m)&y.m)?1<<j:0),0)),ok=!P.some(t=>!t);
 if(ok){let match=new Int8Array(B.length).fill(-1);for(let i=0;i<A.length;i++){let seen=0;function aug(u){for(let m=P[u];m;m&=m-1){let bit=m&-m,j=31-Math.clz32(bit);if(seen&bit)continue;seen|=bit;if(match[j]<0||aug(match[j])){match[j]=u;return true}}return false}if(!aug(i)){ok=false;break}}}
 if(hallCache.size>=1000000)hallCache.clear();hallCache.set(key,ok);return ok}
 let constraints=target.flatMap(t=>Array.from({length:t-1},(_,x)=>[x,t-2-x])).sort((a,b)=>Math.abs(a[0]-a[1])-Math.abs(b[0]-b[1]));
 function meta(o,a){let key=o.id+":"+a,z=metaCache.get(key);if(z)return z;let d=o.g.length,M=new Set,min=new Uint8Array(32).fill(255),minW=new Uint8Array(32).fill(255);
 for(let m=0;m<1<<d;m++)if(m.toString(2).replace(/0/g,"").length===a){let S=Array.from({length:d},(_,i)=>i).filter(i=>m>>i&1),R=rows(o,S),h=new Uint8Array(32),w=new Uint8Array(32);for(let q of R){let z=bad(q.m);for(let l=0;l<32;l++){if(q.m>>>l&1)h[l]++;if(z>>>l&1)w[l]++}}for(let l=0;l<32;l++){min[l]=Math.min(min[l],h[l]);minW[l]=Math.min(minW[l],w[l])}M.add(signature(R))}
 z={min,minW,ids:[...M],order:Array.from({length:32},(_,i)=>i).sort((a,b)=>Math.max(min[b],minW[b])-Math.max(min[a],minW[a]))};metaCache.set(key,z);return z}
 function variants(o,a,mode){let key=o.id+":"+a+":"+mode,z=variantCache.get(key);if(z)return z;let groups=new Map;for(let v of K.variants(o,a,mode)){let id=signature(rows(v,Array.from({length:a},(_,i)=>i))),L=groups.get(id);if(!L){L=[];groups.set(id,L)}L.push(v)}variantCache.set(key,groups);return groups}
 outer:for(let i=stats.startExpanded;i<Q.length;i++){let A=Q[i],d=A.g.length;for(let j=0;j<=i;j++){if(Date.now()>deadline){stats.stopped="time cap";break outer}stats.pairs++;let B=Q[j],e=B.g.length;
 for(let a=Math.max(0,Math.ceil((d+e-k)/2));a<=Math.min(d,e);a++){stats.pairCuts++;let MA=meta(A,a),MB=meta(B,a),T=a*(a-1)/2;if(MA.order.some(l=>MA.min[l]+MB.minW[l]>T||MA.minW[l]+MB.min[l]>T)){stats.countRejected++;continue}
 let compat=[];for(let x of MA.ids)for(let y of MB.ids)if(hall(x,y))compat.push([x,y]);if(!compat.length){stats.allHallRejected++;continue}
 let X=variants(A,a,"A"),Y=variants(B,a,"B");for(let [u,v] of compat){let L=X.get(u),M=Y.get(v);if(!L||!M)continue;for(let x of L)for(let z of M){stats.variantPairs++;let p=K.join(x,z,a);if(p.kind==="duplicate"){stats.duplicate++;continue}if(p.kind==="cycle"){stats.cycle++;continue}stats.accepted++;if(!p.g.length){stats.zero={A:i,B:j,a,pA:x.p,pB:z.p};stats.stopped="complete target-free graph";break outer}
 let sz=Q.length;add(p,{A:i,B:j,a,pA:x.p,pB:z.p});if(Q.length>sz){stats.new++;if(Q.length>(opts.cap||10000)){stats.stopped="state cap";break outer}}}}
 if(Date.now()>deadline){stats.stopped="time cap";break outer}
 }
 }stats.expanded++;if(i+1===Q.length)stats.complete=true
 }stats.states=Q.length;stats.index=ix.stats;stats.internedSignatures=signatures.length;return{stats,states:Q}
}
const result=fastIndexedTargetClosure(4,[4,8,16,32],{cap:1000,timeMs:30000},null);console.log(JSON.stringify(result))
