"use strict";
function ok(x){if(!x)throw Error("assert")}
let rndseed=987;function rnd(n){rndseed=(Math.imul(rndseed,1664525)+1013904223)>>>0;return rndseed%n}
function add(A){A.push(new Set);return A.length-1}
function edge(A,x,y){A[x].add(y);A[y].add(x)}
function addPath(A,x,y,d){let p=[x];for(let i=1;i<d;i++)p.push(add(A));p.push(y);for(let i=1;i<p.length;i++)edge(A,p[i-1],p[i]);return p}
function prices(A,x,y,L,ban=new Set){let p=[];function dfs(v,n,seen){if(v===y){p.push(n);return}for(let w of A[v])if(!seen.has(w)&&!ban.has(w)&&(!L.has(w)||w===y)){seen.add(w);dfs(w,n+1,seen);seen.delete(w)}}dfs(x,0,new Set([x]));return p}
let fixtures=0,thresholds=0,arms=0,crosses=0,localizations=0,vertexHigh=0;
for(let it=0;it<4500;it++){
 let m=it%2===0?1:5,A=Array.from({length:m},()=>new Set);if(m>1)for(let i=0;i<m;i++)edge(A,i,(i+1)%m)
 let classCount=2+rnd(4),classes=[],labels=[],which=new Map;
 for(let c=0;c<classCount;c++){let g=[];for(let j=0;j<1+rnd(3);j++){let x=add(A);labels.push(x);which.set(x,c);g.push(x)}classes.push(g)}
 let L=new Set(labels),branch=[],records=[];
 for(let c=0;c<classCount;c++){
  let g=classes[c],nb=1+rnd(3),assign=Array.from({length:nb},()=>new Set);
  for(let x of g){assign[rnd(nb)].add(x);for(let j=0;j<nb;j++)if(rnd(7)===0)assign[j].add(x)}
  for(let q of assign)if(q.size){let v=rnd(m),r=add(A),len=1+rnd(13),tr=addPath(A,v,r,len);let b={id:branch.length,c,v,labels:[...q],arms:new Map};for(let x of q){let ax=1+rnd(8);addPath(A,r,x,ax);b.arms.set(x,len+ax);records.push({x,v,id:b.id,len:len+ax})}branch.push(b)}
 }
 let k=labels.length,p=Array.from({length:k},()=>Array(k).fill(0)),d=p.map(r=>r.slice());for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){let ps=prices(A,labels[i],labels[j],L);ok(ps.length);p[i][j]=p[j][i]=Math.max(...ps);d[i][j]=d[j][i]=Math.min(...ps)}
 let a=2,b=Infinity;for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)if(which.get(labels[i])===which.get(labels[j]))a=Math.max(a,p[i][j]);else b=Math.min(b,d[i][j]);
 for(let br of branch)for(let x of br.labels)if(br.arms.get(x)>2*a-2&&classes[br.c].length>1){for(let y of classes[br.c]){ok(br.labels.includes(y));ok(branch.filter(v=>v.labels.includes(y)).length===1)}localizations++}
 if(a>=b)continue;
 fixtures++;
 let reached=new Set([0]),t=0;while(reached.size<k){let mn=Infinity,best=-1;for(let i of reached)for(let j=0;j<k;j++)if(!reached.has(j)&&p[i][j]<mn){mn=p[i][j];best=j}ok(best>=0);t=Math.max(t,mn);reached.add(best)}
 ok(t>=b);thresholds++;
 for(let rec of records){ok(rec.len<=2*t);arms++}
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)if(which.get(labels[i])!==which.get(labels[j])){ok(d[i][j]<=6*t);if(m===1){ok(p[i][j]<=4*t);let ai=records.filter(v=>v.x===labels[i]).map(v=>v.len),aj=records.filter(v=>v.x===labels[j]).map(v=>v.len);ok(p[i][j]===Math.max(...ai)+Math.max(...aj)&&d[i][j]===Math.min(...ai)+Math.min(...aj));vertexHigh++}crosses++}
}
console.log(JSON.stringify({fixtures,thresholds,arms,crosses,localizations,vertexHigh}));
