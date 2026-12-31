function run(r,maxP,nodeLimit){
 let adj=[],lev=[],counts=Array(maxP+1).fill(0),nodes=0,stop=false,witness=null,largest=0;
 let add=(h)=>{let v=lev.length;lev.push(h);adj.push([]);return v},edge=(a,b)=>{adj[a].push(b);adj[b].push(a)},unedge=(a,b)=>{if(adj[a].pop()!==b||adj[b].pop()!==a)throw Error("stack")}
 let root=add(r),last=root;for(let h=r-1;h>=0;h--){let v=add(h);edge(last,v);last=v}
 let leaves=[last],maxD=64;
 function visit(prev,p){
  if(stop)return;if(++nodes>nodeLimit){stop=true;return}counts[p]++;if(p>largest){largest=p;witness={lev:lev.slice(),edges:adj.flatMap((a,u)=>a.filter(v=>u<v).map(v=>[u,v])),leaves:leaves.slice()}}
  if(p===maxP)return;
  let valid=lev.map(x=>x>0),remaining=valid.filter(Boolean).length,seen=new Uint8Array(lev.length);seen[prev]=1;
  function scan(u,len){if(valid[u]&&[4,8,16,32,64].includes(len+lev[u]+1)){valid[u]=false;remaining--}if(len>=maxD-2||!remaining)return;
   for(const v of adj[u])if(!seen[v]){seen[v]=1;scan(v,len+1);seen[v]=0;if(!remaining)break}}
  scan(prev,0);
  let n0=lev.length;
  for(let a=0;a<n0&&!stop;a++)if(valid[a]){
   let v=a;for(let h=lev[a]-1;h>=0;h--){let u=add(h);edge(v,u);v=u}edge(prev,v);leaves.push(v);visit(v,p+1);leaves.pop();unedge(prev,v);
   while(lev.length>n0){let u=lev.length-1,pr=adj[u][0];unedge(pr,u);adj.pop();lev.pop()}
  }
 }
 visit(last,1);return{r,largest,nodes,stop,counts,witness}
}
for(let r=2;r<=6;r++){let limit=r===6?18:16,u=run(r,limit,100000);if(u.stop||u.counts[limit])throw Error("incomplete row "+r);console.log(JSON.stringify({r,largest:u.largest,nodes:u.nodes,counts:u.counts}));if(r===6)console.log(JSON.stringify({witness:u.witness}))}
