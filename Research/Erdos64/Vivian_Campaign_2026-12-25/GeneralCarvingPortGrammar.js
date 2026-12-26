function portKit(max=4,target=[4,8,16,32]){
 const K=p=>p.map(([i,j])=>[Math.min(i,j),Math.max(i,j)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";"),patterns=[],indices=[],perms=[],remap=[];
 for(let d=0;d<=max;d++){let P=[];for(let m=0;m<1<<d;m++){let S=Array.from({length:d},(_,i)=>i).filter(i=>m>>i&1);if(S.length%2)continue;function match(L,p){if(!L.length){P.push(p);return}let u=L[0];for(let j=1;j<L.length;j++)match(L.slice(1).filter((_,i)=>i!==j-1),[...p,[u,L[j]]])}match(S,[])}P.sort((a,b)=>a.length-b.length||K(a).localeCompare(K(b)));patterns[d]=P;indices[d]=new Map(P.map((p,i)=>[K(p),i]));let Q=[];function rec(p,left){if(!left.length){Q.push(p);return}for(let v of left)rec([...p,v],left.filter(x=>x!==v))}rec([],Array.from({length:d},(_,i)=>i));perms[d]=Q;remap[d]=Q.map(p=>P.map(M=>indices[d].get(K(M.map(([i,j])=>[p[i],p[j]])))))}
 function norm(g){let M=new Map;return g.map(x=>{if(!M.has(x))M.set(x,M.size);return M.get(x)})}
 function permute(o,i){let d=o.g.length,p=perms[d][i];return{g:norm(p.map(j=>o.g[j])),V:remap[d][i].map(j=>o.V[j]),p}}
 function key(o){return o.g.join(",")+"|"+o.V.join(",")}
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
 function subset(Q,P){if(Q.g.length!==P.g.length)return false;for(let i=0;i<Q.g.length;i++)for(let j=i+1;j<Q.g.length;j++)if(Q.g[i]===Q.g[j]&&P.g[i]!==P.g[j])return false;return Q.V.every((m,i)=>(m&~P.V[i])===0)}
 return {patterns,perms,remap,canon,permute,variants,key,fromCatalogue,tables,join,subset}
}
function directCarving(k,target,opts={}){
 let K=portKit(k,target),Q=[],seen=new Map,raw=new Map,variantCache=new Map,deadline=Date.now()+(opts.timeMs||60000);
 let stats={k,target,expanded:0,states:0,pairs:0,variantPairs:0,duplicate:0,cycle:0,accepted:0,new:0,byCut:{},stopped:null,complete:false,zero:null};
 function add(o,origin){let rk=K.key(o),p=raw.get(rk);if(!p){p=K.canon(o);if(raw.size>=100000)raw.clear();raw.set(rk,p)}if(seen.has(p.key))return seen.get(p.key);let i=Q.length,q={...p,id:i,tag:"q"+i,origin};Q.push(q);seen.set(p.key,i);stats.byCut[q.g.length]=(stats.byCut[q.g.length]||0)+1;return i}
 for(let d=3;d<=k;d++)add({g:Array(d).fill(0),V:K.patterns[d].map(p=>p.length<=1?1:0)},{leaf:d});
 function variants(o,a,mode){let key=o.id+":"+a+":"+mode,q=variantCache.get(key);if(!q){q=K.variants(o,a,mode);variantCache.set(key,q)}return q}
 outer:for(let i=0;i<Q.length;i++){let A=Q[i],d=A.g.length;for(let j=0;j<=i;j++){stats.pairs++;let B=Q[j],e=B.g.length;
 for(let a=Math.max(0,Math.ceil((d+e-k)/2));a<=Math.min(d,e);a++){let X=variants(A,a,"A"),Y=variants(B,a,"B");for(let x of X)for(let y of Y){stats.variantPairs++;let p=K.join(x,y,a);if(p.kind==="duplicate"){stats.duplicate++;continue}if(p.kind==="cycle"){stats.cycle++;continue}stats.accepted++;if(!p.g.length){stats.zero={A:i,B:j,a,pA:x.p,pB:y.p};stats.stopped="complete target-free graph";break outer}
 let sz=Q.length,id=add(p,{A:i,B:j,a,pA:x.p,pB:y.p});if(Q.length>sz){stats.new++;if(Q.length>(opts.cap||10000)){stats.stopped="state cap";break outer}}
 }if(Date.now()>deadline){stats.stopped="time cap";break outer}
 }
 }stats.expanded++;if(i+1===Q.length)stats.complete=true
 }stats.states=Q.length;return{stats,states:Q}
}
function dominantCarving(k,target,opts={}){
 let K=portKit(k,target),Q=[],seen=new Map,raw=new Map,covered=new Map,variantCache=new Map,L=Array.from({length:k+1},()=>[]),deadline=Date.now()+(opts.timeMs||60000);
 let stats={k,target,expanded:0,states:0,pairs:0,variantPairs:0,duplicate:0,cycle:0,accepted:0,new:0,dominated:0,domChecks:0,domVariantChecks:0,byCut:{},stopped:null,complete:false,zero:null};
 const pc=x=>{let c=0;for(;x;x&=x-1)c++;return c},weight=o=>o.V.reduce((a,x)=>a+pc(x),0),rootCount=o=>new Set(o.g).size;
 function label(o){let d=o.g.length,M=new Map;for(let i=0;i<K.perms[d].length;i++){let p=K.permute(o,i),key=K.key(p);if(!M.has(key))M.set(key,{...p,id:o.id,tag:o.tag,w:weight(p),r:rootCount(p)})}L[d].push(...M.values())}
 function cover(o){stats.domChecks++;let w=weight(o),r=rootCount(o),ix=Array.from({length:o.V.length-1},(_,i)=>i+1).sort((a,b)=>pc(o.V[a])-pc(o.V[b]));for(let q of L[o.g.length]){if(q.w>w||q.r<r)continue;stats.domVariantChecks++;let ok=true;for(let i of ix)if(q.V[i]&~o.V[i]){ok=false;break}if(!ok)continue;for(let i=0;i<o.g.length&&ok;i++)for(let j=i+1;j<o.g.length;j++)if(q.g[i]===q.g[j]&&o.g[i]!==o.g[j])ok=false;if(ok)return q}return null}
 function add(o,origin){let rk=K.key(o),cached=covered.get(rk);if(cached!==undefined){stats.dominated++;return cached}let p=raw.get(rk);if(!p){p=K.canon(o);if(raw.size>=50000)raw.clear();raw.set(rk,p)}if(seen.has(p.key)){stats.dominated++;return seen.get(p.key)}
 let old=cover(o);if(old){stats.dominated++;if(covered.size>=100000)covered.clear();covered.set(rk,old.id);return old.id}
 let i=Q.length,q={...p,id:i,tag:"q"+i,origin};Q.push(q);seen.set(p.key,i);stats.byCut[q.g.length]=(stats.byCut[q.g.length]||0)+1;label(q);return i}
 for(let d=3;d<=k;d++)add({g:Array(d).fill(0),V:K.patterns[d].map(p=>p.length<=1?1:0)},{leaf:d});
 function variants(o,a,mode){let key=o.id+":"+a+":"+mode,q=variantCache.get(key);if(!q){q=K.variants(o,a,mode);variantCache.set(key,q)}return q}
 outer:for(let i=0;i<Q.length;i++){let A=Q[i],d=A.g.length;for(let j=0;j<=i;j++){stats.pairs++;let B=Q[j],e=B.g.length;
 for(let a=Math.max(0,Math.ceil((d+e-k)/2));a<=Math.min(d,e);a++){let X=variants(A,a,"A"),Y=variants(B,a,"B");for(let x of X)for(let y of Y){stats.variantPairs++;let p=K.join(x,y,a);if(p.kind==="duplicate"){stats.duplicate++;continue}if(p.kind==="cycle"){stats.cycle++;continue}stats.accepted++;if(!p.g.length){stats.zero={A:i,B:j,a,pA:x.p,pB:y.p};stats.stopped="complete target-free graph";break outer}
 let sz=Q.length,id=add(p,{A:i,B:j,a,pA:x.p,pB:y.p});if(Q.length>sz){stats.new++;if(Q.length>(opts.cap||10000)){stats.stopped="state cap";break outer}}
 }if(Date.now()>deadline){stats.stopped="time cap";break outer}
 }
 }stats.expanded++;if(i+1===Q.length)stats.complete=true
 }stats.states=Q.length;stats.labelled=L.map(x=>x.length);return{stats,states:Q}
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
function exactClosureAudit(run){
 let K=literalKit(run.stats.target),Q=run.states,known=new Set(Q.map(o=>o.key)),cache=new Map,stats={states:Q.length,derivations:0,leaf:0,pairs:0,variantPairs:0,duplicate:0,cycle:0,accepted:0,missing:[],complete:[]};
 // Verify each physical derivation abstractly in recorded order, with separate tracing.
 for(let o of Q){let x=o.origin;if(x.leaf){let p={g:Array(x.leaf).fill(0),V:K.pat[x.leaf].map(p=>p.length<=1?1:0)};if(K.canon(p).key!==o.key)throw Error("leaf mismatch");stats.leaf++}else{if(x.A>=o.id||x.B>=o.id)throw Error("parent order");let p=K.join(K.remap(Q[x.A],x.pA),K.remap(Q[x.B],x.pB),x.a);if(p.kind!=="profile"||K.canon(p).key!==o.key)throw Error("derivation mismatch "+o.id);stats.derivations++}}
 function variants(o,a,mode){let k=o.id+":"+a+":"+mode,q=cache.get(k);if(!q){q=K.variants(o,a,mode);cache.set(k,q)}return q}
 for(let i=0;i<Q.length;i++)for(let j=0;j<=i;j++){let A=Q[i],B=Q[j],d=A.g.length,e=B.g.length;stats.pairs++;
 for(let a=Math.max(0,Math.ceil((d+e-run.stats.k)/2));a<=Math.min(d,e);a++)for(let x of variants(A,a,"A"))for(let y of variants(B,a,"B")){stats.variantPairs++;let p=K.join(x,y,a);if(p.kind==="duplicate"){stats.duplicate++;continue}if(p.kind==="cycle"){stats.cycle++;continue}stats.accepted++;if(!p.g.length)stats.complete.push({i,j,a});else if(!known.has(K.canon(p).key))stats.missing.push({i,j,a,p})}}
 return stats
}
function dominantAudit(run){
 let K=literalKit(run.stats.target),Q=run.states,cache=new Map,all=Array.from({length:5},()=>[]),memo=new Map,stats={states:Q.length,pairs:0,variantPairs:0,duplicate:0,cycle:0,accepted:0,covered:0,missing:[],complete:[]};
 function subset(a,b){for(let i=0;i<a.g.length;i++)for(let j=i+1;j<a.g.length;j++)if(a.g[i]===a.g[j]&&b.g[i]!==b.g[j])return false;return a.V.every((m,i)=>(m&~b.V[i])===0)}
 for(let o of Q){let M=new Map;for(let p of K.perms[o.g.length]){let q=K.remap(o,p);M.set(K.key(q),q)}all[o.g.length].push(...M.values())}
 for(let d=3;d<=4;d++){let leaf={g:Array(d).fill(0),V:K.pat[d].map(p=>p.length<=1?1:0)};if(!all[d].some(q=>subset(q,leaf)))throw Error("leaf not covered")}
 function variants(o,a,mode){let k=o.id+":"+a+":"+mode,q=cache.get(k);if(!q){q=K.variants(o,a,mode);cache.set(k,q)}return q}
 for(let i=0;i<Q.length;i++)for(let j=0;j<=i;j++){let A=Q[i],B=Q[j],d=A.g.length,e=B.g.length;stats.pairs++;
 for(let a=Math.max(0,Math.ceil((d+e-run.stats.k)/2));a<=Math.min(d,e);a++)for(let x of variants(A,a,"A"))for(let y of variants(B,a,"B")){stats.variantPairs++;let p=K.join(x,y,a);if(p.kind==="duplicate"){stats.duplicate++;continue}if(p.kind==="cycle"){stats.cycle++;continue}stats.accepted++;if(!p.g.length){stats.complete.push({i,j,a});continue}let cp=K.canon(p),key=cp.key,covered=memo.get(key);if(covered===undefined){covered=all[p.g.length].some(q=>subset(q,cp));memo.set(key,covered)}if(covered)stats.covered++;else stats.missing.push({i,j,a,p})}}
 return stats
}
function hash(s){let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619)>>>0;return h.toString(16).padStart(8,"0")}
function compactCheckpoint(result){return {stats:result.stats,parents:result.states.map(o=>{let r=o.origin,h=hash(o.key);return r.leaf?["L",r.leaf,h]:[r.A,r.B,r.a,r.pA.join(""),r.pB.join(""),h]})}}
function restoreCheckpoint(ck){let K=portKit(ck.stats.k,ck.stats.target),Q=[];for(let r of ck.parents){let z,origin;if(r[0]==="L"){let d=r[1];z={g:Array(d).fill(0),V:K.patterns[d].map(p=>p.length<=1?1:0)};origin={leaf:d}}else{let [A,B,a,x,y]=r,pA=[...x].map(Number),pB=[...y].map(Number),i=K.perms[Q[A].g.length].findIndex(p=>p.join("")===x),j=K.perms[Q[B].g.length].findIndex(p=>p.join("")===y);z=K.join(K.permute(Q[A],i),K.permute(Q[B],j),a);if(z.kind!=="profile")throw Error("parent not a profile");origin={A,B,a,pA,pB}}
 let p=K.canon(z);if(hash(p.key)!==r.at(-1))throw Error("checkpoint hash mismatch "+Q.length);let id=Q.length;Q.push({...p,id,tag:"q"+id,origin})}return Q}

const fs=require("fs");
const arg=process.argv.find(x=>x.startsWith("--restore="));
if(arg){const ck=JSON.parse(fs.readFileSync(arg.slice(10),"utf8"));console.log(JSON.stringify({stats:ck.stats,states:restoreCheckpoint(ck)}));process.exit(0)}
const get=(name,def)=>process.argv.find(x=>x.startsWith("--"+name+"="))?.split("=")[1]||def,k=Number(get("k","4")),target=get("targets","4,8,16,32").split(",").map(Number),opts={cap:Number(get("cap","10000")),timeMs:Number(get("time","120000"))};
if(k===4&&target.join(",")==="4,8,16,32"&&!process.argv.includes("--dominant")&&!process.argv.includes("--exact")){
 const exact=directCarving(k,target,opts),dominant=dominantCarving(k,target,opts);if(!exact.stats.complete||!dominant.stats.complete)throw Error("incomplete default audit");const independent=exactClosureAudit(exact),independentDominant=dominantAudit(dominant);if(independent.missing.length||independent.complete.length||independentDominant.missing.length||independentDominant.complete.length)throw Error("closure failed");console.log(JSON.stringify({exact,dominant,independent,independentDominant},null,2))
}else{
 const r=process.argv.includes("--dominant")?dominantCarving(k,target,opts):directCarving(k,target,opts);console.log(JSON.stringify(process.argv.includes("--compact")?compactCheckpoint(r):r,null,2))
}
