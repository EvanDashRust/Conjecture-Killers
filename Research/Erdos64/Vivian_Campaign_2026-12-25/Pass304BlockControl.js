// Exhaustive small-graph and explicit unbounded-family controls.
function run(){
  const assert=(v,m)=>{if(!v)throw Error(m)};
  let counts={labeledBiconnected:0,rootTests:0,throughTests:0,rigidPairs:0,rigidNonbipartite:0,thetaCases:0,thetaMaxOrder:0};
  function analyze(n,edges,theta=false){
    let a=Array.from({length:n},()=>[]);
    for(let [u,v] of edges){a[u].push(v);a[v].push(u)}
    if(a.some(x=>x.length<2))return;
    for(let ban=0;ban<n;ban++){let seen=new Set([ban]),q=[ban===0?1:0];seen.add(q[0]);for(let i=0;i<q.length;i++)for(let v of a[q[i]])if(!seen.has(v)){seen.add(v);q.push(v)}if(seen.size!==n)return}
    if(!theta)counts.labeledBiconnected++;else {counts.thetaCases++;counts.thetaMaxOrder=Math.max(counts.thetaMaxOrder,n)}
    let circ=0, min=Array.from({length:n},()=>Array(n).fill(Infinity)), max=Array.from({length:n},()=>Array(n).fill(-1));
    let lens=Array.from({length:n},()=>Array.from({length:n},()=>new Set()));
    let via=Array.from({length:n},()=>Array.from({length:n},()=>Array(n).fill(Infinity)));
    let seen=new Uint8Array(n),p=[];
    function dfs(s,u,d){lens[s][u].add(d);min[s][u]=Math.min(min[s][u],d);max[s][u]=Math.max(max[s][u],d);for(let v of p)via[s][u][v]=Math.min(via[s][u][v],d);
      for(let v of a[u])if(v===s&&d>=2)circ=Math.max(circ,d+1);else if(!seen[v]){seen[v]=1;p.push(v);dfs(s,v,d+1);p.pop();seen[v]=0}}
    for(let s=0;s<n;s++){seen[s]=1;p=[s];dfs(s,s,0);seen[s]=0}
    for(let s=0;s<n;s++){counts.rootTests++;let r=0;
      for(let u=0;u<n;u++)if(s!==u){assert(min[s][u]<=circ/2,"distance");
        for(let v=0;v<n;v++)if(s!==v&&u!==v){counts.throughTests++;assert(via[s][u][v]<=2*circ-1,"fan bound")}
        let boundedRigid=![...lens[s][u]].some(d=>d>min[s][u]&&d<=2*circ);
        if(boundedRigid){r++;counts.rigidPairs++;for(let v=0;v<n;v++)assert(min[s][v]+min[v][u]===min[s][u],"layer membership");
          assert(edges.every(([v,w])=>Math.abs(min[s][v]-min[s][w])===1),"bipartite layers");}
        if(max[s][u]===min[s][u])assert(boundedRigid,"false variation test");
      }assert(r<=1,"two bounded rigid outlets");
    }
    if(theta){assert(circ===6,"theta circumference");assert(min[0][1]===3&&max[0][1]===3,"theta rigidity")}
  }
  for(let n=3;n<=6;n++){
    let pairs=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)pairs.push([u,v]);
    for(let m=0;m<2**pairs.length;m++)analyze(n,pairs.filter((e,i)=>m&(1<<i)));
  }
  for(let r of [2,3,4,8,16,32]){let e=[];for(let i=0;i<r;i++)e.push([0,2+2*i],[2+2*i,3+2*i],[3+2*i,1]);analyze(2+2*r,e,true)}
  return counts;
}
console.log(JSON.stringify(run()));
