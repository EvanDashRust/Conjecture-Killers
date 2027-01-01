// Capped exploratory width-seven cubic grammar; not a proof.
const store=(k,v)=>{if(k==='p799sevenfast')console.log(JSON.stringify({states:v.states.length,stats:v.stats,cursor:v.cursor,complete:!v.stop,productions:v.prod.length}))},notify=console.log;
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
 function sum(x,y,k){let z=0;for(let i=0;i<32;i++)if((x>>>i&1)&&i+k<32)z|=y<<(i+k);return (z&65535)>>>0;}
 function join(A,B,a){let d=A.g.length,e=B.g.length,P=pairidx[d],Q=pairidx[e];for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if((A.g[i]===A.g[j]&&B.g[i]===B.g[j])||(A.V[P[i][j]]&B.W[Q[i][j]]))return null;
 let T=tables(d,e,a);for(let r of T.cyc)if(bad(A.V[r.i],r.k)&B.V[r.j])return null;
 let g=norm(A.g.slice(a).concat(B.g.slice(a).map(x=>x+10))),V=Array(pat[T.p].length).fill(0);for(let r of T.comp)V[r.l]=(V[r.l]|sum(A.V[r.i],B.V[r.j],r.k))>>>0;
 return {g,V};
 }
 return {pat,pairidx,permute,canon,variants,join}
}

const K=exactKit();
let states=[],keys=new Map,raw=new Map,prod=new Set,stats={pairs:0,cuts:0,attempts:0,accepted:0,nodes:0,prunes:0};
function add(o,A,B){let W=o.V.map((m,i)=>{let r=K.pat[o.g.length][i].length,z=0;if(!r)return 1;for(let l=0;l<16;l++)if(m>>l&1)for(let t of [3,4,8,16]){let x=t-l-2*r;if(x>=0)z|=1<<x;}return z;});o.W=W;let k=o.g.join("")+"|"+W.join(","),id=raw.get(k);if(id===undefined){let q=K.canon(o);id=keys.get(q.key);if(id===undefined){id=states.length;keys.set(q.key,id);states.push({...q,id,origin:A===null?null:[A,B],size:A===null?1:states[A].size+states[B].size,variants:{}});}if(raw.size<200000)raw.set(k,id);}
 if(A!==null)prod.add([Math.min(A,B),Math.max(A,B),id].join(","));return id;}
function variants(o,a){return o.variants[a]??(o.variants[a]=K.variants(o,a,0))}
function match(A,B,a,fn){let d=A.g.length,e=B.g.length,P=K.pairidx[d],Q=K.pairidx[e],s=[],used=0;function rec(i){stats.nodes++;if(i===a){let p=s.concat(Array.from({length:e},(_,v)=>v).filter(v=>!(used>>v&1))),g=p.map(v=>B.g[v]),m=new Map;g=g.map(x=>{if(!m.has(x))m.set(x,m.size);return m.get(x)});let I=K.pat[e].map(M=>{let L=M.map(([u,v])=>[p[u],p[v]].sort((x,y)=>x-y)).sort((x,y)=>x[0]-y[0]||x[1]-y[1]);return index[e].get(L.map(x=>x.join(",")).join(";"))});fn({g,V:I.map(j=>B.V[j]),W:I.map(j=>B.W[j])});return;}
for(let v=0;v<e;v++)if(!(used>>v&1)){let ok=true;for(let j=0;j<i;j++)if((A.g[i]===A.g[j]&&B.g[v]===B.g[s[j]])||(A.V[P[i][j]]&B.W[Q[v][s[j]]])){ok=false;break;}if(!ok){stats.prunes++;continue;}s.push(v);used|=1<<v;rec(i+1);used^=1<<v;s.pop();}}
rec(0);}
const index=K.pat.map(P=>new Map(P.map((p,i)=>[p.map(x=>x.join(",")).join(";"),i])));
add({g:[0,0,0],V:K.pat[3].map(p=>p.length<=1?1:0)},null,null);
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
 if(states.length>18000||Date.now()-t0>110000){stop=true;break;}
}
console.log(JSON.stringify({cursor,complete:!stop,states:states.length,stats,by:states.reduce((a,o)=>(a[o.g.length]=(a[o.g.length]||0)+1,a),{})}));
store("p799sevenfast",{states:states.map(({g,V,W,key,id,origin,size})=>({g,V,W,key,id,origin,size})),prod:[...prod],stats,cursor,stop});

