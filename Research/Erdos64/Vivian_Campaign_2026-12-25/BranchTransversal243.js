// Pass 243 addendum: fixed uncovered branching sites with separated recorded ends.
const assert=(x,m="assertion")=>{if(!x)throw Error(m)};
const N=361, cuts=[0,60,110], n=3*N+2, A=3*N,B=A+1, label=(r,i)=>((r+1)*i)%N, site=(r,i)=>r*N+((i%N+N)%N), corner=(r,i)=>n+3*label(r,i)+r;
const G=Array.from({length:n+3*N},()=>new Set()), E=Array.from({length:N},()=>[]), occ=[];
function link(G,u,v){assert(u!==v&&!G[u].has(v));G[u].add(v);G[v].add(u)}
for(let r=0;r<3;r++)for(let i=0;i<N;i++){
 const x=label(r,i),a={x,s:site(r,i),c:corner(r,i)};
 E[x].push(a);occ[a.s]=a;
 link(G,a.s,a.c);
 if(i!==cuts[r])link(G,a.s,site(r,i+1));
}
for(let x=0;x<N;x++)for(let r=0;r<3;r++)for(let t=r+1;t<3;t++)link(G,n+3*x+r,n+3*x+t);
const ends=[[],[]],parts=[];
for(let r=0;r<3;r++){const i=cuts[r],s=site(r,i),t=site(r,i+1);link(G,A,s);link(G,B,t);ends[0].push(occ[s]);ends[1].push(occ[t]);parts.push(Array.from({length:N-2},(_,j)=>occ[site(r,i+2+j)]))}
assert(G.every(a=>a.size===3));
function conflict(U,V){for(const a of U)for(const b of V){
 if(a.x===b.x)return true;
 for(const z of E[a.x])if(z!==a)for(const w of E[b.x])if(w!==b&&G[z.s].has(w.s))return true;
}return false}
assert(ends.every(e=>new Set(e.map(a=>a.x)).size===3)&&!conflict(...ends));
const chosen=[],counts=[];
for(const P of parts){const opts=[];for(let i=1;i<P.length-1;i+=2){const F=[P[i-1],P[i+1]];if(F[0].x!==F[1].x&&!ends.some(U=>conflict(U,F)))opts.push(i)}
 counts.push(opts.length);assert(opts.length>=80);const i=opts.find(i=>!chosen.some(c=>conflict(c.F,[P[i-1],P[i+1]])));assert(i!==undefined);chosen.push({i,F:[P[i-1],P[i+1]]});}
const K=Array.from({length:N+2},()=>new Set()), KE=new Map(), key=(x,y)=>x<y?x+","+y:y+","+x;
function edge(a,b){link(K,a.x,b.x);KE.set(key(a.x,b.x),[a,b])}
for(let j=0;j<2;j++)for(const a of ends[j])edge(a,{x:N+j,s:A+j,c:null});
function pair(P){assert(P.length%2===0);for(let i=0;i<P.length;i+=2)edge(P[i],P[i+1])}
for(let j=0;j<3;j++){const P=parts[j],i=chosen[j].i;edge(P[i-1],P[i]);edge(P[i],P[i+1]);pair(P.slice(0,i-1));pair(P.slice(i+2))}
assert(K.every(s=>s.size>=3));
function cycles(G,max,targets,callback){
 for(let s=0;s<G.length;s++){
 const P=[s],V=new Set(P);function rec(u){if(targets.includes(P.length)&&G[u].has(s)&&P[1]<u)callback(P);if(P.length===max)return;for(const v of G[u])if(v>s&&!V.has(v)){P.push(v);V.add(v);rec(v);V.delete(v);P.pop()}}rec(s)
 }}
cycles(G,8,[4,8],()=>{throw Error("source short dyadic")});
const receipt={sourceVertices:G.length,donorVertices:K.length,branchLabels:ends.map(e=>e.map(a=>a.x)),remainingCandidates:counts,chosen:chosen.map(c=>c.i),lifts:{},targeted16:{}};
function lift(Q,table){
 const h=Q.length,T=[];let b=0,branch=0;
 for(let i=0;i<h;i++){const x=Q[i],e=KE.get(key(Q[(i+h-1)%h],x)).find(a=>a.x===x),f=KE.get(key(x,Q[(i+1)%h])).find(a=>a.x===x);T.push([e,f]);if(e.s===f.s){b++;branch+=x>=N}}
 assert(4*b<=h);let extra=3*b,P=[];for(const [e,f] of T){P.push(e.s);if(e.s===f.s)continue;P.push(e.c);if(extra){P.push(E[e.x].find(a=>a!==e&&a!==f).c);extra--}P.push(f.c,f.s)}
 assert(extra===0&&P.length===4*h&&new Set(P).size===P.length&&P.every((v,i)=>G[v].has(P[(i+1)%P.length])),"bad lift");
 const k=[h,b,branch].join(",");table[k]=(table[k]||0)+1;
}
cycles(K,8,[4,8],Q=>lift(Q,receipt.lifts));
for(let x=N;x<N+2;x++){const P=[x],V=new Set(P);function rec(u){if(P.length===16){if(K[u].has(x)&&P[1]<u)lift(P,receipt.targeted16);return}for(const v of K[u])if(!V.has(v)){P.push(v);V.add(v);rec(v);V.delete(v);P.pop()}}rec(x)}
console.log(JSON.stringify(receipt,null,2));
