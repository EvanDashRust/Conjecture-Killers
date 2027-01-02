"use strict";
const ck=(x,m)=>{if(!x)throw Error(m||"check")},G=n=>Array.from({length:n},()=>new Set());function add(g,a,b){ck(a!==b&&!g[a].has(b));g[a].add(b);g[b].add(a)}
function cycles(g){const out=[];for(let s=0;s<g.length;s++){function dfs(v,p,S){for(const w of g[v])if(w===s&&p.length>=3&&p[1]<p.at(-1))out.push(p.slice());else if(w>s&&!S.has(w)){S.add(w);p.push(w);dfs(w,p,S);p.pop();S.delete(w)}}dfs(s,[s],new Set([s]))}return out}
let fixtures=0,local=0,full=0,priceChecks=0;
for(let q=3;q<=4;q++)for(let seed=0;seed<8;seed++){
let n=4*q,old=G(n),B=Array(n);
for(let i=0;i<q;i++){let a=4*i,b=a+1,c=a+2,d=a+3;for(let v=a;v<=d;v++)B[v]=i;for(const [u,v] of [[a,b],[a,c],[b,d]])add(old,u,v);
if(seed&1)add(old,c,d);if(seed&2)add(old,a,d);if(seed&4)add(old,b,c)}
let localStats=null;
for(let mask=0;mask<(1<<q);mask++){let split=Array.from({length:q},(_,i)=>(mask>>i)&1),rho=q+split.reduce((a,b)=>a+b,0),h=G(n+rho),hubId=n,hubSides=new Map,links=new Set;
for(let u=0;u<n;u++)for(const v of old[u])if(u<v)add(h,u,v);
for(let i=0;i<q;i++){let j=(i+1)%q,x=hubId++,y=split[i]?hubId++:x;add(h,4*i+2,x);add(h,4*i+3,x);add(h,4*j,y);add(h,4*j+1,y);if(x!==y){add(h,x,y);links.add(x+","+y)}}
ck(hubId===n+rho);let lc=new Map,fc=0;
for(const p of cycles(h)){let bs=new Set(p.filter(v=>v<n).map(v=>B[v]));ck(bs.size>0);
if(bs.size===1){local++;let b=[...bs][0],k=b+":"+p.length;lc.set(k,(lc.get(k)||0)+1)}
else{full++;fc++;ck(bs.size===q);let oldCount=p.filter(v=>v<n).length,extra=p.length-oldCount;ck(extra===rho);let segPrice=oldCount-q;ck(p.length===segPrice+q+rho);priceChecks++}}
let stat=JSON.stringify([...lc].sort());if(localStats===null)localStats=stat;else ck(stat===localStats,"local band changed");
fixtures++}}
console.log(JSON.stringify({fixtures,local,full,priceChecks,status:"PASS",scope:"physical fused/split interface cycles; local spectra invariant under switch, full price increment exact"}));