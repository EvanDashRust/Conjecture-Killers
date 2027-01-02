"use strict";
function ok(x){if(!x)throw Error("assert")}
function edges(n){return Array.from({length:n},()=>new Set())}
function edge(A,x,y){A[x].add(y);A[y].add(x)}
function add(A){A.push(new Set());return A.length-1}
function dist(A,s){let d=Array(A.length).fill(Infinity),q=[s];d[s]=0;for(let i=0;i<q.length;i++)for(let v of A[q[i]])if(d[v]===Infinity){d[v]=d[q[i]]+1;q.push(v)}return d}
function proper(A,u,v,labels){let lengths=new Set;function go(x,p,seen){if(x===v){lengths.add(p.length-1);return}for(let y of A[x])if(!seen.has(y)&&(!labels.has(y)||y===v)&&!(labels.has(x)&&labels.has(y))){seen.add(y);p.push(y);go(y,p,seen);p.pop();seen.delete(y)}}go(u,[u],new Set([u]));return [...lengths].sort((a,b)=>a-b)}
let fixtures=0,choices=0,menus=0,depthChecks=0,qChecks=0,degreeChecks=0;
for(let delta=60;delta<=140;delta+=5)for(let h=2;h<=4;h++){
 const step=delta-2,A=edges((h-1)*step+1);for(let i=0;i<A.length-1;i++)edge(A,i,i+1);
 let labels=[],cls=new Map;
 for(let i=0;i<h;i++)for(let f=0;f<2;f++){let l=add(A);edge(A,l,i*step);labels.push(l);cls.set(l,i)}
 let B=new Set(labels),cliques=[];
 // first cross-class path: label, sites 0..step, label.
 let m=Math.floor(delta/40);for(let j=0;j<m;j++){let x=Math.ceil(delta/3)+2*j,y=x+1;let U=[x,y];if(j%2===0){let tip=add(A);edge(A,x,tip);edge(A,y,tip);U.push(tip)}cliques.push(U)}
 let orig=[];for(let x of labels)for(let y of labels)if(x<y){let ps=proper(A,x,y,B);ok(ps.length);orig.push([x,y,ps]);if(cls.get(x)!==cls.get(y))ok(Math.min(...ps)>=delta);else ok(Math.max(...ps)===2)}
 for(let U of cliques)for(let z of U)for(let x of labels){ok(dist(A,z)[x]>=delta/3-3);depthChecks++}
 // Attach the receiver Q through the genuine contacts; it remains shortest.
 let H=A.map(s=>new Set(s));for(let i=0;i<labels.length-1;i++)edge(H,labels[i],labels[i+1]);ok(dist(H,labels[0])[labels.at(-1)]===labels.length-1);
 fixtures++;
 for(let mask=1;mask<1<<m;mask++){
  let S=cliques.filter((_,i)=>mask&(1<<i)),n=A.length,map=Array(n).fill(-1),groups=[];
  for(let U of S){for(let v of U){ok(map[v]===-1);map[v]=groups.length}groups.push(U)}
  for(let v=0;v<n;v++)if(map[v]<0){map[v]=groups.length;groups.push([v])}
  let Q=edges(groups.length),QH=edges(groups.length);
  for(let v=0;v<n;v++)for(let w of H[v])if(v<w&&map[v]!==map[w]){ok(!QH[map[v]].has(map[w]));edge(QH,map[v],map[w]);if(A[v].has(w))edge(Q,map[v],map[w])}
  for(let i=0;i<groups.length;i++){let g=groups[i],sum=g.reduce((s,v)=>s+H[v].size,0)-g.length*(g.length-1);ok(QH[i].size===sum);degreeChecks++}
  let newB=new Set(labels.map(x=>map[x]));
  for(let [x,y,ps] of orig){let lp=proper(Q,map[x],map[y],newB);ok(lp.length);menus++;if(cls.get(x)===cls.get(y))ok(lp.join(",")===ps.join(","));else ok(Math.min(...lp)>=delta-S.length)}
  for(let i=0;i<S.length;i++)for(let x of labels){ok(dist(Q,i)[map[x]]>=delta/3-3-S.length);depthChecks++}
  ok(dist(QH,map[labels[0]])[map[labels.at(-1)]]===labels.length-1);qChecks++;choices++
 }
}
console.log(JSON.stringify({fixtures,choices,menus,depthChecks,qChecks,degreeChecks}));
