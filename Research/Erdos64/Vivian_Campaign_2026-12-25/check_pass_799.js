// Pass 799: self-contained exact six-stub rooted grammar and independent labelled replay.
// Run: node check_pass_799.js
const memory=new Map();const store=(k,v)=>memory.set(k,v),load=k=>memory.get(k),notify=x=>console.log(JSON.stringify(x));
{
function exactKit(){
 const target=[3,4,8,16],max=6,pat=[],idx=[],perms=[],maps=[],pairidx=[];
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
 function canon(o){o.W=o.W||signature(o.V,o.g.length);let best=null;for(let i=0;i<perms[o.g.length].length;i++){let q=permute(o,i),k=key(q);if(!best||k<best.key)best={...q,key:k};}return best;}
 function variants(o,a,side){let d=o.g.length,M=new Map;for(let i=0;i<perms[d].length;i++){let p=perms[d][i];if(p.slice(a).some((v,j)=>j&&p[a+j-1]>v))continue;if(side===0&&p.slice(0,a).some((v,j)=>j&&p[j-1]>v))continue;let q=permute(o,i);M.set(key(q),q);}return [...M.values()];}
 let T=new Map;function tables(d,e,a){let k=d+","+e+","+a;if(T.has(k))return T.get(k);let p=d+e-2*a,comp=[],cyc=[];
 for(let i=0;i<pat[d].length;i++)for(let j=0;j<pat[e].length;j++){let X=pat[d][i],Y=pat[e][j],A=X.flat().filter(u=>u<a),B=Y.flat().filter(u=>u<a);if(A.length!==B.length||A.some(u=>!B.includes(u)))continue;
 let G=Array.from({length:d+e},()=>[]);for(let [u,v] of [...X,...Y.map(([u,v])=>[d+u,d+v]),...A.map(u=>[u,d+u])]){G[u].push(v);G[v].push(u);}
 let seen=new Set,ended=[],loops=0,cc=0;function par(u){return u<d?u-a:u-2*a;}
 for(let u=0;u<G.length;u++)if(G[u].length&&!seen.has(u)){let Q=[u],ends=[];seen.add(u);cc++;for(let v of Q){if(G[v].length===1)ends.push(v);for(let w of G[v])if(!seen.has(w)){seen.add(w);Q.push(w)}}if(!ends.length)loops++;else if(ends.length===2)ended.push(ends.map(par));else throw Error("bad degree");}
 if(loops){if(loops===1&&cc===1)cyc.push({i,j,k:A.length});continue;}let l=idx[p].get(keyP(ended));if(l===undefined)throw Error("parent");comp.push({i,j,l,k:A.length});
 }let v={comp,cyc,p};T.set(k,v);return v;}
 let bc=new Map;function bad(x,k){let b=x*7+k;if(bc.has(b))return bc.get(b);let z=0;for(let l=0;l<32;l++)if(x>>>l&1)for(let t of target){let y=t-k-l;if(y>=0&&y<32)z|=1<<y;}bc.set(b,z);return z}
 function sum(x,y,k){let z=0;for(let i=0;i<32;i++)if((x>>>i&1)&&i+k<32)z|=y<<(i+k);return (z&65535)>>>0;}
 function join(A,B,a){let d=A.g.length,e=B.g.length,P=pairidx[d],Q=pairidx[e];for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if((A.g[i]===A.g[j]&&B.g[i]===B.g[j])||(A.V[P[i][j]]&B.W[Q[i][j]]))return null;
 let T=tables(d,e,a);for(let r of T.cyc)if(bad(A.V[r.i],r.k)&B.V[r.j])return null;
 let g=norm(A.g.slice(a).concat(B.g.slice(a).map(x=>x+10))),V=Array(pat[T.p].length).fill(0);for(let r of T.comp)V[r.l]=(V[r.l]|sum(A.V[r.i],B.V[r.j],r.k))>>>0;
 return {g,V};
 }
 return {pat,pairidx,permute,canon,variants,join}
}

const K=exactKit();

const oldJoin=K.join;let audit={calls:0,cycles:0,parents:0,patterns:0};
function literal(A,B,a){let d=A.g.length,e=B.g.length,p=d+e-2*a,out=Array(K.pat[p].length).fill(0);
 for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if(A.g[i]===A.g[j]&&B.g[i]===B.g[j])return null;
 let R=K.pat[d],S=K.pat[e],T=[3,4,8,16],lookup=new Map(K.pat[p].map((m,i)=>[m.map(x=>x.join(",")).join(";"),i]));
 for(let i=0;i<R.length;i++)if(A.V[i])for(let j=0;j<S.length;j++)if(B.V[j]){
  let X=R[i],Y=S[j],x=X.flat().filter(v=>v<a).sort((x,y)=>x-y),y=Y.flat().filter(v=>v<a).sort((x,y)=>x-y);if(x.join(",")!==y.join(","))continue;audit.patterns++;
  let L=new Map,M=new Map,cross=new Map;for(let [u,v] of X){L.set(u,v);L.set(v,u)}for(let [u,v] of Y){M.set(d+u,d+v);M.set(d+v,d+u)}for(let u of x){cross.set(u,d+u);cross.set(d+u,u)}
  let S1=new Set([...L.keys(),...M.keys()]),seen=new Set,ends=[],loops=0,comp=0;
  function walk(u){let prev=-1,v=u;while(!seen.has(v)){seen.add(v);let w=[L.get(v),M.get(v),cross.get(v)].filter(t=>t!==undefined&&t!==prev)[0];if(w===undefined)return v;prev=v;v=w;}return -1;}
  function par(v){return v<d?v-a:v-2*a;}
  for(let u of S1)if(!cross.has(u)&&!seen.has(u)){let v=walk(u);if(v<0)throw Error("open trace");ends.push([par(u),par(v)].sort((x,y)=>x-y));comp++}
  for(let u of S1)if(!seen.has(u)){if(walk(u)!==-1)throw Error("closed trace");loops++;comp++}
  if(loops&&!(loops===1&&comp===1))continue;
  let dest=loops?-1:lookup.get(ends.sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";"));
  if(!loops&&dest===undefined)throw Error("literal family missing");
  for(let l=0;l<16;l++)if(A.V[i]>>l&1)for(let m=0;m<16;m++)if(B.V[j]>>m&1){let z=l+m+x.length;if(loops){if(T.includes(z))return null;}else if(z<16)out[dest]|=1<<z;}
 }
 let g=A.g.slice(a).concat(B.g.slice(a).map(x=>x+100)),emap=new Map;g=g.map(x=>{if(!emap.has(x))emap.set(x,emap.size);return emap.get(x)});return {g,V:out};
}
K.join=function(A,B,a){audit.calls++;let x=oldJoin(A,B,a),y=literal(A,B,a);if(JSON.stringify(x)!==JSON.stringify(y))throw Error("literal mismatch");audit[x?'parents':'cycles']++;return x;};

let states=[],keys=new Map,raw=new Map,prod=new Set,stats={pairs:0,cuts:0,attempts:0,accepted:0,nodes:0,prunes:0};
function add(o,A,B){let W=o.V.map((m,i)=>{let r=K.pat[o.g.length][i].length,z=0;if(!r)return 1;for(let l=0;l<16;l++)if(m>>l&1)for(let t of [3,4,8,16]){let x=t-l-2*r;if(x>=0)z|=1<<x;}return z;});o.W=W;let k=o.g.join("")+"|"+W.join(","),id=raw.get(k);if(id===undefined){let q=K.canon(o);id=keys.get(q.key);if(id===undefined){id=states.length;keys.set(q.key,id);states.push({...q,id,origin:A===null?null:[A,B],size:A===null?1:states[A].size+states[B].size,variants:{}});}if(raw.size<200000)raw.set(k,id);}
 if(A!==null)prod.add([Math.min(A,B),Math.max(A,B),id].join(","));return id;}
function variants(o,a){return o.variants[a]??(o.variants[a]=K.variants(o,a,0))}
function match(A,B,a,fn){let d=A.g.length,e=B.g.length,P=K.pairidx[d],Q=K.pairidx[e],s=[],used=0;function rec(i){stats.nodes++;if(i===a){let p=s.concat(Array.from({length:e},(_,v)=>v).filter(v=>!(used>>v&1))),g=p.map(v=>B.g[v]),m=new Map;g=g.map(x=>{if(!m.has(x))m.set(x,m.size);return m.get(x)});let I=K.pat[e].map(M=>{let L=M.map(([u,v])=>[p[u],p[v]].sort((x,y)=>x-y)).sort((x,y)=>x[0]-y[0]||x[1]-y[1]);return index[e].get(L.map(x=>x.join(",")).join(";"))});fn({g,V:I.map(j=>B.V[j]),W:I.map(j=>B.W[j])});return;}
for(let v=0;v<e;v++)if(!(used>>v&1)){let ok=true;for(let j=0;j<i;j++)if((A.g[i]===A.g[j]&&B.g[v]===B.g[s[j]])||(A.V[P[i][j]]&B.W[Q[v][s[j]]])){ok=false;break;}if(!ok){stats.prunes++;continue;}s.push(v);used|=1<<v;rec(i+1);used^=1<<v;s.pop();}}
rec(0);}
const index=K.pat.map(P=>new Map(P.map((p,i)=>[p.map(x=>x.join(",")).join(";"),i])));
for(let d=3;d<=6;d++)add({g:Array(d).fill(0),V:K.pat[d].map(p=>p.length<=1?1:0)},null,null);
let cursor=0,stop=false,t0=Date.now();
for(;cursor<states.length;cursor++){
 let A=states[cursor];
 for(let j=0;j<=cursor;j++){let B=states[j];stats.pairs++;let d=A.g.length,e=B.g.length;
 for(let a=Math.max(0,Math.ceil((d+e-6)/2));a<=Math.min(d,e);a++){stats.cuts++;
 for(let x of variants(A,a))match(x,B,a,y=>{stats.attempts++;let p=K.join(x,y,a);if(!p)return;stats.accepted++;add(p,cursor,j);});
 }}
 if(cursor%100===0)console.log(JSON.stringify({cursor,states:states.length,...stats,elapsed:Date.now()-t0}));
 if(states.length>18000||false){stop=true;break;}
}
console.log(JSON.stringify({cursor,complete:!stop,states:states.length,stats,by:states.reduce((a,o)=>(a[o.g.length]=(a[o.g.length]||0)+1,a),{})}));
console.log(JSON.stringify(audit));store("p799all6zeroStats",audit);store("p799all6zero",{states:states.map(({g,V,W,key,id,origin,size})=>({g,V,W,key,id,origin,size})),prod:[...prod],stats,cursor,stop});

}
{

const R=load("p799all6zero"),parents=Array.from({length:R.states.length},()=>[]);
for(const s of R.prod){const [a,b,c]=s.split(",").map(Number);parents[c].push([a,b]);}
const min=[],max=[],seen=new Set,done=new Set;
function visit(i){if(done.has(i))return;if(seen.has(i))throw Error("production cycle");seen.add(i);
 let l=R.states[i].origin===null?1:Infinity,h=R.states[i].origin===null?1:-Infinity;
 for(const [a,b] of parents[i]){visit(a);visit(b);l=Math.min(l,min[a]+min[b]);h=Math.max(h,max[a]+max[b]);}
 min[i]=l;max[i]=h;seen.delete(i);done.add(i);}
for(let i=0;i<parents.length;i++)visit(i);
const by=R.states.reduce((r,s,i)=>{r[s.g.length]=Math.max(r[s.g.length]||0,max[i]);return r;},{});
if(R.stop||R.states.length!==90||R.prod.length!==297||min.some((x,i)=>x!==max[i])||JSON.stringify(by)!==JSON.stringify({3:1,4:2,5:15,6:18}))throw Error("closure/order mismatch");
console.log(JSON.stringify({dag:true,states:R.states.length,productions:R.prod.length,by,uniqueOrders:true}));
}
{
function exactKit(){
 const target=[3,4,8,16],max=6,pat=[],idx=[],perms=[],maps=[],pairidx=[];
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
 function canon(o){o.W=o.W||signature(o.V,o.g.length);let best=null;for(let i=0;i<perms[o.g.length].length;i++){let q=permute(o,i),k=key(q);if(!best||k<best.key)best={...q,key:k};}return best;}
 function variants(o,a,side){let d=o.g.length,M=new Map;for(let i=0;i<perms[d].length;i++){let p=perms[d][i];if(p.slice(a).some((v,j)=>j&&p[a+j-1]>v))continue;if(side===0&&p.slice(0,a).some((v,j)=>j&&p[j-1]>v))continue;let q=permute(o,i);M.set(key(q),q);}return [...M.values()];}
 let T=new Map;function tables(d,e,a){let k=d+","+e+","+a;if(T.has(k))return T.get(k);let p=d+e-2*a,comp=[],cyc=[];
 for(let i=0;i<pat[d].length;i++)for(let j=0;j<pat[e].length;j++){let X=pat[d][i],Y=pat[e][j],A=X.flat().filter(u=>u<a),B=Y.flat().filter(u=>u<a);if(A.length!==B.length||A.some(u=>!B.includes(u)))continue;
 let G=Array.from({length:d+e},()=>[]);for(let [u,v] of [...X,...Y.map(([u,v])=>[d+u,d+v]),...A.map(u=>[u,d+u])]){G[u].push(v);G[v].push(u);}
 let seen=new Set,ended=[],loops=0,cc=0;function par(u){return u<d?u-a:u-2*a;}
 for(let u=0;u<G.length;u++)if(G[u].length&&!seen.has(u)){let Q=[u],ends=[];seen.add(u);cc++;for(let v of Q){if(G[v].length===1)ends.push(v);for(let w of G[v])if(!seen.has(w)){seen.add(w);Q.push(w)}}if(!ends.length)loops++;else if(ends.length===2)ended.push(ends.map(par));else throw Error("bad degree");}
 if(loops){if(loops===1&&cc===1)cyc.push({i,j,k:A.length});continue;}let l=idx[p].get(keyP(ended));if(l===undefined)throw Error("parent");comp.push({i,j,l,k:A.length});
 }let v={comp,cyc,p};T.set(k,v);return v;}
 let bc=new Map;function bad(x,k){let b=x*7+k;if(bc.has(b))return bc.get(b);let z=0;for(let l=0;l<32;l++)if(x>>>l&1)for(let t of target){let y=t-k-l;if(y>=0&&y<32)z|=1<<y;}bc.set(b,z);return z}
 function sum(x,y,k){let z=0;for(let i=0;i<32;i++)if((x>>>i&1)&&i+k<32)z|=y<<(i+k);return (z&65535)>>>0;}
 function join(A,B,a){let d=A.g.length,e=B.g.length,P=pairidx[d],Q=pairidx[e];for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if((A.g[i]===A.g[j]&&B.g[i]===B.g[j])||(A.V[P[i][j]]&B.W[Q[i][j]]))return null;
 let T=tables(d,e,a);for(let r of T.cyc)if(bad(A.V[r.i],r.k)&B.V[r.j])return null;
 let g=norm(A.g.slice(a).concat(B.g.slice(a).map(x=>x+10))),V=Array(pat[T.p].length).fill(0);for(let r of T.comp)V[r.l]=(V[r.l]|sum(A.V[r.i],B.V[r.j],r.k))>>>0;
 return {g,V};
 }
 return {pat,pairidx,permute,canon,variants,join}
}


const K=exactKit(),R=load("p799all6zero"),keys=new Map(R.states.map(o=>[o.key,o.id])),Q=new Set,raw=new Map;let stats={pairs:0,joins:0,accepted:0,missing:0};
for(let i=0;i<R.states.length;i++)for(let j=0;j<=i;j++){let A=R.states[i],B=R.states[j],d=A.g.length,e=B.g.length;stats.pairs++;for(let a=Math.max(0,Math.ceil((d+e-6)/2));a<=Math.min(d,e);a++){let LA=K.variants(A,a,0),LB=K.variants(B,a,1);for(let x of LA)for(let y of LB){stats.joins++;let p=K.join(x,y,a);if(!p)continue;stats.accepted++;let k=p.g.join("")+"|"+p.V.join(","),c=raw.get(k);if(c===undefined){c=keys.get(K.canon(p).key);if(c===undefined){stats.missing++;throw Error("missing");}raw.set(k,c);}Q.add([j,i,c].join(","));}}}
console.log(JSON.stringify({stats,productions:Q.size,equal:Q.size===R.prod.length&&R.prod.every(x=>Q.has(x))}));store("p799all6zeroInd",{stats,productions:Q.size,equal:Q.size===R.prod.length&&R.prod.every(x=>Q.has(x))});

}
if(!load("p799all6zeroInd").equal)throw Error("independent productions differ");
