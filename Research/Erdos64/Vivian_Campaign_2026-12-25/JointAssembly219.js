// Pass 219: independent literal tree assembly at a linked core joint.
function audit(){
 const defs=[[3,[]],[2,[1]],[1,[2]],[0,[3,1]],[0,[3,2]],[0,[4,1]],[0,[5,1]],[1,[5]],[1,[6]],[1,[7]],[2,[8]],[1,[11]],[0,[12,3]],[0,[13,1]],[1,[14]]];
 const F=new Set([2,6,14]),stats={shapeChecks:0,rootCases:0,accepted:0,maxFailed:0,maxLost:0,byLost:{},directPairs:[],pairs:[],triples:[],maxExamples:[]};
 function nodeTree(ids,d,w){
  const adj=[[]],marks=[2*d+w],roots=[];
  function add(id,p){const u=adj.length;let [bits,cs]=defs[id-1];adj.push([p]);adj[p].push(u);marks.push(bits);for(let c of cs)add(c,u);return u;}
  for(let id of ids)roots.push(add(id,0));return {adj,marks,roots};
 }
 function valid({adj,marks},rootWTest){
  for(let u=0;u<adj.length;u++)if(marks[u]&2){let q=[u],dist=Array(adj.length).fill(-1);dist[u]=0;for(let h=0;h<q.length;h++)for(let v of adj[q[h]])if(dist[v]<0){dist[v]=dist[q[h]]+1;q.push(v);}for(let v=u+1;v<adj.length;v++)if((marks[v]&2)&&F.has(dist[v]))return false;}
  for(let u=1;u<adj.length;u++){let b=marks[u];if(adj[u].length-1+((b>>1)&1)+(b&1)<2)throw Error("invalid actual shape");for(let v of adj[u])if(v!==0&&(b&1)&&(marks[v]&1))throw Error("internal WW");if(adj[u].filter(v=>v!==0&&(marks[v]&1)).length>2)throw Error("internal W degree");}
  if(rootWTest&&(marks[0]&1)&&adj[0].some(v=>marks[v]&1))return false;
  return true;
 }
 for(let i=1;i<=15;i++){let G=nodeTree([i],0,0);if(!valid(G,false))throw Error("shape");stats.shapeChecks++;let q=[1],dist=Array(G.adj.length).fill(-1);dist[1]=0;for(let h=0;h<q.length;h++)for(let v of G.adj[q[h]])if(v!==0&&dist[v]<0){dist[v]=dist[q[h]]+1;q.push(v);}if(!q.some(v=>(G.marks[v]&2)&&[0,2,6].includes(dist[v])))throw Error("branch-cap signature");}
 function visit(ids,last){
   for(let d=0;d<=1;d++)for(let w=0;w<=2;w++){stats.rootCases++;if(!valid(nodeTree(ids,d,w>0?1:0),true))continue;stats.accepted++;const lost=ids.length+d+w;stats.maxFailed=Math.max(stats.maxFailed,ids.length);stats.byLost[lost]=(stats.byLost[lost]??0)+1;if(lost>stats.maxLost){stats.maxLost=lost;stats.maxExamples=[];}if(lost===stats.maxLost)stats.maxExamples.push({ids,d,w});if(w===0){if(ids.length===2&&d===0)stats.pairs.push(ids);if(ids.length===2&&d===1)stats.directPairs.push(ids);if(ids.length===3)stats.triples.push({ids,d});}}
   if(ids.length<3)for(let id=last;id<=15;id++)visit([...ids,id],id);
 }
 visit([],1);
 if(stats.maxLost!==3||stats.maxFailed!==2||stats.triples.length||stats.directPairs.length)throw Error("unexpected joint state");
 return stats;
}
if(typeof module!=="undefined"&&module.exports)console.log(JSON.stringify(audit(),null,2));