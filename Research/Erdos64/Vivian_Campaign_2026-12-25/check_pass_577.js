// Pass 577 independent exact two-terminal/path and marked-tree controls.
// Synthetic square-free graphs may contain octagons; no actual minimum assertion.
let seed=577;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
const uniq=a=>[...new Set(a)].sort((x,y)=>x-y);
function graph(n,E){let A=Array.from({length:n},()=>[]),seen=new Set();for(let [a,b] of E){let k=[Math.min(a,b),Math.max(a,b)].join(",");if(a===b||seen.has(k))throw Error("not simple");seen.add(k);A[a].push(b);A[b].push(a);}return A;}
function terminal(A,s,t){let L=new Set(),used=new Set();function walk(v,P){if(v===t){L.add(P.length-1);for(let i=1;i<P.length;i++)used.add([Math.min(P[i-1],P[i]),Math.max(P[i-1],P[i])].join(","));return;}for(let w of A[v])if(!P.includes(w))walk(w,[...P,w]);}walk(s,[s]);return {L:uniq([...L]),used:used.size};}
function squarefree(A){for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)if(A[i].filter(x=>A[j].includes(x)).length>=2)return false;return true;}
function path(l){return {n:l+1,E:Array.from({length:l},(_,i)=>[i,i+1]),s:0,t:l,l};}
function compose(P,Q,parallel){let N=P.n+Q.n,par=Array.from({length:N},(_,i)=>i),E=[...P.E,...Q.E.map(([a,b])=>[a+P.n,b+P.n])];function rt(x){while(par[x]!==x)x=par[x];return x;}function merge(x,y){par[rt(y)]=rt(x);}
 if(parallel){if(P.l!==Q.l)throw Error("not equal");merge(P.s,Q.s+P.n);merge(P.t,Q.t+P.n);}else merge(P.t,Q.s+P.n);
 let V=uniq(par.map((_,i)=>rt(i))),ix=new Map(V.map((x,i)=>[x,i]));return {n:V.length,E:E.map(([a,b])=>[ix.get(rt(a)),ix.get(rt(b))]),s:ix.get(rt(P.s)),t:ix.get(rt(parallel?P.t:Q.t+P.n)),l:parallel?P.l:P.l+Q.l};}
function make(l,depth){if(depth<=0||l<2||rnd(4)===0)return path(l);if(l>=3&&rnd(2)===0)return compose(make(l,depth-1),make(l,depth-1),true);let a=1+rnd(l-1);return compose(make(a,depth-1),make(l-a,depth-1),false);}
function check(P,isPar){let A=graph(P.n,P.E);if(!squarefree(A))throw Error("square");let out=terminal(A,P.s,P.t);if(out.L.length!==1||out.L[0]!==P.l||out.used!==P.E.length)throw Error("through graph");let b=A.filter((v,i)=>i!==P.s&&i!==P.t&&v.length===2).length;if(b<P.l-1||isPar&&b<2*(P.l-1))throw Error("bivalent bound");if(2*b-(P.n-2)<Math.min(P.l-1,2)||isPar&&2*b-(P.n-2)<4)throw Error("potential bound");return b;}
let nets=0,parN=0,biv=0,maxN=0;
for(let i=0;i<500;i++){let l=2+rnd(8),P=make(l,2);biv+=check(P,false);nets++;maxN=Math.max(maxN,P.n);if(l>=3){let Q=compose(make(l,1),make(l,1),true);biv+=check(Q,true);parN++;maxN=Math.max(maxN,Q.n);}}
// Independent arbitrary small square-free graphs with exact s,t paths and all edges through.
let exact=0,randomGraphs=0;
for(let i=0;i<2400;i++){let n=4+rnd(5),E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rnd(3)===0)E.push([a,b]);let A=graph(n,E);randomGraphs++;if(!squarefree(A)||A.some(x=>x.length===0))continue;let T=terminal(A,0,1);if(T.L.length===1&&T.used===E.length){exact++;let b=A.filter((v,k)=>k!==0&&k!==1&&v.length===2).length;if(b<T.L[0]-1||2*b-(n-2)<Math.min(T.L[0]-1,2))throw Error("arbitrary exact graph");}}
// Powers-of-two metrics in all labeled trees <=7. Verify the marked-center and pendant budgets.
const power=t=>t>0&&(t&(t-1))===0;let trees=0,sets=0,valid=0,centerCases=0,leafCases=0,guardCases=0,pendantChecks=0;
for(let n=3;n<=7;n++){let total=n**(n-2);for(let code=0;code<total;code++){let q=code,P=[];for(let i=0;i<n-2;i++){P.push(q%n);q=Math.floor(q/n);}let d=Array(n).fill(1),E=[];for(let x of P)d[x]++;for(let x of P){let l=d.findIndex(z=>z===1);E.push([x,l]);d[x]--;d[l]--;}let last=d.map((z,i)=>z===1?i:-1).filter(i=>i>=0);E.push(last);let A=graph(n,E),dist=[],route=[];trees++;
 for(let s=0;s<n;s++){let D=Array(n).fill(-1),R=Array(n).fill(null),Q=[s];D[s]=0;R[s]=[s];for(let v of Q)for(let w of A[v])if(D[w]<0){D[w]=D[v]+1;R[w]=[...R[v],w];Q.push(w);}dist.push(D);route.push(R);}
 for(let mask=0;mask<1<<n;mask++){let S=[];for(let i=0;i<n;i++)if(mask>>i&1)S.push(i);if(S.length<3)continue;sets++;let ok=true,Dmin=Infinity,steinerEdges=new Set();for(let a of S)for(let b of S)if(a<b){let d=dist[a][b];if(!power(d)){ok=false;break;}Dmin=Math.min(Dmin,d);let P=route[a][b];for(let j=1;j<P.length;j++)steinerEdges.add([Math.min(P[j-1],P[j]),Math.max(P[j-1],P[j])].join(","));}if(!ok)continue;valid++;
 let T=graph(n,[...steinerEdges].map(k=>k.split(",").map(Number))),internal=S.filter(v=>T[v].length>1);
 if(internal.length>1)throw Error("two marked centers");let center=internal[0]??-1;if(center>=0){centerCases++;let radius=dist[center][S.find(x=>x!==center)];if(S.some(x=>x!==center&&dist[center][x]!==radius))throw Error("nonuniform center");}else{leafCases++;for(let a of S)for(let b of S)for(let c of S)if(dist[a][b]>Math.max(dist[a][c],dist[b][c]))throw Error("not ultrametric");}
 let pendant=0;for(let leaf of S){if(leaf===center)continue;let len=0,v=leaf,prev=-1;do{let next=T[v].find(w=>w!==prev);prev=v;v=next;len++;}while(v!==center&&T[v].length===2);if(len<Math.ceil(Dmin/2))throw Error("short pendant");pendant+=len;pendantChecks++;}
 if(S.every(v=>A[v].length>=2)){guardCases++;let Z=A.filter((q,i)=>!S.includes(i)&&q.length<=2).length;if(Z<pendant)throw Error("tree defect charge");}
 }
}}
console.log(JSON.stringify({networks:nets,parallelNetworks:parN,totalBivalents:biv,maxNetworkOrder:maxN,randomGraphs,exactRandom:exact,trees,markedSubsets:sets,validPowerSets:valid,centerCases,leafCases,guardCases,pendantChecks}));