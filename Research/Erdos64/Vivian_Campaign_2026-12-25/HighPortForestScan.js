// Exact interval-seed checks for degree >=6 forest in the corrected catalogue.
// node HighPortForestScan.js CorrectedTurnMenus.json
const fs=require("node:fs"), raw=JSON.parse(fs.readFileSync(process.argv[2]||"CorrectedTurnMenus.json","utf8"));
const M=[];let stats={};for(let d of [6,7,8,10]){let maxGap=0,minSpread=Infinity,none=0;for(let m of raw[d]){let t=false;for(let i=1;i<m.length;i++){maxGap=Math.max(maxGap,m[i]-m[i-1]);if(m[i]===m[i-1]+1)t=true}if(!t)none++;minSpread=Math.min(minSpread,m.at(-1)-2*m[0]);M.push({d,m,b:m.reduce((z,x)=>z|(1n<<BigInt(x)),0n)})}stats[d]={maxGap,minSpread,none}}
function w(b,minwidth){let p=0,start=-1,v=-Infinity;while(b){if(b&1n){if(start<0)start=p}else if(start>=0){if(p-1-start>=minwidth)v=Math.max(v,p-1-2*start);start=-1}p++;b>>=1n}if(start>=0&&p-1-start>=minwidth)v=Math.max(v,p-1-2*start);return v}
let by={},P=new Set;
for(let i=0;i<M.length;i++)for(let j=i;j<M.length;j++){let x=M[i],y=M[j],b=0n;for(let a of x.m)b|=y.b<<BigInt(a);if(x.d===6&&y.d===6)P.add(b);let v=w(b,13),k=x.d+","+y.d,z=by[k]??={min:Infinity,missing:0};if(Number.isFinite(v))z.min=Math.min(z.min,v);else z.missing++}
let six=M.filter(x=>x.d===6),tr=new Set,bad=new Set,min3=Infinity;
for(let b of P)for(let x of six){let z=0n;for(let a of x.m)z|=b<<BigInt(a);if(tr.has(z))continue;tr.add(z);let v=w(z,13);if(Number.isFinite(v))min3=Math.min(min3,v);else bad.add(z)}
let four=new Set,min4=Infinity,missing4=0;for(let b of bad)for(let x of six){let z=0n;for(let a of x.m)z|=b<<BigInt(a);if(four.has(z))continue;four.add(z);let v=w(z,13);if(Number.isFinite(v))min4=Math.min(min4,v);else missing4++}
console.log(JSON.stringify({stats,by,pairSixMasks:P.size,tripleSixMasks:tr.size,min3,badTripleMasks:[...bad].map(x=>x.toString()),fourFromBad:four.size,min4,missing4},null,2));
