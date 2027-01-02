"use strict";
// Deterministic finite controls of the compatible short-span gain argument.
// Synthetic bank menus only; this does not test degree minimality.
function ok(x){if(!x)throw Error("failed")}
function nextPower(a){let t=4;while(t<a)t*=2;return t}
let cases=0,steps=0,absorbed=0,dyadicFound=0,fringe=0,gap=0,metric=0,physicalPaths=0;
let seed=1729;function rnd(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n}
for(let iter=0;iter<30000;iter++){
 const d=5+rnd(32),l=1+rnd(40),W=2+rnd(20),u=l+W,K=1+rnd(Math.max(1,Math.floor(W/2))),L=1+rnd(Math.min(7,d));
 const T=nextPower(d+l);
 if(T<=d+u)continue;
 const rec=[];let id=0;
 // Each owner is an actual private path, with an optional second private route
 // of a different length; labels are the two actual spine ends.
 const adj=Array.from({length:d+1},()=>new Set());function add(a,b){adj[a].add(b);adj[b].add(a)}
 for(let i=0;i<d;i++)add(i,i+1);
 for(let i=0;i<1+rnd(14);i++){
 let a=rnd(d),b=a+1+rnd(Math.min(d-a,L)),span=b-a,del=rnd(2*W+2),p=span+del;
 if(p<2)continue;
 let open=[];for(let q=0;q<p-1;q++){open.push(adj.length);adj.push(new Set())}
 let path=[a,...open,b];for(let q=1;q<path.length;q++)add(path[q-1],path[q]);
 rec.push({x:a,a,b,del,id,open,path});rec.push({x:b,a,b,del,id,open,path});id++;
 }
 let selected=[],S=0;
 while(true){const c=rec.find(r=>r.del>=K&&r.del<=W+1+S&&selected.every(t=>Math.abs(t.x-r.x)>2*L));
 if(!c)break;ok(!selected.some(t=>t.id===c.id));selected.push(c);let prev=S;S+=c.del;steps++;
 // Actual replacements in one spine, with all private interiors.
 let q=selected.slice().sort((a,b)=>a.a-b.a),p=[0],at=0;for(let r of q){ok(r.a>at||at===0&&r.a===0);for(let j=at+1;j<=r.a;j++)p.push(j);p.push(...r.path.slice(1));at=r.b}
 for(let j=at+1;j<=d;j++)p.push(j);
 ok(new Set(p).size===p.length&&p.length-1===d+S);for(let j=1;j<p.length;j++)ok(adj[p[j-1]].has(p[j]));physicalPaths++;
 // Check entire interval via subset sums for small selected families.
 let realizable=new Set([0]);for(let r of selected){for(let x of [...realizable])realizable.add(x+r.del)}
 let full=new Set;for(let x of realizable)for(let b=l;b<=u;b++)full.add(d+x+b);
 for(let k=d+l;k<=d+u+S;k++)ok(full.has(k));absorbed++;
 if(d+u+S>=T){ok(full.has(T));dyadicFound++;break}
 }
 if(d+u+S>=T)continue;
 cases++;
 let blocked=0;for(let x=0;x<=d;x++){if(selected.some(t=>Math.abs(t.x-x)<=2*L)){blocked++;continue}ok(!rec.some(r=>r.x===x&&r.del>=K&&r.del<=W+1+S))}
 ok(blocked<=selected.length*(4*L+1));ok(selected.length*K<=S&&S<=T-d-u-1);fringe++;
 // artificial local menus: verify adjacent high/low gap at any unblocked site
 for(let x=0;x<=d;x++)if(!selected.some(t=>Math.abs(t.x-x)<=2*L)){let ds=[...new Set(rec.filter(r=>r.x===x).map(r=>r.del))].sort((a,b)=>a-b);let lo=ds.filter(a=>a<K),hi=ds.filter(a=>a>W+1+S);if(lo.length&&hi.length){ok(hi[0]-lo.at(-1)>=W+S+3-K);gap++}}
}
// Numeric consequence of max triangle: every cut has cross max >= P/2+1;
// test exact inequalities on finite metric samples with positive margins.
for(let n=2;n<=8;n++)for(let t=0;t<250;t++){let x=Array.from({length:n},()=>1+rnd(20));let p=(i,j)=>i===j?0:x[i]+x[j]+2;let P=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)P=Math.max(P,p(i,j));for(let m=1;m<(1<<n)-1;m++){let k=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(((m>>i)&1)!==((m>>j)&1))k=Math.max(k,p(i,j));ok(P<=2*k-2);metric++}}
console.log(JSON.stringify({cases,steps,absorbed,dyadicFound,fringe,gap,metric,physicalPaths}));
