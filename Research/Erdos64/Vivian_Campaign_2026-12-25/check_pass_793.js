// Pass 793: exact finite parent-tree profile obstruction, no graph-order census.
// 3 root branches, each three binary levels underneath them.  Leaves numbered 0..23,
// actual template vertex IDs 22..45.  All path masks include both endpoints.
function assert(x,m){if(!x)throw Error(m);}
let P=Array.from({length:24},(_,a)=>Array.from({length:24},(_,b)=>{
 let lineage=v=>[0,1+(v>>3),4+(v>>2),10+(v>>1),22+v];
 let A=lineage(a),B=lineage(b),k=0;while(k<4&&A[k+1]===B[k+1])k++;
 let seq=A.slice(k).reverse().concat(B.slice(k+1));
 return {l:seq.length-1,m:seq.reduce((m,v)=>m|(1n<<BigInt(v)),0n),seq};
}));
function power(x){return x===4||x===8||x===16;}
let profiles=[];for(let a=0;a<24;a++)for(let b=a+1;b<24;b++)for(let c=b+1;c<24;c++){
 let v=[a,b,c];if(v.some((x,i)=>v.slice(i+1).some(y=>power(P[x][y].l+2))))continue;
 profiles.push(v);
}
let byType=[0,0];for(let p of profiles)byType[new Set(p.map(x=>x>>3)).size===3?0:1]++;
assert(profiles.length===896&&byType[0]===512&&byType[1]===384,"profile counts");
function compatible(a,b){
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let k=0;k<3;k++)for(let l=k+1;l<3;l++)for(let flip=0;flip<2;flip++){
  let p=P[a[i]][b[flip?l:k]],q=P[a[j]][b[flip?k:l]];
  if(power(p.l+q.l+4)&&!(p.m&q.m))return false;
 }return true;
}
let adj=profiles.map(()=>new Set()),edges=0;
for(let i=0;i<profiles.length;i++)for(let j=i+1;j<profiles.length;j++)if(compatible(profiles[i],profiles[j])){adj[i].add(j);adj[j].add(i);edges++;}
let cache=new Map();
function triple(a,b,c){
 let key=[a,b,c].sort((x,y)=>x-y).join();if(cache.has(key))return cache.get(key);
 let A=profiles[a],B=profiles[b],C=profiles[c];
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j)
 for(let k=0;k<3;k++)for(let l=0;l<3;l++)if(k!==l){
  let p=P[A[j]][B[k]];
  for(let m=0;m<3;m++)for(let n=0;n<3;n++)if(m!==n){
   let q=P[B[l]][C[m]],r=P[C[n]][A[i]],len=6+p.l+q.l+r.l;
   if(power(len)&&!(p.m&q.m)&&!(p.m&r.m)&&!(q.m&r.m)){
    let witness={len,stars:[A,B,C],paths:[p.seq,q.seq,r.seq]};
    cache.set(key,witness);return witness;
   }
  }
 }cache.set(key,null);return null;
}
let stats={profiles:profiles.length,byType,compatibleEdges:edges,rootSeeds:[],twoBranch:null},example=null;
function enumeration(rep,twoBranch){
 let seed=profiles.findIndex(v=>v.join()===rep),counts=Array(7).fill(0),bad5=0,good5=0;
 assert(seed>=0,"seed");
 function dfs(clique,c){
  counts[clique.length]++;
  if(clique.length===5){
   let hit=null;
   outer:for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)for(let k=j+1;k<5;k++){
    hit=triple(clique[i],clique[j],clique[k]);if(hit)break outer;
   }
   if(hit){bad5++;assert(hit.len===16,"expected all witnesses C16");if(!example)example={five:clique.map(x=>profiles[x]),witness:hit};}
   else good5++;
   return;
  }
  for(let i=0;i<c.length;i++){let v=c[i];dfs([...clique,v],c.slice(i+1).filter(x=>adj[v].has(x)));}
 }
 let candidates=[...adj[seed]].filter(v=>!twoBranch||profiles[v][2]<16).sort((a,b)=>a-b);
 dfs([seed],candidates);
 return {seed:rep,candidates:candidates.length,counts,bad5,good5};
}
stats.rootSeeds.push(enumeration("0,8,16",false),enumeration("0,2,8",false));
stats.twoBranch=enumeration("0,2,8",true);
assert(stats.rootSeeds.every(x=>x.good5===0)&&stats.twoBranch.counts[3]===0,"maximal banks");
assert(edges===69120&&stats.rootSeeds[1].bad5===20480,"exact replay tally");
stats.tripleCache=cache.size;
console.log(JSON.stringify(stats,null,2));
console.log("Example literal witness:",JSON.stringify(example));

