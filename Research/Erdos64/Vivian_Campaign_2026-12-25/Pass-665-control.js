// Pass 665: independent finite structural and arithmetic controls.
const result=(function(){
// Pass 664 exact physical shore controls, generated cubic fixtures not necessarily dyadic-free.
let seed=0x665feed;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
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

const stat={graphs:0,nested:0,nonempty:0,referencePairs:0,crossCaps:0,leafCross:0,bypassOnlyLeafCases:0,partitionReal:0,serialCapCycles:0,serialWithMiddle:0,unitLadders:0,partitionCounts:[],arithmeticWitnesses:0,badResidueControls:0};
function edgesOf(P){return P.slice(1).map((x,i)=>key(x,P[i]))}
function simpleCycle(Ps){let E=Ps.flatMap(edgesOf), V=new Set();chk(E.length===new Set(E).size,"duplicate cycle edge");let A=new Map();for(let e of E){let [a,b]=e.split(",").map(Number);V.add(a);V.add(b);if(!A.has(a))A.set(a,[]);if(!A.has(b))A.set(b,[]);A.get(a).push(b);A.get(b).push(a)}chk([...A.values()].every(x=>x.length===2),"cycle degree");let q=[...V].slice(0,1), seen=new Set(q);for(let i=0;i<q.length;i++)for(let x of A.get(q[i]))if(!seen.has(x)){q.push(x);seen.add(x)}chk(seen.size===V.size,"cycle disconnected");return E.length}
function build(A,S,T,L){let P=ports(A,T),Q=ports(A,S),W=new Set([...T].filter(v=>!S.has(v))),domain=new Set([...W,...Q]),G=graph(A.length,es(A).filter(([u,v])=>domain.has(u)&&domain.has(v)&&!(S.has(u)&&S.has(v)))),V=menu(A,W,P),refs=[];
for(let q of [Q,Q.slice().reverse()])for(let X of paths(G,P[0],q[0],domain,new Set([P[1],q[1]])))for(let Y of paths(G,P[1],q[1],domain,new Set([P[0],q[0]])))if(!X.some(x=>Y.includes(x)))refs.push([X,Y]);
stat.nested++;if(!V.size)return {S,T,refs,V};stat.nonempty++;
let Eset=new Set(refs.map(([X,Y])=>X.length+Y.length-2)),cap=null;
for(let [X,Y] of refs){stat.referencePairs++;let u=X.length+Y.length-2,rails=new Set([...X,...Y].filter(v=>W.has(v))),bridges=[];let nonrail=new Set([...W].filter(v=>!rails.has(v)));let groups=[];
for(let v of rails)for(let w of A[v])if(rails.has(w)&&v<w&&!edgesOf(X).includes(key(v,w))&&!edgesOf(Y).includes(key(v,w)))groups.push([v,w]);
let unseen=new Set(nonrail);while(unseen.size){let s=[...unseen][0],C=reach(A,s,nonrail),g=[];for(let v of C){unseen.delete(v);for(let x of A[v])if(rails.has(x))g.push(x)}groups.push(g)}chk(groups.flat().length===u&&new Set(groups.flat()).size===u,"free contacts partition");chk(groups.every(g=>g.length>=2),"one contact");stat.partitionReal++;
for(let x of X.filter(x=>W.has(x)))for(let y of Y.filter(y=>W.has(y))){let allowed=new Set([...nonrail,x,y]);for(let R of paths(A,x,y,allowed)){let i=X.indexOf(x),j=Y.indexOf(y),p=R.length-1,d=i+j,upper=[X.slice(0,i+1),R,Y.slice(0,j+1)],lower=[X.slice(i),R,Y.slice(j)];chk(upper.reduce((s,P)=>s+P.length-1,0)===p+d,"upper price");chk(lower.reduce((s,P)=>s+P.length-1,0)===p+u-d,"lower price");bridges.push({R,i,j,p,d,u,upper,lower});stat.crossCaps++;}}
chk(bridges.length>0,"cross bridge absent");cap??=bridges[0];
for(let F of L)if(sub(F,W)){let M=menu(A,F,ports(A,F));if(containsTranslate(Eset,M))continue;stat.bypassOnlyLeafCases++;chk(![...rails].some(v=>F.has(v)),"bypass-only leaf intersects tracks");let bridge=bridges.find(b=>containsTranslate(new Set(bridges.filter(c=>c.i===b.i&&c.j===b.j&&c.R.some(v=>F.has(v))).map(c=>c.p)),M)&&b.R.some(v=>F.has(v)));chk(bridge,"leaf cross menu absent");stat.leafCross++;}
if(Eset.size===1&&groups.every(g=>g.length===2&&X.includes(g[0])!==X.includes(g[1]))){let pairs=groups.map(g=>X.includes(g[0])?g:g.slice().reverse()).sort((a,b)=>X.indexOf(a[0])-X.indexOf(b[0]));let monotone=pairs.every((p,i)=>i===0||Y.indexOf(pairs[i-1][1])<Y.indexOf(p[1]));if(monotone)stat.unitLadders++;} 
}return {S,T,refs,V,cap};}
function inspect(A){stat.graphs++;let E=es(A),n=A.length,shores=new Map();for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++){let V=reach(A,0,null,new Set([key(...E[i]),key(...E[j])]));if(V.size<n){let S=new Set(seq(n).filter(v=>!V.has(v)));shores.set([...S].join(","),S)}}let L=[...shores.values()],leaves=L.filter(S=>!L.some(T=>T.size<S.size&&sub(T,S))),layers=[];for(let S of L)for(let T of L)if(S.size<T.size&&sub(S,T))layers.push(build(A,S,T,leaves));
for(let I of layers.filter(a=>a.cap))for(let J of layers.filter(a=>a.cap)){if(I.S===J.T){let a=I.cap,b=J.cap;chk(simpleCycle([...a.lower,...b.upper])===a.p+b.p+a.u-a.d+b.d,"two cap formula");stat.serialCapCycles++;}for(let K of layers)if(I.S===K.T&&K.S===J.T){let a=I.cap,b=J.cap,[X,Y]=K.refs[0],v=X.length+Y.length-2;chk(simpleCycle([...a.lower,X,Y,...b.upper])===a.p+b.p+a.u-a.d+v+b.d,"middle cap formula");stat.serialWithMiddle++;}}
}
for(let trial=0;trial<60;trial++){let E=[];for(let u=0;u<4;u++)for(let v=u+1;v<4;v++)E.push([u,v]);let n=4,steps=3+Math.floor(rnd()*3);for(let i=0;i<steps;i++){let j=Math.floor(rnd()*E.length),[a,b]=E[j];E.splice(j,1);let p=n,q=n+1,r=n+2,s=n+3;n+=4;E.push([p,r],[p,s],[q,r],[q,s],[r,s],[a,p],[b,q])}inspect(graph(n,E));}
// Explicit nested ladder with full two-port end bodies; direct rungs are fine structural fixtures.
for(let k=2;k<=6;k++){let E=[],n=2*k+8;for(let i=0;i<k;i++){E.push([i,k+i]);if(i+1<k)E.push([i,i+1],[k+i,k+i+1]);}for(let end of [0,1]){let a=2*k+4*end,b=a+1,c=a+2,d=a+3;E.push([a,c],[a,d],[b,c],[b,d],[c,d]);let i=end?k-1:0;E.push([i,a],[k+i,b]);}let map=seq(n);[map[0],map[n-1]]=[map[n-1],map[0]];inspect(graph(n,E.map(e=>e.map(x=>map[x]))));}
// Three-branch parent guarantees true bypass-only leaf fixtures.
let E=[],n=2;for(let k=0;k<3;k++){let a=n,b=n+1,c=n+2,d=n+3;n+=4;E.push([a,c],[a,d],[b,c],[b,d],[c,d],[0,a],[1,b]);}let map=seq(n);[map[0],map[n-1]]=[map[n-1],map[0]];inspect(graph(n,E.map(e=>e.map(x=>map[x]))));
function partitions(n,cb){const p=[];function rec(i){if(i===n){cb(p.map(a=>a.slice()));return;}for(const b of p){b.push(i);rec(i+1);b.pop()}p.push([i]);rec(i+1);p.pop()}rec(0)}
for(let u=2;u<=9;u++){let ordinary=0,exotic=0,raw=0,examples=[];for(let a=1;a<u;a++){partitions(u,P=>{raw++;if(P.some(g=>g.length<2||g.length===3))return;for(let g of P){if(g.length===2&&g.every(x=>x<a)||g.length===2&&g.every(x=>x>=a))return;for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++){let x=g[i],y=g[j],d=y-x;if((x<a)===(y<a)&&((d&(d-1))===0))return;}}if(P.every(g=>g.length===2))ordinary++;else{exotic++;examples.push({a,P});chk(u===8&&a===4&&P.some(g=>g.join(",")==="0,3,4,7"),"unexpected small singleton pattern")}});}stat.partitionCounts.push({u,raw,ordinary,exotic,examples});}
// Fixed-residue clock windows with all bins populated in one residue class.
const mod=(x,d)=>((x%d)+d)%d;for(let d=1;d<=6;d++)for(let trial=0;trial<50;trial++){let R=2048,u=64,L=R*u,r=Math.floor(rnd()*d),a=2+Math.floor(rnd()*4),D=L/2**a,J=D/u-4;let p=1+Math.floor(rnd()*30),q=1+mod(D-p-1,d),base0=r,base1=J*u+mod(r-J*u,d);chk(mod(base1-base0+p+q,d)===mod(D,d),"residues");let price=base1-base0+p+q,avail=0;for(let k=1;k<J;k++)for(let x=k*u+mod(r-k*u,d);x<(k+1)*u;x+=d)avail++;let z=(D-price)/d;chk(z>=0&&Number.isInteger(z)&&z<=avail&&price+z*d===D,"clock increment witness");stat.arithmeticWitnesses++;}
let bad=[7,13,14,20],stable=new Set([1,2,4]);chk(bad.some(x=>bad.includes(x+1))&&bad.every(x=>bad.every(y=>!stable.has((x+y)%7))),"primitive residue countercontrol");stat.badResidueControls++;
return stat;
})();
console.log(JSON.stringify(result,null,2));
