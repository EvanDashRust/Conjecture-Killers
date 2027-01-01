// Pass 782: exact geometry fixtures (not dyadic-free graph census).
const assert=(b,m)=>{if(!b)throw Error(m)};
let seed=0x641982,rand=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/2**32};
let pairChecks=0,domEdges=0,mergeChecks=0,armChecks=0,freePath=0,cyclic=0;
for(let z=0;z<2500;z++){
 let n=5+Math.floor(rand()*10),adj=Array.from({length:n},()=>new Set());
 let add=(a,b)=>{adj[a].add(b);adj[b].add(a)};
 for(let v=1;v<n;v++)add(v,Math.floor(rand()*v));
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rand()<0.13)add(a,b);
 let depth=Array(n).fill(-1),order=[0];depth[0]=0;
 for(let i=0;i<order.length;i++)for(let y of adj[order[i]])if(depth[y]<0){depth[y]=depth[order[i]]+1;order.push(y)}
 let parents=adj.map((a,v)=>[...a].filter(u=>depth[u]===depth[v]-1));
 let dom=Array(n),paths=Array(n),first=Array(n);dom[0]=new Set([0]);paths[0]=[[0]];first[0]=0;
 for(let v of order.slice(1)){
   let c=new Set(dom[parents[v][0]]);
   for(let u of parents[v])for(let w of c)if(!dom[u].has(w))c.delete(w);
   c.add(v);dom[v]=c;
   first[v]=[...c].filter(w=>w!==0).sort((a,b)=>depth[a]-depth[b])[0];
   paths[v]=parents[v].flatMap(u=>paths[u].map(p=>[v,...p]));
   for(let p of paths[v])for(let w of c)assert(p.includes(w),"dominator intersection");
   if(depth[v]>=2){
     const free=dom[v].size===2,merge=new Set(parents[v].map(u=>first[u])).size>1;
     assert(free===merge,"free iff parent groups merge");mergeChecks++;
   }
 }
 for(let v=1;v<n;v++)for(let u of parents[v])for(let w of dom[v])if(w!==v){
   assert(dom[u].has(w),"inward branch closure");domEdges++;
 }
 for(let u=1;u<n;u++)for(let v=u+1;v<n;v++){
   if(depth[u]!==depth[v])continue;
   let a=[...dom[u]].filter(w=>dom[v].has(w)).sort((x,y)=>depth[y]-depth[x])[0];
   let pu=paths[u].map(p=>p.slice(0,p.indexOf(a)+1)),pv=paths[v].map(p=>p.slice(0,p.indexOf(a)+1));
   assert(pu.some(x=>pv.some(y=>x.filter(w=>w!==a).every(w=>!y.includes(w)))),"Menger disjoint geodesics");
   for(let x of [...pu,...pv])for(let w of x){
     assert(dom[w].has(a),"geodesic prefix within dominator subtree");armChecks++;
   }
   pairChecks++;
 }
}
for(let i=0;i<10000;i++){
 let F=new Set(),B=3+Math.floor(rand()*30);
 for(let j=0;j<100;j++)if(rand()<0.13)F.add(j+B);
 if(!F.size)continue;
 let E=new Set([-B,B,-1,1]);
 let sum=new Set([...F].flatMap(f=>[...E].map(e=>f+e)));
 assert(sum.size>=F.size+E.size-1,"integer sumset bound");freePath++;
}
for(let m=5;m<=19;m+=2){
 let E=[1,m-1,2,m-2];
 for(let mask=1;mask<(1<<m);mask++){
   let forbidden=false,sum=0,f=0;
   for(let i=0;i<m;i++)if(mask>>i&1){
     f++;for(let a of E){let j=(i+a)%m;if(mask>>j&1){forbidden=true;break}sum|=1<<j}
     if(forbidden)break;
   }
   if(forbidden)continue;
   let q=0;for(let k=0;k<m;k++)q+=sum>>k&1;
   assert(q>=f+2&&q>=4,"cyclic outward toll two shifts");
   cyclic++;
 }
}
console.log("Dominator pair disjoint geodesic tests:",pairChecks);
console.log("Dominator subtree geodesic prefix tests:",armChecks);
console.log("Inward closure checks:",domEdges);
console.log("Root-free parent-group merge equivalences:",mergeChecks);
console.log("Integer sumset tests:",freePath);
console.log("Small odd cyclic independent shift-set tests:",cyclic);
