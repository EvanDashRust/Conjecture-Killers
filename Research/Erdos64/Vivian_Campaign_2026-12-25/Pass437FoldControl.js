// Pass437FoldControl.js. Independent finite local controls, not an E64 census.
const assert=(a,b)=>{if(!a)throw Error(b)};
const g=(n,edges)=>{let a=Array.from({length:n},()=>new Set());for(let [u,v] of edges)if(u!==v){a[u].add(v);a[v].add(u)}return a};
const edges=a=>a.flatMap((s,u)=>[...s].filter(v=>u<v).map(v=>[u,v]));
const paths=(a,s,t)=>{let L=new Set();function dfs(u,seen,d){if(u===t){L.add(d);return}for(let v of a[u])if(!(seen&(1<<v)))dfs(v,seen|(1<<v),d+1)}dfs(s,1<<s,0);return L};
const cycles=a=>{let L=new Set();for(let s=0;s<a.length;s++){function dfs(u,seen,d){for(let v of a[u]){if(v===s&&d>=2)L.add(d+1);else if(v>s&&!(seen&(1<<v)))dfs(v,seen|(1<<v),d+1)}}dfs(s,1<<s,0)}return L};
const merge=(a,h)=>{let S=new Set(h),id=[],n=1;for(let i=0;i<a.length;i++)id.push(S.has(i)?0:n++);return g(n,edges(a).map(([u,v])=>[id[u],id[v]]))};
const plus=(a,b)=>g(a.length,edges(a).concat(b));
const orderTest={graphs:0,rooted:0,nonadjacent:0,adjacent:0,commonNeighbor:0,closureNewLengths:0,folds:0,foldNewLengths:0,duplicateChecks:0,threeLabelFolds:0,threeLabelNewLengths:0};
for(let n=3;n<=6;n++){
 let e=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)e.push([i,j]);
 for(let m=0;m<(1<<e.length);m++){
  let a=g(n,e.filter((_,i)=>m&(1<<i)));orderTest.graphs++;
  // All two-label folds with no label-label edge; no assumptions on graph degrees.
  if(!a[0].has(1)){
   let A=paths(a,0,1),old=cycles(a),newL=cycles(merge(a,[0,1]));orderTest.folds++;
   for(let d of newL)if(!old.has(d)){assert(A.has(d),"new two-label cycle fails to open");orderTest.foldNewLengths++}
   if([...a[0]].some(v=>a[1].has(v))){assert(A.has(2),"duplicate fails length two");orderTest.duplicateChecks++}
   if(!a[0].has(2)&&!a[1].has(2)){
    let all=cycles(merge(a,[0,1,2]));orderTest.threeLabelFolds++;
    // Other labels must not occur internally in an opening.
    let lens=new Set();for(let s=0;s<3;s++)for(let t=s+1;t<3;t++){
      let clean=g(n,edges(a).filter(([u,v])=>!(u<3&&u!==s&&u!==t)&&!(v<3&&v!==s&&v!==t)));
      for(let z of paths(clean,s,t))lens.add(z)
    }
    for(let d of all)if(!old.has(d)){assert(lens.has(d),"new triple-label cycle fails private opening");orderTest.threeLabelNewLengths++}
   }
  }
  if(a[0].size!==2||a[1].size!==2)continue;
  orderTest.rooted++;let A=paths(a,0,1),old=cycles(a),C=cycles(merge(a,[0,1]));
  for(let d of C)if(!old.has(d)){assert(A.has(d),"root merger spurious length");orderTest.closureNewLengths++}
  if(a[0].has(1))orderTest.adjacent++;else{
    orderTest.nonadjacent++;
    for(let d of A)if(d>=2)assert(cycles(plus(a,[[0,1]])).has(d+1),"one-lead closure");
    for(let d of cycles(plus(a,[[0,1]])))if(!old.has(d))assert(A.has(d-1),"edge closure spurious length");
  }
  if([...a[0]].some(v=>a[1].has(v)))orderTest.commonNeighbor++;
  let fresh=cycles(g(n+1,edges(a).concat([[0,n],[1,n]])));
  for(let d of A)assert(fresh.has(d+2),"two-lead closure");
  for(let d of fresh)if(!old.has(d))assert(A.has(d-2),"fresh closure spurious length");
 }
}
const projection={cycles:0,parallelPairs:0,fanCollisions:0};
for(let h=2;h<=6;h++)for(let D of [1,2,4,8]){
 let ee=[];for(let i=0;i<h;i++)ee.push([i,(i+1)%h]);let E=[],n=h;
 for(let [s,t] of ee){let p=s;for(let j=1;j<D;j++){E.push([p,n]);p=n++}E.push([p,t])}
 // For h=2,D=1 the two edges would duplicate; not a physical pair.
 if(h===2&&D===1)continue;
 // Use a direct disjoint-cycle construction check (n may exceed bit-mask range).
 let a=g(n,E);assert(a.every(s=>s.size===2),"nonprivate cycle fixture");
 let u=0,p=-1,k=0;do{let v=[...a[u]].find(v=>v!==p);p=u;u=v;k++;assert(k<=n,"cycle traversal overflow")}while(u!==0);
 assert(k===h*D,"projection cycle changes physical length");
 if(h===2){assert(k===2*D,"parallel pair");projection.parallelPairs++}else projection.cycles++;
}
for(let j=2;j<=20;j++){let P=2**j;assert((P-1)+2+(P-1)===2*P,"fan collision");projection.fanCollisions++}
assert(1+2+1===4,"unit fan collision");
const result={status:"passed",scope:"All labeled simple graphs on 3–6 vertices, fixed roots and label sets; exact local closure and opening lengths. Projection and fan controls. Not a candidate graph census or proof of no-raw pricing.",...orderTest,...projection};
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));result;