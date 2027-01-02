"use strict";
const ck=(x,m)=>{if(!x)throw Error(m||"check")};
function gnew(n){return Array.from({length:n},()=>new Set())}
function add(g,a,b){ck(a!==b&&!g[a].has(b),"loop/dup");g[a].add(b);g[b].add(a)}
function cycles(g){const out=[];for(let s=0;s<g.length;s++){function dfs(v,p,seen){for(const w of g[v]){if(w===s&&p.length>=3&&p[1]<p[p.length-1])out.push(p.slice());else if(w>s&&!seen.has(w)){seen.add(w);p.push(w);dfs(w,p,seen);p.pop();seen.delete(w)}}}dfs(s,[s],new Set([s]))}return out}
function canon(p){let a=p.indexOf(Math.min(...p));let s=p.slice(a).concat(p.slice(0,a));let t=[s[0],...s.slice(1).reverse()];return (s[1]<t[1]?s:t).join(",")}
function expand(g,S){let next=0, map=g.map((neighbors,v)=>S.has(v)?[...neighbors].sort((a,b)=>a-b).map(w=>({w,id:next++})): [{w:-1,id:next++}]);const h=gnew(next),its=Array(next);
for(let v=0;v<g.length;v++){for(const a of map[v])its[a.id]=v;if(S.has(v)){ck(map[v].length===3);const [a,b,c]=map[v].map(x=>x.id);add(h,a,b);add(h,b,c);add(h,c,a)}}
for(let v=0;v<g.length;v++)for(const w of g[v])if(v<w){const a=map[v].find(x=>x.w===w)||map[v][0],b=map[w].find(x=>x.w===v)||map[w][0];add(h,a.id,b.id)}
return {h,its}}
function pathCycleSet(g,S){const old=cycles(g),by=new Map(old.map(p=>[canon(p),p]));const {h,its}=expand(g,S);ck(h.length===g.length+2*S.size);const seen=new Map();let tiny=0;
for(const p of cycles(h)){const z=p.map(v=>its[v]),r=z.filter((v,i)=>v!==z[(i+z.length-1)%z.length]);if(!r.length){ck(p.length===3&&S.has(z[0]));tiny++;continue}
ck(r.length>=3&&new Set(r).size===r.length,"dirty");const key=canon(r);ck(by.has(key),"not old");const k=r.filter(v=>S.has(v)).length;ck(p.length>=r.length+k&&p.length<=r.length+2*k);if(!seen.has(key))seen.set(key,new Set());seen.get(key).add(p.length)}
ck(tiny===S.size);for(const [key,p] of by){const k=p.filter(v=>S.has(v)).length, vals=seen.get(key)||new Set();ck(vals.size===k+1);for(let d=k;d<=2*k;d++)ck(vals.has(p.length+d));}return old.length}
let fixtures=0,oldCycles=0;const graphs=[];
const a=gnew(4);for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)add(a,i,j);graphs.push(a);
const b=gnew(6);for(let i=0;i<3;i++)for(let j=3;j<6;j++)add(b,i,j);graphs.push(b);
const c=gnew(8);for(let i=0;i<8;i++)for(let j=0;j<3;j++)if(i<(i^(1<<j)))add(c,i,i^(1<<j));graphs.push(c);
const d=gnew(6);for(let i=0;i<3;i++){add(d,i,(i+1)%3);add(d,i+3,3+(i+1)%3);add(d,i,i+3)}graphs.push(d);
for(const g of graphs)for(let m=0;m<1<<g.length;m++){const S=new Set(g.map((_,i)=>i).filter(i=>m&(1<<i)));if(S.size>4)continue;oldCycles+=pathCycleSet(g,S);fixtures++}
let bankCases=0,menuChecks=0,boundChecks=0;
for(let K=4;K<=22;K++){let h=Math.ceil(3*K*K/2),amax=Math.floor((K-2)/2),qmax=amax*h+K*K;
for(let seed=0;seed<100;seed++){let A=0,B=0;for(let i=0;i<h;i++){let ai=1+(19*i+seed)%amax,bi=2*ai+2+(i+seed)%(K-2*ai-1);A+=ai;B+=bi}
let q=A+K*K;ck(q<=qmax);ck(2*q<=B-K*K);ck(B>2*q);ck(h>=K);bankCases++;
for(let t=q;t<=2*q;t+=Math.max(1,Math.floor(q/13))){ck(A+K*K<=t&&t<=B-K*K);menuChecks++}ck(qmax+h-q>=h);boundChecks++}}
console.log(JSON.stringify({fixtures,oldCycles,bankCases,menuChecks,boundChecks,status:"PASS",scope:"exact triangle lifts and interval/order arithmetic, not a census of genuine minima"}));
