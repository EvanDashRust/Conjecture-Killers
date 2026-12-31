// Pass 671 independent actual gap/tile and ear-bank controls.
const result=(function(){
let seed=0x671feed;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function chk(a,m){if(!a)throw Error(m)}const seq=n=>Array.from({length:n},(_,i)=>i),key=(a,b)=>[Math.min(a,b),Math.max(a,b)].join(",");
function graph(n,E){let A=Array.from({length:n},()=>new Set());for(let [u,v] of E){A[u].add(v);A[v].add(u)}return A}
function es(A){let E=[];for(let i=0;i<A.length;i++)for(let j of A[i])if(i<j)E.push([i,j]);return E}
function reach(A,s,U=null,ban=new Set()){let q=[s],V=new Set(q);for(let i=0;i<q.length;i++)for(let v of A[q[i]])if(!V.has(v)&&(!U||U.has(v))&&!ban.has(key(q[i],v))){V.add(v);q.push(v)}return V}
function paths(A,s,t,U){if(s===t)return [[s]];let out=[],used=new Set([s]),P=[s];function dfs(u){if(u===t){out.push(P.slice());return}for(let v of A[u])if(U.has(v)&&!used.has(v)){used.add(v);P.push(v);dfs(v);P.pop();used.delete(v)}}dfs(s);return out}
function menu(A,S,r){return new Set(paths(A,r[0],r[1],S).map(p=>p.length-1))}
function cut(A,S){return es(A).filter(([u,v])=>S.has(u)!==S.has(v))}
function sub(S,T){return [...S].every(x=>T.has(x))}function same(S,T){return S.size===T.size&&sub(S,T)}

const stat={graphs:0,rootMenus:0,gaps:0,earChecks:0,shorteningEars:0,tilings:0,tileGeodesics:0,tileMenuProducts:0,tileDeficitChecks:0,transversals:0,binPairMenger:0,orderedSwaps:0,reverseCycles:0,rankChecks:0,thetaWarnings:0};
function components(A,U){let V=new Set(U),C=[];while(V.size){let S=reach(A,[...V][0],U);for(let v of S)V.delete(v);C.push(S)}return C}
function exc(A){let x=[...A].sort((a,b)=>a-b),l=x[0],u=l,e=-Infinity;for(let v of x){if(v>u+1){e=Math.max(e,u-2*l);l=v;}u=v;}return Math.max(e,u-2*l);}
const plus=(A,B)=>new Set([...A].flatMap(x=>[...B].map(y=>x+y)));
function earList(A,P){let U=new Set(seq(A.length)),off=new Set([...U].filter(v=>!P.includes(v))),out=[];for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let V=new Set([...off,P[i],P[j]]);for(let Q of paths(A,P[i],P[j],V)){if(Q.length===2&&j===i+1)continue;out.push({i,j,Q,len:Q.length-1,mask:Q.reduce((s,x)=>s|(1<<x),0)});}}return out;}
function hit(A,ears){let Z=new Set(),remain=ears.slice();while(remain.length){let count=seq(A.length).map(v=>remain.filter(e=>e.Q.includes(v)).length),u=count.indexOf(Math.max(...count));Z.add(u);remain=remain.filter(e=>!e.Q.includes(u));}return Z;}
function packing(ears,n){if(!ears.length)return [0,0];let masks=[...new Set(ears.map(e=>e.mask))],memo=new Map();function f(used){if(memo.has(used))return memo.get(used);let v=0;for(let bit of masks)if(!(bit&used))v=Math.max(v,1+f(used|bit));memo.set(used,v);return v;}let max=f(0),min=n;for(let mask=1;mask<(1<<n);mask++){let bits=0,u=mask;while(u){u&=u-1;bits++;}if(bits>=min)continue;if(masks.every(e=>e&mask))min=bits;}return [max,min];}
function inspect(A,s,t){let U=new Set(seq(A.length)),ps=paths(A,s,t,U);if(!ps.length)return;let M=new Set(ps.map(p=>p.length-1)),l=[...M].sort((a,b)=>a-b);stat.rootMenus++;for(let z0=1;z0<l.length;z0++){let g=l[z0]-l[z0-1],m=l[z0];if(g<2)continue;stat.gaps++;let P=ps.find(p=>p.length-1===m),ears=earList(A,P);for(let e of ears){let diff=e.len-(e.j-e.i);chk(M.has(m+diff),"single ear actual price");if(diff<0){chk(-diff>=g,"gap shortening");stat.shorteningEars++;}stat.earChecks++;}
let s0=Math.max(1,Math.floor(g/2)),r=Math.max(1,Math.floor(s0/3)),Z=hit(A,ears.filter(e=>e.j-e.i>=r));chk(ears.filter(e=>e.j-e.i>=r).every(e=>e.Q.some(v=>Z.has(v))),"transversal");stat.transversals++;
let tile=[],id=new Map();for(let i=0;i<P.length;i+=s0){let V=new Set(P.slice(i,i+s0)),j=tile.length;tile.push(V);for(let v of V)id.set(v,j)}let off=new Set([...U].filter(v=>!P.includes(v)&&!Z.has(v)));
for(let C of components(A,off)){let contacts=[...new Set([...C].flatMap(v=>[...A[v]].filter(x=>P.includes(x)&&!Z.has(x))))];if(contacts.length){let idx=contacts.map(x=>P.indexOf(x));chk(Math.max(...idx)-Math.min(...idx)<r,"off-P span");let K=new Set(contacts.map(x=>id.get(x)));if(K.size===1)for(let v of C)tile[[...K][0]].add(v);}}
let totalLow=0,origLow=A.filter(v=>v.size<3).length,closedZ=new Set([...Z,...[...Z].flatMap(v=>[...A[v]])]),sum=new Set([0]),signed=0;
for(let j=0;j<tile.length;j++){let S=tile[j],Q=P.slice(j*s0,(j+1)*s0);let T=menu(A,S,[Q[0],Q[Q.length-1]]);chk(Math.min(...T)===Q.length-1,"tile geodesic");sum=plus(sum,T);signed+=exc(T);for(let v of S)if([...A[v]].filter(x=>S.has(x)).length<3)totalLow++;stat.tileGeodesics++;}
chk(totalLow<=origLow+closedZ.size+(2*r+4)*tile.length,"tile low-degree bound");stat.tileDeficitChecks++;chk([...sum].every(x=>M.has(x+tile.length-1)),"tile path product");chk(exc(M)>=signed-(tile.length-1),"tile signed product");stat.tileMenuProducts++;stat.tilings++;
let b=Math.max(1,Math.floor(r/4)),bins=Math.ceil(P.length/b),pairs=new Map();for(let e of ears){let i=Math.floor(e.i/b),j=Math.floor(e.j/b);if(j-i>=2){let k=key(i,j);if(!pairs.has(k))pairs.set(k,[]);pairs.get(k).push(e);}}
if(A.length<=12){for(let E of [...pairs.values()].slice(0,8)){let [a,b]=packing(E,A.length);chk(a===b,"Menger ear pack/cut");stat.binPairMenger++;}}
for(let E of pairs.values())for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++){let a=E[i],b=E[j];if(a.mask&b.mask)continue;if(a.i>b.i)[a,b]=[b,a];if(a.i===b.i||a.j===b.j)continue;if(a.j<b.j){let delta=a.len+b.len-(b.i-a.i)-(b.j-a.j);let Q=[...P.slice(0,a.i+1),...a.Q.slice(1),...P.slice(b.i,a.j).reverse(),...b.Q.slice(1),...P.slice(b.j+1)];chk(new Set(Q).size===Q.length&&Q.length-1===m+delta&&M.has(m+delta),"ordered two-ear swap");if(delta<0)chk(-delta>=g,"small forbidden swap");stat.orderedSwaps++;}else{// use degree-two actual edge union
let edges=[...a.Q.slice(1).map((x,i)=>key(a.Q[i],x)),...b.Q.slice(1).map((x,i)=>key(b.Q[i],x)),...P.slice(a.i+1,b.i+1).map((x,i)=>key(P[a.i+i],x)),...P.slice(b.j+1,a.j+1).map((x,i)=>key(P[b.j+i],x))];let V=new Set(edges.flatMap(e=>e.split(",").map(Number))),counts=new Map();for(let e of edges)for(let x of e.split(",").map(Number))counts.set(x,(counts.get(x)||0)+1);chk(edges.length===new Set(edges).size&&edges.length===V.size&&[...counts.values()].every(x=>x===2),"reverse pair cycle");chk(edges.length===a.len+b.len+(b.i-a.i)+(a.j-b.j),"reverse cost");stat.reverseCycles++;}}
}}
for(let t=0;t<90;t++){let n=7+t%7,E=[];for(let i=0;i<n-1;i++)E.push([i,i+1]);if(t%3===0)E.push([0,n-1]);for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(rnd()<.06+(t%3)*.04)E.push([i,j]);let A=graph(n,E);stat.graphs++;inspect(A,0,n-1);if(t%3===0)inspect(A,1,n-2);}
for(let b=7;b<=20;b++){let A=graph(b+1,[[0,1],...seq(b).map(i=>[i===0?0:i+1,i===b-1?1:i+2])]);inspect(A,0,1);stat.thetaWarnings++;}
// Explicit same-order and reverse-order pair fixtures, no gap hypothesis imposed.
for(let t=0;t<80;t++){let m=12+t%4,E=[];for(let i=0;i<m;i++)E.push([i,i+1]);let n=m+1,x1=1,x2=3,y1=t%2===0?m-4:m-2,y2=t%2===0?m-2:m-4;let a=[x1],b=[x2];for(let i=0;i<t%3;i++)a.push(n++);for(let i=0;i<(t+1)%3;i++)b.push(n++);a.push(y1);b.push(y2);for(let Q of [a,b])for(let i=1;i<Q.length;i++)E.push([Q[i-1],Q[i]]);let A=graph(n,E),P=seq(m+1),U=new Set(seq(n)),M=menu(A,U,[0,m]);
if(y1<y2){let Q=[...P.slice(0,x1+1),...a.slice(1),...P.slice(x2,y1).reverse(),...b.slice(1),...P.slice(y2+1)],D=a.length-1+b.length-1-(x2-x1)-(y2-y1);chk(new Set(Q).size===Q.length&&Q.length-1===m+D&&M.has(m+D),"ordered formula");stat.orderedSwaps++;}
else{let Q=[...a,...P.slice(y2,y1).reverse(),...b.slice(0,-1).reverse(),...P.slice(x1+1,x2).reverse()];let D=a.length-1+b.length-1+(x2-x1)+(y1-y2);chk(new Set(Q).size===Q.length&&Q.length===D&&Q.every((v,i)=>A[v].has(Q[(i+1)%Q.length])),"reverse physical cycle");stat.reverseCycles++;}}
function lis(A,descending=false){let f=A.map(()=>1),v=1;for(let i=0;i<A.length;i++){for(let j=0;j<i;j++)if(descending?A[j]>A[i]:A[j]<A[i])f[i]=Math.max(f[i],f[j]+1);v=Math.max(v,f[i]);}return v;}
for(let t=0;t<500;t++){let A=seq(2+t%100);for(let i=A.length-1;i>0;i--){let j=Math.floor(rnd()*(i+1));[A[i],A[j]]=[A[j],A[i]];}let inc=lis(A),dec=lis(A,true);chk(inc*dec>=A.length,"rank packing");stat.rankChecks++;}
return stat;
})();
console.log(JSON.stringify(result,null,2));
