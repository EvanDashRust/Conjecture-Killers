// Pass 977: finite weighted core cap and literal external spoke-bank layouts.
const ck=(b,m)=>{if(!b)throw Error(m)};
let seed=0x735c9;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
let hosts=0,paths=0,cycles=0,components=0,pairs=0,lifts=0;
for(let n=4;n<=8;n++)for(let trial=0;trial<55;trial++){
 let adj=Array.from({length:n},()=>new Map()),s=0,t=1;
 const E=(a,b,w=1+rand()%6)=>{adj[a].set(b,w);adj[b].set(a,w)};
 // wheel graph gives literal simple 3-connectivity; add further chords.
 for(let i=1;i<n;i++){if(i!==n-1)E(i,i+1);else E(i,1);E(0,i)}
 for(let i=1;i<n;i++)for(let j=i+1;j<n;j++)if(!adj[i].has(j)&&rand()%4===0)E(i,j);
 E(s,t,0); // formal marker, weight zero.
 let maxST=0;
 const dfsST=(v,seen,k)=>{if(v===t){maxST=Math.max(maxST,k);return}for(let [w,c] of adj[v])if(!(seen>>w&1)&&!(v===s&&w===t)&&!(v===t&&w===s))dfsST(w,seen|1<<w,k+c)};
 dfsST(s,1<<s,0);
 for(let a=0;a<n;a++){
  const dfs=(v,seen,len,depth)=>{paths++;ck(len<=5*maxST,"weighted arbitrary path cap");for(let [w,c] of adj[v]){
    if(w===a&&depth>=3){cycles++;ck(len+c<=2*maxST,"weighted cycle cap");}
    else if(!(seen>>w&1))dfs(w,seen|1<<w,len+c,depth+1);
  }};
  dfs(a,1<<a,0,1);
 }
 // Remove marker, expand physical ordinary core edges and add independently selectable x-w spoke intervals.
 let G=Array.from({length:n+1},()=>[]),X=n;const add=(a,b)=>{if(!G[a].includes(b)){G[a].push(b);G[b].push(a)}};
 const newv=()=>{G.push([]);return G.length-1};
 const physical=(a,b,k)=>{let p=[a];for(let i=1;i<k;i++){let v=newv();add(p.at(-1),v);p.push(v)}add(p.at(-1),b);return p};
 for(let a=0;a<n;a++)for(let [b,w] of adj[a])if(a<b&&w>0)physical(a,b,w);
 let Csz=G.length,M=new Set();for(let i=0;i<n;i++)if(rand()%3===0)M.add(i);
 if(M.size<2){M.add(0);M.add(1)}
 let S=new Map();for(let v of M){let p=[];for(let k=3;k<=7;k++)p.push(physical(X,v,k));S.set(v,p)}
 let seen=new Set();
 for(let a=0;a<Csz;a++)if(a!==X&&!M.has(a)&&!seen.has(a)){
  let q=[a];seen.add(a);
  for(let i=0;i<q.length;i++)for(let v of G[q[i]])if(v<Csz&&v!==X&&!M.has(v)&&!seen.has(v)){seen.add(v);q.push(v)}
  let I=new Set(q),L=[...new Set(q.flatMap(v=>G[v].filter(z=>M.has(z))))];components++;
  for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){pairs++;
    for(let p of S.get(L[i]))for(let q of S.get(L[j])){let ext=[...p].reverse().concat(q.slice(1));ck(new Set(ext).size===ext.length,"genuine exterior simple");ck(ext.slice(1,-1).every(v=>!I.has(v)),"misses open core");ck(ext.length-1===p.length+q.length-2,"exact price");lifts++}
  }
 }
 hosts++;
}
console.log(JSON.stringify({hosts,paths,cycles,components,pairs,lifts}));
