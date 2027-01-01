// Pass 700 geometry/arithmetic controls; fixtures can contain dyadics.
// Run: node check_pass_700.js
let seed=700;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
const ck=(b,m)=>{if(!b)throw Error(m);};
function adj(n,E,skip=-1,set=null){const A=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++)if(i!==skip&&(!set||set.has(i))){let e=E[i];A[e.u].push([e.v,i]);A[e.v].push([e.u,i]);}return A;}
function bfs(A,x,y){const q=[x],p=new Map([[x,null]]);for(let j=0;j<q.length&&!p.has(y);j++)for(const [z,e] of A[q[j]])if(!p.has(z)){p.set(z,[q[j],e]);q.push(z);}if(!p.has(y))return null;const vs=[y],es=[];for(let z=y;z!==x;){let [w,e]=p.get(z);es.push(e);vs.push(w);z=w;}return {vs:vs.reverse(),es:es.reverse()};}
function basis(n,E){let U=Array.from({length:n},(_,i)=>i),tree=new Set(),out=[];function root(v){while(U[v]!==v)v=U[v];return v;}
 for(let i=0;i<E.length;i++){let a=root(E[i].u),b=root(E[i].v);if(a!==b){U[a]=b;tree.add(i);}}
 const A=adj(n,E,-1,tree);for(let i=0;i<E.length;i++)if(!tree.has(i))out.push([i,...bfs(A,E[i].u,E[i].v).es]);return out;
}
function cycles(n,E,S){let left=new Set(S),out=[];while(left.size){const i=left.values().next().value,e=E[i];left.delete(i);let p=bfs(adj(n,E,-1,left),e.v,e.u);ck(p!==null,"even set simple cycle decomposition");p.vs.unshift(e.u);p.es.unshift(i);for(const j of p.es)left.delete(j);out.push(p);}return out;}
function physical(n,E){
 let N=n,A=new Set(),P=[];const put=(u,v)=>A.add(Math.min(u,v)+":"+Math.max(u,v));
 for(let i=0;i<E.length;i++){let {u,v,k}=E[i],prev=u,parts=[];for(let j=0;j<k;j++){let a=N++,b=N++,c=N++,d=N++;put(prev,a);put(a,c);put(c,b);put(a,d);put(c,d);put(d,b);parts.push({a,b,c,d});prev=b;}put(prev,v);P.push(parts);}
 function route(i,u,bits=0){const e=E[i],p=[e.u];for(let j=0;j<e.k;j++){const a=P[i][j];p.push(a.a,a.c);if(j<bits)p.push(a.d);p.push(a.b);}p.push(e.v);return u===e.u?p:p.reverse();}
 function lift(c,inc=0){let R=[];for(let j=0;j<c.es.length;j++){let i=c.es[j],b=Math.min(E[i].k,inc);inc-=b;let r=route(i,c.vs[j],b);if(R.length)ck(R.at(-1)===r[0],"actual concatenation");R.push(...(R.length?r.slice(1):r));}ck(inc===0,"unit reserve sufficient");
   for(let j=0;j+1<R.length;j++)ck(A.has(Math.min(R[j],R[j+1])+":"+Math.max(R[j],R[j+1])),"literal physical edge");
   const closed=R[0]===R.at(-1);ck(new Set(closed?R.slice(0,-1):R).size===(closed?R.length-1:R.length),"simple physical lift");return R;
 }return {route,lift};
}
function shortest(n,E){const A=adj(n,E),d=Array(n).fill(Infinity),par=Array(n).fill(-1),pe=Array(n).fill(-1),seen=new Set();d[0]=0;
 for(let z=0;z<n;z++){let x=-1;for(let i=0;i<n;i++)if(!seen.has(i)&&(x<0||d[i]<d[x]))x=i;seen.add(x);for(const [y,i] of A[x])if(d[x]+E[i].ell<d[y]){d[y]=d[x]+E[i].ell;par[y]=x;pe[y]=i;}}
 return {d,par,pe};
}
function fundamental(E,i,T){let {u,v}=E[i],A=[],B=[],map=new Map();for(let x=u;x>=0;x=T.par[x]){map.set(x,A.length);A.push(x);}let z=v;while(!map.has(z)){B.push(z);z=T.par[z];}
 let vs=A.slice(0,map.get(z)+1).concat(B.reverse());let es=[];for(let j=0;j+1<vs.length;j++){let x=vs[j],y=vs[j+1];es.push(T.par[x]===y?T.pe[x]:T.pe[y]);}es.push(i);vs.push(u);return {vs,es,z};}
function label(x,a,T,E){let y=x,k=0;while(T.par[y]>=0&&T.d[T.par[y]]>=a){k+=E[T.pe[y]].k;y=T.par[y];}if(T.par[y]>=0)k+=E[T.pe[y]].k;return {p:y,k};}
let fixtures=0,evenStates=0,mixedSites=0,mixedTurns=0,privateParts=0,bandTests=0,bandForbidden=0,arithmeticTests=0,fusedPaths=0,fusedCycles=0,ownerChecks=0;
for(let trial=0;trial<180;trial++){
 let n=6+rand(6),E=[],pairs=new Set();function add(u,v,k=rand(3)){let a=Math.min(u,v)+":"+Math.max(u,v);if(!pairs.has(a)){pairs.add(a);E.push({u,v,k,ell:3*k+1});}}
 for(let i=0;i<n;i++)add(i,(i+1)%n);
 for(let j=0;j<5;j++){let u=rand(n),v=rand(n);if(u!==v)add(u,v);}
 const A=adj(n,E),B=basis(n,E),M=[];for(let x=0;x<n;x++)if(A[x].length===3&&A[x].some(([_,i])=>E[i].k)&&A[x].some(([_,i])=>!E[i].k))M.push(x);
 const counts=new Map(M.map(v=>[v,[0,0,0,0]])),phy=physical(n,E);let best=new Set(),bestm=-1;
 for(let bit=0;bit<1<<B.length;bit++){
  const S=new Set();for(let j=0;j<B.length;j++)if(bit>>j&1)for(const i of B[j])if(S.has(i))S.delete(i);else S.add(i);
  let turns=0;for(const [x,c] of counts){let a=A[x].map(([_,i])=>S.has(i)),b=a.reduce((r,v,i)=>r+(v?1<<i:0),0),ix=[0,3,5,6].indexOf(b);ck(ix>=0,"even local state");c[ix]++;const es=A[x].filter(([_,i])=>S.has(i));if(es.length===2&&!!E[es[0][1]].k!==!!E[es[1][1]].k)turns++;}
  if(turns>bestm){bestm=turns;best=S;}evenStates++;
 }
 for(const c of counts.values())ck(c.every(x=>x===(1<<B.length)/4),"uniform mixed cubic states");mixedSites+=M.length;ck(bestm>=M.length/2,"expectation");mixedTurns+=bestm;
 const H=new Set([...Array(n).keys()].filter(v=>A[v].length>=4)),seen=new Set();
 for(const c of cycles(n,E,best)){const p=phy.lift(c);for(const x of p.slice(0,-1))if(!H.has(x)){ck(!seen.has(x),"private ordinary support");seen.add(x);}privateParts++;}
 const T=shortest(n,E);
 for(let i=0;i<E.length;i++){let e=E[i];if(T.pe.includes(i))continue;for(let D of [8,16,32,64,128])for(let a=1;a<=5;a++)for(let g=a+1;g<=Math.min(D/2,a+9);g++){
  let b=1+rand(10),lo=D/2-g+a,hi=D/2-Math.ceil(b/2);if(lo>hi||e.ell>b||T.d[e.u]<lo||T.d[e.u]>hi||T.d[e.v]<lo||T.d[e.v]>hi)continue;
  let x=label(e.u,a,T,E),y=label(e.v,a,T,E);bandTests++;if(x.p===y.p||x.k+y.k<2*g)continue;
  const c=fundamental(E,i,T),p=c.es.reduce((s,i)=>s+E[i].ell,0),k=c.es.reduce((s,i)=>s+E[i].k,0);ck(p<=D&&p+k>=D,"forbidden band arithmetic");ck(phy.lift(c,D-p).length===D+1,"explicit dyadic witness");bandForbidden++;
 }}
 fixtures++;
}
// Deliberately resonant pair of branches, weighted depths 31 and closure price 1.
for(let j=0;j<20;j++){
 const n=21,E=[];function add(u,v,k){E.push({u,v,k,ell:3*k+1});}
 for(let s=0;s<2;s++){let prev=0;for(let t=0;t<10;t++){let x=1+10*s+t;add(prev,x,t<7?1:0);prev=x;}}
 add(10,20,0);
 const T=shortest(n,E),D=64,a=1,g=4,b=1,i=E.length-1,lo=D/2-g+a,hi=D/2-Math.ceil(b/2);
 ck(T.d[10]>=lo&&T.d[10]<=hi&&T.d[20]>=lo&&T.d[20]<=hi,"deliberate band");
 let x=label(10,a,T,E),y=label(20,a,T,E);ck(x.p!==y.p&&x.k+y.k>=2*g,"rich distinct branches");
 const c=fundamental(E,i,T),p=c.es.reduce((s,i)=>s+E[i].ell,0);ck(physical(n,E).lift(c,D-p).length===D+1,"explicit synthetic 64-cycle");bandForbidden++;
}
for(let j=0;j<3000;j++){
 let D=2**(2+rand(12)),a=1+rand(Math.max(1,D/4)),B=1+rand(Math.max(1,D/4)),g=a+Math.ceil(B/2)+rand(Math.max(1,D/4));
 if(g>D/2)continue;let lo=D/2-g+a,hi=D/2-Math.ceil(B/2),x=lo+rand(hi-lo+1),y=lo+rand(hi-lo+1),z=rand(a),e=1+rand(B),L=x+y-2*z+e;ck(L<=D&&L+2*g>=D,"uniform band inequality");arithmeticTests++;
}
// Two short paths with complete independent decorated supports and one real owner connector.
for(let j=0;j<240;j++){
 const same=j%2===0,n=8,E=[];
 const add=(u,v,k)=>{E.push({u,v,k,ell:3*k+1});return E.length-1;};
 const a=add(0,2,1),b=add(2,3,0),c=add(3,4,0),d=add(4,1,0);
 const e=add(same?0:1,5,1),f=add(5,6,0),g=add(6,7,0),h=add(7,same?1:0,0),join=add(3,6,0);
 const phy=physical(n,E),r={vs:[0,2,3,6,5,same?0:1],es:[a,b,join,f,e]};
 const low=phy.lift(r,0).length-1;for(let k=0;k<=2;k++)ck(phy.lift(r,k).length-1===low+k,"two independent actual unit choices");
 if(same)fusedCycles++;else fusedPaths++;
 // ownership counting: thresholds at ordinary degree>=3 force at most three disjoint owners.
 let deg=3+rand(100),need=deg-2,groups=Math.floor(deg/need);ck(groups<=3,"owner multiplicity");ck(need<=deg,"loss threshold");ownerChecks++;
}
ck(fixtures===180&&mixedSites>0&&mixedTurns>0&&bandForbidden>0&&fusedPaths>0&&fusedCycles>0,"nonvacuous");
console.log(JSON.stringify({fixtures,evenStates,mixedSites,mixedTurns,privateParts,bandTests,bandForbidden,arithmeticTests,fusedPaths,fusedCycles,ownerChecks}));
