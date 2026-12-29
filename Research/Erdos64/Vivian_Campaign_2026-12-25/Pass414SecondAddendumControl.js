// Exact independent controls for the exterior path hitting lemma.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let seed=414002;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8};
 let trials=0,paths=0;
 for(let t=0;t<2500;t++){
  const n=1+rand()%9,p=Array(n).fill(-1),depth=Array(n).fill(0),ancestor=Array(n).fill(0);
  for(let v=0;v<n;v++){if(v&&rand()%4){p[v]=rand()%v;depth[v]=depth[p[v]]+1}ancestor[v]=(1<<v)|(p[v]<0?0:ancestor[p[v]])}
  const all=[];
  for(let u=0;u<n;u++)for(let v=u;v<n;v++){
   if(rand()%3)continue;
   const common=ancestor[u]&ancestor[v];if(!common)continue;
   const a=31-Math.clz32(common),mask=(ancestor[u]^ancestor[v])|(1<<a);all.push({a,mask});
  }
  let rem=all.slice(),hit=0,used=0,k=0;
  while(rem.length){rem.sort((a,b)=>depth[b.a]-depth[a.a]);const z=rem[0];assert(!(used&z.mask),"greedy overlap");used|=z.mask;hit|=1<<z.a;k++;rem=rem.filter(x=>!(x.mask&(1<<z.a)))}
  assert(all.every(x=>x.mask&hit),"not a hitting set");
  const pop=x=>{let count=0;while(x){x&=x-1;count++}return count};
  let min=n;
  for(let mask=0;mask<(1<<n);mask++)if(pop(mask)<min&&all.every(x=>x.mask&mask))min=pop(mask);
  const dp=Array(1<<n).fill(-100);dp[0]=0;
  for(let mask=0;mask<(1<<n);mask++)if(dp[mask]>=0)for(const x of all)if(!(mask&x.mask))dp[mask|x.mask]=Math.max(dp[mask|x.mask],dp[mask]+1);
  assert(k===min&&k===Math.max(...dp),"packing/hitting mismatch");paths+=all.length;trials++;
 }
 return {trials,paths,scope:"Synthetic forest-path packing/hitting test only."}
}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
