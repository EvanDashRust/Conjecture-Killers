// Pass 667 independent finite routing and adaptive arithmetic controls.
const result=(function(){
// Pass 664 exact physical shore controls, generated cubic fixtures not necessarily dyadic-free.
let seed=0x667feed;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function chk(a,m){if(!a)throw Error(m)}
function graph(n,E){let A=Array.from({length:n},()=>new Set());for(let [u,v]of E){A[u].add(v);A[v].add(u)}return A}
function es(A){let E=[];for(let i=0;i<A.length;i++)for(let j of A[i])if(i<j)E.push([i,j]);return E}
const seq=n=>Array.from({length:n},(_,i)=>i), key=(a,b)=>[Math.min(a,b),Math.max(a,b)].join(",");
function reach(A,s,allow=null,forbid=new Set()){let q=[s],V=new Set(q);for(let i=0;i<q.length;i++)for(let v of A[q[i]])if(!V.has(v)&&(!allow||allow.has(v))&&!forbid.has(key(q[i],v))){V.add(v);q.push(v)}return V}
function paths(A,s,t,allow,blocked=new Set(),all=false){if(!allow.has(s)||!allow.has(t))return [];if(s===t)return [[s]];let out=[],used=new Set([s]),P=[s];function dfs(u){if(u===t){out.push(P.slice());return}for(let v of A[u])if(allow.has(v)&&!used.has(v)&&(!blocked.has(v)||v===t)){used.add(v);P.push(v);dfs(v);P.pop();used.delete(v)}}dfs(s);return out}
function menu(A,S,r){return new Set(paths(A,r[0],r[1],S).map(p=>p.length-1))}
function cut(A,S){return es(A).filter(([u,v])=>S.has(u)!==S.has(v))}
function ports(A,S){let e=cut(A,S);chk(e.length===2,"cut");let p=e.map(([u,v])=>S.has(u)?u:v);chk(p[0]!==p[1],"ports");return p}
function sub(S,T){return [...S].every(x=>T.has(x))}
function same(S,T){return S.size===T.size&&sub(S,T)}
function containsTranslate(S,L){if(!S.size||!L.size)return false;let a=Math.min(...L);return [...S].some(x=>[...L].every(y=>S.has(x+y-a)))}

const stat={graphs:0,highGraphs:0,shores:0,nested:0,sameClass:0,distinctClass:0,series:0,seriesHigh:0,parallel:0,parallelExact:0,rigid:0,rigidHigh:0,rigidRoutes:0,compatibleExpanded:0,incompatibleExpanded:0,allBareAsideMarked:0,cutCriterion:0,capFactor:0,skippedNonpole:0,clockConstants:0,adaptiveChecks:0};
function components(A,U,ban=new Set()){let left=new Set(U),out=[];while(left.size){let C=reach(A,[...left][0],U,ban);out.push(C);for(let x of C)left.delete(x)}return out;}
function blocks(A,U){let d=new Map(),l=new Map(),stack=[],result=[],time=0;function dfs(v,p){d.set(v,++time);l.set(v,d.get(v));for(let w of A[v])if(U.has(w)&&w!==p){if(!d.has(w)){stack.push([v,w]);dfs(w,v);l.set(v,Math.min(l.get(v),l.get(w)));if(l.get(w)>=d.get(v)){let es=[],B=new Set(),e;do{e=stack.pop();es.push(e);e.forEach(x=>B.add(x));}while(e[0]!==v||e[1]!==w);result.push({B,es});}}else if(d.get(w)<d.get(v)){stack.push([v,w]);l.set(v,Math.min(l.get(v),d.get(w)));}}}dfs([...U][0],-1);return result;}
function threeConn(A,U){if(U.size<4)return false;let L=[...U];for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){let V=new Set(L.filter((_,k)=>k!==i&&k!==j));if(reach(A,[...V][0],V).size!==V.size)return false;}return true;}
function em(A,S,T){let P=ports(A,T),Q=ports(A,S),W=new Set([...T].filter(x=>!S.has(x))),domain=new Set([...W,...Q]),G=graph(A.length,es(A).filter(([u,v])=>domain.has(u)&&domain.has(v)&&!(S.has(u)&&S.has(v)))),E=new Set(),V=menu(A,W,P);
for(let q of [Q,Q.slice().reverse()])for(let X of paths(G,P[0],q[0],domain,new Set([P[1],q[1]])))for(let Y of paths(G,P[1],q[1],domain,new Set([P[0],q[0]])))if(!X.some(x=>Y.includes(x)))E.add(X.length+Y.length-2);
chk(E.size>0,"no through");return {E,V};}
const plus=(a,b)=>new Set([...a].flatMap(x=>[...b].map(y=>x+y)));
function inspect(A){let n=A.length,E=es(A),all=new Set(seq(n)),shores=new Map();stat.graphs++;let high=A.some(a=>a.size>3);if(high)stat.highGraphs++;for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++){let R=reach(A,0,null,new Set([key(...E[i]),key(...E[j])]));if(R.size<n){let S=seq(n).filter(v=>!R.has(v)),U=new Set(S);if(cut(A,U).length!==2)continue;let p=cut(A,U).map(e=>e.find(v=>U.has(v)));if(p[0]===p[1]||p.some(v=>[...A[v]].filter(w=>U.has(w)).length!==2)){stat.skippedNonpole++;continue;}shores.set(S.join(","),U)}}let L=[...shores.values()];stat.shores+=L.length;
for(let T of L)for(let P of L)if(T.size<P.size&&sub(T,P)){stat.nested++;let X=em(A,T,P);if(!X.V.size){stat.sameClass++;continue;}stat.distinctClass++;let [s,t]=ports(A,P);chk(!T.has(s)&&!T.has(t),"bypass outer port");let B=blocks(A,P);if(B.length>1){stat.series++;if(high)stat.seriesHigh++;let [f,g]=cut(A,T);let K=B.find(b=>b.es.some(e=>key(...e)===key(...f))&&b.es.some(e=>key(...e)===key(...g)));chk(K&&K.es.length>1&&sub(T,K.B),"series confinement");chk(B.some(b=>b!==K&&b.es.length>1),"other full block");continue;}
let I=new Set([...P].filter(v=>v!==s&&v!==t)),IC=components(A,I);
if(A[s].has(t)||IC.length>1){stat.parallel++;let C=IC.find(c=>sub(T,c));chk(C,"parallel confinement");if(C.size===T.size){chk(same(X.E,new Set([2])),"plain arm advance");stat.parallelExact++;}else{let Y=em(A,T,C);chk(same(X.E,new Set([...Y.E].map(v=>v+2))),"parallel exact shift");}continue;}
// Independently find maximal proper port-free sets with at most two exterior neighbors.
let cs=new Map(),L0=[...P];for(let i=0;i<L0.length;i++)for(let j=i+1;j<L0.length;j++){let V=new Set(L0.filter((_,k)=>k!==i&&k!==j)),D=new Set();for(let C of components(A,V))if(!C.has(s)&&!C.has(t))for(let x of C)D.add(x);if(D.size&&D.size<I.size)cs.set([...D].sort((a,b)=>a-b).join(","),D);}
let M=[...cs.values()].filter(C=>![...cs.values()].some(D=>C.size<D.size&&sub(C,D))),inside=new Set(M.flatMap(c=>[...c])),R=new Set([...P].filter(v=>!inside.has(v))),RG=graph(n,[]),slots=new Map();
for(let C of M){let p=[...new Set([...C].flatMap(v=>[...A[v]].filter(w=>P.has(w)&&!C.has(w))))];chk(p.length===2&&p.every(x=>R.has(x)),"rigid maximal boundaries");let k=key(...p);chk(!slots.has(k),"duplicate slot");slots.set(k,{p,C,menu:menu(A,new Set([...C,...p]),p)});RG[p[0]].add(p[1]);RG[p[1]].add(p[0]);}
for(let [a,b] of E)if(R.has(a)&&R.has(b)){let k=key(a,b);if(!slots.has(k))slots.set(k,{p:[a,b],C:new Set(),menu:new Set([1])});RG[a].add(b);RG[b].add(a);}
chk(!RG[s].has(t),"virtual parent unexpectedly real");let F=graph(n,[...es(RG),[s,t]]);chk(threeConn(F,R),"skeleton not 3connected");stat.rigid++;if(high)stat.rigidHigh++;chk([...T].every(x=>!R.has(x)),"inner T hits skeleton");let G=[...slots.values()].find(x=>sub(T,x.C));chk(G,"T not in unique slot");
let local=new Set(),[a,b]=G.p;for(let q of paths(A,a,b,new Set([...G.C,a,b])))if(q.some(x=>T.has(x))){let u=q.slice(1).filter((v,i)=>!(T.has(v)&&T.has(q[i]))).length;local.add(u);}chk(local.size,"no g path uses T");
let routes=paths(RG,s,t,R).filter(q=>q.slice(1).some((v,i)=>key(v,q[i])===key(...G.p))),compat=new Set(),expected=new Set();chk(routes.length,"no e,g circuit");
for(let q of routes){stat.rigidRoutes++;let m=new Set([0]);for(let i=1;i<q.length;i++){let k=key(q[i-1],q[i]);compat.add(k);let z=k===key(...G.p)?local:slots.get(k).menu;m=plus(m,z);}for(let v of m)expected.add(v);}
chk(same(X.E,expected),"actual E rigid factors");stat.capFactor++;
let bad=[...slots.keys()].filter(k=>k!==key(...G.p)&&!compat.has(k));chk(bad.length<=1,"two incompatible edges");for(let h of bad){let K=new Set([key(s,t),key(...G.p),h]),D=components(F,R,K);chk(D.length===2,"incompatible not actual 3-cut");for(let C of D)if(C.size>1){let p=[...K].map(k=>k.split(",").map(Number).find(v=>C.has(v)));chk(p.every(x=>x!==undefined)&&new Set(p).size===3,"nontrivial cut tips");}stat.cutCriterion++;}
let varH=[...slots.keys()].filter(k=>k!==key(...G.p)&&compat.has(k)&&slots.get(k).C.size);if(varH.length)stat.compatibleExpanded++;else if(bad.some(k=>slots.get(k).C.size))stat.incompatibleExpanded++;else stat.allBareAsideMarked++;
}
}
function edgeReplace(E,n,j,chain=1){let [a,b]=E.splice(j,1)[0],prev=a;for(let i=0;i<chain;i++){let p=n++,q=n++,r=n++,s=n++;E.push([p,r],[p,s],[q,r],[q,s],[r,s],[prev,p]);prev=q;}E.push([prev,b]);return n;}
function K4(){let E=[];for(let u=0;u<4;u++)for(let v=u+1;v<4;v++)E.push([u,v]);return E;}
function wheel(k){let E=[];for(let i=0;i<k;i++)E.push([i,(i+1)%k],[i,k]);return E;}
for(let trial=0;trial<80;trial++){let E=trial%3===0?wheel(5):K4(),n=trial%3===0?6:4,steps=2+Math.floor(rnd()*3);for(let i=0;i<steps;i++){let j=Math.floor(rnd()*E.length);n=edgeReplace(E,n,j,i===0&&trial%5===0?2:1);}if(trial%2===1){let q=n-1;E=E.map(e=>e.map(x=>x===0?q:x===q?0:x));}inspect(graph(n,E));}
for(let k=2;k<=5;k++){let E=[],n=2*k+8;for(let i=0;i<k;i++){E.push([i,k+i]);if(i+1<k)E.push([i,i+1],[k+i,k+i+1]);}for(let end of [0,1]){let a=2*k+4*end,b=a+1,c=a+2,d=a+3;E.push([a,c],[a,d],[b,c],[b,d],[c,d]);let i=end?k-1:0;E.push([i,a],[k+i,b]);}let q=n-1;inspect(graph(n,E.map(e=>e.map(x=>x===0?q:x===q?0:x))));}
// Explicit incompatible expanded slot: K4 parent mark e and continuing g at vertex0; remaining incident h expanded.
for(let trial=0;trial<4;trial++){let E=K4(),n=4;for(let [a,b] of [[0,1],[0,2],[0,3]])n=edgeReplace(E,n,E.findIndex(e=>key(...e)===key(a,b)));if(trial%2===1)n=edgeReplace(E,n,0);let q=4;inspect(graph(n,E.map(e=>e.map(x=>x===0?q:x===q?0:x))));}
// Explicit series by an actual high-degree identification of adjacent bivalent child ports.
// Outer K4 edge (0,1) replaced by two body copies sharing a site with degree four;
// a fresh inserted body inside one of the original blocks provides a proper nested cut.
for(let trial=0;trial<4;trial++){let E=K4().filter(e=>key(...e)!=="0,1"),n=4,a=n++,j=n++,c=n++,d=n++,b=n++,e=n++,f=n++;E.push([a,c],[a,d],[j,c],[j,d],[c,d],[j,e],[j,f],[b,e],[b,f],[e,f],[0,a],[b,1]);n=edgeReplace(E,n,trial%2?E.findIndex(e=>key(...e)===key(j,e)):E.findIndex(e=>key(...e)===key(a,c)));inspect(graph(n,E));}
// Elementary coefficient checks for the effective mean-mass bound (no giant powers evaluated).
for(let B=1;B<=1000;B++){let S=8;while(S<=112*B)S*=2;let C=8*S+6,eps=1/(8*(C+1)),T=Math.ceil(4*B/eps),alpha=eps/(64*(B+1));chk(14*2*B/(112*B-1)<0.26,"ordinary holes");chk(C*eps<1/8&&1-eps>0.99,"ordinary coefficient");chk((3*eps/64)/(2*(B+1))>=alpha,"active density");chk(T>=4*B/eps,"active trim");stat.clockConstants++;}
// Adaptive subdivision inequalities model the worst allowed density increase.
for(let den=1;den<=10000;den++){let beta=1/den,R=1;while(R<256/beta)R*=2;chk((R/4-5)*beta/2>6,"enough interior switch positions");chk(1/(beta*(2*R+1))>=1/1025-1e-14,"reciprocal gain");chk(R<512/beta||Math.abs(R-512/beta)<1e-9,"subdivision factor");stat.adaptiveChecks++;}
return stat;
})();
console.log(JSON.stringify(result,null,2));
