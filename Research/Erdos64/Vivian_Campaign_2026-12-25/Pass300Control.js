// Pass 300: logical return-core bridge pruning. No external dependencies.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const ids=n=>Array.from({length:n},(_,i)=>i);
const key=(a,b)=>a<b?a+","+b:b+","+a;
function adj(n,E){const A=ids(n).map(()=>[]);for(const [a,b] of E){A[a].push(b);A[b].push(a)}return A}
function components(n,E,V,skip=""){const A=adj(n,E.filter(([a,b])=>key(a,b)!==skip)),seen=new Set,cs=[];for(let x of V)if(!seen.has(x)){let C=[x];seen.add(x);for(let i=0;i<C.length;i++)for(let y of A[C[i]])if(V.has(y)&&!seen.has(y)){seen.add(y);C.push(y)}cs.push(C)}return cs}
function core(n,E,T,C){const A=adj(n,E),D=new Set(T),used=new Set;for(let t of T){function dfs(x,path,mask){if(x!==t&&T.has(x)){for(let v of path)D.add(v);for(let i=1;i<path.length;i++)used.add(key(path[i-1],path[i]));return}for(let y of A[x])if(!C.has(y)&&!(mask&(1<<y)))dfs(y,[...path,y],mask|(1<<y))}dfs(t,[t],1<<t)}
 const DE=E.filter(([a,b])=>D.has(a)&&D.has(b));assert(DE.every(([a,b])=>used.has(key(a,b))),"induced edge not on T-ear");return [D,DE]}
function bridgeSet(n,E,V){let b=new Set;for(let [a,z] of E){let k=key(a,z),J=components(n,E,V,k);if(!J.some(c=>c.includes(a)&&c.includes(z)))b.add(k)}return b}
function check(n,E,P,C,U){
 const T=new Set(P.filter(x=>!C.has(x)));if(T.size<2)return;
 const [D,DE]=core(n,E,T,C),Ui=new Set([...U].filter(x=>D.has(x))),Y=new Set;
 for(let [a,b] of DE){if(Ui.has(a)&&!Ui.has(b))Y.add(b);if(Ui.has(b)&&!Ui.has(a))Y.add(a)}
 const Q=new Set([...Ui,...Y]),QE=DE.filter(([a,b])=>Q.has(a)&&Q.has(b));
 const br=bridgeSet(n,QE,Q),blocks=components(n,QE.filter(([a,b])=>!br.has(key(a,b))),Q),index=new Map;
 blocks.forEach((B,i)=>B.forEach(v=>index.set(v,i)));
 const BAdj=blocks.map(()=>new Set);for(let [a,b] of QE)if(br.has(key(a,b))){let u=index.get(a),v=index.get(b);BAdj[u].add(v);BAdj[v].add(u)}
 const marked=new Set;blocks.forEach((B,i)=>{if(B.some(x=>T.has(x)))marked.add(i)});
 const keep=new Set(ids(blocks.length));let changed=true;
 while(changed){changed=false;for(let i of [...keep])if(!marked.has(i)&&[...BAdj[i]].filter(x=>keep.has(x)).length<=1){keep.delete(i);changed=true}}
 const F=new Set([...keep].flatMap(i=>blocks[i])),FE=QE.filter(([a,b])=>F.has(a)&&F.has(b));assert([...T].filter(x=>Ui.has(x)).every(x=>F.has(x)),"lost T");
 const cut=QE.filter(([a,b])=>F.has(a)!==F.has(b));assert(cut.length<=Y.size,"branch count");
 // Every cut leads to a distinct removed branch, and the branch contains Y.
 const lost=new Set([...Q].filter(x=>!F.has(x)));const L=components(n,QE,lost);
 for(let [a,b] of cut){let x=F.has(a)?b:a;let sub=L.find(s=>s.includes(x));assert(sub.some(v=>Y.has(v)),"pruned branch has no boundary label");assert(cut.filter(([d,e])=>sub.includes(d)||sub.includes(e)).length===1,"pruned branch has multiple bridge joins")}
 const PE=P.slice(1).map((x,i)=>[P[i],x]),pk=new Set(PE.map(([a,b])=>key(a,b))),union=new Map;for(let e of [...FE,...PE])union.set(key(...e),e);
 const V=new Set([...F,...P]),ub=bridgeSet(n,[...union.values()],V);
 assert(FE.every(([a,b])=>pk.has(key(a,b))||!ub.has(key(a,b))),"unpaid retained bridge");
 for(let [a,b] of DE)if(T.has(a)&&T.has(b)&&Ui.has(a)&&Ui.has(b)){assert(F.has(a)&&F.has(b),"lost path edge")}
 cases++;pruned+=cut.length;maxClip=Math.max(maxClip,br.size-cut.length);
 return {qBridges:br.size,pruned:cut.length,Y:Y.size,retained:F.size};
}
let cases=0,pruned=0,maxClip=0;
for(let n=3;n<=5;n++){
 let P=[0,1,2],required=[[0,1],[1,2]],opt=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!required.some(e=>key(...e)===key(a,b)))opt.push([a,b]);
 for(let mask=0;mask<(1<<opt.length);mask++){
 let E=required.concat(opt.filter((_,i)=>mask>>i&1));
 for(let c=0;c<n;c++){let C=c===0?new Set:new Set([c]);for(let u=0;u<(1<<n);u++)check(n,E,P,C,new Set(ids(n).filter(x=>u>>x&1)))}
 }
}
let seed=73641;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
for(let q=0;q<5000;q++){let n=5+rng(6),P=ids(3+rng(n-2)),E=P.slice(1).map((x,i)=>[P[i],x]);for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!E.some(e=>key(...e)===key(a,b))&&rng(6)<2)E.push([a,b]);let C=new Set(ids(n).filter(()=>rng(7)===0));let U=new Set(ids(n).filter(()=>rng(2)===0));check(n,E,P,C,U)}
let n=14,P=[0,1],E=[[0,1],[0,2]];for(let i=2;i<n-1;i++)E.push([i,i+1]);E.push([n-1,1]);let control=check(n,E,P,new Set,new Set(ids(n).filter(x=>x!==7&&x!==8&&x!==9)));assert(control.qBridges>2*control.Y,"control should have many bridges");assert(control.pruned<=control.Y,"control pruning");
console.log(JSON.stringify({cases,pruned,maxClip,longReturn:control}));