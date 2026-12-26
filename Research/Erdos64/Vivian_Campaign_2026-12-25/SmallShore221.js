// Pass 221: finite controls for socket-free shores and bipartite copy parity.
function run(){
 const n=5, all=(1<<n)-1,pairs=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)pairs.push([u,v]);
 const pop=x=>x.toString(2).replace(/0/g,"").length;
 const adjOf=(m,es)=>{const a=Array(m).fill(0);for(let [u,v] of es){a[u]|=1<<v;a[v]|=1<<u;}return a;};
 function parts(adj,S){let out=[];while(S){let x=S&-S,front=x;while(front){let g=0;for(let i=0;i<adj.length;i++)if(front>>i&1)g|=adj[i];front=g&S&~x;x|=front;}out.push(x);S&=~x;}return out;}
 function boundary(adj,U){let N=0;for(let i=0;i<adj.length;i++)if(U>>i&1)N|=adj[i];return N&~U;}
 function three(adj,mask){if(pop(mask)<4)return false;for(let S=mask;;S=(S-1)&mask){if(pop(S)<=2&&parts(adj,mask&~S).length>1)return false;if(!S)break;}return true;}
 const stats={graphs:0,markedCases:0,skippedBoundaryOne:0,smallCapChecks:0,augmentationChecks:0,pruneChecks:0,bipartiteCopies:0,crossCycles:0};
 for(let m=0;m<1<<pairs.length;m++){
  const es=pairs.filter((_,i)=>m>>i&1),adj=adjOf(n,es);stats.graphs++;
  for(let P=1;P<=all;P++){
   stats.markedCases++;
   let U=0,invalid=false;
   for(let S=0;S<=all;S++)if(pop(S)<=2)for(let C of parts(adj,all&~S))if(!(C&P)){
    if(pop(boundary(adj,C))!==2){invalid=true;continue;}
    if(!U||pop(C)<pop(U))U=C;
   }
   if(invalid){stats.skippedBoundaryOne++;continue;}
   if(U){const N=boundary(adj,U),p=31-Math.clz32(N&-N),q=31-Math.clz32(N&~(N&-N));let cap=adj.slice();cap[p]|=1<<q;cap[q]|=1<<p;if(pop(U|N)>=4){stats.smallCapChecks++;if(!three(cap,U|N))throw Error("minimal cap not 3connected");}
    if([...Array(n).keys()].every(v=>!(U>>v&1)||pop(adj[v])>=3)){
      let K=U|N;while(true){let z=-1;for(let v=0;v<n;v++)if(K>>v&1&&pop(adj[v]&K)<2){z=v;break;}if(z<0)break;K&=~(1<<z);}
      stats.pruneChecks++;if(!K||[...Array(n).keys()].filter(v=>(K>>v&1)&&pop(adj[v]&K)<3).length>2)throw Error("pruning");
    }
   }else{
    let aug=es.slice();for(let a=n;a<n+3;a++){for(let b=a+1;b<n+3;b++)aug.push([a,b]);for(let p=0;p<n;p++)if(P>>p&1)aug.push([a,p]);}
    stats.augmentationChecks++;if(!three(adjOf(n+3,aug),(1<<(n+3))-1))throw Error("augmentation");
   }
  }
  // Test the parity of all cross-copy cycles for each bipartite graph and terminals.
  let color=Array(n).fill(-1),bip=true;for(let i=0;i<n;i++)if(color[i]<0){color[i]=0;let q=[i];for(let p=0;p<q.length;p++)for(let v=0;v<n;v++)if(adj[q[p]]>>v&1){if(color[v]<0){color[v]=1-color[q[p]];q.push(v);}else if(color[v]===color[q[p]])bip=false;}}
  if(!bip)continue;
  for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){
   const map=(v,k)=>k&&v!==a?n+v-(v>a?1:0):v;
   const E=[];for(let k=0;k<2;k++)for(let [u,v] of es)E.push([map(u,k),map(v,k)]);
   const z1=map(b,0),z2=map(b,1),A=adjOf(2*n-1,E);
   // Every path between the two edge endpoints avoiding the new edge closes an odd cycle.
   let count=0;function dfs(u,seen,len){if(u===z2){count++;if((len+1)%2!==1)throw Error("cross cycle parity");return;}for(let v=0;v<A.length;v++)if(A[u]>>v&1&&!(seen>>v&1))dfs(v,seen|1<<v,len+1);}
   dfs(z1,1<<z1,0);stats.bipartiteCopies++;stats.crossCycles+=count;
  }
 }
 return stats;
}
if(typeof module!=="undefined"&&module.exports)console.log(JSON.stringify(run(),null,2));