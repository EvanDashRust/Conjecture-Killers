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
 const data=Array.from({length:max+1},(_,d)=>{let order=K.patterns[d].map((p,i)=>({p,i})).filter(x=>x.p.length===1||x.p.length===2&&x.i%3===0).map(x=>x.i);return{order,maps:order.map(()=>new Map),variants:[],states:0}}),
 pc=x=>{let n=0;for(;x;x&=x-1)n++;return n},weight=o=>K.signature(o).reduce((a,m)=>a+pc(m),0),roots=o=>new Set(o.g).size,stats={queries:0,postings:0,variantChecks:0,indexedVariants:0,indexedStates:0};
 function add(o){let d=o.g.length,L=data[d],M=new Map;for(let i=0;i<K.perms[d].length;i++){let p=K.permute(o,i),key=K.key(p);if(!M.has(key))M.set(key,p)}let w=weight(o),r=roots(o);
 for(let p of M.values()){let id=L.variants.length,q={g:p.g,V:Uint32Array.from(K.signature(p)),p:p.p,id:o.id,w,r};L.variants.push(q);L.order.forEach((i,j)=>{let m=q.V[i],a=L.maps[j].get(m);if(!a){a=[];L.maps[j].set(m,a)}a.push(id)})}
 L.states++;stats.indexedStates++;stats.indexedVariants+=M.size;
 }
 function allowed(map,m,countOnly=false,bound=Infinity){let out=[],n=0,bits=pc(m),keys=map.size;if(2**bits<keys){let s=m>>>0;for(;;){let a=map.get(s);if(a){n+=a.length;if(!countOnly)out.push(a);if(n>=bound&&countOnly)return n}if(!s)break;s=((s-1)&m)>>>0}}else{for(let [u,a] of map)if((u&~m)===0){n+=a.length;if(!countOnly)out.push(a);if(n>=bound&&countOnly)return n}}return countOnly?n:out}
 function cover(o,ignore=null){stats.queries++;let d=o.g.length,L=data[d];if(!L.variants.length)return null;let W=K.signature(o),w=weight(o),r=roots(o),best=Infinity,jbest=-1;
 // Seek smallest posting union of any indexed pair/quad mask.
 for(let j=0;j<L.order.length;j++){let n=allowed(L.maps[j],W[L.order[j]],true,best);if(n<best){best=n;jbest=j;if(!best)return null}}
 let order=Array.from({length:W.length-1},(_,i)=>i+1).sort((a,b)=>pc(W[a])-pc(W[b]));
 for(let list of allowed(L.maps[jbest],W[L.order[jbest]]))for(let id of list){stats.postings++;let q=L.variants[id];if(q.id===ignore||q.w>w||q.r<r)continue;stats.variantChecks++;let ok=true;for(let i of order)if(q.V[i]&~W[i]){ok=false;break}if(!ok)continue;for(let i=0;i<d&&ok;i++)for(let j=i+1;j<d;j++)if(q.g[i]===q.g[j]&&o.g[i]!==o.g[j])ok=false;if(ok)return q}
 return null}
 return{add,cover,stats,weight,roots}
}
function pruneBank(run){
 let K=portKit(run.stats.k,run.stats.target),ix=makeCoverIndex(K,run.stats.k),Q=[],dominated=[],W=run.states.map(o=>({o,w:ix.weight(o)})).sort((a,b)=>a.w-b.w||a.o.id-b.o.id);
 for(let {o,w} of W){let q=ix.cover(o);if(q)dominated.push({id:o.id,by:q.id,p:q.p});else{Q.push(o);ix.add(o)}}
 return{states:Q,dominated,stats:ix.stats}
}
function indexedTargetClosure(k,target,opts={},seed=null){
 let K=portKit(k,target),ix=makeCoverIndex(K,k),Q=[],seen=new Map,covered=new Map,variantsCache=new Map,deadline=Date.now()+(opts.timeMs||60000);
 let stats={k,target,seed:0,expanded:0,states:0,pairs:0,variantPairs:0,screened:0,screenGroups:0,duplicate:0,cycle:0,accepted:0,new:0,dominated:0,byCut:{},stopped:null,complete:false,zero:null};
 function add(o,origin){let rk=K.key(o),c=covered.get(rk);if(c!==undefined){stats.dominated++;return c}let old=ix.cover(o);if(old){stats.dominated++;if(covered.size>=150000)covered.clear();covered.set(rk,old.id);return old.id}
 let p=K.canon(o);if(seen.has(p.key)){stats.dominated++;return seen.get(p.key)}let id=Q.length,q={...p,id,tag:"q"+id,origin};Q.push(q);seen.set(p.key,id);stats.byCut[q.g.length]=(stats.byCut[q.g.length]||0)+1;ix.add(q);return id}
 if(seed)for(let o of seed)add(o,{seed:o.id});stats.seed=Q.length;
 for(let d=3;d<=k;d++)add({g:Array(d).fill(0),V:K.patterns[d].map(p=>p.length<=1?1:0)},{leaf:d});
 const badCache=new Map;function bad(m){let t=badCache.get(m);if(t!==undefined)return t;t=0;for(let x=0;x<32;x++)if(m>>>x&1)for(let d of target){let y=d-2-x;if(y>=0&&y<32)t|=1<<y}badCache.set(m,t);return t}
 let pairIndex=[];for(let d=0;d<=k;d++){let P=Array.from({length:d},()=>Array(d));K.patterns[d].forEach((p,i)=>{if(p.length===1){let [a,b]=p[0];P[a][b]=P[b][a]=i}});pairIndex[d]=P}
 function pairRows(o,a){let d=o.g.length,R=[];for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)R.push({m:o.V[pairIndex[d][i][j]],same:o.g[i]===o.g[j]});return R}
 function hall(A,B){if(A.length<=1){if(!A.length)return true;return !(A[0].same&&B[0].same)&&!(bad(A[0].m)&B[0].m)}
 let P=A.map(x=>B.reduce((m,y,j)=>m|(!(x.same&&y.same)&&!(bad(x.m)&y.m)?1<<j:0),0));if(P.some(x=>!x))return false;
 let match=new Int8Array(B.length).fill(-1);for(let i=0;i<A.length;i++){let seen=0;function aug(u){for(let m=P[u];m;m&=m-1){let bit=m&-m,j=31-Math.clz32(bit);if(seen&bit)continue;seen|=bit;if(match[j]<0||aug(match[j])){match[j]=u;return true}}return false}if(!aug(i))return false}return true}
 function variants(o,a,mode){let key=o.id+":"+a+":"+mode,q=variantsCache.get(key);if(q)return q;let M=K.variants(o,a,mode),groups=new Map;if(mode==="A")q=M.map(v=>({v,row:pairRows(v,a)}));else{for(let v of M){let k=v.p.slice(0,a).slice().sort((x,y)=>x-y).join(",");let g=groups.get(k);if(!g){g={vs:[],row:pairRows(v,a)};groups.set(k,g)}g.vs.push(v)}q=[...groups.values()]}variantsCache.set(key,q);return q}
 outer:for(let i=0;i<Q.length;i++){let A=Q[i],d=A.g.length;for(let j=0;j<=i;j++){stats.pairs++;let B=Q[j],e=B.g.length;
 for(let a=Math.max(0,Math.ceil((d+e-k)/2));a<=Math.min(d,e);a++){let X=variants(A,a,"A"),Y=variants(B,a,"B");for(let x of X)for(let y of Y){if(!hall(x.row,y.row)){stats.screened+=y.vs.length;stats.screenGroups++;continue}for(let z of y.vs){
 stats.variantPairs++;let p=K.join(x.v,z,a);if(p.kind==="duplicate"){stats.duplicate++;continue}if(p.kind==="cycle"){stats.cycle++;continue}stats.accepted++;if(!p.g.length){stats.zero={A:i,B:j,a,pA:x.v.p,pB:z.p};stats.stopped="complete target-free graph";break outer}
 let sz=Q.length,id=add(p,{A:i,B:j,a,pA:x.v.p,pB:z.p});if(Q.length>sz){stats.new++;if(Q.length>(opts.cap||10000)){stats.stopped="state cap";break outer}}
 }}if(Date.now()>deadline){stats.stopped="time cap";break outer}
 }
 }stats.expanded++;if(i+1===Q.length)stats.complete=true
 }stats.states=Q.length;stats.index=ix.stats;return{stats,states:Q}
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
 const signatures=[],sigMap=new Map,hallCache=new Map;function signature(R){let key=R.map(x=>x.m*2+Number(x.same)).sort((a,b)=>a-b).join(",");let id=sigMap.get(key);if(id===undefined){id=signatures.length;sigMap.set(key,id);signatures.push(R)}return id}
 function hall(idA,idB){let key=Math.min(idA,idB)*67108864+Math.max(idA,idB),old=hallCache.get(key);if(old!==undefined){stats.hallHits++;return old}stats.hallMisses++;let A=signatures[idA],B=signatures[idB],P=A.map(x=>B.reduce((m,y,j)=>m|(!(x.same&&y.same)&&!(bad(x.m)&y.m)?1<<j:0),0)),ok=!P.some(t=>!t);
 if(ok){let match=new Int8Array(B.length).fill(-1);for(let i=0;i<A.length;i++){let seen=0;function aug(u){for(let m=P[u];m;m&=m-1){let bit=m&-m,j=31-Math.clz32(bit);if(seen&bit)continue;seen|=bit;if(match[j]<0||aug(match[j])){match[j]=u;return true}}return false}if(!aug(i)){ok=false;break}}}
 if(hallCache.size>=1000000)hallCache.clear();hallCache.set(key,ok);return ok}
 let constraints=target.flatMap(t=>Array.from({length:t-1},(_,x)=>[x,t-2-x])).sort((a,b)=>Math.abs(a[0]-a[1])-Math.abs(b[0]-b[1]));
 function meta(o,a){let key=o.id+":"+a,z=metaCache.get(key);if(z)return z;let d=o.g.length,M=new Set,min=new Uint8Array(32).fill(255);
 for(let m=0;m<1<<d;m++)if(m.toString(2).replace(/0/g,"").length===a){let S=Array.from({length:d},(_,i)=>i).filter(i=>m>>i&1),R=rows(o,S),h=new Uint8Array(32);for(let q of R)for(let l=0;l<32;l++)if(q.m>>>l&1)h[l]++;for(let l=0;l<32;l++)min[l]=Math.min(min[l],h[l]);M.add(signature(R))}
 z={min,ids:[...M]};metaCache.set(key,z);return z}
 function variants(o,a,mode){let key=o.id+":"+a+":"+mode,z=variantCache.get(key);if(z)return z;let groups=new Map;for(let v of K.variants(o,a,mode)){let id=signature(rows(v,Array.from({length:a},(_,i)=>i))),L=groups.get(id);if(!L){L=[];groups.set(id,L)}L.push(v)}variantCache.set(key,groups);return groups}
 outer:for(let i=stats.startExpanded;i<Q.length;i++){let A=Q[i],d=A.g.length;for(let j=0;j<=i;j++){if(Date.now()>deadline){stats.stopped="time cap";break outer}stats.pairs++;let B=Q[j],e=B.g.length;
 for(let a=Math.max(0,Math.ceil((d+e-k)/2));a<=Math.min(d,e);a++){stats.pairCuts++;let MA=meta(A,a),MB=meta(B,a),T=a*(a-1)/2;if(constraints.some(([x,y])=>MA.min[x]+MB.min[y]>T)){stats.countRejected++;continue}
 let compat=[];for(let x of MA.ids)for(let y of MB.ids)if(hall(x,y))compat.push([x,y]);if(!compat.length){stats.allHallRejected++;continue}
 let X=variants(A,a,"A"),Y=variants(B,a,"B");for(let [u,v] of compat){let L=X.get(u),M=Y.get(v);if(!L||!M)continue;for(let x of L)for(let z of M){stats.variantPairs++;let p=K.join(x,z,a);if(p.kind==="duplicate"){stats.duplicate++;continue}if(p.kind==="cycle"){stats.cycle++;continue}stats.accepted++;if(!p.g.length){stats.zero={A:i,B:j,a,pA:x.p,pB:z.p};stats.stopped="complete target-free graph";break outer}
 let sz=Q.length;add(p,{A:i,B:j,a,pA:x.p,pB:z.p});if(Q.length>sz){stats.new++;if(Q.length>(opts.cap||10000)){stats.stopped="state cap";break outer}}}}
 if(Date.now()>deadline){stats.stopped="time cap";break outer}
 }
 }stats.expanded++;if(i+1===Q.length)stats.complete=true
 }stats.states=Q.length;stats.index=ix.stats;stats.internedSignatures=signatures.length;return{stats,states:Q}
}
function literalKit(target=[4,8,16,32]){
 const max=4,pat=[],pIndex=[],perms=[];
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
function auditExceptional(c,closure,full){
 let K=literalKit(),P=portKit(),ordinary=closure.ordinary.map(o=>({...o,tag:"o"+o.id})),special=closure.special,known=new Set(special.map(x=>x.key)),V=new Map,stats={initial:0,initialMismatch:0,initialSubstitutions:0,initialExceptions:0,variantPairs:0,duplicate:0,cycle:0,special:0,unexpected:[],round:[]};
 function variants(o,a,mode){let k=o.tag+":"+a+":"+mode,r=V.get(k);if(!r){r=K.variants(o,a,mode);V.set(k,r)}return r}
 for(let h of full.records){let A=P.fromCatalogue(c.types[h.a]),B=P.fromCatalogue(c.types[h.b]),q=K.join(K.remap(A,h.pA),K.remap(B,h.pB),2);stats.initial++;if(q.kind!=="profile"||JSON.stringify(q.V)!==JSON.stringify(h.P)){stats.initialMismatch++;continue}if(h.fit){let X=K.remap(P.fromCatalogue(c.types[h.fit.id]),h.fit.p);if(!P.subset(X,q))throw Error("substitution not subset");stats.initialSubstitutions++}else{let p=K.canon(q);if(!known.has(p.key))throw Error("missing initial exception");stats.initialExceptions++}}
 for(let i=0;i<special.length;i++){let A=special[i],count={i,pairs:0,cycles:0,duplicates:0,special:0};for(let B of [...ordinary,...special.slice(0,i+1)]){let d=A.g.length,e=B.g.length;for(let a=Math.max(0,Math.ceil((d+e-4)/2));a<=Math.min(d,e);a++)for(let x of variants(A,a,"A"))for(let y of variants(B,a,"B")){
 count.pairs++;stats.variantPairs++;let q=K.join(x,y,a);if(q.kind==="cycle"){count.cycles++;stats.cycle++;continue}if(q.kind==="duplicate"){count.duplicates++;stats.duplicate++;continue}let p=K.canon(q);if(!known.has(p.key))stats.unexpected.push({A:A.tag,B:B.tag,a,p});else{stats.special++;count.special++}
 }}stats.round.push(count)}
 return stats
}
function auditTargetCover(run){
 let K=literalKit(run.stats.target),target=run.stats.target,Q=run.states,cache=new Map,all=Array.from({length:5},()=>[]),memo=new Map,stats={states:Q.length,pairs:0,variantPairs:0,duplicate:0,cycle:0,accepted:0,covered:0,missing:[],complete:[]};
 function signature(o){return o.V.map((m,i)=>{let r=K.pat[o.g.length][i].length;if(!r)return [0];let S=new Set;for(let l=0;l<32;l++)if(m>>>l&1)for(let t of target)if(t-l>=2*r)S.add(t-l);return [...S].sort((a,b)=>a-b)})}
 function labelled(o){return{...o,W:signature(o)}}
 function key(o){return o.g.join(",")+"|"+o.W.map(x=>x.join(".")).join(",")}
 function subset(a,b){for(let i=0;i<a.g.length;i++)for(let j=i+1;j<a.g.length;j++)if(a.g[i]===a.g[j]&&b.g[i]!==b.g[j])return false;return a.W.every((L,i)=>L.every(x=>b.W[i].includes(x)))}
 for(let o of Q){let M=new Map;for(let p of K.perms[o.g.length]){let q=labelled(K.remap(o,p));M.set(key(q),q)}all[o.g.length].push(...M.values())}
 for(let d=3;d<=run.stats.k;d++){let leaf=labelled({g:Array(d).fill(0),V:K.pat[d].map(p=>p.length<=1?1:0)});if(!all[d].some(q=>subset(q,leaf)))throw Error("leaf not covered")}
 function variants(o,a,mode){let k=o.id+":"+a+":"+mode,q=cache.get(k);if(!q){q=K.variants(o,a,mode);cache.set(k,q)}return q}
 for(let i=0;i<Q.length;i++)for(let j=0;j<=i;j++){let A=Q[i],B=Q[j],d=A.g.length,e=B.g.length;stats.pairs++;
 for(let a=Math.max(0,Math.ceil((d+e-run.stats.k)/2));a<=Math.min(d,e);a++)for(let x of variants(A,a,"A"))for(let y of variants(B,a,"B")){stats.variantPairs++;let p=K.join(x,y,a);if(p.kind==="duplicate"){stats.duplicate++;continue}if(p.kind==="cycle"){stats.cycle++;continue}stats.accepted++;if(!p.g.length){stats.complete.push({i,j,a});continue}let q=labelled(p),key2=key(q),covered=memo.get(key2);if(covered===undefined){covered=all[p.g.length].some(z=>subset(z,q));memo.set(key2,covered)}if(covered)stats.covered++;else stats.missing.push({i,j,a,p})}}
 return stats
}
function hashText(s){let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619)>>>0;return h.toString(16).padStart(8,"0")}
function targetCheckpoint(run){return{stats:run.stats,parents:run.states.map(o=>{let x=o.origin,key=hashText(o.key),w=hashText(o.V.join(","));return x.leaf?["L",x.leaf,key,w]:[x.A,x.B,x.a,x.pA.join(""),x.pB.join(""),key,w]})}}
function restoreTargetCheckpoint(ck){let K=portKit(ck.stats.k,ck.stats.target),Q=[];for(let r of ck.parents){let p,origin;if(r[0]==="L"){let d=r[1];p={g:Array(d).fill(0),V:K.patterns[d].map(p=>p.length<=1?1:0)};origin={leaf:d}}else{let [A,B,a,u,v]=r,pA=[...u].map(Number),pB=[...v].map(Number),i=K.perms[Q[A].g.length].findIndex(q=>q.join("")===u),j=K.perms[Q[B].g.length].findIndex(q=>q.join("")===v);p=K.join(K.permute(Q[A],i),K.permute(Q[B],j),a);if(p.kind!=="profile")throw Error("checkpoint join not a profile");origin={A,B,a,pA,pB}}
 let z=K.canon(p);if(hashText(z.key)!==r.at(-2)||hashText(z.V.join(","))!==r.at(-1))throw Error("checkpoint hash mismatch "+Q.length);let id=Q.length;Q.push({...z,id,tag:"q"+id,origin})}return{stats:ck.stats,states:Q}}

const fs=require("fs"),get=(name,def)=>process.argv.find(x=>x.startsWith("--"+name+"="))?.split("=")[1]||def;
let arg=get("resume",null),prefix=arg?restoreTargetCheckpoint(JSON.parse(fs.readFileSync(arg,"utf8"))):null,
k=Number(get("k",prefix?.stats.k||4)),target=String(get("targets",prefix?.stats.target.join(",")||"4,8,16,32")).split(",").map(Number),opts={cap:Number(get("cap","10000")),timeMs:Number(get("time","120000"))};
if(prefix&&(k!==prefix.stats.k||target.join(",")!==prefix.stats.target.join(",")))throw Error("resume parameters differ");
if(process.argv.includes("--restore-only")){if(!prefix)throw Error("need checkpoint");console.log(JSON.stringify({stats:prefix.stats,states:prefix.states.length,verified:true}));process.exit(0)}
let result=fastIndexedTargetClosure(k,target,opts,prefix);
if(k===4&&target.join(",")==="4,8,16,32"&&result.stats.complete){let independent=auditTargetCover(result);if(independent.missing.length||independent.complete.length)throw Error("independent cover audit failed");console.log(JSON.stringify({result,independent},null,2))}
else console.log(JSON.stringify(process.argv.includes("--compact")?targetCheckpoint(result):result))
