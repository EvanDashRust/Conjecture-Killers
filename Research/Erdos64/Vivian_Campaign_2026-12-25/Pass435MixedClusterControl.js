// Independent path/cycle enumeration of both mixed quotient triangle clusters.
const assert=(b,m)=>{if(!b)throw Error(m)};
function cluster(rings,seams,ports,n){let E=[...seams];for(let [a,k] of rings)for(let i=0;i<k;i++)E.push([a+i,a+(i+1)%k]);let G=Array.from({length:n},()=>[]);for(let [a,b] of E){G[a].push(b);G[b].push(a)}assert(G.every((a,i)=>a.length===(ports.includes(i)?2:3)),'degree table');
let cycles=new Set(),menus=[];
for(let s=0;s<n;s++){let v=new Set([s]);function f(x,d){for(let y of G[x])if(y===s&&d>=2)cycles.add(d+1);else if(y>s&&!v.has(y)){v.add(y);f(y,d+1);v.delete(y)}}f(s,0)}
assert(![4,8,16].some(x=>cycles.has(x)),'internal dyadic');
for(let i=0;i<ports.length;i++)for(let j=i+1;j<ports.length;j++){let a=ports[i],b=ports[j],v=new Set([a]),A=new Set();function go(x,d){if(x===b){A.add(d+1);return}for(let y of G[x])if(!v.has(y)){v.add(y);go(y,d+1);v.delete(y)}}go(a,0);let S=[...A].sort((a,b)=>a-b);assert(S.some((a,k)=>S[k+1]===a+1),'unit');menus.push({ports:[a,b],A:S})}
return {n,cycles:[...cycles].sort((a,b)=>a-b),menus,minSlack:Math.min(...menus.map(x=>x.A.at(-1)-2*x.A[0])),maxGap:Math.max(...menus.flatMap(x=>x.A.slice(1).map((y,i)=>y-x.A[i])))}}
let a=cluster([[0,3],[3,5],[8,5]],[[0,3],[1,8],[4,9]],[2,5,6,7,10,11,12],13),b=cluster([[0,5],[5,5],[10,3],[13,3]],[[0,5],[1,10],[6,11],[4,13],[9,14]],[2,3,7,8,12,15],16);
assert(a.minSlack===-1&&a.maxGap===4&&b.minSlack===2&&b.maxGap===4,'scope');
const result={isolated:a,double:b,scope:"complete finite local path menus; no global graph census"};
if(typeof text==="function")text(result);else console.log(JSON.stringify(result));