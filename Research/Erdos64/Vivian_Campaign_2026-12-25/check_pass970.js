// Pass 970 deterministic layout and fold controls; not a search for H.
const assert=(b,m)=>{if(!b)throw Error(m)};
let hosts=0,folds=0,cycles=0,unfold=0,pairs=0,support=0,bill=0;
for(let n=1;n<=12;n++)for(let mode=0;mode<8;mode++){
 const X=0,Y=1,W=2,adj=[[],[],[]],edges=[];
 const vert=()=>{adj.push([]);return adj.length-1};
 const edge=(a,b)=>{assert(a!==b&&!adj[a].includes(b),"simple");adj[a].push(b);adj[b].push(a);edges.push([a,b])};
 const path=(a,b,k)=>{let w=a,U=[];for(let i=1;i<k;i++){let u=vert();edge(w,u);w=u;U.push(u)}edge(w,b);return U};
 const J=[];
 for(let i=0;i<n;i++){
  let A=path(Y,W,3+(i+mode)%4),nodes=new Set(A);
  if(mode&1){let u=path(A[0],A[A.length-1],3);u.forEach(v=>nodes.add(v))}
  let r=2+(i+mode)%3;
  for(let j=0;j<r;j++){
    let v=A[j%A.length],u=path(X,v,3+(j+i)%3);u.forEach(t=>nodes.add(t));
  }
  J.push(nodes);
 }
 // Test each literal local fold, not necessarily degree-compliant in synthetic graphs.
 for(let i=0;i<n;i++){
  let V=new Set([...J[i],X,Y,W]);
  for(let t of [Y,W]){
    let s=t===Y?W:Y,map=v=>v===t?X:v,fa=Array.from({length:adj.length},()=>[]),origin=new Map();
    for(let [a,b] of edges)if(V.has(a)&&V.has(b)){
      let u=map(a),v=map(b);
      assert(u!==v&&!fa[u].includes(v),"fold simple");
      fa[u].push(v);fa[v].push(u);
      if(u===X)origin.set(v,a);if(v===X)origin.set(u,b);
    }
    // Enumerate only cycles through merged port; compare exact unfolded path.
    const dfs=(v,P)=>{for(let w of fa[v]){
      if(w===X&&P.length>=3){cycles++;let a=origin.get(P[1]),b=origin.get(P.at(-1));if(a!==b){
       let Q=[a,...P.slice(1),b];
       assert(Q.every((u,j)=>j===0||adj[Q[j-1]].includes(u)),"actual path");
       assert(new Set(Q).size===Q.length,"simple unfolded path");
       assert(Q.length-1===P.length,"price equality");unfold++;
      }}else if(!P.includes(w))dfs(w,[...P,w]);
    }};
    dfs(X,[X]);folds++;
  }
  for(let j=0;j<i;j++)assert([...J[i]].every(v=>!J[j].has(v)),"disjoint module interiors"),pairs++;
 }
 hosts++;
}
// All 3x3 support multigraphs with edge multiplicities 0,1,2.
// Peel only genuine nodes of degree <=2, test 2-degenerate edge budget.
for(let code=0;code<3**9;code++){
 let x=code,E=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++){let c=x%3;x=Math.floor(x/3);for(let z=0;z<c;z++)E.push([i,3+j])}
 let S=new Set(E.flat()),v0=S.size,rem=E.slice(),e0=E.length;
 while(S.size){let d=[...S].find(v=>rem.filter(e=>e.includes(v)).length<=2);if(d===undefined)break;S.delete(d);rem=rem.filter(e=>!e.includes(d))}
 if(!S.size&&v0){assert(e0<=2*(v0-1),"support sparsity");bill++}
 support++;
}
console.log(JSON.stringify({hosts,folds,cycles,unfold,pairs,support,bill}));
