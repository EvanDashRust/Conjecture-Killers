// Pass 802: exact seven-stub rooted grammar (primary), order DAG and independent labelled literal replay.
// node check_pass_802.js       (full)
// node check_pass_802.js --primary-only   (primary and order proof only)
const memory=new Map(),store=(k,v)=>memory.set(k,v),load=k=>memory.get(k),notify=x=>console.log(JSON.stringify(x));
{
function exactKit(){
 const target=[3,4,8,16],max=7,pat=[],idx=[],perms=[],maps=[],pairidx=[];
 function norm(g){let z=new Map;return g.map(v=>{if(!z.has(v))z.set(v,z.size);return z.get(v)})}
 function keyP(p){return p.map(([a,b])=>a<b?[a,b]:[b,a]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";")}
 for(let d=0;d<=max;d++){let A=[];for(let m=0;m<(1<<d);m++){let L=Array.from({length:d},(_,x)=>x).filter(x=>m>>x&1);if(L.length&1)continue;function match(S,P){if(S.length===0){A.push(P);return}for(let j=1;j<S.length;j++)match(S.slice(1).filter((_,i)=>i!==j-1),P.concat([[S[0],S[j]]]))}match(L,[])}
 A.sort((a,b)=>a.length-b.length||keyP(a).localeCompare(keyP(b)));pat[d]=A;idx[d]=new Map(A.map((p,i)=>[keyP(p),i]));let PP=Array.from({length:d},()=>Array(d));A.forEach((P,i)=>{if(P.length===1){let [a,b]=P[0];PP[a][b]=PP[b][a]=i}});pairidx[d]=PP;
 let ps=[];function perm(p,L){if(!L.length){ps.push(p);return}for(let v of L)perm(p.concat(v),L.filter(u=>u!==v))}perm([],Array.from({length:d},(_,i)=>i));perms[d]=ps;maps[d]=ps.map(p=>A.map(M=>idx[d].get(keyP(M.map(([a,b])=>[p[a],p[b]])))));
 }
 let sc=Array.from({length:4},()=>new Map());function sig(m,r){if(!r)return 1;if(sc[r].has(m))return sc[r].get(m);let z=0;for(let l=0;l<32;l++)if(m>>>l&1)for(let t of target){let x=t-l-2*r;if(x>=0&&x<32)z|=1<<x;}z>>>=0;sc[r].set(m,z);return z;}
 function signature(V,d){return V.map((m,i)=>sig(m,pat[d][i].length));}
 function permute(o,i){let d=o.g.length,p=perms[d][i],M=maps[d][i];return {g:norm(p.map(j=>o.g[j])),V:M.map(j=>o.V[j]),W:M.map(j=>o.W[j])};}
 function key(o){return o.g.join("")+"|"+o.W.join(",")}
 const pcache=new Map();function canon(o){const d=o.g.length;o.W=o.W||signature(o.V,d);let gkey=o.g.join(""),ids=pcache.get(gkey);if(!ids){let bestG=null;ids=[];for(let i=0;i<perms[d].length;i++){let g=norm(perms[d][i].map(j=>o.g[j])).join("");if(bestG===null||g<bestG){ids=[i];bestG=g;}else if(g===bestG)ids.push(i);}pcache.set(gkey,ids);}let j=ids[0],W=o.W.map(String);for(let q of ids.slice(1)){let P=maps[d][q],Q=maps[d][j];for(let h=0;h<P.length;h++){let x=W[P[h]],y=W[Q[h]];if(x<y){j=q;break;}if(x>y)break;}}let q=permute(o,j);return {...q,key:key(q)};}
 function variants(o,a,side){let d=o.g.length,M=new Map;for(let i=0;i<perms[d].length;i++){let p=perms[d][i];if(p.slice(a).some((v,j)=>j&&p[a+j-1]>v))continue;if(side===0&&p.slice(0,a).some((v,j)=>j&&p[j-1]>v))continue;let q=permute(o,i);M.set(key(q),q);}return [...M.values()];}
 let T=new Map;function tables(d,e,a){let k=d+","+e+","+a;if(T.has(k))return T.get(k);let p=d+e-2*a,comp=[],cyc=[];
 for(let i=0;i<pat[d].length;i++)for(let j=0;j<pat[e].length;j++){let X=pat[d][i],Y=pat[e][j],A=X.flat().filter(u=>u<a),B=Y.flat().filter(u=>u<a);if(A.length!==B.length||A.some(u=>!B.includes(u)))continue;
 let G=Array.from({length:d+e},()=>[]);for(let [u,v] of [...X,...Y.map(([u,v])=>[d+u,d+v]),...A.map(u=>[u,d+u])]){G[u].push(v);G[v].push(u);}
 let seen=new Set,ended=[],loops=0,cc=0;function par(u){return u<d?u-a:u-2*a;}
 for(let u=0;u<G.length;u++)if(G[u].length&&!seen.has(u)){let Q=[u],ends=[];seen.add(u);cc++;for(let v of Q){if(G[v].length===1)ends.push(v);for(let w of G[v])if(!seen.has(w)){seen.add(w);Q.push(w)}}if(!ends.length)loops++;else if(ends.length===2)ended.push(ends.map(par));else throw Error("bad degree");}
 if(loops){if(loops===1&&cc===1)cyc.push({i,j,k:A.length});continue;}let l=idx[p].get(keyP(ended));if(l===undefined)throw Error("parent");comp.push({i,j,l,k:A.length});
 }let v={comp,cyc,p};T.set(k,v);return v;}
 let bc=new Map;function bad(x,k){let b=x*8+k;if(bc.has(b))return bc.get(b);let z=0;for(let l=0;l<32;l++)if(x>>>l&1)for(let t of target){let y=t-k-l;if(y>=0&&y<32)z|=1<<y;}bc.set(b,z);return z}
 const sumcache=new Map();function sum(x,y,k){let b=((x*65536+y)*8+k);if(sumcache.has(b))return sumcache.get(b);let z=0;for(let m=x;m;m&=m-1){let i=31-Math.clz32(m&-m);z|=y<<(i+k);}z&=65535;if(sumcache.size<500000)sumcache.set(b,z);return z;}
 function join(A,B,a){let d=A.g.length,e=B.g.length,P=pairidx[d],Q=pairidx[e];for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if((A.g[i]===A.g[j]&&B.g[i]===B.g[j])||(A.V[P[i][j]]&B.W[Q[i][j]]))return null;
 let T=tables(d,e,a);for(let r of T.cyc)if(A.V[r.i]&&B.V[r.j]&&(bad(A.V[r.i],r.k)&B.V[r.j]))return null;
 let g=norm(A.g.slice(a).concat(B.g.slice(a).map(x=>x+10))),V=Array(pat[T.p].length).fill(0);for(let r of T.comp)if(A.V[r.i]&&B.V[r.j])V[r.l]=(V[r.l]|sum(A.V[r.i],B.V[r.j],r.k))>>>0;
 return {g,V};
 }
 const permind=perms.map(P=>new Map(P.map((p,i)=>[p.join(''),i])));return {pat,pairidx,permute,canon,variants,join,signature,permuteBy:(o,p)=>permute(o,permind[p.length].get(p.join('')))}
}

const K=exactKit();
let states=[],keys=new Map,raw=new Map,prod=new Set,stats={pairs:0,cuts:0,attempts:0,accepted:0,nodes:0,prunes:0,duplicates:0};
function add(o,A,B){let W=K.signature(o.V,o.g.length);o.W=W;let k=o.g.join("")+"|"+W.join(","),id=raw.get(k);if(id===undefined){let q=K.canon(o);id=keys.get(q.key);if(id===undefined){id=states.length;keys.set(q.key,id);states.push({...q,id,origin:A===null?null:[A,B],size:A===null?1:states[A].size+states[B].size,variants:{}});}if(raw.size<200000)raw.set(k,id);}
 if(A!==null)prod.add([Math.min(A,B),Math.max(A,B),id].join(","));return id;}
function variants(o,a){return o.variants[a]??(o.variants[a]=K.variants(o,a,0))}
function match(A,B,a,fn){let d=A.g.length,e=B.g.length,P=K.pairidx[d],Q=K.pairidx[e],s=[],used=0,seen=new Set;function rec(i){stats.nodes++;if(i===a){let p=s.concat(Array.from({length:e},(_,v)=>v).filter(v=>!(used>>v&1)));let o=K.permuteBy(B,p),key=o.g.join('')+'|'+o.W.join(',');if(!seen.has(key)){seen.add(key);fn(o);}else stats.duplicates++;return;}
for(let v=0;v<e;v++)if(!(used>>v&1)){let ok=true;for(let j=0;j<i;j++)if((A.g[i]===A.g[j]&&B.g[v]===B.g[s[j]])||(A.V[P[i][j]]&B.W[Q[v][s[j]]])){ok=false;break;}if(!ok){stats.prunes++;continue;}s.push(v);used|=1<<v;rec(i+1);used^=1<<v;s.pop();}}
rec(0);}
const index=K.pat.map(P=>new Map(P.map((p,i)=>[p.map(x=>x.join(",")).join(";"),i])));
for(let d=3;d<=7;d++)add({g:Array(d).fill(0),V:K.pat[d].map(p=>p.length<=1?1:0)},null,null);
let cursor=0,stop=false,t0=Date.now();
for(;cursor<states.length;cursor++){
 let A=states[cursor];
 for(let j=0;j<=cursor;j++){let B=states[j];stats.pairs++;let d=A.g.length,e=B.g.length;
 for(let a=Math.max(0,Math.ceil((d+e-7)/2));a<=Math.min(d,e);a++){stats.cuts++;
 for(let x of variants(A,a)){
 if(a>=2){
   let P=K.pairidx[d],Q=K.pairidx[e],union=0,ok=true;
   for(let u=0;u<a&&ok;u++)for(let v=u+1;v<a;v++){let m=0,h=0;
   for(let f=0;f<e;f++)for(let g=f+1;g<e;g++,h++)if(!(x.V[P[u][v]]&B.W[Q[f][g]])&&!(x.g[u]===x.g[v]&&B.g[f]===B.g[g]))m|=1<<h;
   if(!m){ok=false;break}union|=m;
   }
   if(!ok)continue;let n=0;for(let m=union;m;m&=m-1)n++;if(n<a*(a-1)/2)continue;
 }
 match(x,B,a,y=>{stats.attempts++;let p=K.join(x,y,a);if(!p)return;stats.accepted++;add(p,cursor,j);});}
 }}
 if(cursor%10===0)console.log(JSON.stringify({cursor,states:states.length,...stats,elapsed:Date.now()-t0}));
 if(states.length>18000||false){stop=true;break;}
}
console.log(JSON.stringify({cursor,complete:!stop,states:states.length,stats,by:states.reduce((a,o)=>(a[o.g.length]=(a[o.g.length]||0)+1,a),{})}));
store("p802sevenAll",{states:states.map(({g,V,W,key,id,origin,size})=>({g,V,W,key,id,origin,size})),prod:[...prod],stats,cursor,stop});

}
{

const R=load("p802sevenAll"),P=Array.from({length:R.states.length},()=>[]);
for(const s of R.prod){const [a,b,c]=s.split(",").map(Number);P[c].push([a,b]);}
const min=[],max=[],seen=new Set,done=new Set;
function f(i){if(done.has(i))return;if(seen.has(i))throw Error("production cycle");seen.add(i);let l=R.states[i].origin===null?1:Infinity,h=R.states[i].origin===null?1:-Infinity;for(const [a,b] of P[i]){f(a);f(b);l=Math.min(l,min[a]+min[b]);h=Math.max(h,max[a]+max[b]);}seen.delete(i);done.add(i);min[i]=l;max[i]=h;}
for(let i=0;i<P.length;i++)f(i);
const by=R.states.reduce((z,s,i)=>{let d=s.g.length;z[d]??={states:0,max:0};z[d].states++;z[d].max=Math.max(z[d].max,max[i]);return z},{}),verify=R.states.every((s,i)=>s.size===min[i]&&min[i]===max[i]);if(R.stop||!verify||R.states.length!==1628||R.prod.length!==12977||JSON.stringify(by)!==JSON.stringify({3:{states:1,max:1},4:{states:2,max:2},5:{states:7,max:15},6:{states:89,max:18},7:{states:1529,max:19}}))throw Error("order/closure mismatch");
console.log(JSON.stringify({dag:true,by,uniqueOrders:verify,productions:R.prod.length}));

}
if(!process.argv.includes("--primary-only")){
function exactKit(){
 const target=[3,4,8,16],max=7,pat=[],idx=[],perms=[],maps=[],pairidx=[];
 function norm(g){let z=new Map;return g.map(v=>{if(!z.has(v))z.set(v,z.size);return z.get(v)})}
 function keyP(p){return p.map(([a,b])=>a<b?[a,b]:[b,a]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";")}
 for(let d=0;d<=max;d++){let A=[];for(let m=0;m<(1<<d);m++){let L=Array.from({length:d},(_,x)=>x).filter(x=>m>>x&1);if(L.length&1)continue;function match(S,P){if(S.length===0){A.push(P);return}for(let j=1;j<S.length;j++)match(S.slice(1).filter((_,i)=>i!==j-1),P.concat([[S[0],S[j]]]))}match(L,[])}
 A.sort((a,b)=>a.length-b.length||keyP(a).localeCompare(keyP(b)));pat[d]=A;idx[d]=new Map(A.map((p,i)=>[keyP(p),i]));let PP=Array.from({length:d},()=>Array(d));A.forEach((P,i)=>{if(P.length===1){let [a,b]=P[0];PP[a][b]=PP[b][a]=i}});pairidx[d]=PP;
 let ps=[];function perm(p,L){if(!L.length){ps.push(p);return}for(let v of L)perm(p.concat(v),L.filter(u=>u!==v))}perm([],Array.from({length:d},(_,i)=>i));perms[d]=ps;maps[d]=ps.map(p=>A.map(M=>idx[d].get(keyP(M.map(([a,b])=>[p[a],p[b]])))));
 }
 let sc=Array.from({length:4},()=>new Map());function sig(m,r){if(!r)return 1;if(sc[r].has(m))return sc[r].get(m);let z=0;for(let l=0;l<32;l++)if(m>>>l&1)for(let t of target){let x=t-l-2*r;if(x>=0&&x<32)z|=1<<x;}z>>>=0;sc[r].set(m,z);return z;}
 function signature(V,d){return V.map((m,i)=>sig(m,pat[d][i].length));}
 function permute(o,i){let d=o.g.length,p=perms[d][i],M=maps[d][i];return {g:norm(p.map(j=>o.g[j])),V:M.map(j=>o.V[j]),W:M.map(j=>o.W[j])};}
 function key(o){return o.g.join("")+"|"+o.W.join(",")}
 const pcache=new Map();function canon(o){const d=o.g.length;o.W=o.W||signature(o.V,d);let gkey=o.g.join(""),ids=pcache.get(gkey);if(!ids){let bestG=null;ids=[];for(let i=0;i<perms[d].length;i++){let g=norm(perms[d][i].map(j=>o.g[j])).join("");if(bestG===null||g<bestG){ids=[i];bestG=g;}else if(g===bestG)ids.push(i);}pcache.set(gkey,ids);}let j=ids[0],W=o.W.map(String);for(let q of ids.slice(1)){let P=maps[d][q],Q=maps[d][j];for(let h=0;h<P.length;h++){let x=W[P[h]],y=W[Q[h]];if(x<y){j=q;break;}if(x>y)break;}}let q=permute(o,j);return {...q,key:key(q)};}
 function variants(o,a,side){let d=o.g.length,M=new Map;for(let i=0;i<perms[d].length;i++){let p=perms[d][i];if(p.slice(a).some((v,j)=>j&&p[a+j-1]>v))continue;if(side===0&&p.slice(0,a).some((v,j)=>j&&p[j-1]>v))continue;let q=permute(o,i);M.set(key(q),q);}return [...M.values()];}
 let T=new Map;function tables(d,e,a){let k=d+","+e+","+a;if(T.has(k))return T.get(k);let p=d+e-2*a,comp=[],cyc=[];
 for(let i=0;i<pat[d].length;i++)for(let j=0;j<pat[e].length;j++){let X=pat[d][i],Y=pat[e][j],A=X.flat().filter(u=>u<a),B=Y.flat().filter(u=>u<a);if(A.length!==B.length||A.some(u=>!B.includes(u)))continue;
 let G=Array.from({length:d+e},()=>[]);for(let [u,v] of [...X,...Y.map(([u,v])=>[d+u,d+v]),...A.map(u=>[u,d+u])]){G[u].push(v);G[v].push(u);}
 let seen=new Set,ended=[],loops=0,cc=0;function par(u){return u<d?u-a:u-2*a;}
 for(let u=0;u<G.length;u++)if(G[u].length&&!seen.has(u)){let Q=[u],ends=[];seen.add(u);cc++;for(let v of Q){if(G[v].length===1)ends.push(v);for(let w of G[v])if(!seen.has(w)){seen.add(w);Q.push(w)}}if(!ends.length)loops++;else if(ends.length===2)ended.push(ends.map(par));else throw Error("bad degree");}
 if(loops){if(loops===1&&cc===1)cyc.push({i,j,k:A.length});continue;}let l=idx[p].get(keyP(ended));if(l===undefined)throw Error("parent");comp.push({i,j,l,k:A.length});
 }let v={comp,cyc,p};T.set(k,v);return v;}
 let bc=new Map;function bad(x,k){let b=x*8+k;if(bc.has(b))return bc.get(b);let z=0;for(let l=0;l<32;l++)if(x>>>l&1)for(let t of target){let y=t-k-l;if(y>=0&&y<32)z|=1<<y;}bc.set(b,z);return z}
 const sumcache=new Map();function sum(x,y,k){let b=((x*65536+y)*8+k);if(sumcache.has(b))return sumcache.get(b);let z=0;for(let m=x;m;m&=m-1){let i=31-Math.clz32(m&-m);z|=y<<(i+k);}z&=65535;if(sumcache.size<500000)sumcache.set(b,z);return z;}
 function join(A,B,a){let d=A.g.length,e=B.g.length,P=pairidx[d],Q=pairidx[e];for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if((A.g[i]===A.g[j]&&B.g[i]===B.g[j])||(A.V[P[i][j]]&B.W[Q[i][j]]))return null;
 let T=tables(d,e,a);for(let r of T.cyc)if(A.V[r.i]&&B.V[r.j]&&(bad(A.V[r.i],r.k)&B.V[r.j]))return null;
 let g=norm(A.g.slice(a).concat(B.g.slice(a).map(x=>x+10))),V=Array(pat[T.p].length).fill(0);for(let r of T.comp)if(A.V[r.i]&&B.V[r.j])V[r.l]=(V[r.l]|sum(A.V[r.i],B.V[r.j],r.k))>>>0;
 return {g,V};
 }
 const permind=perms.map(P=>new Map(P.map((p,i)=>[p.join(''),i])));return {pat,pairidx,permute,canon,variants,join,signature,permuteBy:(o,p)=>permute(o,permind[p.length].get(p.join('')))}
}


const K=exactKit(),R=load("p802sevenAll"),states=R.states,keys=new Map(states.map(o=>[o.key,o.id])),wanted=new Set(R.prod),found=new Set,raw=new Map,stats={pairs:0,cuts:0,subsetReject:0,nodes:0,assignments:0,duplicates:0,traced:0,accepted:0,missing:0},audit={patterns:0};
const lookups=K.pat.map(P=>new Map(P.map((m,i)=>[m.map(x=>x.join(",")).join(";"),i])));
const traceCache=new Map, lenCache=new Map,convCache=new Map,cycleCache=new Map;
function lengths(m){if(lenCache.has(m))return lenCache.get(m);let L=[];for(let i=0;i<16;i++)if(m>>i&1)L.push(i);lenCache.set(m,L);return L}
function rawSum(x,y,k){let key=((x*65536+y)*8+k);if(convCache.has(key))return convCache.get(key);let z=0;for(let l of lengths(x))for(let m of lengths(y))if(l+m+k<16)z|=1<<(l+m+k);if(convCache.size<500000)convCache.set(key,z);return z}
function cycleBad(x,y,k){let key=x*8+k,z=cycleCache.get(key);if(z===undefined){z=0;for(let l of lengths(x))for(let t of [3,4,8,16])if(t-l-k>=0&&t-l-k<16)z|=1<<(t-l-k);cycleCache.set(key,z)}return !!(z&y);}
function traceTables(d,e,a){let key=d+","+e+","+a;if(traceCache.has(key))return traceCache.get(key);let p=d+e-2*a,R=K.pat[d],S=K.pat[e],lookup=lookups[p],open=[],closed=[];
 let A=R.map(X=>X.flat().filter(v=>v<a).sort((x,y)=>x-y)), B=S.map(Y=>Y.flat().filter(v=>v<a).sort((x,y)=>x-y)),ak=A.map(x=>x.join(",")),bk=B.map(x=>x.join(","));
 for(let i=0;i<R.length;i++)for(let j=0;j<S.length;j++){
  let X=R[i],Y=S[j],x=A[i];if(ak[i]!==bk[j])continue;
  let L=new Map,M=new Map,cross=new Map;for(let [u,v] of X){L.set(u,v);L.set(v,u)}for(let [u,v] of Y){M.set(d+u,d+v);M.set(d+v,d+u)}for(let u of x){cross.set(u,d+u);cross.set(d+u,u)}
  let S1=new Set([...L.keys(),...M.keys()]),seen=new Set,ends=[],loops=0,comp=0;
  function walk(u){let prev=-1,v=u;while(!seen.has(v)){seen.add(v);let w=[L.get(v),M.get(v),cross.get(v)].filter(t=>t!==undefined&&t!==prev)[0];if(w===undefined)return v;prev=v;v=w;}return -1;}
  function par(v){return v<d?v-a:v-2*a;}
  for(let u of S1)if(!cross.has(u)&&!seen.has(u)){let v=walk(u);if(v<0)throw Error("open trace");ends.push([par(u),par(v)].sort((x,y)=>x-y));comp++}
  for(let u of S1)if(!seen.has(u)){if(walk(u)!==-1)throw Error("closed trace");loops++;comp++}
  if(loops){if(loops===1&&comp===1)closed.push([i,j,x.length]);continue;}
  let dest=lookup.get(ends.sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";"));if(dest===undefined)throw Error("literal family missing");open.push([i,j,x.length,dest]);
 }
 let o={open,closed,p};traceCache.set(key,o);audit.tables=(audit.tables||0)+1;audit.tablePatterns=(audit.tablePatterns||0)+open.length+closed.length;return o;
}
function literal(A,B,a){let d=A.g.length,e=B.g.length;
 for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if(A.g[i]===A.g[j]&&B.g[i]===B.g[j])return null;
 let t=traceTables(d,e,a),out=Array(K.pat[t.p].length).fill(0);for(let [i,j,k] of t.closed)if(A.V[i]&&B.V[j]){audit.patterns++;if(cycleBad(A.V[i],B.V[j],k))return null;}
 for(let [i,j,k,l] of t.open)if(A.V[i]&&B.V[j]){audit.patterns++;out[l]|=rawSum(A.V[i],B.V[j],k);}
 let g=A.g.slice(a).concat(B.g.slice(a).map(x=>x+100)),emap=new Map;g=g.map(x=>{if(!emap.has(x))emap.set(x,emap.size);return emap.get(x)});return {g,V:out};}
function masks(n){let out=[];for(let m=0;m<(1<<n);m++)out.push(Array.from({length:n},(_,i)=>i).filter(i=>m>>i&1));return out}
const subsets=Array.from({length:8},(_,d)=>masks(d)),pairbits=Array.from({length:8},(_,d)=>{let A=Array.from({length:d},()=>Array(d).fill(0)),i=0;for(let a=0;a<d;a++)for(let b=a+1;b<d;b++)A[a][b]=A[b][a]=1<<i++;return A});
const pop=m=>{let k=0;while(m){m&=m-1;k++;}return k;};
const cm=new Map;function complement(m){if(cm.has(m))return cm.get(m);let a=0;for(let i=0;i<16;i++)if(m>>i&1)for(let t of [3,4,8,16])if(t-i-2>=0)a|=1<<(t-i-2);cm.set(m,a);return a;}
const variantCache=new Map;
function variants(A,a){let key=A.id+","+a;if(variantCache.has(key))return variantCache.get(key);let seen=new Set,out=[];for(let L of subsets[A.g.length])if(L.length===a){let p=L.concat(Array.from({length:A.g.length},(_,i)=>i).filter(i=>!L.includes(i))),o=K.permuteBy(A,p),key=o.g.join("")+"|"+o.W.join(",");if(!seen.has(key)){seen.add(key);out.push({o,L});}}variantCache.set(key,out);return out}
let t0=Date.now(),cursor=0,stop=false;for(;cursor<states.length;cursor++){let A=states[cursor],d=A.g.length,PA=K.pairidx[d];for(let j=0;j<=cursor;j++){let B=states[j],e=B.g.length,PB=K.pairidx[e],bits=pairbits[e];stats.pairs++;
 let C=Array.from({length:d},()=>Array(d).fill(0));for(let u=0;u<d;u++)for(let v=u+1;v<d;v++){let m=0;for(let f=0;f<e;f++)for(let g=f+1;g<e;g++)if(!(A.V[PA[u][v]]&complement(B.V[PB[f][g]]))&&!(A.g[u]===A.g[v]&&B.g[f]===B.g[g]))m|=bits[f][g];C[u][v]=C[v][u]=m;}
 for(let a=Math.max(0,Math.ceil((d+e-7)/2));a<=Math.min(d,e);a++){stats.cuts++;for(let {o:x,L} of variants(A,a)){let U=0,ok=true;for(let u=0;u<a&&ok;u++)for(let v=u+1;v<a;v++){let m=C[L[u]][L[v]];if(!m){ok=false;break;}U|=m}if(!ok||pop(U)<a*(a-1)/2){stats.subsetReject++;continue;}
 let seen=new Set,s=[],used=0;
 function assign(i){stats.nodes++;if(i===a){stats.assignments++;let p=s.concat(Array.from({length:e},(_,v)=>v).filter(v=>!(used>>v&1))),y=K.permuteBy(B,p),key=y.g.join("")+"|"+y.W.join(",");if(seen.has(key)){stats.duplicates++;return;}seen.add(key);stats.traced++;let o=literal(x,y,a);if(!o)return;stats.accepted++;let rawkey=o.g.join("")+"|"+o.V.join(","),id=raw.get(rawkey);if(id===undefined){id=keys.get(K.canon(o).key);if(id===undefined)throw Error("uncovered parent");if(raw.size<200000)raw.set(rawkey,id);}let pkey=[j,cursor,id].join(",");if(!wanted.has(pkey))throw Error("new production");found.add(pkey);return;}
 for(let v=0;v<e;v++)if(!(used>>v&1)){let good=true;for(let q=0;q<i;q++)if(!(C[L[i]][L[q]]&bits[v][s[q]])){good=false;break;}if(!good)continue;s.push(v);used|=1<<v;assign(i+1);used^=1<<v;s.pop();}}
 assign(0);
 }}}
 variantCache.clear();if(cursor%100===0)console.log(JSON.stringify({cursor,...stats,patterns:audit.patterns,elapsed:Date.now()-t0}));
 if(false){stop=true;break;}
}
console.log(JSON.stringify({cursor,complete:!stop,stats,patterns:audit.patterns,found:found.size,wanted:wanted.size,equal:!stop&&found.size===wanted.size}));store("p802sevenAudit2",{cursor,stop,stats,audit,found:[...found],wanted:wanted.size,equal:!stop&&found.size===wanted.size});

if(!load("p802sevenAudit2").equal)throw Error("independent production set incomplete");
}
