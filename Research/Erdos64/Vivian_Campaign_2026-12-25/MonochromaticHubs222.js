// Pass 222: literal controls for leaf marks, same-color folds, and projection accounting.
function run(n=5){
 const all=(1<<n)-1,pairs=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)pairs.push([u,v]);
 const pop=x=>x.toString(2).replace(/0/g,"").length;
 function parts(adj,S){let a=[];while(S){let x=S&-S,f=x;while(f){let g=0;for(let i=0;i<adj.length;i++)if(f>>i&1)g|=adj[i];f=g&S&~x;x|=f;}a.push(x);S&=~x;}return a;}
 function boundary(adj,U,F){let x=0;for(let i=0;i<adj.length;i++)if(U>>i&1)x|=adj[i];return x&F&~U;}
 function bicon(adj,S){if(pop(S)<2||parts(adj,S).length!==1)return false;for(let x=0;x<adj.length;x++)if(S>>x&1&&parts(adj,S&~(1<<x)).length>1)return false;return true;}
 const stats={graphs:0,initialMarks:0,componentMarks:0,leafMarks:0,leafBodyChecks:0,boundaryChecks:0,bipartiteGraphs:0,hubChoices:0,folds:0,duplicates:0,liftedDyadics:0};
 for(let m=0;m<1<<pairs.length;m++){
  const adj=Array(n).fill(0);for(let k=0;k<pairs.length;k++)if(m>>k&1){let [u,v]=pairs[k];adj[u]|=1<<v;adj[v]|=1<<u;}stats.graphs++;
  function shape(F){
   const comps=parts(adj,F),info=[];for(let K of comps){
    let cuts=0;for(let v=0;v<n;v++)if(K>>v&1&&parts(adj,K&~(1<<v)).length>1)cuts|=1<<v;
    if(!cuts){info.push({K,cuts,leaves:[]});continue;}
    const candidates=[];for(let S=K;S;S=(S-1)&K)if(bicon(adj,S))candidates.push(S);
    const blocks=candidates.filter(B=>!candidates.some(D=>B!==D&&(B&D)===B));
    const leaves=[];for(let B of blocks)if(pop(B&cuts)===1){const U=B&~cuts,x=B&cuts;if(boundary(adj,U,F)!==x)throw Error("leaf outside wrong");leaves.push({U,x});stats.leafBodyChecks++;}
    for(let i=0;i<leaves.length;i++)for(let j=i+1;j<leaves.length;j++)if((leaves[i].U&leaves[j].U)||(leaves[i].U&leaves[j].x))throw Error("nonprivate leaf");
    const jointCounts=new Map();for(const b of leaves){jointCounts.set(b.x,1+(jointCounts.get(b.x)||0));}for(const [x,k] of jointCounts){const v=31-Math.clz32(x);if(k>pop(adj[v]&F))throw Error("joint multiplicity");}
    info.push({K,cuts,leaves});
   }return info;
  }
  const info=shape(all);
  for(let P=0;P<=all;P++){stats.initialMarks++;let Z=P;
   for(const {K,cuts,leaves} of info){if(!cuts){while(pop(K&Z)<Math.min(2,pop(K))){Z|=(K&~Z)&-(K&~Z);stats.componentMarks++;}}
    else for(const {U} of leaves)if(!(U&Z)){Z|=U&-U;stats.leafMarks++;}}
   for(let W=all&~Z;W;W=(W-1)&(all&~Z)){stats.boundaryChecks++;if(pop(boundary(adj,W,all))<2)throw Error("T2 fails");}
  }
  // Only bipartite square-free graphs, all independent same-color hub choices per coloring.
  let color=Array(n).fill(-1),ok=true;for(let u=0;u<n;u++)if(color[u]<0){color[u]=0;let q=[u];for(let i=0;i<q.length;i++)for(let v=0;v<n;v++)if(adj[q[i]]>>v&1){if(color[v]<0){color[v]=1-color[q[i]];q.push(v);}else if(color[v]===color[q[i]])ok=false;}}
  if(!ok||pairs.some(([u,v])=>pop(adj[u]&adj[v])>1))continue;stats.bipartiteGraphs++;
  for(let Y=1;Y<all;Y++){const y0=31-Math.clz32(Y&-Y);if([...Array(n).keys()].some(u=>(Y>>u&1)&&color[u]!==color[y0]))continue;stats.hubChoices++;
   const F=all&~Y,blocks=shape(F);for(const b of blocks)for(const {U,x} of (b.cuts?b.leaves:[{U:b.K,x:0}])){
    const K=U|x,fold=Array(n+1).fill(0),labels=new Map();let dup=false,used=false;
    for(let v=0;v<n;v++)if(K>>v&1){fold[v]|=adj[v]&K;if(U>>v&1){let N=adj[v]&Y;if(pop(N)>1){dup=true;if(pop(N)<2)throw Error("false duplicate");}if(N){used=true;labels.set(v,31-Math.clz32(N&-N));fold[v]|=1<<n;fold[n]|=1<<v;}}}
    if(dup){stats.duplicates++;continue;}if(!used)continue;stats.folds++;
    function dfs(u,seen,p){for(let v=0;v<=n;v++)if(fold[u]>>v&1){if(v===n&&p.length>=4&&(p.length&(p.length-1))===0){let a=labels.get(p[1]),b=labels.get(u);if(a===undefined||b===undefined||a===b)throw Error("false distinct labels");stats.liftedDyadics++;}else if(!(seen>>v&1))dfs(v,seen|1<<v,[...p,v]);}}
    dfs(n,1<<n,[n]);
   }
  }
 }
 return stats;
}
function fixture(){
 // 6-cycle with two private same-color hub contacts at vertices 1 and 3.
 // Two additional physical labels 6,7; folded apex 8.
 const edges=[[0,1],[1,2],[2,3],[3,4],[4,5],[5,0],[6,1],[7,3]],adj=Array.from({length:9},()=>new Set());
 for(const [u,v] of edges){adj[u].add(v);adj[v].add(u);}
 const folded=[[0,1],[1,2],[2,3],[3,4],[4,5],[5,0],[8,1],[8,3]],f=Array.from({length:9},()=>new Set());for(const [u,v] of folded){f[u].add(v);f[v].add(u);}
 const cyc=[8,1,2,3,8],lift=[6,1,2,3,7];
 for(let j=1;j<cyc.length;j++)if(!f[cyc[j-1]].has(cyc[j]))throw Error("fixture fold");
 for(let j=1;j<lift.length;j++)if(!adj[lift[j-1]].has(lift[j]))throw Error("fixture opening");
 return {cycle:cyc,physicalOpening:lift};
}
if(typeof module!=="undefined"&&module.exports)console.log(JSON.stringify({enumerations:[run(5),run(6)],fixture:fixture()},null,2));