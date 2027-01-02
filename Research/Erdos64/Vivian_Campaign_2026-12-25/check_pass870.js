"use strict";
function ok(x){if(!x)throw Error("assert")}
let seed=2027;function rnd(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n}
function add(A){A.push(new Set());return A.length-1}
function edge(A,x,y){A[x].add(y);A[y].add(x)}
function path(A,x,y,p){let a=[x];for(let i=1;i<p;i++)a.push(add(A));a.push(y);for(let i=1;i<a.length;i++)edge(A,a[i-1],a[i]);return a}
let fixtures=0,lowBounds=0,connectedChecks=0,orderChecks=0,tilings=0,arcs=0;
function con(A,V,omit=-1){let vs=[...V].filter(v=>v!==omit);if(!vs.length)return true;let seen=new Set([vs[0]]),q=[vs[0]];for(let i=0;i<q.length;i++)for(let y of A[q[i]])if(V.has(y)&&y!==omit&&!seen.has(y)){seen.add(y);q.push(y)}return q.length===vs.length}
for(let it=0;it<1200;it++){
 let m=2+rnd(5),A=[new Set()],s=0,x=0;
 for(let j=0;j<m;j++){let y=add(A);edge(A,x,y);if(rnd(2))path(A,x,y,4+rnd(3));x=y}
 let t=x,base=A.length,hang=2+rnd(5);
 for(let j=0;j<hang;j++){let x=rnd(base),y=add(A);edge(A,x,y);let n=1+rnd(4);for(let i=0;i<n;i++){let z=add(A);edge(A,y,z);y=z}}
 let Y=new Set(Array.from({length:A.length},(_,i)=>i)),K=new Set;
 function dfs(v,seen){if(v===t){for(let x of seen)K.add(x);return}for(let w of A[v])if(!seen.has(w)){seen.add(w);dfs(w,seen);seen.delete(w)}}dfs(s,new Set([s]));
 ok(K.size===base);
 let z=[...Y].filter(v=>A[v].size<3).length,zk=[...K].filter(v=>[...A[v]].filter(w=>K.has(w)).length<3).length;ok(zk<=2*z);lowBounds++;
 let h=2+rnd(5),R=path(A,s,t,h),X=new Set([...K,...R]);for(let v of X){ok(con(A,X,v));connectedChecks++}ok(X.size<=Y.size+h-1);orderChecks++;fixtures++;
}
// exact rational protected-tile signed accounting, mu=1/10, eps=1/100.
for(let d=100000;d<=1000000;d+=1537){let r=Math.floor(d/1000),k=Math.floor((d-2*r)/r),f=d-k*r;ok(f<=3*r);let l=Math.ceil(101*r/100),u=Math.floor(21*r/10),E=k*(u-2*l)-f;ok(E>=d/40);tilings++}
// two physical arc signed intervals may have radically different scales.
for(let i=0;i<5000;i++){let a=10+rnd(10000),b=10+rnd(10000),ea=1+rnd(a),eb=1+rnd(b);let lo=a+b,hi=2*a+ea+2*b+eb,t=4;while(t<lo)t*=2;ok(t<=hi);arcs++}
console.log(JSON.stringify({fixtures,lowBounds,connectedChecks,orderChecks,tilings,arcs}));
