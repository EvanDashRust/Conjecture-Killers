"use strict";
function ck(x,m){if(!x)throw Error(m||"check")}
const G=n=>Array.from({length:n},()=>new Set());function add(g,u,v){ck(u!==v&&!g[u].has(v),"loop or parallel");g[u].add(v);g[v].add(u)}
function cyc(g){const out=[];for(let s=0;s<g.length;s++){function rec(v,p,S){for(const w of g[v])if(w===s&&p.length>=3&&p[1]<p.at(-1))out.push(p.slice());else if(w>s&&!S.has(w)){S.add(w);p.push(w);rec(w,p,S);p.pop();S.delete(w)}}rec(s,[s],new Set([s]))}return out}
function build(q,seed){let n=4*q+1,g=G(n),B=Array(n),contacts=[];for(let i=0;i<q;i++){let a=4*i,b=a+1,c=a+2,d=a+3;for(let j=a;j<=d;j++)B[j]=i;add(g,a,c);add(g,b,d);add(g,a,b);
const e=[[c,d],[a,d],[b,c]];e.forEach(([u,v],k)=>{if((seed+i*3)&(1<<k))add(g,u,v)})}
for(let i=0;i<q;i++){let j=(i+1)%q;contacts.push([4*i+2,4*j],[4*i+3,4*j+1]);for(const [a,b] of contacts.slice(-2))add(g,a,b)}
// one unused index n-1 stands for omitted outside material, not a vertex of carrier
return {g:g.slice(0,n-1),B:B.slice(0,n-1),contacts}}
function quotient(g,contacts,pair){const n=g.length,h=G(n+pair.length),cut=new Set(contacts.map(([a,b])=>a<b?a+","+b:b+","+a));for(let a=0;a<n;a++)for(const b of g[a])if(a<b&&!cut.has(a+","+b))add(h,a,b);let pre=new Map;
for(let i=0;i<pair.length;i++)for(const x of pair[i])for(const a of contacts[x]){add(h,n+i,a);pre.set((n+i)+","+a,x)}return {h,pre}}
function valid(g,p){ck(new Set(p).size===p.length);for(let i=0;i<p.length;i++)ck(g[p[i]].has(p[(i+1)%p.length]),"bad projection")}
function matching(q,seed){let a=Array.from({length:2*q},(_,i)=>i);for(let i=a.length-1;i>0;i--){let j=(seed*31+i*17+i*i*7)%(i+1);[a[i],a[j]]=[a[j],a[i]]}return Array.from({length:q},(_,i)=>[a[2*i],a[2*i+1]])}
let fixtures=0,cycles=0,aligned=0,mismatch=0,local=0,ring=0,segments=0;
for(let q=3;q<=4;q++)for(let seed=0;seed<8;seed++){let {g,B,contacts}=build(q,seed),n=g.length;
for(let j=0;j<5;j++){let pairs=j===0?Array.from({length:q},(_,i)=>[2*i,2*i+1]):matching(q,j+seed*7);let {h,pre}=quotient(g,contacts,pairs);fixtures++;
for(let p of cyc(h)){let k=p.findIndex(v=>v>=n);if(k<0){valid(g,p);continue}p=p.slice(k).concat(p.slice(0,k));let hubs=p.map((v,i)=>v>=n?i:-1).filter(i=>i>=0),all=true,used=new Set,price=0,bandSet=new Set;
for(let z of hubs){let v=p[z],a=p[(z+p.length-1)%p.length],b=p[(z+1)%p.length];if(pre.get(v+","+a)!==pre.get(v+","+b))all=false}
for(let i=0;i<hubs.length;i++){let a=hubs[i],b=i+1<hubs.length?hubs[i+1]:p.length,part=p.slice(a+1,b);ck(part.length>=1&&part.every(v=>v<n));let bi=B[part[0]];ck(part.every(v=>B[v]===bi));bandSet.add(bi);for(let v of part){ck(!used.has(v));used.add(v)}for(let t=1;t<part.length;t++)ck(g[part[t-1]].has(part[t]));price+=part.length+1;segments++}
ck(price===p.length);
if(all){let old=p.filter(v=>v<n);valid(g,old);ck(p.length-old.length===hubs.length);aligned++}else mismatch++;
if(j===0){if(bandSet.size===1)local++;else{ck(bandSet.size===q&&hubs.length===q);ring++}}
cycles++}}}
console.log(JSON.stringify({fixtures,cycles,aligned,mismatch,local,ring,segments,status:"PASS",scope:"exact paired-cut fusion and physical local-segment decomposition on explicit fixtures; not a minimum census"}));