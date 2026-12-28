/* Run: node Pass364Control.js */
function control364(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let seed=364881;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
 const out={matrices:0,ownerSystems:0,threeBoundarySystems:0,merges:0,vertices:0,subsetChecks:0,graphTrials:0,fullDegreeGraphs:0,irreducibleGraphs:0,logicalSubsetChecks:0,sharedProjectionControls:0};
 function testMatrix(A,pin){
   out.matrices++;let H=A.length,C=A[0].length,d=A.map(r=>r.reduce((s,x)=>s+x,0));
   if(d.some(x=>x<5))return;
   let owner=true,three=true;
   for(let m=1;m<1<<C;m++){if(m&pin)continue;let cross=0,ok=false;for(let h=0;h<H;h++){let inn=A[h].reduce((s,x,i)=>s+(m>>i&1?x:0),0),ext=d[h]-inn;if(inn&&ext)cross++;if(inn>0&&ext>=1&&ext<=2)ok=true}out.subsetChecks++;if(!ok)owner=false;if(cross<3)three=false}
   if(!owner)return;out.ownerSystems++;if(three)out.threeBoundarySystems++;
   let clusters=Array.from({length:C},(_,i)=>1<<i),used=new Set();
   while(clusters.some(v=>!(v&pin))){
      let S=clusters.find(v=>!(v&pin));
      let h=A.findIndex((row,h)=>{let o=row.reduce((s,x,i)=>s+(S>>i&1?0:x),0);return o>=1&&o<=2});
      assert(h>=0&&!used.has(h),"owner merge reuse");
      let external=clusters.filter(v=>v!==S&&A[h].some((x,i)=>x&&(v>>i&1)));
      assert(external.length>=1&&external.length<=2,"arity");
      let cross=A.map((row,h)=>{let inn=row.reduce((s,x,i)=>s+(S>>i&1?x:0),0);return inn>0&&inn<d[h]?h:-1}).filter(h=>h>=0);
      assert(cross.every(h=>!used.has(h)),"previous owner crossing");if(three)assert(cross.length>=3,"three boundary");
      used.add(h);let union=external.reduce((s,x)=>s|x,S);clusters=clusters.filter(x=>!(x&union));clusters.push(union);
      out.merges++;
   }
   if(three&&C>pop(pin))assert(used.size<=H-2,"unused boundary");out.vertices+=used.size;
 }
 const pop=m=>{let c=0;while(m){m&=m-1;c++}return c};
 for(let t=0;t<12000;t++){
    let H=3+rnd(7),C=2+rnd(7),A=Array.from({length:H},()=>Array(C).fill(0)),pin=1|(rnd(2)?2:0);
    if(C===2&&pin===3)pin=1;
    // Planted owner weights or independently sparse boundary rows, with extra edges.
    for(let h=0;h<H;h++){
      let i=rnd(C),j=rnd(C);A[h][i]=3+rnd(7);
      if(t%3!==0){A[h][j]+=1+rnd(2);if(rnd(2))A[h][rnd(C)]++}
      else for(let k=0;k<C;k++)if(rnd(3)===0)A[h][k]+=1+rnd(3)
    }
    testMatrix(A,pin);
 }
 function testGraph(adj){
   out.graphTrials++;let n=adj.length,deg=adj.map(pop);
   if(deg[0]!==2||deg[1]!==2||deg.slice(2).some(d=>d<3))return;
   out.fullDegreeGraphs++;
   let valid=true,all=(1<<n)-1;for(let u=2;u<n;u++)if(deg[u]>=4)for(let v=u+1;v<n;v++)if(deg[v]>=4&&(adj[u]>>v&1))valid=false;
   for(let m=1;m<=all;m++){if(m&3||m&adj[0]||m&adj[1])continue;out.logicalSubsetChecks++;if(deg.every((_,u)=>(m>>u&1)||u<2||pop(adj[u]&~m)>=3)){valid=false;break}}
   if(!valid)return;out.irreducibleGraphs++;
   for(let D=3;D<=5;D++){let H=deg.map((d,i)=>d>D?i:-1).filter(i=>i>=0),Hset=new Set(H);
      let seen=new Set(),C=[],pin=0;
      for(let u=0;u<n;u++)if(!Hset.has(u)&&!seen.has(u)){let q=[u],mask=0;seen.add(u);for(let i=0;i<q.length;i++){let v=q[i];mask|=1<<v;for(let w=0;w<n;w++)if((adj[v]>>w&1)&&!Hset.has(w)&&!seen.has(w)){seen.add(w);q.push(w)}}C.push(mask);if(mask&3)pin|=1<<(C.length-1)}
      if(H.length&&C.length>pop(pin)){let A=H.map(h=>C.map(mask=>pop(adj[h]&mask)));if(D>=4)testMatrix(A,pin);else for(let m=1;m<1<<C.length;m++){if(m&pin)continue;let U=C.reduce((s,v,i)=>s|(m>>i&1?v:0),0);assert(H.some(h=>{let o=pop(adj[h]&~U);return o>=1&&o<=2}),"logical deletion owner");}}
   }
 }
 // Random logical graphs, fixing terminal neighbor sets and random other incidences.
 for(let t=0;t<12000;t++){let n=6+rnd(5),adj=Array(n).fill(0);function add(u,v){if(u===v)return;adj[u]|=1<<v;adj[v]|=1<<u}
   for(let u=0;u<2;u++){while(pop(adj[u])<2)add(u,2+rnd(n-2))}
   for(let u=2;u<n;u++)for(let v=u+1;v<n;v++)if(rnd(3)!==0)add(u,v);
   testGraph(adj)
 }
 return out
}
console.log(JSON.stringify(control364(),null,2));
