function simulate236(iterations=5000,allowComplex=false){
 let seed=1393919;function rand(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed>>>8)%n}
 let total={graphs:0,vertices:0,blocks:0,cycles:0,leafBlocks:0,triangles:0,scales4Leaf:0,chainGroups:0,scales4Chain:0,scales8Chain:0,maxCycleCount:0,maxEssential:0,maxChain:0,complexBlocks:0,complexLeaves:0,rankTotal:0,abstractBoundTests:0};
 function pathIn(blocks,marks,blocked){let adj=new Map();function edge(a,b){if(!adj.has(a))adj.set(a,[]);if(!adj.has(b))adj.set(b,[]);adj.get(a).push(b);adj.get(b).push(a)}
   for(let b of blocks){for(let i=1;i<b.length;i++)edge(b[i-1],b[i]);if(b.length>2)edge(b.at(-1),b[0]);}
   for(let D of [2,6])for(let s of adj.keys())if(marks[s]&&!blocked.has(s)){let seen=new Set([s,...blocked]),P=[s];function dfs(v){if(P.length===D+1)return marks[v]?[...P]:null;for(let w of adj.get(v))if(!seen.has(w)){seen.add(w);P.push(w);let ans=dfs(w);if(ans)return ans;P.pop();seen.delete(w)}return null}let ans=dfs(s);if(ans)return ans}
   return null;
 }
 function build(blocks,n,term,complex){
  let inc=Array.from({length:n},()=>[]),degree=new Uint32Array(n);
  for(let i=0;i<blocks.length;i++){let b=blocks[i];for(let v of b){inc[v].push(i);degree[v]+=complex.has(i)?(v===b[0]||v===b[1]?3:2):(b.length===2?1:2)}}
  let marks=Array.from(degree,(d,v)=>d<=2&&(!term.has(v)||d<2));
  let B=blocks.length,art=[],artId=new Map();
  for(let v=0;v<n;v++)if(inc[v].length>=2){artId.set(v,B+art.length);art.push(v)}
  let T=Array.from({length:B+art.length},()=>[]);
  for(let v of art)for(let b of inc[v]){let u=artId.get(v);T[b].push(u);T[u].push(b)}
  let E=new Set(T.map((a,i)=>a.length!==2?i:-1).filter(i=>i>=0));
  for(let v of term){for(let b of inc[v])E.add(b);if(artId.has(v))E.add(artId.get(v))} for(let i of complex)E.add(i);
  let leaves=0,exceptions=0,complexLeaves=0,m=0,A=0,tri=0,triGroups=new Map(),q4LeafPaths=[];
  for(let v=0;v<n;v++)if(!degree[v])m++;
  let length2Interiors=new Set();
  function add2(v){if(length2Interiors.has(v))throw Error("reused length2 interior");length2Interiors.add(v);m++}
  for(let i=0;i<B;i++){
   if(T[i].length>1)continue;
   leaves++;if(complex.has(i)){complexLeaves++;continue}let b=blocks[i],joint=T[i].length?art[T[i][0]-B]:null,inside=b.filter(v=>v!==joint);
   if(b.length===2){let v=inside.find(v=>!term.has(v));if(v===undefined){exceptions++;continue}add2(v);continue}
   if(inside.some(v=>term.has(v))){exceptions++;continue}
   if(b.length===3&&joint!==null){
     tri++;for(let v of inside)add2(v);m-=2; // count both paths in 2*tri separately
     if(!triGroups.has(joint))triGroups.set(joint,[inside[0],joint,inside[1]]);
   }else{
     let b2;if(joint===null)b2=b.slice(0,3);else{let k=b.indexOf(joint);b2=[b[(k+1)%b.length],b[(k+2)%b.length],b[(k+3)%b.length]]}
     if(b2.some(v=>!marks[v]||v===joint))throw Error("bad leaf triple");
     A++;q4LeafPaths.push(b2)
   }
  }
  q4LeafPaths.push(...triGroups.values());
  if(exceptions>2||E.size>2*leaves+6+complex.size||leaves>m+A+tri+exceptions+complexLeaves)throw Error("leaf counts");
  let usedEdges=new Set(),usedPaths=new Set();
  function put(P){for(let v of P){if(usedPaths.has(v))throw Error("reused opening site");usedPaths.add(v)}if(!marks[P[0]]||!marks[P.at(-1)])throw Error("opening unmarked end")}
  for(let P of q4LeafPaths)put(P);
  function edge(a,b){return a<b?a+":"+b:b+":"+a}
  let chains=0,groups=0,q4=0,q8=0,maxChain=0,interiorCycles=0;
  for(let a of E)for(let b of T[a]){
    if(usedEdges.has(edge(a,b)))continue;
    usedEdges.add(edge(a,b));let nodes=[],prev=a,v=b;
    while(!E.has(v)){nodes.push(v);if(T[v].length!==2)throw Error("non-chain");let w=T[v][0]===prev?T[v][1]:T[v][0];usedEdges.add(edge(v,w));prev=v;v=w}
    chains++;let sequence=nodes.filter(x=>x<B),cycles=[];if(sequence.some(x=>complex.has(x)))throw Error('complex in open chain');
    for(let i=0;i<sequence.length;i++)if(blocks[sequence[i]].length>2)cycles.push(i);
    let k=cycles.length;maxChain=Math.max(maxChain,k);interiorCycles+=k;
    let q=0;for(let i=0;i+2<k;i+=3){
     let full=[a,...nodes,v],first=sequence[cycles[i]],last=sequence[cycles[i+2]],incoming=full[full.indexOf(first)-1],outgoing=full[full.indexOf(last)+1];
     if(incoming<B||outgoing<B)throw Error("missing chain cut");
     let blocked=new Set([art[incoming-B],art[outgoing-B]]);
     let group=sequence.slice(cycles[i],cycles[i+2]+1).map(b=>blocks[b]),P=pathIn(group,marks,blocked);
     if(!P)throw Error("no chain opening");
     put(P);if(P.length===3)q4++;else if(P.length===7)q8++;else throw Error("bad length");q++;groups++
    }
    if(k>3*q+2)throw Error("chain packing count");
  }
  if(usedEdges.size*2!==T.reduce((s,x)=>s+x.length,0)||chains>E.size)throw Error("skeleton coverage");
  let f=blocks.filter((b,i)=>b.length>2&&!complex.has(i)).length;
  if(f!==interiorCycles+[...E].filter(x=>x<B&&blocks[x].length>2&&!complex.has(x)).length||f>E.size-complex.size+3*groups+2*chains)throw Error("cycle count"); let u=triGroups.size,k=complex.size,g=k,rank=f+2*k,t=2,P=1;while(m>P||m+2*tri>P+2*u||A+u+q4>P||q8>P){t++;P=2*t-3} if(rank>15*P+30+10*g)throw Error('rank bound');total.abstractBoundTests++;total.complexBlocks+=k;total.complexLeaves+=complexLeaves;total.rankTotal+=rank;
  total.graphs++;total.vertices+=n;total.blocks+=B;total.cycles+=f;total.leafBlocks+=leaves;total.triangles+=tri;total.scales4Leaf+=q4LeafPaths.length;total.chainGroups+=groups;total.scales4Chain+=q4;total.scales8Chain+=q8;total.maxCycleCount=Math.max(total.maxCycleCount,f);total.maxEssential=Math.max(total.maxEssential,E.size);total.maxChain=Math.max(total.maxChain,maxChain)
 }
 for(let it=0;it<iterations;it++){
  let n=0,blocks=[],complex=new Set(),N=1+rand(6);
  for(let c=0;c<N;c++){
   let start=n++,anchor=start,nb=rand(25);
   for(let k=0;k<nb;k++){
    if(rand(4)===0)anchor=start+rand(n-start);
    let isComplex=allowComplex&&rand(6)===0;let len=isComplex?8:[2,2,3,3,3,5,6,7,10][rand(9)],b=[anchor];if(isComplex)complex.add(blocks.length);for(let j=1;j<len;j++)b.push(n++);
    blocks.push(b);anchor=b[1+rand(len-1)];
   }
  }
  let degree=new Uint32Array(n);for(let i=0;i<blocks.length;i++){let b=blocks[i];for(let v of b)degree[v]+=complex.has(i)?(v===b[0]||v===b[1]?3:2):(b.length===2?1:2)}
  let avail=Array.from({length:n},(_,i)=>i).filter(i=>degree[i]<=2),term=new Set();
  for(let k=0;k<2;k++)if(avail.length&&rand(3)!==0)term.add(avail.splice(rand(avail.length),1)[0]);
  build(blocks,n,term,complex)
 }
 return total
}
function localCases236(){
 function trial(lens,gaps,dist){
  let n=0,adj=[],boundary=new Set();
  function site(){adj.push([]);return n++}
  function edge(a,b){adj[a].push(b);adj[b].push(a)}
  let incoming=site();boundary.add(incoming);let outgoing;
  for(let i=0;i<lens.length;i++){
   let b=[incoming];for(let j=1;j<lens[i];j++)b.push(site());
   for(let k=0;k<b.length;k++)edge(b[k],b[(k+1)%b.length]);
   outgoing=b[dist[i]];
   if(i<lens.length-1){incoming=outgoing;for(let k=0;k<gaps[i];k++){let v=site();edge(incoming,v);incoming=v}}
  }
  boundary.add(outgoing);let marked=adj.map((a,i)=>a.length===2&&!boundary.has(i));
  for(let d of [2,6])for(let s=0;s<n;s++)if(marked[s]){
   let mask=new Set([s]);function dfs(v,r){if(!r)return marked[v];for(let w of adj[v])if(!mask.has(w)){mask.add(w);if(dfs(w,r-1))return true;mask.delete(w)}return false}
   if(dfs(s,d))return d;
  }
  return 0
 }
 let long=0,pair=0,triple=0,pairExamples={};
 for(let l=5;l<=50;l++)for(let d=1;d<l;d++){if(trial([l],[],[d])!==2)throw Error("long cycle");long++}
 for(let g=0;g<=20;g++)for(let a=1;a<=2;a++)for(let b=1;b<=2;b++){let r=trial([3,3],[g],[a,b]);if((g===1)!==(r===0))throw Error("triangle pair "+g);pair++;pairExamples[g]=r}
 for(let g=0;g<=8;g++)for(let h=0;h<=8;h++)for(let a=1;a<=2;a++)for(let b=1;b<=2;b++)for(let c=1;c<=2;c++){
  if(!trial([3,3,3],[g,h],[a,b,c]))throw Error("triangle triple");triple++
 }
 return {long,pair,triple,pairExamples}
}
function circular236(){
 let tested=0,survivors={},examples={};
 for(let n=3;n<=8;n++){
   let count=0,first=null;
   for(let x=0;x<3**n;x++){
    let a=x,w=Array.from({length:n},()=>{let k=a%3;a=Math.floor(a/3);return k}),adj=Array.from({length:n+3},()=>[]);
    const edge=(u,v)=>{adj[u].push(v);adj[v].push(u)};
    for(let i=0;i<n;i++){edge(i,(i+1)%n);edge(i,n+w[i])}
    function cycle(D){if(D>adj.length)return false;for(let s=0;s<adj.length;s++){let used=new Uint8Array(adj.length);used[s]=1;function dfs(v,d){if(d===D-1)return adj[v].includes(s);for(let u of adj[v])if(u>s&&!used[u]){used[u]=1;if(dfs(u,d+1))return true;used[u]=0}return false}if(dfs(s,0))return true}return false}
    tested++;if(cycle(4)||cycle(8))continue;
    count++;if(!first)first=w;
    let pairs=new Set();for(let i=0;i<n;i++){let p=w[i],q=w[(i+2)%n];if(p===q)throw Error("same label length2");pairs.add([Math.min(p,q),Math.max(p,q)].join(","))}
    if(pairs.size!==3)throw Error("missing hub pair");
   }
   survivors[n]=count;examples[n]=first
 }
 return {tested,survivors,examples}
}

function main(){return {cactusForests:simulate236(5000),mixedBlockForests:simulate236(5000,true),localChainCases:localCases236(),circularWords:circular236()}}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(main(),null,2));
