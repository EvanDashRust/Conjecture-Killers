// Pass 220: literal finite check of terminal incidence splitting and return edges.
function run(){
 let graphs=0,terminalSets=0,paths=0,loops=0,coreEdges=0,markedPaths=0,cutChecks=0;
 const n=5,all=(1<<n)-1,pairs=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)pairs.push([u,v]);
 const key=p=>{const a=p.join(","),b=p.slice().reverse().join(",");return a<b?a:b;};
 for(let mask=0;mask<1<<pairs.length;mask++){
  const adj=Array.from({length:n},()=>[]);for(let k=0;k<pairs.length;k++)if(mask>>k&1){let [u,v]=pairs[k];adj[u].push(v);adj[v].push(u);}graphs++;
  for(let T=1;T<all;T++){
   if(T.toString(2).replace(/0/g,"").length<2)continue;terminalSets++;
   const truth=new Map(),same=new Map(),edgeSet=new Set();let core=T;
   function dfs(a,u,seen,p){
    for(let v of adj[u]){
     if(T>>v&1){
      if(v===a){if(p.length>=3){let q=[...p,a];same.set(key(q),q);}}
      else {let q=[...p,v];truth.set(key(q),q);for(let x of q)core|=1<<x;for(let i=1;i<q.length;i++)edgeSet.add(key([q[i-1],q[i]]));}
     }else if(!(seen>>v&1))dfs(a,v,seen|(1<<v),[...p,v]);
    }
   }
   for(let a=0;a<n;a++)if(T>>a&1)dfs(a,a,1<<a,[a]);
   for(let [u,v] of pairs)if((core>>u&1)&&(core>>v&1)&&adj[u].includes(v)){coreEdges++;if(!edgeSet.has(key([u,v])))throw Error("induced core edge misses return");}
   // Keep nonterminals, replace each terminal-to-interior incidence by one leaf, optionally
   // subdivided by a marked vertex. Choose the mark by a fixed deterministic rule.
   let clone=Array.from({length:n},()=>[]),meaning=Array.from({length:n},(_,i)=>({kind:"ordinary",v:i})),leaves=[],marks=new Set();
   function add(u,v){clone[u].push(v);clone[v].push(u);}
   function newNode(obj){const i=clone.length;clone.push([]);meaning.push(obj);return i;}
   for(let a=0;a<n;a++)if(T>>a&1)for(let u of adj[a])if(!(T>>u&1)){
    const l=newNode({kind:"leaf",a,u});leaves.push(l);
    if((a+u)%3===0){const s=newNode({kind:"marker",a,u});marks.add(s);add(l,s);add(s,u);}else add(l,u);
   }
   for(let [u,v] of pairs)if(!(T>>u&1)&&!(T>>v&1)&&adj[u].includes(v))add(u,v);
   let found=new Set(),fp=[];
   for(let l of leaves){
    function go(u,seen,p){for(let v of clone[u])if(!seen.has(v)){
     const q=[...p,v];if(meaning[v].kind==="leaf"){
      const lift=q.filter(z=>meaning[z].kind!=="marker").map(z=>meaning[z].kind==="leaf"?meaning[z].a:z);
      if(meaning[l].a===meaning[v].a){if(lift.length<4||!same.has(key(lift)))throw Error("false loop");loops++;}
      else {if(!truth.has(key(lift)))throw Error("false return");paths++;}
      if(q.some(z=>marks.has(z)))markedPaths++;
      found.add(key(lift));fp.push({q,lift});
     }else{const x=new Set(seen);x.add(v);go(v,x,q);}
    }}
    go(l,new Set([l]),[l]);
   }
   for(let [k,p] of truth)if(p.length>2&&!found.has(k))throw Error("missing true return");
   for(let [k] of same)if(!found.has(k))throw Error("missing rooted cycle");
   // Each auxiliary deletion translates to one off-terminal vertex, and a surviving real return lifts.
   const active=meaning.map((x,i)=>i).filter(i=>i>=n||!(T>>i&1));
   for(let z of active){const d=meaning[z].kind==="ordinary"?z:meaning[z].u;for(let p of fp)if(!p.lift.includes(d)){cutChecks++;if(p.q.includes(z))throw Error("bad cut translation");}}
  }
 }
 return {graphs,terminalSets,coreEdges,orientedClonedReturns:paths,orientedClonedCycles:loops,markedPaths,cutChecks};
}
if(typeof module!=="undefined"&&module.exports)console.log(JSON.stringify(run(),null,2));