// Pass 514 finite geometry/accounting checks; the synthetic graphs below
// are not asserted dyadic-free or actual minimal-counterexample supports.
let seed=0x514723ac; function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,s){if(!x)throw Error(s)}
// Abstract block-cut trees with at most four leaf blocks.
let trees=0,maxSpecial=0;
for(let t=0;t<2000;t++){
 let types=[],adj=[];
 function node(type){let u=types.length;types.push(type);adj.push([]);return u}
 function edge(a,b){adj[a].push(b);adj[b].push(a)}
 function leg(a,len){let u=a;for(let k=0;k<len;k++){let v=node(1-types[u]);edge(u,v);u=v}return u}
 let mode=rnd(2),center=node(rnd(2));
 if(mode===0){
   let k=2+rnd(3);for(let j=0;j<k;j++)leg(center,2+2*rnd(5)+types[center]);
 }else{
   let v=leg(center,1+rnd(7));for(let j=0;j<2;j++)leg(center,2+2*rnd(4)+types[center]);for(let j=0;j<2;j++)leg(v,2+2*rnd(4)+types[v])
 }
 let leaves=types.map((_,i)=>i).filter(i=>adj[i].length===1);
 ok(leaves.length<=4&&leaves.every(i=>types[i]===0),"leaf blocks");
 ok(adj.every(A=>A.length<=4),"degree from leaves");
 let contacts=leaves.slice();while(contacts.length<4) contacts.push(rnd(types.length));
 let special=new Set();
 for(let i=0;i<types.length;i++)if(types[i]===0&&adj[i].length!==2)special.add(i);
 for(let x of contacts){if(types[x]===0)special.add(x);else for(let y of adj[x])special.add(y)}
 for(let i=0;i<types.length;i++)if(types[i]===1&&adj[i].length>2)for(let y of adj[i])special.add(y);
 ok(special.size<=40,"special block count");
 for(let i=0;i<types.length;i++)if(types[i]===0&&!special.has(i)){
 ok(adj[i].length===2&&adj[i].every(j=>adj[j].length===2),"ordinary block boundaries");
 ok(!contacts.includes(i)&&adj[i].every(j=>!contacts.includes(j)),"terminal contacts absent");
 }
 maxSpecial=Math.max(maxSpecial,special.size);trees++;
}
// Concrete synthetic parallel branches of K4 minus pole edge. Real leads,
// identifications, bridges, and branch choices are accounted exactly.
let geom=0,layouts=0;
for(let test=0;test<500;test++){
 let n=2,edges=new Map(),records=[],raws=[];
 const fresh=()=>n++, key=(a,b)=>a<b?a+","+b:b+","+a;
 function add(a,b,kind,record=-1){let e=key(a,b);ok(a!==b&&!edges.has(e),"simple support");edges.set(e,{kind,record})}
 function branch(){
  let count=1+rnd(4),first=fresh(),last=first,blocks=[],bridges=[];add(0,first,"lead");
  for(let j=0;j<count;j++){
   let l=last,r=fresh(),a=fresh(),b=fresh(),idx=records.length;
   for(let [u,v] of [[l,a],[l,b],[a,b],[a,r],[b,r]])add(u,v,"raw",idx);
   records.push({kind:"raw",verts:[l,a,b,r],special:j===0||j===count-1});
   blocks.push([[l,a,r],[l,b,r],[l,a,b,r],[l,b,a,r]]);
   if(j===count-1){last=r;break}
   if(rnd(2)){let l2=fresh(),k=records.length;add(r,l2,"bridge",k);records.push({kind:"bridge",verts:[r,l2],special:false});bridges.push([r,l2]);last=l2}else last=r;
  }
  add(last,1,"lead");
  let paths=[[0]];
  for(let opts of blocks){
    let next=[];for(let old of paths)for(let path of opts){
      let cat=old.at(-1)===path[0]?[...old,...path.slice(1)]:[...old,...path];
      next.push(cat)
    }paths=next;
  }
  return paths.map(p=>[...p,1]);
 }
 let A=branch(),B=rnd(2)?branch():[[0,1]];
 if(B.length===1&&B[0].length===2)add(0,1,"lead");
 const deg=Array(n).fill(0);for(let k of edges.keys()){let [a,b]=k.split(",").map(Number);deg[a]++;deg[b]++}
 ok(deg[0]===2&&deg[1]===2&&deg.slice(2).every(d=>d>=3),"ordinary synthetic degree");
 // sample full transverse cycles; all old synthetic blocks are smaller than
 // the whole sample and all chosen passages are real simple paths.
 for(let s=0;s<24;s++){
   let pa=A[rnd(A.length)],pb=B[rnd(B.length)],cyc=[...pa,...pb.slice(1,-1).reverse()];
   ok(new Set(cyc).size===cyc.length,"simple cycle");
   let used=new Map(),un=0,other=0,lastKind="";
   for(let j=0;j<cyc.length;j++){
     let e=edges.get(key(cyc[j],cyc[(j+1)%cyc.length]));ok(e,"physical edge");
     if(e.kind==="raw"&&!records[e.record].special){used.set(e.record,(used.get(e.record)||0)+1);lastKind="raw"}
     else if(e.kind==="bridge"&&!records[e.record].special){ok(lastKind!=="bridge","bridge adjacency");un++;lastKind="bridge"}
     else {other++;lastKind="other"}
   }
   for(let q of used.values())ok(q===2||q===3,"full raw transit");
   ok(un<=used.size+other,"unit overhead");
   ok(un+other<=used.size+2*other,"charged units");layouts++;
 }
 geom++;
}
// Actual series chains of bare edges and nonbridge cycles. Verify the list
// of true bivalent interior sites, adjacency distance, isolated-clean charge.
let chains=0,adjPairs=0,shortBound=0;
for(let t=0;t<2000;t++){
 let n=1,adj=[[]],blocks=[],last=0,marks=[];
 const fresh=()=>{adj.push([]);return n++};
 function edge(a,b){adj[a].push(b);adj[b].push(a)}
 for(let j=0;j<1+rnd(25);j++){
   let a=last,b=fresh();
   if(rnd(3)===0){edge(a,b);blocks.push({a,b,inner:[],bridge:true,len:1})}
   else{
     let c=5+rnd(8),list=[a,b];
     for(let j=2;j<c;j++)list.push(fresh());
     for(let i=0;i<list.length;i++)edge(list[i],list[(i+1)%list.length]);
     blocks.push({a,b,inner:list.slice(2),bridge:false,len:c})
   }last=b
 }
 for(let j=0;j<blocks.length;j++){
   if(j&&blocks[j-1].bridge&&blocks[j].bridge)marks.push(blocks[j].a);
   if(!blocks[j].bridge)marks.push(...blocks[j].inner);
 }
 if(t%2){} // allow arbitrary within-block order; here the construction order.
 let trueMarks=adj.map((A,i)=>[A,i]).filter(([A,i])=>i!==0&&i!==last&&A.length===2).map(x=>x[1]);
 ok(marks.length===trueMarks.length&&marks.every(v=>trueMarks.includes(v)),"all bivalent sites exactly once");
 function dist(a,b){let Q=[a],d=new Map([[a,0]]);for(let i=0;i<Q.length;i++){let u=Q[i];if(u===b)return d.get(u);for(let v of adj[u])if(!d.has(v)){Q.push(v);d.set(v,d.get(u)+1)}}throw Error("disconnected")}
 for(let j=1;j<marks.length;j++){ok(dist(marks[j-1],marks[j])<=2*12+1,"adjacent mark locality");adjPairs++}
 let bad=marks.map(()=>rnd(4)===0),b=bad.filter(Boolean).length,iso=0;
 for(let i=0;i<marks.length;i++)if(!bad[i]&&(i===0||bad[i-1])&&(i===marks.length-1||bad[i+1]))iso++;
 ok(iso<=2*b+1,"isolated clean charge");
 let big=blocks.map((B,i)=>B.len>=10?i:-1).filter(i=>i>=0),choose=big.filter((_,i)=>i%2===0);
 for(let j=1;j<choose.length;j++)ok(choose[j]-choose[j-1]>=2,"disjoint long blocks");
 ok(2*choose.length>=big.length,"long-block packing");
 let runs=0,wasLong=true;for(let B of blocks){let long=B.len>=10;if(!long&&wasLong)runs++;wasLong=long}
 ok(runs<=big.length+1,"short runs");
 chains++;shortBound+=runs;
}
console.log("Block-cut tree fixtures "+trees+"; maximum special blocks "+maxSpecial+".");
console.log("Concrete synthetic ordinary supports "+geom+"; sampled cross-cycle layouts "+layouts+".");
console.log("Physical series chain fixtures "+chains+"; adjacent mark distances "+adjPairs+"; short runs "+shortBound+".");

// Independent cycle pattern test on small concrete 2-connected graphs
// with two bivalent ports, other vertices full (may contain dyadic cycles).
let patternGraphs=0,patternCycles=0,blockRoutes=0;
for(let test=0;test<200;test++){
 let n=6+rnd(4),x=0,y=1+rnd(n-1),A=Array.from({length:n},()=>new Set());
 function edge(a,b){A[a].add(b);A[b].add(a)}
 for(let i=0;i<n;i++)edge(i,(i+1)%n);
 let interior=Array.from({length:n},(_,i)=>i).filter(i=>i!==x&&i!==y);
 for(let a of interior){while(A[a].size<3){let bs=interior.filter(b=>b!==a&&!A[a].has(b));ok(bs.length>0,"fill");edge(a,bs[rnd(bs.length)])}}
 for(let a of interior)for(let b of interior)if(a<b&&!A[a].has(b)&&rnd(3)===0)edge(a,b);
 let ek=(a,b)=>a<b?a+","+b:b+","+a,disc=Array(n).fill(0),low=Array(n).fill(0),stack=[],map=new Map(),time=0,bc=0;
 function dfs(u,p){disc[u]=low[u]=++time;for(let v of A[u]){if(v===x||v===y||v===p)continue;if(!disc[v]){stack.push([u,v]);dfs(v,u);low[u]=Math.min(low[u],low[v]);if(low[v]>=disc[u]){while(true){let [a,b]=stack.pop();map.set(ek(a,b),bc);if(a===u&&b===v)break}bc++}}else if(disc[v]<disc[u]){low[u]=Math.min(low[u],disc[v]);stack.push([u,v])}}}
 for(let u of interior)if(!disc[u])dfs(u,-1);
 let patterns=new Map(),all=new Set();
 const xn=Math.min(...A[x]),yn=[...A[y]].sort((a,b)=>a-b);
 function visit(cyc){
   let ix=cyc.indexOf(x),iy=cyc.indexOf(y);if(ix<0&&iy<0)return;
   let key;
   if(ix<0)key="y";else if(iy<0)key="x";else if(A[x].has(y))key="xy";
   else {let first=cyc[(ix+1)%cyc.length],last=cyc[(iy-1+cyc.length)%cyc.length],p=yn.indexOf(last);ok(p>=0,"actual y incidence");key="both"+(first===xn?p:1-p)}
   let s=new Set();for(let j=0;j<cyc.length;j++){let a=cyc[j],b=cyc[(j+1)%cyc.length];if(a===x||a===y||b===x||b===y)continue;let k=map.get(ek(a,b));ok(k!==undefined,"actual block");s.add(k);all.add(k)}
   let repr=[...s].sort((a,b)=>a-b).join(",");
   if(patterns.has(key))ok(patterns.get(key)===repr,"fixed block routes for each port pattern");else patterns.set(key,repr);
   patternCycles++;
 }
 for(let start=0;start<n;start++){let P=[start],used=new Set(P);function walks(u){for(let v of A[u]){if(v===start){if(P.length>=3&&P[1]<P.at(-1))visit(P)}else if(v>start&&!used.has(v)){used.add(v);P.push(v);walks(v);P.pop();used.delete(v)}}}walks(start)}
 ok(patterns.size<=4&&all.size===bc,"four pattern cover");patternGraphs++;blockRoutes+=bc;
}
console.log("Concrete port-pattern census "+patternGraphs+" graphs, "+patternCycles+" port cycles, "+blockRoutes+" covered blocks.");
