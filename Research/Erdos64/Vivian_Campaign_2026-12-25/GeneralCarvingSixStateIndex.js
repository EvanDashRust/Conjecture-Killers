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
 const pc=x=>{let c=0;while(x){x&=x-1;c++}return c},data=Array.from({length:max+1},(_,d)=>({states:[],post:[],dim:[],pidx:null,byStub:null})),stats={queries:0,postings:0,variantChecks:0,indexedVariants:0,indexedStates:0,histReject:0,domainReject:0,searchNodes:0};
 function patternKey(p){return p.map(([i,j])=>[Math.min(i,j),Math.max(i,j)]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(q=>q.join(",")).join(";")}
 for(let d=0;d<=max;d++){let L=data[d],R=Math.floor(d/2);L.dim=Array.from({length:R*32},(_,i)=>i);L.post=L.dim.map(()=>new Map);L.pidx=new Map(K.patterns[d].map((p,i)=>[patternKey(p),i]));L.pair=Array.from({length:d},()=>Array(d));L.byStub=Array.from({length:d},()=>[]);L.pmask=K.patterns[d].map((p,i)=>{let m=0;for(let [u,v] of p){m|=1<<u|1<<v;L.byStub[u].push(i);L.byStub[v].push(i)}if(p.length===1){let [u,v]=p[0];L.pair[u][v]=L.pair[v][u]=i}return m})}
 function features(o){let d=o.g.length,L=data[d],W=K.signature(o),H=new Uint8Array(L.dim.length),R=Array.from({length:d},()=>new Uint8Array(32)),sizes=o.g.map(g=>o.g.filter(x=>x===g).length);
 for(let i=1;i<W.length;i++){let p=K.patterns[d][i],r=p.length,m=W[i];for(let z=m>>>0;z;z&=z-1){let l=31-Math.clz32(z&-z);H[(r-1)*32+l]++;if(r===1){let[u,v]=p[0];R[u][l]++;R[v][l]++}}}
 return{o,W,H,R,sizes,w:W.reduce((s,x)=>s+pc(x),0),r:new Set(o.g).size}
 }
 function add(o){let d=o.g.length,L=data[d],q=features(o),id=L.states.length;L.states.push(q);for(let j=0;j<q.H.length;j++){let h=q.H[j],A=L.post[j].get(h);if(!A){A=[];L.post[j].set(h,A)}A.push(id)}stats.indexedStates++;stats.indexedVariants++}
 function count(map,bound,cap){let n=0;for(let [v,A] of map)if(v<=bound){n+=A.length;if(n>=cap)break}return n}
 function findMap(A,B){let d=A.o.g.length,L=data[d],domain=Array(d).fill(0),ALL=(1<<d)-1,assign=new Int8Array(d).fill(-1);
 for(let i=0;i<d;i++)for(let j=0;j<d;j++)if(A.sizes[i]<=B.sizes[j]){let ok=true;for(let l=0;l<32;l++)if(A.R[i][l]>B.R[j][l]){ok=false;break}if(ok)domain[i]|=1<<j}
 if(domain.some(m=>!m)){stats.domainReject++;return null}
 function pairOK(i,j,mask){for(let u=0;u<d;u++)if(mask>>u&1){let v=assign[u];if(A.o.g[u]===A.o.g[i]&&B.o.g[v]!==B.o.g[j])return false;if(A.W[L.pair[u][i]]&~B.W[L.pair[v][j]])return false}return true}
 function visit(mask,used){stats.searchNodes++;if(mask===ALL)return Array.from({length:d},(_,j)=>Array.from(assign).indexOf(j));let i=-1,opts=0,best=d+1;
 for(let u=0;u<d;u++)if(!(mask>>u&1)){let m=domain[u]&~used,z=0;for(let t=m;t;t&=t-1){let v=31-Math.clz32(t&-t);if(pairOK(u,v,mask))z|=1<<v}let n=pc(z);if(!n)return null;if(n<best){best=n;i=u;opts=z}}
 for(let t=opts;t;t&=t-1){let j=31-Math.clz32(t&-t);assign[i]=j;let S=mask|1<<i,ok=true;for(let k of L.byStub[i])if(K.patterns[d][k].length>1&&(L.pmask[k]&S)===L.pmask[k]){let m=K.patterns[d][k].map(([u,v])=>[assign[u],assign[v]]),ix=L.pidx.get(patternKey(m));if(A.W[k]&~B.W[ix]){ok=false;break}}if(ok){let p=visit(S,used|1<<j);if(p)return p}assign[i]=-1}
 return null}
 return visit(0,0)
 }
 function cover(o,ignore=null){stats.queries++;let d=o.g.length,L=data[d],P=features(o);if(!L.states.length)return null;let best=Infinity,which=-1;
 for(let j=0;j<P.H.length;j++){let n=count(L.post[j],P.H[j],best);if(n<best){best=n;which=j;if(!n)return null}}
 let order=Array.from({length:P.H.length},(_,i)=>i).sort((a,b)=>P.H[a]-P.H[b]);let lists=which<0?[L.states.map((_,i)=>i)]:[...L.post[which]].filter(([h])=>h<=P.H[which]).map(x=>x[1]);
 for(let A of lists)for(let id of A){stats.postings++;let q=L.states[id];if(q.o.id===ignore||q.w>P.w||q.r<P.r)continue;let ok=true;for(let j of order)if(q.H[j]>P.H[j]){ok=false;break}if(!ok){stats.histReject++;continue}stats.variantChecks++;let p=findMap(q,P);if(p)return{id:q.o.id,p}}
 return null}
 return{add,cover,stats,weight:o=>features(o).w,roots:o=>features(o).r}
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
function hashText(s){let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619)>>>0;return h.toString(16).padStart(8,"0")}
function targetCheckpoint(run){return{stats:run.stats,parents:run.states.map(o=>{let x=o.origin,key=hashText(o.key),w=hashText(o.V.join(","));return x.leaf?["L",x.leaf,key,w]:[x.A,x.B,x.a,x.pA.join(""),x.pB.join(""),key,w]})}}
function restoreTargetCheckpoint(ck){let K=portKit(ck.stats.k,ck.stats.target),Q=[];for(let r of ck.parents){let p,origin;if(r[0]==="L"){let d=r[1];p={g:Array(d).fill(0),V:K.patterns[d].map(p=>p.length<=1?1:0)};origin={leaf:d}}else{let [A,B,a,u,v]=r,pA=[...u].map(Number),pB=[...v].map(Number),i=K.perms[Q[A].g.length].findIndex(q=>q.join("")===u),j=K.perms[Q[B].g.length].findIndex(q=>q.join("")===v);p=K.join(K.permute(Q[A],i),K.permute(Q[B],j),a);if(p.kind!=="profile")throw Error("checkpoint join not a profile");origin={A,B,a,pA,pB}}
 let z=K.canon(p);if(hashText(z.key)!==r.at(-2)||hashText(z.V.join(","))!==r.at(-1))throw Error("checkpoint hash mismatch "+Q.length);let id=Q.length;Q.push({...z,id,tag:"q"+id,origin})}return{stats:ck.stats,states:Q}}

function indexControls(run,count){
 let K=portKit(run.stats.k,run.stats.target),by=Array.from({length:run.stats.k+1},(_,d)=>run.states.filter(o=>o.g.length===d)),seed=0x4cb1d8f3,rng=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0},p=0,n=0;
 for(let i=0;i<count;i++){let d=3+rng()%(run.stats.k-2),Q=by[d][rng()%by[d].length],P=by[d][rng()%by[d].length];
 if(i%2===0){P=K.permute(Q,rng()%K.perms[d].length);P={...P,W:P.W.map((m,j)=>j&&rng()%3===0?(m|1<<(rng()%30))>>>0:m)}}
 let I=makeCoverIndex(K,run.stats.k);I.add(Q);let r=I.cover(P),exists=false;for(let j=0;j<K.perms[d].length;j++)if(K.subset(K.permute(Q,j),P)){exists=true;break}
 if(!!r!==exists)throw Error("index/brute mismatch");if(r){let j=K.perms[d].findIndex(q=>q.join(",")===r.p.join(","));if(j<0||!K.subset(K.permute(Q,j),P))throw Error("bad witness");p++}else n++
 }return{count,positive:p,negative:n}
}
function oldRestore(ck){function portKit(max=4,target=[4,8,16,32]){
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
function hashText(s){let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619)>>>0;return h.toString(16).padStart(8,"0")}
function targetCheckpoint(run){return{stats:run.stats,parents:run.states.map(o=>{let x=o.origin,key=hashText(o.key),w=hashText(o.V.join(","));return x.leaf?["L",x.leaf,key,w]:[x.A,x.B,x.a,x.pA.join(""),x.pB.join(""),key,w]})}}
function restoreTargetCheckpoint(ck){let K=portKit(ck.stats.k,ck.stats.target),Q=[];for(let r of ck.parents){let p,origin;if(r[0]==="L"){let d=r[1];p={g:Array(d).fill(0),V:K.patterns[d].map(p=>p.length<=1?1:0)};origin={leaf:d}}else{let [A,B,a,u,v]=r,pA=[...u].map(Number),pB=[...v].map(Number),i=K.perms[Q[A].g.length].findIndex(q=>q.join("")===u),j=K.perms[Q[B].g.length].findIndex(q=>q.join("")===v);p=K.join(K.permute(Q[A],i),K.permute(Q[B],j),a);if(p.kind!=="profile")throw Error("checkpoint join not a profile");origin={A,B,a,pA,pB}}
 let z=K.canon(p);if(hashText(z.key)!==r.at(-2)||hashText(z.V.join(","))!==r.at(-1))throw Error("checkpoint hash mismatch "+Q.length);let id=Q.length;Q.push({...z,id,tag:"q"+id,origin})}return{stats:ck.stats,states:Q}}

return restoreTargetCheckpoint(ck)}
const fs=require("fs"),get=(name,def)=>process.argv.find(x=>x.startsWith("--"+name+"="))?.split("=")[1]||def,reb=get("rebase",null),arg=get("resume",reb||"GeneralCarvingSixRefined10001.json"),ck=JSON.parse(fs.readFileSync(arg,"utf8")),prefix=reb?rebaseRun(oldRestore(ck)):restoreTargetCheckpoint(ck);
if(process.argv.includes("--audit-index")){console.log(JSON.stringify({states:prefix.states.length,indexControls:indexControls(prefix,800)}));process.exit(0)}
if(process.argv.includes("--restore-only")){console.log(JSON.stringify({states:prefix.states.length,verified:true}));process.exit(0)}
let r=fastIndexedTargetClosure(6,[4,8,16,32],{cap:Number(get("cap","20000")),timeMs:Number(get("time","120000"))},prefix);console.log(JSON.stringify(targetCheckpoint(r)))
