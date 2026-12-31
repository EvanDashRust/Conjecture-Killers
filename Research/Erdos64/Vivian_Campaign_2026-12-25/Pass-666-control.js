// Pass 666 independent arithmetic and graph controls.
const result=(function(){
// Pass 664 exact physical shore controls, generated cubic fixtures not necessarily dyadic-free.
let seed=0x666babe;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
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

const stat={smallGraphs:0,smallRootMenus:0,largeGraphs:0,largeRootMenus:0,exactMenus:0,nonconstantMenus:0,equalParallelDeletion:0,antipodalChecks:0,specialConfigs:0,squareFreeSpecial:0,minimumRefSpecial:0,localSwapTests:0,largeGapArithmetic:0};
function square(A){for(let x=0;x<A.length;x++)for(let y=x+1;y<A.length;y++){let k=0;for(let z of A[x])if(A[y].has(z)&&++k>=2)return true;}return false;}
function twoConn(A){if(A.length<3||A.some(x=>x.size<2))return false;for(let v=0;v<A.length;v++){let U=new Set(seq(A.length).filter(x=>x!==v)),s=[...U][0];if(reach(A,s,U).size!==A.length-1)return false;}return true;}
function rootCheck(A,a,b){let r=A.filter((x,i)=>i!==a&&i!==b&&x.size===2).length,G=2*Math.ceil((r+1)/2),m=[...menu(A,new Set(seq(A.length)),[a,b])].sort((a,b)=>a-b);chk(m.length>0,"no root path");if(m.length===1){stat.exactMenus++;return;}stat.nonconstantMenus++;chk(m.slice(1).some((x,i)=>x-m[i]<=G),"root variation bound "+JSON.stringify({a,b,r,m,E:es(A)}));}
for(let n=3;n<=6;n++){let e=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)e.push([i,j]);for(let mask=0;mask<(1<<e.length);mask++){let A=graph(n,e.filter((_,i)=>(mask>>i)&1));if(A.some(x=>x.size<2)||square(A)||!twoConn(A))continue;stat.smallGraphs++;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){rootCheck(A,i,j);stat.smallRootMenus++;}}}
function randomCubic(n){let stubs=seq(n).flatMap(i=>[i,i,i]),E=[];for(let i=stubs.length-1;i>0;i--){let j=Math.floor(rnd()*(i+1));[stubs[i],stubs[j]]=[stubs[j],stubs[i]];}let seen=new Set();for(let i=0;i<stubs.length;i+=2){let a=stubs[i],b=stubs[i+1],k=key(a,b);if(a===b||seen.has(k))return null;seen.add(k);E.push([a,b]);}let A=graph(n,E);return square(A)||!twoConn(A)?null:A}
function subdivide(A,r){let E=es(A),n=A.length;for(let i=0;i<r;i++){let j=Math.floor(rnd()*E.length),[a,b]=E[j];E.splice(j,1,[a,n],[n,b]);n++;}return graph(n,E)}
for(let t=0;t<120;t++){let n=10+2*(t%6),A=null;for(let j=0;j<1000&&!A;j++)A=randomCubic(n);chk(A,"cubic generator");let B=subdivide(A,t%8);stat.largeGraphs++;for(let k=0;k<6;k++){let a=Math.floor(rnd()*B.length),b;do{b=Math.floor(rnd()*B.length)}while(a===b);rootCheck(B,a,b);stat.largeRootMenus++;}
if(t<60){let E=es(A),[x,y]=E.splice(Math.floor(rnd()*E.length),1)[0],n=A.length;let newE=[...E,[x,n],[n,n+1],[n+1,y],[x,n+2],[n+2,n+3],[n+3,y]],B=graph(n+4,newE),C=graph(n+2,newE.filter(e=>e.every(v=>v<n+2)));chk(twoConn(B)&&!square(B)&&twoConn(C)&&!square(C),"parallel fixture");for(let k=0;k<4;k++){let a=Math.floor(rnd()*n),b;do{b=Math.floor(rnd()*n)}while(a===b);let m=menu(B,new Set(seq(B.length)),[a,b]),q=menu(C,new Set(seq(C.length)),[a,b]);chk(same(m,q),"equal removal root menu");rootCheck(B,a,b);stat.equalParallelDeletion++;}}}
// At least g candidate sites with positive imbalance <= g for long rims;
// for short rims any distinct non-antipodal original position works.
for(let r=0;r<=50;r++){let g=2*Math.ceil((r+1)/2);for(let n=3;n<=300;n++){if(n===4)continue;let candidates=seq(n).slice(1).filter(i=>Math.abs(n-2*i)>0&&Math.abs(n-2*i)<=g);if(n>=g+3)chk(candidates.length>r,"antipodal candidate count");else chk(candidates.length>=n-2,"short rim at most one bad besides root");stat.antipodalChecks++;}}
function perm(n,cb){let a=seq(n);function f(k){if(k===n){cb(a.slice());return}for(let j=k;j<n;j++){[a[k],a[j]]=[a[j],a[k]];f(k+1);[a[k],a[j]]=[a[j],a[k]];}}f(0)}
function eMenu(A,n){let U=new Set(seq(A.length)),Q=[n-1,2*n-1],P=[0,n],r=new Set();for(let q of [Q,Q.slice().reverse()])for(let X of paths(A,P[0],q[0],U,new Set([P[1],q[1]])))for(let Y of paths(A,P[1],q[1],U,new Set([P[0],q[0]])))if(!X.some(x=>Y.includes(x)))r.add(X.length+Y.length);return [...r].sort((a,b)=>a-b)}
// Matching permutations with aligned special pairs (each has a long diagonal).
for(let n=4;n<=7;n++)perm(n,P=>{let pairs=[];for(let i=0;i+3<n;i++)if(P[i+3]===P[i]+3)pairs.push([i,i+3]);for(let mask=1;mask<(1<<pairs.length);mask++){let picked=pairs.filter((_,i)=>(mask>>i)&1),used=picked.flat();if(new Set(used).size!==used.length)continue;let E=[],N=2*n;for(let i=0;i<n-1;i++)E.push([i,i+1],[n+i,n+i+1]);for(let i=0;i<n;i++)if(!used.includes(i))E.push([i,n+P[i]]);for(let [i,j] of picked){let x=N++,y=N++;E.push([i,x],[n+P[i],x],[x,y],[j,y],[n+P[j],y]);}stat.specialConfigs++;let A=graph(N,E);if(square(A))continue;stat.squareFreeSpecial++;let m=eMenu(A,n);chk(m.includes(2*n),"reference not in menu");if(m[0]!==2*n)continue;stat.minimumRefSpecial++;chk(m.slice(1).some((v,i)=>v-m[i]<=2),"special pair large gap "+JSON.stringify({n,P,picked,m}));}});
for(let j=0;j<32;j++)for(let k=0;k<36;k++)if(k!==j&&k!==j+3)for(let p of [1,2]){let d=[];if(k<j+3)d.push(p+k-j-1);if(k>j)d.push(p+1+j-k);if(k<j&&p===2)d.push(4-(1+j-k));chk(d.some(x=>x<0||(x>0&&x<=2)),"local special swap");stat.localSwapTests++;}
for(let D=3;D<=1000;D++){let g=2*Math.floor((D-1)/2);if(g>=4)chk(g+2>=D,"contact threshold");stat.largeGapArithmetic++;}
return stat;
})();
console.log(JSON.stringify(result,null,2));
