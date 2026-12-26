// Pass 188 connected chord subfamilies. Exact physical path is the unique
// terminal component when every selected ear must be used; other components
// are cycles. Check using matching-plus-alternating-rail links.
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){let x=a%b;a=b;b=x}return a}
function fam(k,d,q,lastShort=true){let x=Array.from({length:2*k},(_,i)=>q*(d*i+(i===2*k-2?1:0))),M=[[1,2*k-1,2*d*q]];for(let i=0;i<k-2;i++)M.push([2*i,2*i+3,d*q]);M.push([2*k-4,2*k-2,(lastShort?1:2*d+1)*q]);M.sort((a,b)=>a[0]-b[0]);return{x,M}}
function actual(x,M){let P=M.flatMap(e=>[e[0],e[1]]).sort((a,b)=>a-b),n=x.length,s=n,t=s+1;if(!P.length)return 0;let a=Array.from({length:n+2},()=>[]);function add(u,v,w){a[u].push([v,w]);a[v].push([u,w])}
for(let [u,v,p] of M)add(u,v,p);add(s,P[0],x[P[0]]-x[0]);for(let i=1;i<P.length-1;i+=2)add(P[i],P[i+1],x[P[i+1]]-x[P[i]]);add(P.at(-1),t,x.at(-1)-x[P.at(-1)]);
let v=s,prev=-1,seen=new Set([s]),w=0;while(v!==t){let e=a[v].find(z=>z[0]!==prev);if(!e||seen.has(e[0]))throw Error("invalid path");let [u,p]=e;w+=p;prev=v;v=u;seen.add(v)}if(seen.size!==P.length+2)return null;return w-(x.at(-1)-x[0])}
let stats={systems:0,subsets:0,connectedProper:0,full:0,maxK:0,scaledDyadicFree:0,properGcd:[],fullGcd:[],explicitFamily:[]};
for(let k=3;k<=15;k++)for(let d of [3,4,7])for(let q of [1,5])for(let lastShort of [true,false]){let{x,M}=fam(k,d,q,lastShort),g=0,f=0,h=2*d*q;for(let mask=0;mask<(1<<k);mask++){let S=M.filter((_,i)=>mask&(1<<i));let a=actual(x,S);stats.subsets++;if(a===null)continue;if(mask===(1<<k)-1){if(a!==2*q+(lastShort?0:2*d*q))throw Error("wrong full");stats.full++;f=a;}else{if(a%h)throw Error("proper breaks");g=gcd(g,a);stats.connectedProper++;}}
if(g!==h||gcd(g,f)!==2*q)throw Error("wrong gcd");stats.systems++;stats.maxK=k;if(q>1)stats.scaledDyadicFree++;if(k===5)stats.explicitFamily.push({d,q,lastShort,g,fullGain:f,fullGcd:gcd(g,f)});}
console.log(JSON.stringify(stats,null,2));