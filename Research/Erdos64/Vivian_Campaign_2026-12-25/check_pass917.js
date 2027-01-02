// Pass 917: actual bottleneck-class hulls and representative lifts.
const ok=(x,m)=>{if(!x)throw Error(m)};
let seed=1234567;function rnd(n){seed=(1664525*seed+1013904223)>>>0;return seed%n}
function graph(n,k){const a=Array.from({length:n+k},()=>new Set),edge=(u,v)=>{a[u].add(v);a[v].add(u)};for(let i=1;i<n;i++)edge(i,rnd(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(9)===0)edge(i,j);for(let i=n;i<n+k;i++){edge(i,rnd(n));if(rnd(4)===0)edge(i,rnd(n))}return a}
function paths(g,n,x,y,S=null){const out=[],vis=new Set([x]);function dfs(v,p){if(v===y){out.push(p);return}for(const w of g[v])if(!vis.has(w)&&(w<n||w===y)&&(!S||S.has(w))){vis.add(w);dfs(w,[...p,w]);vis.delete(w)}}dfs(x,[x]);return out}
function cpts(V,adj){const seen=new Set,out=[];for(const v of V)if(!seen.has(v)){const c=[v];seen.add(v);for(let i=0;i<c.length;i++)for(const w of adj(c[i]))if(V.has(w)&&!seen.has(w)){seen.add(w);c.push(w)}out.push(c)}return out}
let fixtures=0,groups=0,disjoint=0,lifts=0,representative=0;
for(let t=0;t<300;t++){
 const n=4+rnd(6),k=3+rnd(5),g=graph(n,k),L=Array.from({length:k},(_,i)=>n+i),ps=new Map(),d=Array.from({length:k},()=>Array(k).fill(0));let D=0,P=0;
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){const a=paths(g,n,L[i],L[j]);ps.set(i+','+j,a);d[i][j]=d[j][i]=Math.min(...a.map(p=>p.length-1));P=Math.max(P,...a.map(p=>p.length-1))}
 for(let mask=1;mask<(1<<k)-1;mask++){let c=Infinity;for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)if((mask>>i&1)!==(mask>>j&1))c=Math.min(c,d[i][j]);D=Math.max(D,c)}
 const classes=cpts(new Set(L),x=>L.filter(y=>x!==y&&d[x-n][y-n]<D)),cls=new Map();ok(classes.length>=2,'bottleneck classes');
 classes.forEach((C,i)=>C.forEach(x=>cls.set(x,i)));groups+=classes.length;
 const r=Math.max(0,D-2),F=new Set(L),wit=new Map(L.map(x=>[x,[x]]));
 for(const [ij,a] of ps)for(const p of a)if(p.length-1<=r){
  const c=cls.get(p[0]);ok(c===cls.get(p.at(-1)),'low witness same class');
  for(const v of p){if(cls.has(v))ok(cls.get(v)===c,'disjoint hulls');else cls.set(v,c);F.add(v);if(v<n&&(!wit.has(v)||wit.get(v).length>p.length))wit.set(v,p)}
 }
 for(const v of F)for(const w of g[v])if(F.has(w)){ok(cls.get(v)===cls.get(w),'nonadjacent classes');disjoint++}
 const rem=new Set(Array.from({length:n},(_,i)=>i).filter(v=>!F.has(v)));let found=false;
 for(const Z of cpts(rem,v=>g[v])){const U=new Set(Z),M=[...new Set(Z.flatMap(v=>[...g[v]].filter(w=>F.has(w))))],classesM=new Set(M.map(v=>cls.get(v)));if(classesM.size<2)continue;found=true;
 for(let i=0;i<M.length;i++)for(let j=i+1;j<M.length;j++){
 const c=M[i],e=M[j];if(cls.get(c)===cls.get(e))continue;
 const tail=v=>{const p=wit.get(v),i=p.indexOf(v);return i<=p.length-1-i?p.slice(0,i+1).reverse():p.slice(i)};
 const a=tail(c),b=tail(e);ok(a.length+b.length-2<=r&&!a.some(x=>b.includes(x)),'independent cheap tails');
 for(const p of paths(g,n+k+1,c,e,new Set([...U,c,e])))if(p.length>=3){
 ok(p.length-1>=D-r,'cross high min');ok(p.length+a.length+b.length-3>=D,'old lift crosses bottleneck');ok(p.length+a.length+b.length-3<=P,'old lift max');lifts++}
 representative++;
 }
 }
 ok(found,'multi-class component exists');fixtures++;
}
console.log('fixtures',fixtures,'bottleneck classes',groups,'adjacency checks',disjoint,'cross contact pairs',representative,'proper lifts',lifts);
console.log('PASS: physical hull geometry, not guarded detour theorem.');
