// Exact first-generation square interaction scan, no dependencies other than Node fs.
// Usage: node SquareTurnScan.js CorrectedTurnMenus.json
const fs = require("node:fs");
const raw=JSON.parse(fs.readFileSync(process.argv[2]||"CorrectedTurnMenus.json","utf8"));
const D=Object.keys(raw).map(Number).sort((a,b)=>a-b), M={};
for(const d of D)M[d]=raw[d].map(m=>({m,b:m.reduce((x,i)=>x|(1n<<BigInt(i)),0n)}));
function sum(a,b){let x=0n;for(let i of a.m)x|=b.b<<BigInt(i);return x}
function target(mask,shift){let y=0n,i=0;while(mask){if(mask&1n){for(let p=4;p<=512;p*=2)if(p>=i+shift)y|=1n<<BigInt(p-i-shift)}mask>>=1n;i++}return y}
let P=new Map,stats={};for(let i=0;i<D.length;i++)for(let j=i;j<D.length;j++){let a=D[i],b=D[j],map=new Map;for(let x of M[a])for(let y of M[b]){let z=sum(x,y),k=z.toString();if(!map.has(k))map.set(k,{b:z,t:target(z,4),m:[x.m,y.m]})}P.set(a+","+b,[...map.values()]);stats[a+","+b]=map.size}
let safe=[],no=0;for(let i=0;i<D.length;i++)for(let j=i;j<D.length;j++)for(let k=j;k<D.length;k++)for(let l=k;l<D.length;l++){let a=D[i],b=D[j],c=D[k],d=D[l],A=P.get(a+","+b),B=P.get(c+","+d),hit=null;outer:for(let x of A)for(let y of B)if(!(x.b&y.t)){hit=[...x.m,...y.m];break outer}if(hit)safe.push({degrees:[a,b,c,d],out:a+b+c+d-8,menus:hit});else no++}
console.log(JSON.stringify({tested:safe.length+no,safe:safe.length,no,patterns:safe,maxBoundary:Math.max(...safe.map(x=>x.out)),pairMaskCounts:stats},null,2));
