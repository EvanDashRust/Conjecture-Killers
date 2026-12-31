console.log(JSON.stringify((()=>{
// Pass 664 exact physical shore controls, generated cubic fixtures not necessarily dyadic-free.
let seed=0x664feed;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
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
let stat={graphs:0,shoreCount:0,nestedPairs:0,emptyV:0,nonemptyV:0,leafTests:0,throughRich:0,bypassRich:0,sharedPortCases:0,trackPairs:0};
function inspect(A){let E=es(A),n=A.length;for(let e of E)chk(reach(A,0,null,new Set([key(...e)])).size===n,"bridge fixture");let shores=new Map();for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++){let V=reach(A,0,null,new Set([key(...E[i]),key(...E[j])]));if(V.size<n){let S=new Set(seq(n).filter(v=>!V.has(v)));shores.set([...S].join(","),S)}}
let L=[...shores.values()],leaves=L.filter(S=>!L.some(T=>T.size<S.size&&sub(T,S)));stat.graphs++;stat.shoreCount+=L.length;
for(let S of L)for(let T of L)if(S.size<T.size&&sub(S,T)){stat.nestedPairs++;let P=ports(A,T),Q=ports(A,S),U=new Set([...T].filter(v=>!S.has(v))),domain=new Set([...U,...Q]),Etrack=es(A).filter(([u,v])=>domain.has(u)&&domain.has(v)&&!(S.has(u)&&S.has(v))),G=graph(n,Etrack),Eset=new Set(),Vset=menu(A,U,P);if(P.some(v=>S.has(v)))stat.sharedPortCases++;
for(let pair of [Q,Q.slice().reverse()]){let block0=new Set([P[1],pair[1]]),block1=new Set([P[0],pair[0]]);for(let X of paths(G,P[0],pair[0],domain,block0))for(let Y of paths(G,P[1],pair[1],domain,block1))if(!X.some(x=>Y.includes(x))){let d=X.length+Y.length-2;chk(d>=1&&d<=U.size,"E price");Eset.add(d);stat.trackPairs++;}}
chk(Eset.size>0,"empty E");let a=menu(A,S,Q),b=menu(A,T,P),res=new Set(Vset);for(let e of Eset)for(let v of a)res.add(e+v);chk(same(b,res),"recurrence");
let f=cut(A,T)[0],g=cut(A,S)[0],equiv=key(...f)===key(...g)||reach(A,0,null,new Set([key(...f),key(...g)])).size<n;chk(equiv===(Vset.size===0),"series equivalence");stat[Vset.size?"nonemptyV":"emptyV"]++;
for(let M of leaves)if(sub(M,U)){let m=menu(A,M,ports(A,M));let t=containsTranslate(Eset,m),v=containsTranslate(Vset,m);chk(t||v,"leaf mode");stat.leafTests++;if(t)stat.throughRich++;if(v)stat.bypassRich++;}}
}
for(let trial=0;trial<80;trial++){let E=[];for(let u=0;u<4;u++)for(let v=u+1;v<4;v++)E.push([u,v]);let n=4,steps=2+Math.floor(rnd()*3);for(let i=0;i<steps;i++){let j=Math.floor(rnd()*E.length),[a,b]=E[j];E.splice(j,1);let p=n,q=n+1,r=n+2,s=n+3;n+=4;E.push([p,r],[p,s],[q,r],[q,s],[r,s],[a,p],[b,q])}inspect(graph(n,E));}
// Parallel parent fixture: three disjoint K4-minus-edge branches between a,b; root in third branch.
let E=[],n=2;for(let k=0;k<3;k++){let a=n,b=n+1,c=n+2,d=n+3;n+=4;E.push([a,c],[a,d],[b,c],[b,d],[c,d],[0,a],[1,b]);}let map=seq(n);[map[0],map[n-1]]=[map[n-1],map[0]];inspect(graph(n,E.map(e=>e.map(x=>map[x]))));
return stat;
})(),null,2));
