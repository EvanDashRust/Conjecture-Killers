"use strict";
const assert=(v,msg)=>{if(!v)throw Error(msg||"assert")};
function graph(n){return Array.from({length:n},()=>new Set())}
function edge(g,a,b){assert(a!==b&&!g[a].has(b),"bad edge");g[a].add(b);g[b].add(a)}
function pathMenu(g,s,t){const out=new Set();function dfs(v,vis,len){if(v===t){out.add(len);return}for(const w of g[v])if(!vis.has(w)){vis.add(w);dfs(w,vis,len+1);vis.delete(w)}}dfs(s,new Set([s]),0);return out}
function cycleMenu(g){const out=new Set();for(let s=0;s<g.length;s++){function dfs(v,vis,len){for(const w of g[v]){if(w===s&&len>=2)out.add(len+1);else if(w>s&&!vis.has(w)){vis.add(w);dfs(w,vis,len+1);vis.delete(w)}}}dfs(s,new Set([s]),0)}return out}
function makeRail(m,f,cL,cR,split){const blocks=[];let n=0;for(let i=0;i<m;i++){let a=i&&i-1<f&&!split.has(i-1)?blocks[i-1][1]:n++;let b=n++;blocks.push([a,b,n++,n++])}let s=blocks[0][0],t=blocks[m-1][1];const g=graph(n+cL+cR);for(const [a,b,x,y] of blocks){for(const [u,v] of [[a,x],[a,y],[b,x],[b,y],[x,y]])edge(g,u,v)}for(let i=1;i<m;i++)if(blocks[i-1][1]!==blocks[i][0])edge(g,blocks[i-1][1],blocks[i][0]);if(cL){edge(g,n,s);s=n++;}if(cR){edge(g,n,t);t=n++;}return {g,s,t,innerS:blocks[0][0],innerT:blocks[m-1][1]}}
let rails=0, comparisons=0;
for(let m=2;m<=6;m++)for(let f=0;f<m;f++)for(let cL=0;cL<=1;cL++)for(let cR=0;cR<=1;cR++){
const old=makeRail(m,f,cL,cR,new Set()), oldMenu=pathMenu(old.g,old.s,old.t), oldCycles=cycleMenu(old.g);rails++;
for(let q=0;q<=f;q++){
const p=q+1-cL-cR;if(p<1)continue;
const newer=makeRail(m,f,0,0,new Set(Array.from({length:q},(_,i)=>i)));
const newMenu=pathMenu(newer.g,newer.s,newer.t);assert(newer.g.length===old.g.length-cL-cR+q);
for(const z of newMenu)assert(oldMenu.has(z-q+cL+cR));
edge(newer.g,newer.s,newer.t);for(const z of cycleMenu(newer.g)){assert(oldCycles.has(z)||oldMenu.has(z-p),"unlifted cycle")}
assert(newer.g.every(a=>a.size>=3),"new degree");
assert(newer.g.length<old.g.length+p); // outside order p
comparisons++;
}}
let ledger=0;
for(let p=1;p<=100;p++)for(let c=0;c<=2;c++)for(let spare=0;spare<=1;spare++){
let q=p+c-1-spare;if(q<0)continue;
for(let w=p;w<=p+5;w++){assert(q+spare-w-c===p-1-w);assert(q+spare-w-c<0);ledger++;}}
console.log(JSON.stringify({rails,comparisons,ledger,status:"PASS",note:"fixtures test exact price, cycles, degree and order; not dyadic-free minimum witnesses"}));
