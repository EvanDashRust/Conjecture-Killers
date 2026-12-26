function run(){
const c=[[0,1,2],[1,3,4],[3,5,10],[4,5,6],[6,7,8],[2,7,9],[8,9,11],[0,9,12],[0,3,13],[5,8,14]],g=Array.from({length:20},()=>[]);
for(let i=0;i<10;i++)for(let r of c[i])if(r<10){g[i].push(10+r);g[10+r].push(i)}
const socks=g.map((x,i)=>x.length===2?i:-1).filter(i=>i>=0),pm={};for(let x of socks)for(let y of socks)if(x<y){let arr=[];function dfs(u,m,k){if(u===y){arr.push([m,k]);return;}for(let v of g[u])if(!(m>>v&1))dfs(v,m|1<<v,k+1)}dfs(x,1<<x,0);pm[x+","+y]=arr}
const power=x=>x>=4&&(x&(x-1))===0,parity=(x,y)=>(x<10)!==(y<10);
function paths(x,y){return pm[[x,y].sort((a,b)=>a-b).join(",")]}
function disjoint(e,f){return new Set([...e,...f]).size===4}
const same=[],opp=[];for(let i=0;i<10;i++)for(let j=i+1;j<10;j++)(parity(socks[i],socks[j])?opp:same).push([socks[i],socks[j]]);
const memo=new Map();function close(e,f,a,b){if(!disjoint(e,f))return false;let key=JSON.stringify([e,f,a,b]);if(memo.has(key))return memo.get(key);let [x,y]=e,[z,w]=f;for(let [s,t] of [[z,w],[w,z]])for(let [m1,k1] of paths(x,s))for(let [m2,k2] of paths(y,t))if(!(m1&m2)&&power(k1+k2+a+b)){memo.set(key,true);return true}memo.set(key,false);return false}
function table(a,b){const es=a%2?same:opp,fs=b%2?same:opp;let n=0,k=0;for(let i=0;i<es.length;i++)for(let j=0;j<fs.length;j++)if((a!==b||i<j)&&disjoint(es[i],fs[j])){n++;if(close(es[i],fs[j],a,b))k++}return {a,b,total:n,closed:k}}
const tables=[[4,4],[4,5],[5,5],[5,6],[6,6]].map(([a,b])=>table(a,b));
const return7=opp.filter(([x,y])=>!paths(x,y).some(([m,l])=>power(l+7))),return9=opp.filter(([x,y])=>!paths(x,y).some(([m,l])=>power(l+9)));
if(return7.some(e=>return9.some(f=>e[0]===f[0]&&e[1]===f[1])))throw Error("7/9 overlap");
function pairFamilies(es,l){const out=[];for(let i=0;i<es.length;i++)for(let j=i+1;j<es.length;j++)if(disjoint(es[i],es[j])&&!close(es[i],es[j],l,l))out.push([es[i],es[j]]);return out}
const h4=pairFamilies(opp,4),h5=pairFamilies(same,5);
for(const [a,b] of h4)for(const e of opp)if(disjoint(e,a)&&disjoint(e,b)&&!close(a,e,4,4)&&!close(b,e,4,4))throw Error("third H4");
let checked=0,accepted=[];for(const [o1,o2] of h4)for(const u of same.filter(e=>e[0]<10))for(const v of same.filter(e=>e[0]>=10)){if(new Set([...o1,...o2,...u,...v]).size<8)continue;checked++;if(!close(u,v,5,5)&&[o1,o2].every(o=>!close(o,u,4,5)&&!close(o,v,4,5)))accepted.push({o1,o2,u,v})}
if(accepted.length)throw Error("cross families possible");
// Dreamer's independent demand-profile account: the two H5 pairs lie in the five-socket color.
let profiles=0,full=0,partial=0,counts=[];
for(let color=0;color<2;color++){
 const smallAll=socks.filter(x=>(x<10?0:1)===color),big=socks.filter(x=>(x<10?0:1)!==color);
 const bigPairs=h5.filter(p=>p.flat().every(x=>big.includes(x)));let pcount=0,solutions=0;
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
  const small=smallAll.filter((_,k)=>k!==i&&k!==j);
  for(const [a,b] of bigPairs)for(let s=0;s<=2;s++)for(let t=0;t<=2;t++){
   profiles++;pcount++;
   let demand=Object.fromEntries(big.map(x=>[x,2]));demand[a[0]]=s;demand[a[1]]=2-s;demand[b[0]]=t;demand[b[1]]=2-t;
   const seq=small.flatMap(x=>[x,x]),placed=[];
   function dfs(k){partial++;if(k===seq.length){full++;solutions++;return}
    let x=seq[k];for(let y of big)if(demand[y]>0){let e=[x,y].sort((a,b)=>a-b);if(close(a,e,5,6)||close(b,e,5,6)||placed.some(f=>close(f,e,6,6)))continue;demand[y]--;placed.push(e);dfs(k+1);placed.pop();demand[y]++}}
   dfs(0)
  }
 }
 counts.push({color,bigPairs:bigPairs.length,profiles:pcount,solutions});
}
if(profiles!==900||full!==0)throw Error("dreamer mismatch");
return {sockets:socks,tables,return7,return9,compatible4Pairs:h4.length,crossFamiliesTested:checked,crossFamiliesAccepted:accepted,dreamer:{profiles,full,partial,counts}}
}
if(typeof module!=="undefined")module.exports=run;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));