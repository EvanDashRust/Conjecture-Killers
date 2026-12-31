// Pass 670: actual physical first-over/path controls.
const result=(function(){
let seed=0x668feed;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function chk(a,m){if(!a)throw Error(m)}const seq=n=>Array.from({length:n},(_,i)=>i),key=(a,b)=>[Math.min(a,b),Math.max(a,b)].join(",");
function graph(n,E){let A=Array.from({length:n},()=>new Set());for(let [u,v] of E){A[u].add(v);A[v].add(u)}return A}
function es(A){let E=[];for(let i=0;i<A.length;i++)for(let j of A[i])if(i<j)E.push([i,j]);return E}
function reach(A,s,U=null,ban=new Set()){let q=[s],V=new Set(q);for(let i=0;i<q.length;i++)for(let v of A[q[i]])if(!V.has(v)&&(!U||U.has(v))&&!ban.has(key(q[i],v))){V.add(v);q.push(v)}return V}
function paths(A,s,t,U){if(s===t)return [[s]];let out=[],used=new Set([s]),P=[s];function dfs(u){if(u===t){out.push(P.slice());return}for(let v of A[u])if(U.has(v)&&!used.has(v)){used.add(v);P.push(v);dfs(v);P.pop();used.delete(v)}}dfs(s);return out}
function menu(A,S,r){return new Set(paths(A,r[0],r[1],S).map(p=>p.length-1))}
function cut(A,S){return es(A).filter(([u,v])=>S.has(u)!==S.has(v))}
function sub(S,T){return [...S].every(x=>T.has(x))}function same(S,T){return S.size===T.size&&sub(S,T)}

const stat={graphs:0,rootMenus:0,cutoffs:0,splits:0,geodesic:0,translatedMenus:0,lowSiteBounds:0,stripDegreeBounds:0,squareFreeBanks:0,closureMenus:0,closureCutoffs:0,markedEdgePaths:0,physicalOrderInequalities:0,explicitGapWitnesses:0};
function menuPaths(ps){return new Set(ps.map(p=>p.length-1))}
function exc(A){let a=[...A].sort((x,y)=>x-y),v=-Infinity,l=a[0],u=l;for(let x of a){if(x>u+1){v=Math.max(v,u-2*l);l=x;}u=x;}return Math.max(v,u-2*l);}
function boundary(A,R,C){return new Set([...R].flatMap(x=>[...A[x]].filter(y=>C.has(y))));}
function sqfree(A){for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){let n=0;for(let x of A[i])if(A[j].has(x)&&++n>=2)return false}return true}
function ins(A,s,t,domain,allSplits=true){let ps=paths(A,s,t,domain);if(!ps.length)return;let M=menuPaths(ps),Q=exc(M),lens=[...M].sort((a,b)=>a-b),z=[...domain].filter(v=>[...A[v]].filter(w=>domain.has(w)).length<3).length;stat.rootMenus++;
for(let k=1;k<=lens[lens.length-1];k++){let m=lens.find(x=>x>=k),P=ps.find(p=>p.length-1===m);stat.cutoffs++;let choices=allSplits?seq(k):[0,k-1,Math.floor((k-1)/2)];for(let p of new Set(choices)){let q=k-1-p,R=new Set([...P.slice(0,p),...P.slice(m-q+1)]);chk(R.size===k-1,"end strip size");let U=new Set([...domain].filter(x=>!R.has(x))),a=P[p],b=P[m-q];let C=reach(A,a,U);chk(C.has(b),"central comp");let mC=menuPaths(paths(A,a,b,C));chk(Math.min(...mC)===m-k+1,"first over central geodesic");stat.geodesic++;
chk([...mC].every(v=>M.has(v+k-1)),"complete menu translate");chk(exc(mC)<=Q+k-1,"signed shift");stat.translatedMenus++;
let Z=[...C].filter(v=>[...A[v]].filter(w=>C.has(w)).length<3).length,B=boundary(A,R,C);chk(Z<=z+B.size,"actual low neighbor bound");stat.lowSiteBounds++;
let degEx=[...R].reduce((s,v)=>s+Math.max(0,[...A[v]].filter(w=>domain.has(w)).length-3),0);chk(B.size<=k-1+4+degEx,"strip charge");stat.stripDegreeBounds++;stat.splits++;}
if(k>=2&&m>=2*(k-1)){let R1=new Set(P.slice(0,k-1)),R2=new Set(P.slice(m-(k-1)+1));chk(![...R1].some(x=>R2.has(x)),"banks disjoint");if(sqfree(A)){let V=new Set([...domain].filter(x=>!R1.has(x)&&!R2.has(x))),B1=boundary(A,R1,V),B2=boundary(A,R2,V);chk([...B1].filter(x=>B2.has(x)).length<=(k-1)**2,"square-free bank overlap");stat.squareFreeBanks++;}}
}
}
function randGraph(n,prob){let E=[];for(let i=0;i<n;i++)E.push([i,(i+1)%n]);for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(!(i===0&&j===n-1)&&rnd()<prob)E.push([i,j]);return graph(n,E)}
for(let t=0;t<75;t++){let n=5+t%7,A=randGraph(n,.14+(t%3)*.06),U=new Set(seq(n));stat.graphs++;for(let i=0;i<3;i++){let a=Math.floor(rnd()*n),b=(a+1+Math.floor(rnd()*(n-1)))%n;ins(A,a,b,U,t<35);}
let r=2+t%3,R=seq(r+1),a=R[0],b=R[r],rem=new Set(R.slice(1,-1)),V=new Set(seq(n).filter(v=>!rem.has(v))),C=reach(A,a,V);if(C.has(b)){let M=menuPaths(paths(A,a,b,C));for(let d of M){let cyc=[...paths(A,a,b,C)].some(P=>P.length-1===d&&new Set([...P,...R.slice(1,-1)]).size===P.length+R.length-2);chk(cyc,"real cycle closure");}stat.closureMenus++;for(let k=3;k<=Math.max(...M)+r;k++){let aK=Math.max(1,k-r),v=[...M].filter(x=>x>=aK);chk(v.length&&Math.min(...v)+r>=k,"first qualifying cycle");stat.closureCutoffs++;}}
// shortest path through a specified edge: choose shorter side containing that edge; fix/delete it.
let [s,u]=[0,n-1],ps=paths(A,s,u,U);for(let [x,y] of es(A).slice(0,5)){let marked=ps.filter(P=>P.slice(1).some((v,i)=>key(v,P[i])===key(x,y)));if(!marked.length)continue;let P=marked.reduce((a,b)=>a.length<=b.length?a:b),i=P.slice(1).findIndex((v,j)=>key(v,P[j])===key(x,y));if(i+1>P.length-i-1){P=P.slice().reverse();i=P.slice(1).findIndex((v,j)=>key(v,P[j])===key(x,y));}let a=P[i+1],b=P[P.length-1];if(a===b)continue;let R=new Set(P.slice(0,i+1)),V=new Set(seq(n).filter(v=>!R.has(v))),C=reach(A,a,V),M=menuPaths(paths(A,a,b,C));chk(Math.min(...M)===P.length-i-2,"marked suffix geodesic");stat.markedEdgePaths++;}
}
// Explicit square-free subdivision incidence graph: branch banks share at most one middle per ordered pair.
for(let n=4;n<=12;n++){let E=[],m=n;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){E.push([i,m],[m,j]);m++;}let A=graph(m,E);chk(sqfree(A),"incidence fixture square");for(let k=1;k<=Math.floor(n/2);k++){let S=new Set(seq(k)),T=new Set(seq(k).map(v=>v+k)),V=new Set(seq(m).filter(v=>!S.has(v)&&!T.has(v))),X=boundary(A,S,V),Y=boundary(A,T,V);chk([...X].filter(v=>Y.has(v)).length===k*k,"tight overlap");stat.squareFreeBanks++;}}
// A simple theta with a huge ratio of branch lengths is a synthetic large-gap warning, not a minimum example.
for(let b=10;b<=20;b++){let A=graph(b+1,[[0,1],...seq(b).map(i=>[i===0?0:i+1,i===b-1?1:i+2])]),U=new Set(seq(b+1)),M=menuPaths(paths(A,0,1,U));chk(M.has(1)&&M.has(b),"theta warning");ins(A,0,1,U);stat.explicitGapWitnesses++;}
for(let w=3;w<=10000;w++){let R=1+Math.ceil(Math.log2(1+w));chk(R<=4*Math.sqrt(w*Math.log(2+w)),"physical logarithm charge");stat.physicalOrderInequalities++;}
return stat;
})();
console.log(JSON.stringify(result,null,2));
