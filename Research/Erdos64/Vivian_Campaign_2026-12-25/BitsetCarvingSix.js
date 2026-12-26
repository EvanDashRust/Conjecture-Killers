// Pass 171: exact orthant-bitset cover index and monotone retirement refresh.
function basePortKit(max=4,target=[4,8,16,32]){
 const enc=p=>{let z=0;for(let [u,v] of p)z|=(v+1)<<(4*u)|(u+1)<<(4*v);return z>>>0},numIndex=[];const K=p=>p.map(([i,j])=>[Math.min(i,j),Math.max(i,j)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";"),patterns=[],indices=[],perms=[],remap=[];
 for(let d=0;d<=max;d++){let P=[];for(let m=0;m<1<<d;m++){let S=Array.from({length:d},(_,i)=>i).filter(i=>m>>i&1);if(S.length%2)continue;function match(L,p){if(!L.length){P.push(p);return}let u=L[0];for(let j=1;j<L.length;j++)match(L.slice(1).filter((_,i)=>i!==j-1),[...p,[u,L[j]]])}match(S,[])}P.sort((a,b)=>a.length-b.length||K(a).localeCompare(K(b)));patterns[d]=P;numIndex[d]=new Map(P.map((p,i)=>[enc(p),i]));indices[d]=new Map(P.map((p,i)=>[K(p),i]));let Q=[];function rec(p,left){if(!left.length){Q.push(p);return}for(let v of left)rec([...p,v],left.filter(x=>x!==v))}rec([],Array.from({length:d},(_,i)=>i));perms[d]=Q;remap[d]=new Map}
 function norm(g){let M=new Map;return g.map(x=>{if(!M.has(x))M.set(x,M.size);return M.get(x)})}

 const sigCache=Array.from({length:max+1},()=>new Map);function sigMask(m,r){if(!r)return 1;let C=sigCache[r],v=C.get(m);if(v!==undefined)return v;v=0;for(let l=0;l<32;l++)if(m>>>l&1)for(let t of target){let x=t-l-2*r;if(x>=0&&x<32)v|=1<<x}v>>>=0;C.set(m,v);return v}
 function signature(o){return o.W||o.V.map((m,i)=>sigMask(m,patterns[o.g.length][i].length))}
 function permute(o,i){let d=o.g.length,p=perms[d][i],W=signature(o),R=remap[d].get(i);if(!R){R=patterns[d].map(M=>{let z=0;for(let [u,v] of M){let a=p[u],b=p[v];z|=(b+1)<<(4*a)|(a+1)<<(4*b)}return numIndex[d].get(z>>>0)});if(remap[d].size>=Math.max(128,Math.floor(300000/patterns[d].length)))remap[d].clear();remap[d].set(i,R)}return{g:norm(p.map(j=>o.g[j])),V:R.map(j=>o.V[j]),W:R.map(j=>W[j]),p}}
 const twinCache=new WeakMap;function twinGroups(o){let old=twinCache.get(o);if(old)return old;let d=o.g.length,t=Array.from({length:d},(_,i)=>i),base=key(o);for(let u=0;u<d;u++)for(let v=u+1;v<d;v++){if(t[u]===t[v])continue;let p=Array.from({length:d},(_,i)=>i);[p[u],p[v]]=[p[v],p[u]];if(key(permute(o,permIndex[d].get(p.join(","))))===base){let a=t[v],b=t[u];t=t.map(x=>x===a?b:x)}}twinCache.set(o,t);return t}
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
 let twins=Array.from({length:d},(_,i)=>i);let base=key(o);
 for(let G of groups)for(let i=0;i<G.length;i++)for(let j=i+1;j<G.length;j++){let u=G[i],v=G[j];if(twins[u]===twins[v])continue;let p=Array.from({length:d},(_,t)=>t);[p[u],p[v]]=[p[v],p[u]];if(key(permute(o,permIndex[d].get(p.join(","))))===base){let old=twins[v],to=twins[u];twins=twins.map(x=>x===old?to:x)}}
 function recGroup(j,p){if(j===groups.length){let i=permIndex[d].get(p.join(",")),q=permute(o,i),k=key(q);canonStats.permutations++;if(!best||k<best.key)best={...q,key:k};return}function choose(L,z){if(!L.length){recGroup(j+1,[...p,...z]);return}let used=new Set;for(let u of L){if(used.has(twins[u]))continue;used.add(twins[u]);choose(L.filter(v=>v!==u),[...z,u])}}choose(groups[j],[])}recGroup(0,[]);return best
 }

 function fromCatalogue(o){let g=o.caps.flatMap((c,i)=>Array(c).fill(i)),d=g.length,V=patterns[d].map(p=>p.length===0?1:p.length===1?o.masks[g[p[0][0]]][g[p[0][1]]]:o.four[indices[4].get(K(p))-7]);return {g,V,id:o.id,n:o.min}}
 function variants(o,a,mode){let d=o.g.length,M=new Map;let I=[];if(mode==="A"){let t=twinGroups(o),earlier=t.map((x,i)=>t.reduce((m,y,j)=>m|(j<i&&y===x?1<<j:0),0));for(let m=0;m<1<<d;m++){if(earlier.some((x,i)=>(m>>i&1)&&((m&x)!==x)))continue;let p=[],q=[];for(let u=0;u<d;u++)(m>>u&1?p:q).push(u);if(p.length===a)I.push(permIndex[d].get([...p,...q].join(",")))}}else{for(let i=0;i<perms[d].length;i++){let p=perms[d][i];if(!p.slice(a).some((v,j)=>j&&p[a+j-1]>v))I.push(i)}}for(let i of I){let q=permute(o,i),k=key(q);if(!M.has(k))M.set(k,q)}return [...M.values()]}
 const limit=Math.max(...target),limitMask=limit===32?0xffffffff:(1<<limit)-1;let T=new Map;function tables(d,e,a){let k=[d,e,a].join(","),q=T.get(k);if(q)return q;let p=d+e-2*a;if(p>max||p<0)throw Error("bad parent");let comp=[],cycles=[],M=(1<<a)-1,mask=p=>p.reduce((m,[u,v])=>m|1<<u|1<<v,0)&M,groups=Array.from({length:1<<a},()=>[]);for(let j=0;j<patterns[e].length;j++)groups[mask(patterns[e][j])].push(j);
 for(let i=0;i<patterns[d].length;i++)for(let j of groups[mask(patterns[d][i])]){let X=patterns[d][i],Y=patterns[e][j],A=X.flat().filter(u=>u<a);
 let G=Array.from({length:d+e},()=>[]);for(let [u,v] of [...X,...Y.map(([u,v])=>[d+u,d+v]),...A.map(u=>[u,d+u])]){G[u].push(v);G[v].push(u)}let seen=new Set,ended=[],cyc=0,components=0;function parent(u){return u<d?u-a:d-a+u-d-a}
 for(let u=0;u<G.length;u++)if(G[u].length&&!seen.has(u)){let Q=[u],ends=[];seen.add(u);components++;for(let k=0;k<Q.length;k++){let v=Q[k];if(G[v].length===1)ends.push(v);for(let w of G[v])if(!seen.has(w)){seen.add(w);Q.push(w)}}if(!ends.length)cyc++;else if(ends.length===2)ended.push(ends.map(parent));else throw Error("bad degree")}
 if(cyc){if(cyc===1&&components===1)cycles.push({i,j,edges:A.length});continue}
 let k=numIndex[p].get(enc(ended));if(k===undefined)throw Error("bad matching");comp.push({i,j,k,edges:A.length})
 }q={comp,cycles,p};T.set(k,q);return q}
 let badCache=new Map;function bad(x,k){let key=x*(max+1)+k,t=badCache.get(key);if(t!==undefined)return t;t=0;for(let i=0;i<32;i++)if(x>>>i&1)for(let d of target){let j=d-k-i;if(j>=0&&j<32)t|=1<<j}badCache.set(key,t);return t}
 const sums=Array.from({length:max+1},()=>new Map);function sum(x,y,k){if(!x||!y)return 0;if(x>y)[x,y]=[y,x];let key=x*4294967296+y,t=limit<=16?sums[k].get(key):undefined;if(t!==undefined)return t;t=0;for(let z=x>>>0;z;z&=z-1){let i=31-Math.clz32(z&-z);if(i+k<32)t|=y<<(i+k)}t=(t&limitMask)>>>0;if(limit<=16){if(sums[k].size>100000)sums[k].clear();sums[k].set(key,t)}return t}
 function join(A,B,a){let d=A.g.length,e=B.g.length,Q=tables(d,e,a);for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if(A.g[i]===A.g[j]&&B.g[i]===B.g[j])return {kind:"duplicate"};
 for(let r of Q.cycles)if(bad(A.V[r.i],r.edges)&B.V[r.j])return{kind:"cycle"};
 let g=norm([...A.g.slice(a),...B.g.slice(a).map(u=>100+u)]),V=Array(patterns[Q.p].length).fill(0);for(let r of Q.comp){let x=A.V[r.i],y=B.V[r.j];if(x&&y)V[r.k]=(V[r.k]|sum(x,y,r.edges))>>>0;}
 return {kind:"profile",g,V}
 }
 function subset(Q,P){if(Q.g.length!==P.g.length)return false;for(let i=0;i<Q.g.length;i++)for(let j=i+1;j<Q.g.length;j++)if(Q.g[i]===Q.g[j]&&P.g[i]!==P.g[j])return false;return signature(Q).every((m,i)=>(m&~signature(P)[i])===0)}
 return {patterns,perms,remap,twinGroups,canon,permute,variants,key,fromCatalogue,tables,join,subset,signature,canonStats}
}

function portKit(max=4,target=[4,8,16,32]){
 const enc=p=>{let z=0;for(let [u,v] of p)z|=(v+1)<<(4*u)|(u+1)<<(4*v);return z>>>0},numIndex=[];const K=p=>p.map(([i,j])=>[Math.min(i,j),Math.max(i,j)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";"),patterns=[],indices=[],perms=[],remap=[];
 for(let d=0;d<=max;d++){let P=[];for(let m=0;m<1<<d;m++){let S=Array.from({length:d},(_,i)=>i).filter(i=>m>>i&1);if(S.length%2)continue;function match(L,p){if(!L.length){P.push(p);return}let u=L[0];for(let j=1;j<L.length;j++)match(L.slice(1).filter((_,i)=>i!==j-1),[...p,[u,L[j]]])}match(S,[])}P.sort((a,b)=>a.length-b.length||K(a).localeCompare(K(b)));patterns[d]=P;numIndex[d]=new Map(P.map((p,i)=>[enc(p),i]));indices[d]=new Map(P.map((p,i)=>[K(p),i]));let Q=[];function rec(p,left){if(!left.length){Q.push(p);return}for(let v of left)rec([...p,v],left.filter(x=>x!==v))}rec([],Array.from({length:d},(_,i)=>i));perms[d]=Q;remap[d]=new Map}
 const complements=patterns.map((P,d)=>{let groups=new Map,mask=p=>p.reduce((m,[u,v])=>m|1<<u|1<<v,0);for(let i=0;i<P.length;i++){let m=mask(P[i]);if(!groups.has(m))groups.set(m,[]);groups.get(m).push(i)}return P.map((N,i)=>{if(!N.length)return [0];let S=mask(N),A=Array(d).fill(-1);for(let[u,v]of N){A[u]=v;A[v]=u}let out=[];for(let j of groups.get(S)){let M=P[j],B=Array(d).fill(-1);for(let[u,v]of M){B[u]=v;B[v]=u}let visited=0,stack=[N[0][0]];while(stack.length){let u=stack.pop();if(visited>>u&1)continue;visited|=1<<u;stack.push(A[u],B[u])}if(visited===S)out.push(j)}return out})});
 function norm(g){let M=new Map;return g.map(x=>{if(!M.has(x))M.set(x,M.size);return M.get(x)})}

 const sigCache=Array.from({length:max+1},()=>new Map);function sigMask(m,r){if(!r)return 1;let C=sigCache[r],v=C.get(m);if(v!==undefined)return v;v=0;for(let l=0;l<32;l++)if(m>>>l&1)for(let t of target){let x=t-l-2*r;if(x>=0&&x<32)v|=1<<x}v>>>=0;C.set(m,v);return v}
 function rawSignature(o){return o.W||o.V.map((m,i)=>sigMask(m,patterns[o.g.length][i].length))}
 function contextSignature(o){let W=rawSignature(o);return complements[o.g.length].map(L=>L.reduce((m,i)=>(m|W[i])>>>0,0))}
 const subfields=patterns.map((P,d)=>P.map(N=>{let r=N.length;if(r<2)return null;let F=[];for(let m=1;m<(1<<r)-1;m++)F.push([m,numIndex[d].get(enc(N.filter((_,i)=>m>>i&1)))]);return F})),satCache=Array.from({length:Math.floor(max/2)+1},()=>new Map),satStats={queries:0,hits:0};
 function unavoidable(r,F,M){let L=Math.max(...target)-2*r,lim=(1<<(L+1))-1,cache=satCache[r],key=F.map(([m,i])=>M[i]).join(","),old=cache.get(key);satStats.queries++;if(old!==undefined){satStats.hits++;return old}let U=new Uint32Array(1<<r);for(let[m,i] of F)U[m]=M[i];let values=Array(r).fill(0),safe=0,ALL=(1<<r)-1,last=1<<(r-1);
 function sums(m){let n=0;for(let i=0;i<r;i++)if(m>>i&1)n+=values[i];return n}
 function visit(i,total){if(safe===lim)return;if(i===r-1){let allow=(1<<(L-total+1))-1;for(let m=last;m<ALL;m++)if(m&last){let x=sums(m^last);allow&=~(U[m]>>>x)}safe|=allow<<total;return}let b=1<<i;for(let x=0;x<=L-total;x++){values[i]=x;let fail=false;for(let m=b;m<(b<<1);m++)if(U[m]>>>sums(m)&1){fail=true;break}if(!fail)visit(i+1,total+x)}}
 visit(0,0);let out=(lim&~safe)>>>0;if(cache.size>=250000)cache.clear();cache.set(key,out);return out}
 function signature(o){if(o.C)return o.C;let d=o.g.length,M=contextSignature(o);for(let i=0;i<M.length;i++)if(subfields[d][i])M[i]=(M[i]|unavoidable(patterns[d][i].length,subfields[d][i],M))>>>0;o.C=M;return M}
 function permute(o,i){let d=o.g.length,p=perms[d][i],W=rawSignature(o),C=signature(o),R=remap[d].get(i);if(!R){R=patterns[d].map(M=>{let z=0;for(let [u,v] of M){let a=p[u],b=p[v];z|=(b+1)<<(4*a)|(a+1)<<(4*b)}return numIndex[d].get(z>>>0)});if(remap[d].size>=Math.max(128,Math.floor(300000/patterns[d].length)))remap[d].clear();remap[d].set(i,R)}return{g:norm(p.map(j=>o.g[j])),V:R.map(j=>o.V[j]),W:R.map(j=>W[j]),C:R.map(j=>C[j]),p}}
 const twinCache=new WeakMap;function twinGroups(o){let old=twinCache.get(o);if(old)return old;let d=o.g.length,t=Array.from({length:d},(_,i)=>i),base=key(o);for(let u=0;u<d;u++)for(let v=u+1;v<d;v++){if(t[u]===t[v])continue;let p=Array.from({length:d},(_,i)=>i);[p[u],p[v]]=[p[v],p[u]];if(key(permute(o,permIndex[d].get(p.join(","))))===base){let a=t[v],b=t[u];t=t.map(x=>x===a?b:x)}}twinCache.set(o,t);return t}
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
 let twins=Array.from({length:d},(_,i)=>i);let base=key(o);
 for(let G of groups)for(let i=0;i<G.length;i++)for(let j=i+1;j<G.length;j++){let u=G[i],v=G[j];if(twins[u]===twins[v])continue;let p=Array.from({length:d},(_,t)=>t);[p[u],p[v]]=[p[v],p[u]];if(key(permute(o,permIndex[d].get(p.join(","))))===base){let old=twins[v],to=twins[u];twins=twins.map(x=>x===old?to:x)}}
 function recGroup(j,p){if(j===groups.length){let i=permIndex[d].get(p.join(",")),q=permute(o,i),k=key(q);canonStats.permutations++;if(!best||k<best.key)best={...q,key:k};return}function choose(L,z){if(!L.length){recGroup(j+1,[...p,...z]);return}let used=new Set;for(let u of L){if(used.has(twins[u]))continue;used.add(twins[u]);choose(L.filter(v=>v!==u),[...z,u])}}choose(groups[j],[])}recGroup(0,[]);return best
 }

 function fromCatalogue(o){let g=o.caps.flatMap((c,i)=>Array(c).fill(i)),d=g.length,V=patterns[d].map(p=>p.length===0?1:p.length===1?o.masks[g[p[0][0]]][g[p[0][1]]]:o.four[indices[4].get(K(p))-7]);return {g,V,id:o.id,n:o.min}}
 function variants(o,a,mode){let d=o.g.length,M=new Map;let I=[];if(mode==="A"){let t=twinGroups(o),earlier=t.map((x,i)=>t.reduce((m,y,j)=>m|(j<i&&y===x?1<<j:0),0));for(let m=0;m<1<<d;m++){if(earlier.some((x,i)=>(m>>i&1)&&((m&x)!==x)))continue;let p=[],q=[];for(let u=0;u<d;u++)(m>>u&1?p:q).push(u);if(p.length===a)I.push(permIndex[d].get([...p,...q].join(",")))}}else{for(let i=0;i<perms[d].length;i++){let p=perms[d][i];if(!p.slice(a).some((v,j)=>j&&p[a+j-1]>v))I.push(i)}}for(let i of I){let q=permute(o,i),k=key(q);if(!M.has(k))M.set(k,q)}return [...M.values()]}
 const limit=Math.max(...target),limitMask=limit===32?0xffffffff:(1<<limit)-1;let T=new Map;function tables(d,e,a){let k=[d,e,a].join(","),q=T.get(k);if(q)return q;let p=d+e-2*a;if(p>max||p<0)throw Error("bad parent");let comp=[],cycles=[],M=(1<<a)-1,mask=p=>p.reduce((m,[u,v])=>m|1<<u|1<<v,0)&M,groups=Array.from({length:1<<a},()=>[]);for(let j=0;j<patterns[e].length;j++)groups[mask(patterns[e][j])].push(j);
 for(let i=0;i<patterns[d].length;i++)for(let j of groups[mask(patterns[d][i])]){let X=patterns[d][i],Y=patterns[e][j],A=X.flat().filter(u=>u<a);
 let G=Array.from({length:d+e},()=>[]);for(let [u,v] of [...X,...Y.map(([u,v])=>[d+u,d+v]),...A.map(u=>[u,d+u])]){G[u].push(v);G[v].push(u)}let seen=new Set,ended=[],cyc=0,components=0;function parent(u){return u<d?u-a:d-a+u-d-a}
 for(let u=0;u<G.length;u++)if(G[u].length&&!seen.has(u)){let Q=[u],ends=[];seen.add(u);components++;for(let k=0;k<Q.length;k++){let v=Q[k];if(G[v].length===1)ends.push(v);for(let w of G[v])if(!seen.has(w)){seen.add(w);Q.push(w)}}if(!ends.length)cyc++;else if(ends.length===2)ended.push(ends.map(parent));else throw Error("bad degree")}
 if(cyc){if(cyc===1&&components===1)cycles.push({i,j,edges:A.length});continue}
 let k=numIndex[p].get(enc(ended));if(k===undefined)throw Error("bad matching");comp.push({i,j,k,edges:A.length})
 }q={comp,cycles,p};T.set(k,q);return q}
 let badCache=new Map;function bad(x,k){let key=x*(max+1)+k,t=badCache.get(key);if(t!==undefined)return t;t=0;for(let i=0;i<32;i++)if(x>>>i&1)for(let d of target){let j=d-k-i;if(j>=0&&j<32)t|=1<<j}badCache.set(key,t);return t}
 const sums=Array.from({length:max+1},()=>new Map);function sum(x,y,k){if(!x||!y)return 0;if(x>y)[x,y]=[y,x];let key=x*4294967296+y,t=limit<=16?sums[k].get(key):undefined;if(t!==undefined)return t;t=0;for(let z=x>>>0;z;z&=z-1){let i=31-Math.clz32(z&-z);if(i+k<32)t|=y<<(i+k)}t=(t&limitMask)>>>0;if(limit<=16){if(sums[k].size>100000)sums[k].clear();sums[k].set(key,t)}return t}
 function join(A,B,a){let d=A.g.length,e=B.g.length,Q=tables(d,e,a);for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if(A.g[i]===A.g[j]&&B.g[i]===B.g[j])return {kind:"duplicate"};
 for(let r of Q.cycles)if(bad(A.V[r.i],r.edges)&B.V[r.j])return{kind:"cycle"};
 let g=norm([...A.g.slice(a),...B.g.slice(a).map(u=>100+u)]),V=Array(patterns[Q.p].length).fill(0);for(let r of Q.comp){let x=A.V[r.i],y=B.V[r.j];if(x&&y)V[r.k]=(V[r.k]|sum(x,y,r.edges))>>>0;}
 return {kind:"profile",g,V}
 }
 function subset(Q,P){if(Q.g.length!==P.g.length)return false;for(let i=0;i<Q.g.length;i++)for(let j=i+1;j<Q.g.length;j++)if(Q.g[i]===Q.g[j]&&P.g[i]!==P.g[j])return false;return signature(Q).every((m,i)=>(m&~signature(P)[i])===0)}
 return {patterns,perms,remap,complements,contextSignature,satStats,rawSignature,twinGroups,canon,permute,variants,key,fromCatalogue,tables,join,subset,signature,canonStats}
}

function makeCoverIndex(K,max,opts={}){
 const pc=x=>{let c=0;while(x){x&=x-1;c++}return c},data=Array.from({length:max+1},(_,d)=>({states:[],post:[],root:[],limits:[],dim:[],pidx:null,byStub:null})),stats={queries:0,postings:0,variantChecks:0,indexedVariants:0,indexedStates:0,histReject:0,domainReject:0,searchNodes:0,wordVisits:0,wordIntersections:0,capacity:opts.capacity||65536};
 function patternKey(p){let z=0;for(let[u,v]of p)z|=(v+1)<<(4*u)|(u+1)<<(4*v);return z>>>0}
 for(let d=0;d<=max;d++){let L=data[d],R=Math.floor(d/2);L.dim=Array.from({length:R*32},(_,i)=>i);L.limits=L.dim.map(j=>K.patterns[d].filter(p=>p.length===1+Math.floor(j/32)).length);L.post=L.dim.map((j)=>Array.from({length:L.limits[j]},()=>null));L.root=Array.from({length:d+1},()=>null);L.pidx=new Map(K.patterns[d].map((p,i)=>[patternKey(p),i]));L.pair=Array.from({length:d},()=>Array(d));L.byStub=Array.from({length:d},()=>[]);L.pmask=K.patterns[d].map((p,i)=>{let m=0;for(let [u,v] of p){m|=1<<u|1<<v;L.byStub[u].push(i);L.byStub[v].push(i)}if(p.length===1){let [u,v]=p[0];L.pair[u][v]=L.pair[v][u]=i}return m})}
 function features(o){let d=o.g.length,L=data[d],W=K.signature(o),H=new Uint16Array(L.dim.length),R=Array.from({length:d},()=>new Uint8Array(32)),sizes=o.g.map(g=>o.g.filter(x=>x===g).length);
 for(let i=1;i<W.length;i++){let p=K.patterns[d][i],r=p.length,m=W[i];for(let z=m>>>0;z;z&=z-1){let l=31-Math.clz32(z&-z);H[(r-1)*32+l]++;if(r===1){let[u,v]=p[0];R[u][l]++;R[v][l]++}}}
 return{o,W,H,R,sizes,w:W.reduce((s,x)=>s+pc(x),0),r:new Set(o.g).size}
 }

 function setBit(box,id){if(!box)box={bits:new Uint32Array(Math.ceil(stats.capacity/32)),words:[],n:0};let w=id>>>5;if(!box.bits[w])box.words.push(w);box.bits[w]|=1<<(id&31);box.n++;return box}
 function add(o){let d=o.g.length,L=data[d],q=features(o),id=L.states.length;if(id>=stats.capacity)throw Error("index capacity");L.states.push(q);for(let j=0;j<q.H.length;j++)for(let h=q.H[j];h<L.limits[j];h++)L.post[j][h]=setBit(L.post[j][h],id);for(let r=1;r<=q.r;r++)L.root[r]=setBit(L.root[r],id);stats.indexedStates++;stats.indexedVariants++}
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

 function cover(o,ignore=null){stats.queries++;let d=o.g.length,L=data[d],P=features(o),n=L.states.length;if(!n)return null;let masks=[];for(let j=0;j<P.H.length;j++)if(P.H[j]<L.limits[j]){let b=L.post[j][P.H[j]];if(!b)return null;if(b.n<n)masks.push(b)}let root=L.root[P.r];if(!root)return null;if(root.n<n)masks.push(root);masks.sort((a,b)=>a.n-b.n);let first=masks[0],words=first?first.words:Array.from({length:Math.ceil(n/32)},(_,i)=>i),rest=masks.slice(1);
 for(let w of words){stats.wordVisits++;let bit=first?first.bits[w]:0xffffffff;if(w===((n-1)>>>5)&&n%32)bit&=(1<<(n%32))-1;for(let b of rest){stats.wordIntersections++;bit&=b.bits[w];if(!bit)break}for(let m=bit;m;m&=m-1){let i=32*w+31-Math.clz32(m&-m),q=L.states[i];stats.postings++;if(q.o.id===ignore)continue;stats.variantChecks++;let p=findMap(q,P);if(p)return{id:q.o.id,p}}}
 return null}
 return{add,cover,stats,weight:o=>features(o).w,roots:o=>features(o).r}
}

function fastIndexedTargetClosure(k,target,opts={},prefix=null){
 let K=portKit(k,target),ix=makeCoverIndex(K,k),Q=[],seen=new Map,covered=new Map,variantCache=new Map,metaCache=new Map,deadline=Date.now()+(opts.timeMs||60000);
 let dead=new Set(opts.dead||[]);let stats={skippedRows:0,skippedPairs:0,dead:dead.size,cspNodes:0,pairConflictPrunes:0,assignmentDuplicates:0,fourConflictPrunes:0,k,target,prefixStates:prefix?.states.length||0,startExpanded:prefix?.stats.expanded||0,expanded:prefix?.stats.expanded||0,states:0,pairs:0,pairCuts:0,countRejected:0,allHallRejected:0,variantPairs:0,screenedVariantGroups:0,duplicate:0,cycle:0,accepted:0,new:0,dominated:0,byCut:{},stopped:null,complete:false,zero:null,hallHits:0,hallMisses:0};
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
 const permIndex=K.perms.map(Q=>new Map(Q.map((p,i)=>[p.join(","),i])));let variantVectors=0;
 function variants(o,a){let key=o.id+":"+a,z=variantCache.get(key);if(z)return z;let groups=new Map;for(let v of K.variants(o,a,"A")){let id=signature(rows(v,Array.from({length:a},(_,i)=>i))),L=groups.get(id);if(!L){L=[];groups.set(id,L)}L.push(v)}let count=0;for(let L of groups.values())count+=L.length;if(variantVectors+count>(opts.variantCap||6000)){variantCache.clear();variantVectors=0}variantCache.set(key,groups);variantVectors+=count;return groups}
 const fourIndex=Array.from({length:k+1},(_,d)=>{let M=new Map;for(let i=0;i<K.patterns[d].length;i++){let p=K.patterns[d][i];if(p.length===2){let z=0;for(let[u,v]of p)z|=(v+1)<<(4*u)|(u+1)<<(4*v);M.set(z>>>0,i)}}return M});function four(d,u,v,w,x){return fourIndex[d].get(((v+1)<<(4*u)|(u+1)<<(4*v)|(x+1)<<(4*w)|(w+1)<<(4*x))>>>0)}
 function assignments(A,B,a,seenFull){
 let d=A.g.length,e=B.g.length,assigned=new Int8Array(a).fill(-1),ALL=(1<<a)-1,out=[],twins=K.twinGroups(B);
 function ok(i,j,mask){for(let u=0;u<a;u++)if(mask>>u&1){let v=assigned[u];if(A.g[i]===A.g[u]&&B.g[j]===B.g[v]||A.V[pairIndex[d][i][u]]&B.W[pairIndex[e][j][v]]){stats.pairConflictPrunes++;return false}}return true}
 function fourOK(i,j,mask){if(a<4)return true;let s=[];for(let u=0;u<a;u++)if(mask>>u&1)s.push(u);if(s.length<3)return true;for(let h=0;h<s.length;h++)for(let l=h+1;l<s.length;l++)for(let m=l+1;m<s.length;m++){let u=s[h],v=s[l],w=s[m],U=assigned[u],V=assigned[v],W=assigned[w],p=[A.V[four(d,i,u,v,w)],A.V[four(d,i,v,u,w)],A.V[four(d,i,w,u,v)]],q=[B.W[four(e,j,U,V,W)],B.W[four(e,j,V,U,W)],B.W[four(e,j,W,U,V)]];if((p[0]&(q[1]|q[2]))||(p[1]&(q[0]|q[2]))||(p[2]&(q[0]|q[1]))){stats.fourConflictPrunes++;return false}}return true}
 function visit(mask,used){stats.cspNodes++;if(mask===ALL){let p=[...assigned,...Array.from({length:e-a},(_,i)=>i+a)],q=K.permute(B,permIndex[e].get(p.join(",")));q.p=p.map(i=>B.p[i]);let key=K.key(q);if(!seenFull.has(key)){seenFull.add(key);out.push(q)}else stats.assignmentDuplicates++;return}
 let i=-1,options=0,best=a+1;for(let u=0;u<a;u++)if(!(mask>>u&1)){let M=0;for(let z=ALL^used;z;z&=z-1){let v=31-Math.clz32(z&-z);if(ok(u,v,mask)&&fourOK(u,v,mask))M|=1<<v}let n=0;for(let z=M;z;z&=z-1)n++;if(!n)return;if(n<best){i=u;options=M;best=n}}
 let doneTwin=new Set;for(let z=options;z;z&=z-1){let v=31-Math.clz32(z&-z);if(doneTwin.has(twins[v]))continue;doneTwin.add(twins[v]);assigned[i]=v;visit(mask|1<<i,used|1<<v);assigned[i]=-1}}
 visit(0,0);return out
 }
 outer:for(let i=stats.startExpanded;i<Q.length;i++){let A=Q[i],d=A.g.length;if(dead.has(i)){stats.skippedRows++;stats.expanded++;continue}for(let j=0;j<=i;j++){if(dead.has(j)){stats.skippedPairs++;continue}if(Date.now()>deadline){stats.stopped="time cap";break outer}stats.pairs++;let B=Q[j],e=B.g.length;
 for(let a=Math.max(0,Math.ceil((d+e-k)/2));a<=Math.min(d,e);a++){stats.pairCuts++;let MA=meta(A,a),MB=meta(B,a),T=a*(a-1)/2;if(MA.order.some(l=>MA.min[l]+MB.minW[l]>T||MA.minW[l]+MB.min[l]>T)){stats.countRejected++;continue}
 let compat=[];for(let x of MA.ids)for(let y of MB.ids)if(hall(x,y))compat.push([x,y]);if(!compat.length){stats.allHallRejected++;continue}
 let X=variants(A,a),Y=variants(B,a),done=new Map;for(let [u,v] of compat){let L=X.get(u),M=Y.get(v);if(!L||!M)continue;for(let x of L){let key=K.key(x),seenFull=done.get(key);if(!seenFull){seenFull=new Set;done.set(key,seenFull)}for(let z0 of M)for(let z of assignments(x,z0,a,seenFull)){stats.variantPairs++;let p=K.join(x,z,a);if(p.kind==="duplicate"){stats.duplicate++;continue}if(p.kind==="cycle"){stats.cycle++;continue}stats.accepted++;if(!p.g.length){stats.zero={A:i,B:j,a,pA:x.p,pB:z.p};stats.stopped="complete target-free graph";break outer}
 let sz=Q.length;add(p,{A:i,B:j,a,pA:x.p,pB:z.p});if(Q.length>sz){stats.new++;if(Q.length>(opts.cap||10000)){stats.stopped="state cap";break outer}}}}}
 if(Date.now()>deadline){stats.stopped="time cap";break outer}
 }
 }stats.expanded++;if(i+1===Q.length)stats.complete=true
 }stats.states=Q.length;stats.index=ix.stats;stats.internedSignatures=signatures.length;return{stats,states:Q}
}

function hashText(s){let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619)>>>0;return h.toString(16).padStart(8,"0")}
function targetCheckpoint(run){return{stats:run.stats,parents:run.states.map(o=>{let x=o.origin,key=hashText(o.key),w=hashText(o.V.join(","));return x.leaf?["L",x.leaf,key,w]:[x.A,x.B,x.a,x.pA.join(""),x.pB.join(""),key,w]})}}
function restoreTargetCheckpoint(ck){let K=portKit(ck.stats.k,ck.stats.target),Q=[];for(let r of ck.parents){let p,origin;if(r[0]==="L"){let d=r[1];p={g:Array(d).fill(0),V:K.patterns[d].map(p=>p.length<=1?1:0)};origin={leaf:d}}else{let [A,B,a,u,v]=r,pA=[...u].map(Number),pB=[...v].map(Number),i=K.perms[Q[A].g.length].findIndex(q=>q.join("")===u),j=K.perms[Q[B].g.length].findIndex(q=>q.join("")===v);p=K.join(K.permute(Q[A],i),K.permute(Q[B],j),a);if(p.kind!=="profile")throw Error("checkpoint join not a profile");origin={A,B,a,pA,pB}}
 let z=K.canon(p);if(hashText(z.key)!==r.at(-2)||hashText(z.V.join(","))!==r.at(-1))throw Error("checkpoint hash mismatch "+Q.length);let id=Q.length;Q.push({...z,id,tag:"q"+id,origin})}return{stats:ck.stats,states:Q}}

function restoreBaseCheckpoint(ck){let K=basePortKit(ck.stats.k,ck.stats.target),Q=[];for(let r of ck.parents){let p,origin;if(r[0]==="L"){let d=r[1];p={g:Array(d).fill(0),V:K.patterns[d].map(p=>p.length<=1?1:0)};origin={leaf:d}}else{let [A,B,a,u,v]=r,pA=[...u].map(Number),pB=[...v].map(Number),i=K.perms[Q[A].g.length].findIndex(q=>q.join("")===u),j=K.perms[Q[B].g.length].findIndex(q=>q.join("")===v);p=K.join(K.permute(Q[A],i),K.permute(Q[B],j),a);if(p.kind!=="profile")throw Error("checkpoint join not a profile");origin={A,B,a,pA,pB}}
 let z=K.canon(p);if(hashText(z.key)!==r.at(-2)||hashText(z.V.join(","))!==r.at(-1))throw Error("checkpoint hash mismatch "+Q.length);let id=Q.length;Q.push({...z,id,tag:"q"+id,origin})}return{stats:ck.stats,states:Q}}

function pruneBank(p,K){let I=makeCoverIndex(K,6),t=Date.now();for(let o of p.states){delete o.C;o.C=K.signature(o);o.key=K.key(o);I.add(o)}let edges=[],bad=0,strict=0;for(let o of p.states){let c=I.cover(o,o.id);if(c){edges.push([o.id,c.id,c.p]);let q=K.permute(p.states[c.id],K.perms[o.g.length].findIndex(x=>x.join(",")===c.p.join(",")));if(!K.subset(q,o))bad++;if(q.W.some((v,i)=>v&~o.W[i]))strict++}}if(bad)throw Error("bad map");
let E=new Map(edges.map(([a,b,p])=>[a,{b,p}])),roots=new Map,dead=[];for(let o of p.states){let path=[],seen=new Map,c=o.id;while(E.has(c)&&!roots.has(c)&&!seen.has(c)){seen.set(c,path.length);path.push(c);c=E.get(c).b}let root=roots.get(c)??(seen.has(c)?Math.min(...path.slice(seen.get(c))):c);for(let a of path)roots.set(a,root);roots.set(c,root);if(root!==o.id)dead.push(o.id)}
return {states:p.states.length,edges,verified:edges.length,strictRawNonCover:strict,dead,byCut:Object.fromEntries([3,4,5,6].map(d=>[d,dead.filter(i=>p.states[i].g.length===d).length])),ms:Date.now()-t,index:I.stats}}
function restoreMixedCheckpoint(base,ck){let Q=restoreBaseCheckpoint(base).states,K=portKit(6,base.stats.target);for(let o of Q){o.C=K.signature(o);o.key=K.key(o)}for(let r of ck.parents){let[A,B,a,u,v]=r,pA=[...u].map(Number),pB=[...v].map(Number),i=K.perms[Q[A].g.length].findIndex(q=>q.join("")===u),j=K.perms[Q[B].g.length].findIndex(q=>q.join("")===v),p=K.join(K.permute(Q[A],i),K.permute(Q[B],j),a);if(p.kind!=="profile")throw Error("bad mixed join");let z=K.canon(p);if(hashText(z.key)!==r.at(-2)||hashText(z.V.join(","))!==r.at(-1))throw Error("mixed hash "+Q.length);let id=Q.length;Q.push({...z,id,tag:"q"+id,origin:{A,B,a,pA,pB}})}return {stats:ck.stats,states:Q}}
function mixedCheckpoint(run,baseCount,dead){return{stats:run.stats,baseCount,dead,parents:targetCheckpoint(run).parents.slice(baseCount)}}
function makeCoverIndexOld(K,max,opts={}){
 const pc=x=>{let c=0;while(x){x&=x-1;c++}return c},data=Array.from({length:max+1},(_,d)=>({states:[],post:[],dim:[],pidx:null,byStub:null})),stats={queries:0,postings:0,variantChecks:0,indexedVariants:0,indexedStates:0,histReject:0,domainReject:0,searchNodes:0};
 function patternKey(p){let z=0;for(let[u,v]of p)z|=(v+1)<<(4*u)|(u+1)<<(4*v);return z>>>0}
 for(let d=0;d<=max;d++){let L=data[d],R=Math.floor(d/2);L.dim=Array.from({length:R*32},(_,i)=>i);L.post=L.dim.map(()=>new Map);L.pidx=new Map(K.patterns[d].map((p,i)=>[patternKey(p),i]));L.pair=Array.from({length:d},()=>Array(d));L.byStub=Array.from({length:d},()=>[]);L.pmask=K.patterns[d].map((p,i)=>{let m=0;for(let [u,v] of p){m|=1<<u|1<<v;L.byStub[u].push(i);L.byStub[v].push(i)}if(p.length===1){let [u,v]=p[0];L.pair[u][v]=L.pair[v][u]=i}return m})}
 function features(o){let d=o.g.length,L=data[d],W=K.signature(o),H=new Uint16Array(L.dim.length),R=Array.from({length:d},()=>new Uint8Array(32)),sizes=o.g.map(g=>o.g.filter(x=>x===g).length);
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
function benchmarkIndexes(p,oldDead){let K=portKit(6,[4,8,16,32]),D=new Set(oldDead),live=p.states.filter(o=>!D.has(o.id)),t=Date.now(),I=makeCoverIndexOld(K,6);for(let o of live)I.add(o);let oldBuild=Date.now()-t;t=Date.now();let J=makeCoverIndex(K,6);for(let o of live)J.add(o);let newBuild=Date.now()-t,qs=Array.from({length:2400},(_,i)=>live[(i*7919+441)%live.length]);t=Date.now();let x=qs.map(o=>I.cover(o,o.id));let oldMs=Date.now()-t;t=Date.now();let y=qs.map(o=>J.cover(o,o.id));let newMs=Date.now()-t,mismatch=0,bad=0,positive=0;for(let i=0;i<x.length;i++){if(!!x[i]!==!!y[i])mismatch++;if(y[i]){positive++;let q=K.permute(p.states[y[i].id],K.perms[qs[i].g.length].findIndex(v=>v.join(",")===y[i].p.join(",")));if(!K.subset(q,qs[i]))bad++}}return{queries:qs.length,oldBuild,newBuild,oldMs,newMs,mismatch,bad,positive,oldStats:I.stats,newStats:J.stats}}
function refreshRetirement(p,oldDeadIds){let K=portKit(6,[4,8,16,32]),oldDead=new Set(oldDeadIds),live=p.states.filter(o=>!oldDead.has(o.id)),I=makeCoverIndex(K,6),t=Date.now();for(let o of live)I.add(o);let edges=[],bad=0;for(let o of live){let c=I.cover(o,o.id);if(c){let q=K.permute(p.states[c.id],K.perms[o.g.length].findIndex(v=>v.join(",")===c.p.join(",")));if(!K.subset(q,o))bad++;edges.push([o.id,c.id,c.p])}}if(bad)throw Error("bad retirement map");
let E=new Map(edges.map(([a,b])=>[a,b])),roots=new Map,dead=[];for(let o of live){let path=[],seen=new Map,c=o.id;while(E.has(c)&&!roots.has(c)&&!seen.has(c)){seen.set(c,path.length);path.push(c);c=E.get(c)}let root=roots.get(c)??(seen.has(c)?Math.min(...path.slice(seen.get(c))):c);for(let a of path)roots.set(a,root);roots.set(c,root);if(root!==o.id)dead.push(o.id)}let D=new Set([...oldDead,...dead]),badChain=0;for(let u of dead){let v=u,seen=new Set;while(D.has(v)&&!seen.has(v)){seen.add(v);v=E.get(v);if(v===undefined)break}if(v===undefined||seen.has(v))badChain++}if(badChain)throw Error("bad chain");return {base:p.states.length,oldDead:oldDead.size,newDead:dead.length,totalDead:D.size,edges:edges.length,verified:edges.length-bad,newChains:dead.length-badChain,byCut:Object.fromEntries([3,4,5,6].map(d=>[d,dead.filter(i=>p.states[i].g.length===d).length])),ms:Date.now()-t,index:I.stats,edgeMaps:edges,newDeadIds:dead,deadIds:[...D]}}
function verifyRetired(p,prior,z){let K=portKit(6,[4,8,16,32]),all=[...prior.edges,...z.edgeMaps],bad=0;for(let [a,b,v]of all){let q=K.permute(p.states[b],K.perms[p.states[b].g.length].findIndex(x=>x.join(",")===v.join(",")));if(!K.subset(q,p.states[a]))bad++}let dead=new Set(z.deadIds),E=new Map(all.map(([a,b])=>[a,b])),chain=0,badChain=0;for(let u of dead){let v=u,seen=new Set;while(dead.has(v)&&!seen.has(v)){seen.add(v);v=E.get(v);if(v===undefined)break}if(v===undefined||seen.has(v))badChain++;else chain++}return {restored:p.states.length,base:16001,appended:p.states.length-16001,allCoverMaps:all.length,verified:all.length-bad,deadChainToLive:chain,badChain}}
function terminalPairCover(run,K,deadIds){let dead=new Set(deadIds),Q=run.states.filter(o=>!dead.has(o.id)),pairs=K.patterns.map((P,d)=>{let I=Array.from({length:d},()=>Array(d));P.forEach((p,i)=>{if(p.length===1){let[u,v]=p[0];I[u][v]=I[v][u]=i}});return I}),pc=x=>{let n=0;for(;x;x&=x-1)n++;return n},P3=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function vecs(o,a,raw){let d=o.g.length,R=[],V=raw?o.V:o.W;for(let m=0;m<1<<d;m++)if(pc(m)===a){let S=Array.from({length:d},(_,i)=>i).filter(i=>m>>i&1),x=[];for(let i=0;i<a;i++)for(let j=i+1;j<a;j++){let u=S[i],v=S[j];x.push([V[pairs[d][u][v]],Number(o.g[u]===o.g[v])])}x.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);R.push(x)}return R}
function fit(A,B,cmp){if(A.length===1)return cmp(A[0],B[0]);return P3.some(p=>cmp(A[0],B[p[0]])&&cmp(A[1],B[p[1]])&&cmp(A[2],B[p[2]]))}
const sub=(a,b)=>!(a[0]&~b[0])&&a[1]<=b[1],compatible=(a,b)=>!(a[0]&b[0])&&!(a[1]&&b[1]),weight=x=>x.reduce((s,[m,c])=>s+pc(m)+c,0);
let M=[null,null,new Map,new Map];for(let o of Q){let a=Math.ceil(o.g.length/2);for(let v of vecs(o,a,false))M[a].set(JSON.stringify(v),v)}let mins={};for(let a of [2,3]){let out=[];for(let v of [...M[a].values()].sort((u,v)=>weight(u)-weight(v)||JSON.stringify(u).localeCompare(JSON.stringify(v))))if(!out.some(w=>fit(w,v,sub)))out.push(v);mins[a]=out}
let term=[],tests=0,witness={2:0,3:0};for(let o of Q){if(o.g.length!==6)continue;let ok=false;for(let a of [2,3]){for(let v of vecs(o,a,true)){for(let w of mins[a]){tests++;if(fit(v,w,compatible)){ok=true;witness[a]++;break}}if(ok)break}if(ok)break}if(!ok)term.push(o.id)}
return{live:Q.length,cut6:Q.filter(o=>o.g.length===6).length,unique:{2:M[2].size,3:M[3].size},minimal:{2:mins[2].length,3:mins[3].length},tests,witness,terminal:term.length,term,mins}}
if(typeof require!=="undefined"&&require.main===module){const fs=require("fs"),path=require("path"),read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,n),"utf8")),base=read("GeneralCarvingSixCSP16001.json");if(process.argv.includes("--benchmark")||process.argv.includes("--refresh")){let before=read("GeneralCarvingSixSaturated21001.json"),p=restoreMixedCheckpoint(base,before);console.log(JSON.stringify(process.argv.includes("--benchmark")?benchmarkIndexes(p,before.dead):refreshRetirement(p,before.dead)));}else if(process.argv.includes("--fresh")){let r=fastIndexedTargetClosure(6,[4,8,16,32],{timeMs:100000,cap:12000,variantCap:3000});console.log(JSON.stringify(r.stats));fs.writeFileSync("GeneralCarvingSixSaturatedFresh-continued.json",JSON.stringify(targetCheckpoint(r)))}else{let ck=read("GeneralCarvingSixBitset29001.json"),z=read("GeneralCarvingSixRetirementRefresh.json"),p=restoreMixedCheckpoint(base,ck);console.log(JSON.stringify({stats:p.stats,verify:verifyRetired(p,read("GeneralCarvingSixSaturatedPrune.json"),z)}));if(process.argv.includes("--terminal"))console.log(JSON.stringify(terminalPairCover(p,portKit(6,p.stats.target),ck.dead)));if(process.argv[2]==="--continue"){let r=fastIndexedTargetClosure(6,[4,8,16,32],{timeMs:1000*Number(process.argv[3]||90),cap:Number(process.argv[4]||35000),variantCap:3000,dead:ck.dead},p);console.log(JSON.stringify(r.stats));fs.writeFileSync("GeneralCarvingSixBitset-continued.json",JSON.stringify(mixedCheckpoint(r,16001,ck.dead)))}}}
