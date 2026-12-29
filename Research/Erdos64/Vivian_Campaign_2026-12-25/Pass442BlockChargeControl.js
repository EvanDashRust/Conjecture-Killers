// Pass442BlockChargeControl.js
// Independent finite block-tree and omission-price arithmetic, not a marked-law proof.
const assert=(b,s)=>{if(!b)throw Error(s)};
let stats={graphs:0,qualifying:0,blocks:0,nonbridge:0,blockChargeTests:0,termChargeTests:0};
function blocks(n,E){
 let A=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++){let [u,v]=E[i];A[u].push([v,i]);A[v].push([u,i])}
 let t=0,disc=Array(n).fill(-1),low=Array(n).fill(-1),stack=[],B=[];
 function dfs(u,pe){disc[u]=low[u]=t++;for(let [v,id] of A[u])if(id!==pe){
  if(disc[v]<0){stack.push(id);dfs(v,id);low[u]=Math.min(low[u],low[v]);if(low[v]>=disc[u]){let es=[],e;do{e=stack.pop();es.push(e)}while(e!==id);B.push(es)}}else if(disc[v]<disc[u]){stack.push(id);low[u]=Math.min(low[u],disc[v])}
 }}
 for(let i=0;i<n;i++)if(disc[i]<0){dfs(i,-1);assert(!stack.length,"residual edge stack")}
 return {A,B}
}
for(let n=1;n<=6;n++){
 let list=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)list.push([i,j]);
 for(let mask=0;mask<(1<<list.length);mask++){
 let E=list.filter((_,j)=>mask&(1<<j)),{A,B}=blocks(n,E);stats.graphs++;
 let membership=Array(n).fill(0),sites=[],degrees=[];let ok=true;
 for(let b of B){let d=new Map;for(let id of b)for(let v of E[id])d.set(v,(d.get(v)||0)+1);let V=[...d.keys()];if(b.length>1&&V.filter(v=>d.get(v)===2).length<3)ok=false;for(let v of V)membership[v]++;sites.push(V);degrees.push(d)}
 if(!ok)continue;
 stats.qualifying++;stats.blocks+=B.length;
 let deg=A.map(x=>x.length),bd=deg.filter(x=>x<=2).length,b0=0,leaves=0,charged=0,unmarked=0,bridge=0;
 for(let j=0;j<B.length;j++){
  let V=sites[j],art=V.filter(v=>membership[v]>1).length;
  if(art<=1)leaves++;
  if(B[j].length===1){bridge++;continue}
  b0++;
  if(V.some(v=>membership[v]===1&&degrees[j].get(v)===2))charged++;
  else{assert(art>=3,"uncharged block lacks branching");unmarked++}
 }
 assert(leaves<=bd,"leaf blocks not uniquely chargeable");
 assert(charged<=bd&&unmarked<=leaves&&b0<=2*bd,"nonbridge charge");
 let art2Bridge=0,art2Block=0,artBranch=0;
 for(let i=0;i<n;i++)if(membership[i]>=2){if(membership[i]>=3)artBranch++;
 else if(deg[i]===2)art2Bridge++;
 else art2Block++}
 assert(artBranch<=leaves&&art2Bridge<=bd&&art2Block<=n*b0,"articulation count");
 assert(n<= (8*n*n+8)*(bd),"coarse block order charge");
 stats.nonbridge+=b0;stats.blockChargeTests++;
 }
}
// Signed cost arithmetic: two sufficiently large arm maxima, fixed circumference and short rail length.
for(let L=4;L<=30;L++)for(let k=1;k<=20;k++){
 let C=20,c=0.1,p=Math.ceil((C*L*Math.log2(2*L)+k+4)/c);
 let e=Math.floor(c*p-C*L*Math.log2(2*L)),lo1=7,lo2=8,hi1=2*lo1+e,hi2=2*lo2+e;
 let lo=lo1+lo2+k,hi=hi1+hi2+k,D=4;while(D<lo)D*=2;
 assert(D<=hi&&e>=k,"large price fails pair hit");stats.termChargeTests++;
}
stats.status="passed";stats.scope="All labeled simple graphs through six vertices satisfying the block hypothesis; arithmetic for complete large-arm pair interval. No compactness or global proof check.";if(typeof console!=="undefined")console.log(JSON.stringify(stats,null,2));stats;