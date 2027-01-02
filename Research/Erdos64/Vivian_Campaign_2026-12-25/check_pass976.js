// Pass 976: actual union degree and closure translations for rooted separator modules.
const ck=(b,m)=>{if(!b)throw Error(m)};
let graphs=0,unions=0,folds=0,cycles=0,unfold=0,edges=0,twos=0,bills=0;
for(let n=2;n<=4;n++)for(let flag=0;flag<32;flag++){
 const x=0,a=1,b=2,adj=[[],[],[]],all=[];
 const newv=()=>{adj.push([]);return adj.length-1};
 const E=(u,v)=>{if(!adj[u].includes(v)){adj[u].push(v);adj[v].push(u);all.push([u,v])}};
 const modules=[];
 for(let i=0;i<n;i++){
  const u=newv(),v=(i===0&&flag&1)?u:newv(),w=newv();
  E(a,u);E(b,v);E(x,w);E(u,w);if(v!==u)E(w,v);
  let S=new Set([u,v,w]);if(flag>>i&2){let z=newv();S.add(z);E(x,z);E(z,u);E(z,v)}
  modules.push(S);
 }
 for(let mask=1;mask<1<<n;mask++){
  const ss=modules.filter((_,j)=>mask>>j&1),V=new Set([x,a,b,...ss.flatMap(s=>[...s])]);
  const d=[x,a,b].map(v=>adj[v].filter(w=>V.has(w)).length);
  ck(d.every(z=>z>=ss.length),"actual incidence bill");if(ss.length>=3)ck(d.every(z=>z>=3),"triple full");bills++;
  if(ss.length!==2||d[0]<3||d[1]!==2||d[2]!==2)continue;unions++;
  const common=adj[a].filter(v=>adj[b].includes(v)&&V.has(v));ck(common.length<=1,"at most one common ordinary neighbor");
  const P=(u,v,fa)=>{let out=[];function dfs(w,p){if(w===v){out.push(p);return}for(let z of fa[w])if(V.has(z)&&!p.includes(z))dfs(z,[...p,z])}dfs(u,[u]);return out};
  const prices=new Set(P(a,b,adj).map(p=>p.length-1));
  let map=v=>v===b?a:v,fa=Array.from({length:adj.length},()=>[]);
  for(let [u,v] of all)if(V.has(u)&&V.has(v)){let j=map(u),k=map(v);ck(j!==k,"no loop");if(!fa[j].includes(k)){fa[j].push(k);fa[k].push(j)}}
  ck(fa[a].length===4-common.length,"merged degree");folds++;
  const DFS=(v,p)=>{for(let w of fa[v]){
    if(w===a&&p.length>=3){cycles++;let A=[a,b].filter(z=>adj[z].includes(p[1])),B=[a,b].filter(z=>adj[z].includes(p.at(-1)));
     if(!A.some(z=>B.includes(z))){ck(A.length===1&&B.length===1&&A[0]!==B[0],"unique opposite preimages");ck(prices.has(p.length),"exact unfolded price");unfold++}
    }else if(!p.includes(w))DFS(w,[...p,w]);
  }};DFS(a,[a]);
  for(let p of prices){ck(p+1>=3,"edge closure");edges++;ck(p+2>=4,"two-edge closure");twos++}
 }
 graphs++;
}
console.log(JSON.stringify({graphs,unions,bills,folds,cycles,unfold,edges,twos}));
