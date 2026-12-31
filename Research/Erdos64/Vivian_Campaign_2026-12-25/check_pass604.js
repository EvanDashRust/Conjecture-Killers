const mod=(x,h)=>(x%h+h)%h;
function periods(h){let a=1%h,s=[],seen=new Map();while(!seen.has(a)){seen.set(a,s.length);s.push(a);a=(2*a)%h;}return new Set(s.slice(seen.get(a)));}
function maximal(h,cb,cap=2000000){
 const P=periods(h),V=Array.from({length:h},(_,i)=>i).filter(i=>!P.has(2*i%h)),bits=Array.from({length:h},(_,i)=>1n<<BigInt(i)),N=Array(h).fill(0n);
 let all=0n;for(const i of V){all|=bits[i];for(const j of V)if(i!==j&&!P.has((i+j)%h))N[i]|=bits[j];}
 const list=m=>V.filter(v=>m&bits[v]);let nodes=0,cliques=0,stopped=false;
 function dfs(R,P,X){if(stopped)return;if(++nodes>cap){stopped=true;return;}if(!P&&!X){cliques++;cb(list(R));return;}
 let p=-1,b=-1;for(const v of list(P|X)){const k=list(P&N[v]).length;if(k>b){p=v;b=k;}}
 let can=P&~N[p];for(const v of list(can)){dfs(R|bits[v],P&N[v],X&N[v]);P&=~bits[v];X|=bits[v];if(stopped)return;}}
 dfs(0n,all,0n);return {nodes,cliques,complete:!stopped};}
function scan(h,cap){let solutions=0,good=0,cover=0,maxSize=0,best=null,allMax=0;const d=h/(h%2?1:2),required=Array.from({length:d},(_,i)=>2*i%h).filter(x=>h%4!==0||x!==h/2);
 const info=maximal(h,B=>{if(!B.length)return;const s=new Set(B),D=new Set(B.flatMap(x=>B.map(y=>mod(x-y,h))));if(!required.every(x=>D.has(x)))return;solutions++;maxSize=Math.max(maxSize,B.length);const pair=B.filter(x=>s.has((x+1)%h));const dt=new Set(pair.flatMap(x=>pair.map(y=>mod(x-y,h))));let n=Array.from({length:d},(_,i)=>2*i%h).filter(x=>dt.has(x)).length;if(n>good){good=n;best=B;}if(required.every(x=>dt.has(x)))allMax++;
 let v=Array.from({length:d},(_,i)=>2*i%h).filter(x=>B.filter(y=>s.has((y+x)%h)).length>=2).length;cover=Math.max(cover,v);
 },cap);
 return {h,d,...info,solutions,maxSize,good,cover,forcedBad:solutions?Math.max(0,d-1-good):null,allGood:allMax,best};}

function assert(b,m){if(!b)throw Error(m);}
function exact(h){
 const P=periods(h),V=Array.from({length:h},(_,i)=>i).filter(i=>!P.has(2*i%h));
 const sol=[];let tested=0;
 function dfs(B,C){if(!C.length){tested++;const D=new Set(B.flatMap(x=>B.map(y=>mod(x-y,h))));if(D.size===h)sol.push(B);return;}const x=C[0],c=C.slice(1);dfs(B.concat(x),c.filter(y=>!P.has((x+y)%h)));dfs(B,c);}
 dfs([],V);
 const info=sol.map(B=>{const counts=Array.from({length:h},(_,i)=>B.filter(x=>B.includes((x+i)%h)).length);return {B,maxOverlap:Math.max(...counts.slice(1)),singleton:counts.filter(x=>x===1).length,adj:B.filter(x=>B.includes((x+1)%h)),stabilizer:counts.map((x,i)=>x===B.length?i:null).filter(x=>x!==null)};});
 return {h,valid:V.length,tested,info};
}
const out=Array.from({length:49},(_,i)=>i+3).filter(h=>(h&(h-1))!==0).map(h=>scan(h,500000));
assert(out.every(x=>x.complete),"incomplete maximal clique scan");
const actual=out.filter(x=>x.solutions).map(x=>[x.h,x.d,x.maxSize,x.good,x.cover,x.forcedBad,x.allGood]);
const wanted=[[21,21,6,1,9,19,0],[24,12,11,10,12,1,0],[28,14,9,9,14,4,0],[30,15,9,9,13,5,0],[31,31,9,13,23,17,0],[35,35,8,1,11,33,0],[40,20,17,16,20,3,0],[42,21,13,11,21,9,0],[48,24,23,24,24,0,2648],[51,51,12,17,43,33,0]];
assert(JSON.stringify(actual)===JSON.stringify(wanted),"scan changed");
console.log(JSON.stringify({maximalScan:{rows:out.length,nodes:out.reduce((s,x)=>s+x.nodes,0),cliques:out.reduce((s,x)=>s+x.cliques,0),actual}}));
const es=[exact(21),exact(35)];assert(es[0].tested===488&&es[1].tested===4196&&es.every(x=>x.info.length===2),"exact subset enumeration");
for(const e of es){assert(e.info.every(b=>b.adj.length===1&&b.stabilizer.length===1),"unique adjacency or period");}
console.log(JSON.stringify({exact:es}));
function isPower(x){return x>=4&&(x&(x-1))===0;}
let checks=0,models=[];
for(const [h,B] of [[21,[0,3,6,7,12,14]],[35,[0,5,7,10,14,20,21,28]]]){
 const a=Array.from({length:h},(_,i)=>Array.from({length:h},(_,j)=>j+1).find(c=>B.includes(mod(c+i,h))&&B.includes(mod(c-i,h))));assert(a.every(x=>x!==undefined),"station pair");
 for(const Q of [1024,4096]){
  const g=Math.ceil(Math.sqrt(Q))+2*h,menus=a.map(x=>{
   const r=[];for(let i=x;i<=Q-g;i+=h)r.push(i);
   for(let i=Q;i<=Q+Math.floor(g/2);i++)r.push(i);
   assert(r.includes(Q)&&r.includes(Q+1),"real power and unit pair");
   assert(r.length-1>=(Q+Math.floor(g/2))/(2*h),"density");
   return r;
  });
  let vertices=h+1+menus.reduce((sum,p)=>sum+p.reduce((s,x)=>s+x-1,0),0);
  for(let i=0;i<h;i++)for(let j=i;j<h;j++)for(let u=0;u<menus[i].length;u++)for(let v=i===j?u+1:0;v<menus[j].length;v++){
   const len=menus[i][u]+menus[j][v]+j-i;checks++;assert(!isPower(len),"dyadic in real parallel-bundle model");
  }
  models.push({h,Q,g,vertices,armPaths:menus.reduce((n,m)=>n+m.length,0)});
 }
}
console.log(JSON.stringify({referencePathCountercontrols:{models,checkedCycleChoices:checks}}));
