// Pass 969: exact private-core overlap controls, synthetic graphs only.
const A=(x,m)=>{if(!x)throw Error(m)};
let hosts=0,branches=0,cross=0,tripod=0,arith=0;
const n=4,L=[4,5,6],edges=[];
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);
for(let i=0;i<n;i++)for(let j of L)edges.push([i,j]);
function comps(S,adj){let seen=new Set(),out=[];for(let x of S)if(!seen.has(x)){let q=[x];seen.add(x);for(let i=0;i<q.length;i++)for(let y of adj[q[i]])if(S.has(y)&&!seen.has(y)){seen.add(y);q.push(y)}out.push(new Set(q))}return out}
for(let mask=0;mask<(1<<edges.length);mask++){
 let adj=Array.from({length:n+L.length},()=>[]);
 for(let e=0;e<edges.length;e++)if(mask>>e&1){let [a,b]=edges[e];adj[a].push(b);adj[b].push(a)}
 if(L.some(x=>!adj[x].length)||comps(new Set([0,1,2,3]),adj).length!==1)continue;
 let all=[];
 for(let y of L){
  let [s,t]=L.filter(z=>z!==y),K=new Set([s,t]);
  const dfs=(v,P)=>{if(v===t){for(let x of P)K.add(x);return}for(let z of adj[v])if(z!==y&&!P.has(z)){P.add(z);dfs(z,P);P.delete(z)}};
  dfs(s,new Set([s]));
  for(let U of comps(new Set([0,1,2,3].filter(x=>!K.has(x))),adj)){
   if(!adj[y].some(x=>U.has(x)))continue;
   let bd=new Set([...U].flatMap(x=>adj[x].filter(z=>!U.has(z))));
   if(bd.size!==2||!bd.has(y)||[...bd].some(z=>z!==y&&z>=n))continue;
   let v=[...bd].find(z=>z!==y);all.push({y,U,v});branches++;
  }
 }
 for(let i=0;i<all.length;i++)for(let j=i+1;j<all.length;j++){
  let {y,U,v}=all[i],{y:z,U:V,v:w}=all[j];if(y===z)continue;
  A([...U].every(q=>!V.has(q)),"different labels overlap");
  A([...U].every(q=>adj[q].every(r=>!V.has(r))),"cross edge");
  A(!U.has(w)&&!V.has(v),"joint in other branch");cross++;
  for(let u of U)for(let v of V){
   // Attach disjoint powered paths at marked sites to one actual new hub.
   // The two resulting label-to-hub paths must have disjoint open supports.
   const path=(label,target,S)=>{let q=[[label]],seen=new Set([label]);for(let i=0;i<q.length;i++){let p=q[i],w=p.at(-1);if(w===target)return p;for(let r of adj[w])if(S.has(r)&&!seen.has(r)){seen.add(r);q.push([...p,r])}}throw Error("branch not connected")};
   let p=path(y,u,U),q=path(z,v,V);A(p.every(w=>!q.includes(w)),"label arms overlap");tripod++;
  }
 }
 hosts++;
}
for(let D=7;D<=400;D++)for(let H0=0;H0<=Math.floor((D-7)/3);H0++)for(let Hm=0;Hm<=Math.floor((D-7)/3);Hm++){
 let d=Math.ceil((D-H0)/2), f=Math.max(0,Math.ceil((D-H0-2*Hm-4)/3));
 let exact=0;while(Math.floor(3*(exact+2)/2)<d+1-Hm)exact++;
 A(exact>=f&&f>=1,"necessary deficit");arith++;
}
console.log(JSON.stringify({hosts,branches,cross,tripod,arith}));
