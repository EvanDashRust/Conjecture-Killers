// Independent synthetic controls on constructed unit-edge SP networks; not a dyadic-free census.
const result=(function(){
 let seed=581;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};const chk=(v,m)=>{if(!v)throw Error(m)};
 let stats={graphs:0,seriesNodes:0,jointPairs:0,bypassMenus:0,nondirectPowerCases:0,volumeChecks:0,guardedQuads:0,validSeparatedTriples:0,clusterChecks:0,parityBanks:0};
 const powers=Array.from({length:40},(_,i)=>2**i),powerSet=new Set(powers);
 for(let t=0;t<180;t++){
   let adj=[],series=[];
   const node=()=>{adj.push(new Set());return adj.length-1},edge=(x,y)=>{chk(!adj[x].has(y),"duplicate");adj[x].add(y);adj[y].add(x)};
   const rootA=node(),rootB=node(),l=3+rand(9);
   function makeBlock(a,b,d,anc,depth){
      if(d===1){edge(a,b);return}
      chk(d>=3,"square-free block length");
      const r=2+(depth===0?rand(2):0);
      for(let branch=0;branch<r;branch++)makeSeries(a,b,d,anc.concat(d),depth+1);
   }
   function makeSeries(a,b,d,anc,depth){
     let parts=Array(d).fill(1);
     if(d>=5&&depth<=2&&rand(2)===0){
       let size=3+rand(d-4),start=1+rand(d-size-1);parts.splice(start,size,size);
     }
     let v=a,pos=0,joints=[];
     for(let i=0;i<parts.length;i++){let q=i===parts.length-1?b:node();makeBlock(v,q,parts[i],anc,depth);pos+=parts[i];v=q;if(i<parts.length-1)joints.push({v:q,pos})}
     series.push({a,b,d,anc,joints});
   }
   if(t%2===0)makeBlock(rootA,rootB,l,[],0);else makeSeries(rootA,rootB,l,[],0);
   const cache=new Map();
   function menu(a,b) {
     let key=Math.min(a,b)+":"+Math.max(a,b);if(cache.has(key))return cache.get(key);
     const seen=new Set([a]),lens=new Set();let visited=0;
     function dfs(v,depth){if(++visited>1000000)throw Error("enumeration cap");if(v===b){lens.add(depth);return}for(let w of adj[v])if(!seen.has(w)){seen.add(w);dfs(w,depth+1);seen.delete(w)}}
     dfs(a,0);cache.set(key,lens);return lens;
   }
   let paths=menu(rootA,rootB);chk(paths.size===1&&paths.has(l),"root exact");
   stats.graphs++;stats.volumeChecks++;
   chk(adj.length<=4**(l-1)+1,"volume bound");
   for(let s of series){
     stats.seriesNodes++;
     for(let i=0;i<s.joints.length;i++)for(let j=i+1;j<s.joints.length;j++){
       let x=s.joints[i],y=s.joints[j],delta=y.pos-x.pos;
       let pred=new Set([delta,...s.anc.map(d=>2*d-delta)]),actual=menu(x.v,y.v);stats.jointPairs++;
       chk(pred.size===actual.size&&[...pred].every(q=>actual.has(q)),"joint menu");
       if(s.anc.length)stats.bypassMenus++;
       if(!powerSet.has(delta)&&[...actual].some(z=>powerSet.has(z))){
          chk(s.anc.some(d=>powerSet.has(2*d-delta)),"no power ancestor");stats.nondirectPowerCases++;
       }
     }
   }
   // Test random bivalent good-pair groups for the parity conclusion.
   let dist=new Map([[rootA,0]]),queue=[rootA];
   for(let i=0;i<queue.length;i++)for(let u of adj[queue[i]])if(!dist.has(u)){dist.set(u,dist.get(queue[i])+1);queue.push(u)}
   let gates=queue.filter(v=>v!==rootA&&v!==rootB&&adj[v].size===2);
   for(let j=0;j<20;j++){
      if(gates.length<4)break;let pick=[];while(pick.length<4){let v=gates[rand(gates.length)];if(!pick.includes(v))pick.push(v)}
      let good=true;for(let i=0;i<pick.length;i++)for(let j=i+1;j<pick.length;j++)if(![...menu(pick[i],pick[j])].some(p=>powerSet.has(p)))good=false;
      if(good){chk(pick.every(v=>dist.get(v)%2===dist.get(pick[0])%2),"mixed parity bank");stats.parityBanks++}
   }
 }
 for(let t=0;t<100000;t++){
    let E=1+rand(300),a=rand(10000),b=rand(10000),c=rand(10000);
    if(t%4===0){let p=2**(4+rand(13));a=p+(rand(2*E+1)-E);b=p+(rand(2*E+1)-E);c=p+(rand(2*E+1)-E);}
    if(Math.min(a,b,c)<8*E+1)continue;
    stats.guardedQuads++;const near=x=>powers.some(p=>Math.abs(p-x)<=E);
    chk(![a,b,c,a+b,b+c,a+b+c].every(near),"separated quadruple");
    if([a,b,a+b].every(near))stats.validSeparatedTriples++;
 }
 for(let t=0;t<10000;t++){
   let E=1+rand(100),q=8*E+1,p=2**(12+rand(6)),points=[];
   for(let i=0;i<3;i++){let n=1+rand(20);for(let j=0;j<n;j++)points.push(i*p+rand(E+1))}
   points.sort((a,b)=>a-b);let centers=[];
   for(let x of points)if(!centers.some(y=>Math.abs(x-y)<q))centers.push(x);
   chk(centers.length<=3&&points.every(x=>centers.some(y=>Math.abs(x-y)<q)),"cluster");stats.clusterChecks++;
 }
 stats.dfsHosts=0;stats.dfsRepeatedTriples=0;stats.dfsDecoratedTriples=0;stats.dfsFullVertices=0;stats.dfsExceptionChildren=0;
for(let t=0;t<400;t++){
 const adj=[],node=()=>{adj.push(new Set());return adj.length-1},edge=(a,b)=>{adj[a].add(b);adj[b].add(a)};
 const a=node(),b=node();
 for(let k=0;k<4+rand(14);k++){
   let v=a,len=3+rand(4);for(let j=1;j<len;j++){let q=node();edge(v,q);v=q;}edge(v,b);
 }
 // Add dense ears and edges, without assuming these synthetic hosts avoid dyadics.
 for(let i=0;i<10;i++){let u=rand(adj.length),v=rand(adj.length);if(u!==v)edge(u,v);}
 const gates=adj.map((x,i)=>i).filter(v=>adj[v].size===2&&v!==a&&v!==b);
 const exception=gates.length&&rand(2)===0?gates[rand(gates.length)]:-1;
 const exceptions=new Set([a,b,exception]);
 const Fsize=adj.length;
 const y=node(),decs=new Map();
 for(let v of gates)if(v!==exception){
   if(rand(2)===0){edge(v,y);decs.set(v,[])}
   else{let u=Array.from({length:4},node);for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)edge(u[i],u[j]);edge(v,u[0]);edge(y,u[1]);decs.set(v,u)}
 }
 const parent=Array(Fsize).fill(-2),children=Array.from({length:Fsize},()=>[]),sub=Array.from({length:Fsize},()=>[]);
 function dfs(v,p){parent[v]=p;sub[v].push(v);for(let u of adj[v])if(u<Fsize&&parent[u]===-2){children[v].push(u);dfs(u,v);sub[v].push(...sub[u])}}
 dfs(a,-1);chk(parent.every(v=>v!==-2),"DFS disconnected");
 for(let v=0;v<Fsize;v++){
    let anc=new Set();for(let u=v;u!==-1;u=parent[u])anc.add(u);
    let classes=new Map(),bad=0;
    for(let u of children[v]){
      if(sub[u].some(w=>exceptions.has(w))){bad++;stats.dfsExceptionChildren++;continue}
      let S=new Set(),decorated=false,inside=new Set(sub[u]);
      for(let w of sub[u]){
        if(decs.has(w))decorated=true;
        for(let z of adj[w])if(z<Fsize&&!inside.has(z)){chk(anc.has(z),"nonancestor attachment");S.add(z)}
      }
      chk(S.has(v),"no parent attachment");
      let key=[...S].sort((a,b)=>a-b).join(",")+":"+decorated;
      if(!classes.has(key))classes.set(key,[]);classes.get(key).push({u,S,decorated});
    }
    chk(bad<=3,"exception child bound");
    for(let arr of classes.values())for(let k=0;k+2<arr.length;k+=3){
      let chosen=arr.slice(k,k+3),U=new Set(chosen[0].S);
      for(let z of chosen)for(let w of sub[z.u]){U.add(w);if(decs.has(w)){U.add(y);decs.get(w).forEach(q=>U.add(q));}}
      for(let w of U){chk([...adj[w]].filter(z=>U.has(z)).length>=3,"triple degree deficiency");stats.dfsFullVertices++}
      stats.dfsRepeatedTriples++;if(chosen[0].decorated)stats.dfsDecoratedTriples++;
    }
 }
 stats.dfsHosts++;
}
return stats;
})();
console.log(JSON.stringify(result,null,2));
