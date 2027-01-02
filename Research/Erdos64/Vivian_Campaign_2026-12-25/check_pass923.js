// Pass923 finite hub-cover controls. Exact C4/C8 tests; no claim of all-scale avoidance.
const assert=(b,m)=>{if(!b)throw Error(m)};
let fixtures=0,rejected=0,stars=0,paths=0,armPairs=0,clean=0;
let seed=311;const next=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;};
function run(n,k,h,tree,extra,assign,inc){
 const g=Array.from({length:n+k+h},()=>[]);
 const edge=(x,y)=>{if(!g[x].includes(y)){g[x].push(y);g[y].push(x);}};
 for(const [a,b] of [...tree,...extra,...inc])edge(a,b);
 for(let i=0;i<k;i++)edge(n+i,n+k+assign[i]);
 function hasCycle(len){for(let start=0;start<g.length;start++){
  function dfs(x,path){if(path.length===len)return g[x].includes(start);
   for(const y of g[x])if(y>start&&!path.includes(y)&&dfs(y,path.concat(y)))return true;return false;}
  if(dfs(start,[start]))return true;}return false;}
 if(hasCycle(4)||hasCycle(8)){rejected++;return;}
 fixtures++;const F=new Set(),S=new Set(),ref=new Map();
 const label=v=>g[v].filter(x=>x>=n&&x<n+k);
 for(let v=0;v<n;v++){const L=label(v);for(let a=0;a<L.length;a++)for(let b=a+1;b<L.length;b++){
  const x=assign[L[a]-n],y=assign[L[b]-n];assert(x!==y,"same hub");
  const key=[x,y].sort((a,b)=>a-b).join(",");
  if(!ref.has(key)){ref.set(key,v);F.add(v);S.add(L[a]);S.add(L[b]);}
 }}
 const G=new Set();for(let v=0;v<n;v++){const L=label(v);if(!F.has(v))assert(L.filter(x=>!S.has(x)).length<=1,"uncovered label pair");
  if(L.filter(x=>S.has(x)).length>=2)G.add(v);stars++;}
 assert(F.size<=h*(h-1)/2&&S.size<=h*(h-1),"core size");
 assert(G.size<=S.size*(S.size-1)/2,"S common neighbors");
 const tg=Array.from({length:n},()=>[]);for(const [a,b] of tree){tg[a].push(b);tg[b].push(a);}
 const dist=(a,b)=>{const q=[a],d=new Map([[a,0]]);for(let i=0;i<q.length;i++)for(const w of tg[q[i]])if(!d.has(w)){d.set(w,d.get(q[i])+1);q.push(w);}return d.get(b);};
 const end=new Set(extra.flat()),z=g.slice(0,n).filter(a=>a.length<3).length,groups=new Map();
 const leaves=tg.map((a,i)=>a.length===1?i:-1).filter(i=>i>=0);
 for(const v of leaves)if(g[v].length>=3&&!end.has(v)&&!F.has(v)&&!G.has(v)){
  const L=label(v),s=L.filter(x=>S.has(x)),b=L.filter(x=>!S.has(x));
  assert(s.length===1&&b.length===1&&g[v].length===3,"not clean cubic");clean++;
  let y=assign[b[0]-n];const key=s[0]+","+y;
  if(!groups.has(key))groups.set(key,[]);
  groups.get(key).push([v,b[0]]);
 }
 const M=[...groups.values()].reduce((a,b)=>a+b.length,0);
 assert(leaves.length<=z+2*extra.length+F.size+G.size+M,"leaf bill");
 for(const list of groups.values())for(let i=0;i<list.length;i++)for(let j=0;j<i;j++){
  const [v,b]=list[i],[w,c]=list[j];assert(b!==c,"shared b");assert(![2,4].includes(dist(v,w)),"short pair");armPairs++;
 }
 const feet=Array.from({length:n},(_,i)=>i).filter(v=>label(v).length);
 const used=new Set();if(feet.length){const a=feet[0];for(const b of feet){
  let q=[a],pa=new Map([[a,-1]]);for(let i=0;i<q.length;i++)for(const x of tg[q[i]])if(!pa.has(x)){pa.set(x,q[i]);q.push(x);}
  for(let x=b;x!==-1;x=pa.get(x))used.add(x);paths++;
 }}
 const diameter=feet.reduce((d,v)=>Math.max(d,...feet.map(w=>dist(v,w))),0);
 assert(used.size<=1+diameter*leaves.length,"spanning footprint");
}
for(let t=0;t<1000;t++){const n=6+(next()%4),k=3+(next()%4),h=2+(next()%3);
 const tree=Array.from({length:n-1},(_,i)=>[i+1,next()%(i+1)]),extra=[],assign=Array.from({length:k},()=>next()%h),inc=[];
 for(let l=0;l<k;l++){inc.push([next()%n,n+l]);if(next()%6===0){const v=next()%n;if(!inc.some(([a,b])=>a===v&&b===n+l))inc.push([v,n+l]);}}
 run(n,k,h,tree,extra,assign,inc);
}
// repeated arm fixtures: separated cubic leaves, common core label and residual hub, with private labels.
for(let m=2;m<=10;m++){
 const n=7*m+2,k=m+1,h=2,tree=[];
 for(let i=0;i<n-m-1;i++)tree.push([i,i+1]);
 for(let i=0;i<m;i++)tree.push([5*i+1,n-m+i]);
 const inc=[];for(let i=0;i<m;i++){inc.push([n-m+i,n]);inc.push([n-m+i,n+1+i]);}
 run(n,k,h,tree,[],[0,...Array(m).fill(1)],inc);
}
console.log(JSON.stringify({fixtures,rejected,stars,paths,armPairs,clean}));