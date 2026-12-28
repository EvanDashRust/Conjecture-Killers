"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
const pow=x=>x>0&&Number.isInteger(Math.log2(x));
let arcs={circles:0,pairs:0,overlapAllowed:0,triples:0,threeVisits:0};
for(let e=2;e<=11;e++)for(let i=0;i<=e-2;i++){
 const D=2**e,K=2**i,M=D+K;arcs.circles++;
 let good=[];
 for(let x=1;x<M;x++){
   // Normalize small arc [0,K], other start x. If disjoint, simultaneous deletion gives D-K.
   arcs.pairs++;
   if(x>=K&&x<=M-K){assert(!pow(D-K),"disjoint");continue;}
   let d=x<K?x:M-x;
   // For interlaced shortcuts, the two alternate arc masses are 2d and M-2d.
   if(pow(2*d)&&pow(M-2*d)){assert(2*d===K,"interlacing rigidity");good.push(x);arcs.overlapAllowed++;}
 }
 for(let i=0;i<good.length;i++)for(let j=i+1;j<good.length;j++){
  let d=good[j]-good[i];let sep=Math.min(d,M-d);assert(sep>=K,"three intersecting small arcs");arcs.triples++;
 }
 // Three consecutive visits on K-grid: two small arcs removed at once.
 assert(M-2*K===D-K&&!pow(M-2*K),"three visits");arcs.threeVisits++;
}
let supports={graphs:0,classes:0,cycles:0,assignChecks:0};
function connected(n,E){let S=1;while(true){let T=S;for(let [u,v] of E)if((S>>u&1)||(S>>v&1))T|=(1<<u)|(1<<v);if(S===T)return S===(1<<n)-1;S=T;}}
function check(n,E){
 if(!connected(n,E))return;const f=E.length,V=[];
 for(let m=1;m<1<<f;m++){let p=0;for(let i=0;i<f;i++)if(m>>i&1)p^=(1<<E[i][0])^(1<<E[i][1]);if(p===0)V.push(m);}
 const C=V.filter(m=>!V.some(t=>t!==m&&(t&m)===t));if(!C.length)return;supports.graphs++;supports.cycles+=C.length;let groups=new Map();
 for(let i=0;i<f;i++){let key=C.map(m=>Number(Boolean(m>>i&1))).join("");if(!key.includes("1"))continue;if(!groups.has(key))groups.set(key,[]);groups.get(key).push(i);}
 let prices=E.map((_,i)=>7+i*3),cost=m=>prices.reduce((s,x,i)=>s+(m>>i&1?x:0),0),p=Array(f).fill(0);
 for(let ids of groups.values()){let X=ids.reduce((s,i)=>s|(1<<i),0),A=C.filter(m=>(m&X)===X),pair=null;
 for(let a of A)for(let b of A)if((a&b)===X){pair=[a,b];break;}
 assert(pair,"missing intersection witnesses");let diff=pair[0]^pair[1],S=0;while(diff){let d=C.find(m=>(diff&m)===m);assert(d,"cycle decomposition");diff^=d;S+=cost(d);}
 let px=(cost(pair[0])+cost(pair[1])-S)/2;assert(px===cost(X),"class price");p[ids[0]]=px;supports.classes++;}
 for(let c of C){assert(p.reduce((s,x,i)=>s+(c>>i&1?x:0),0)===cost(c),"cycle assignment");supports.assignChecks++;}
}
for(let n=1;n<=4;n++){let types=[];for(let i=0;i<n;i++)for(let j=i;j<n;j++)types.push([i,j]);for(let m=Math.max(1,n-1);m<=6;m++){
 let E=[];function go(k,i){if(k===0){check(n,E);return}for(let j=i;j<types.length;j++){E.push(types[j]);go(k-1,j);E.pop()}}go(m,0);
}}
let seed=343064;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
let shortcuts={fixtures:0,sharedInterior:0,simpleReplacement:0};
// Visits v0,v1,v2 are three disjoint all-light paths on the original circuit.
// Two connecting paths may share outside vertices; their union with v1 is enough.
for(let z=0;z<5000;z++){
 let n=18,adj=Array.from({length:n},()=>new Set()),add=(u,v)=>{if(u!==v){adj[u].add(v);adj[v].add(u)}};
 // C order: v0=(0,1); arc 1-2-3; v1=(3,4); arc 4-5-6; v2=(6,7); retained 7-8-9-0.
 for(let i=0;i<10;i++)add(i,(i+1)%10);
 const x=rnd(2),y=3+rnd(2),y2=3+rnd(2),w=6+rnd(2),U=Array.from({length:8},(_,i)=>10+i),V=U.slice();
 function sh(a){for(let i=a.length-1;i>0;i--){let j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
 let P=[x,...sh(U).slice(0,rnd(7)),y],Q=[y2,...sh(V).slice(0,rnd(7)),w];
 if(P.filter(v=>v>=10).some(v=>Q.includes(v)))shortcuts.sharedInterior++;
 // Only paths and the middle visit's edge are used for a combined shortcut.
 let h=Array.from({length:n},()=>[]);function e(a,b){h[a].push(b);h[b].push(a)}
 for(let a of [P,Q])for(let i=1;i<a.length;i++)e(a[i-1],a[i]);e(3,4);
 const todo=[x],parent=new Map([[x,-1]]);while(todo.length){let v=todo.shift();for(let u of h[v])if(!parent.has(u)){parent.set(u,v);todo.push(u)}}
 assert(parent.has(w),"combined shortcut");let route=[];for(let v=w;v>=0;v=parent.get(v))route.push(v);route.reverse();
 assert(route.slice(1,-1).every(v=>v>=10||v===3||v===4),"retained circuit intersection");
 shortcuts.fixtures++;shortcuts.simpleReplacement++;
}
console.log(JSON.stringify({arcs,supports,shortcuts},null,2));