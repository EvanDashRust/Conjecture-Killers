// Pass 973 deterministic exact two-contact descent and maximum triangle controls.
const ck=(x,m)=>{if(!x)throw Error(m)};
let seed=0x5f3d9;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
let hosts=0,parts=0,traversals=0,tails=0,triangles=0,prices=0;
const n=6,s=n,t=n+1;
for(let run=0;run<350;run++){
 let adj=Array.from({length:n+2},()=>[]);
 function e(a,b){if(!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}}
 e(s,0);e(n-1,t);for(let i=0;i+1<n;i++)e(i,i+1);e(s,t);
 for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(rand()%6===0)e(i,j);
 for(let i=1;i<n;i++)if(rand()%8===0)e(s,i);
 for(let i=0;i<n-1;i++)if(rand()%8===0)e(t,i);
 const paths=(a,b,allowed,skipMarker=false)=>{let out=[];const dfs=(v,p)=>{if(v===b){out.push(p);return}for(let w of adj[v])if(!p.includes(w)&&allowed.has(w)&&!(skipMarker&&((v===s&&w===t)||(v===t&&w===s))))dfs(w,[...p,w])};dfs(a,[a]);return out};
 let V=new Set(Array.from({length:n+2},(_,i)=>i)),ST=paths(s,t,V,true);
 let P=Math.max(...ST.map(p=>p.length-1));let C=[];
 for(let mask=1;mask<1<<n;mask++){
  let U=new Set([...V].filter(v=>v<n&&(mask>>v&1)));
  if([...U].some(v=>adj[v].includes(t)))continue;
  let a=[...U][0],q=[a],seen=new Set(q);for(let i=0;i<q.length;i++)for(let w of adj[q[i]])if(U.has(w)&&!seen.has(w)){seen.add(w);q.push(w)}
  if(seen.size!==U.size)continue;
  let B=[...new Set([...U].flatMap(v=>adj[v].filter(w=>!U.has(w))))];
  if(B.length===2)C.push({U,B,mask});
 }
 C=C.filter(a=>!C.some(b=>a.mask!==b.mask&&(a.mask&b.mask)===a.mask));
 for(let i=0;i<C.length;i++){
  let {U,B}=C[i];parts++;
  for(let j=0;j<i;j++){ck([...U].every(v=>!C[j].U.has(v)&&adj[v].every(w=>!C[j].U.has(w))),"max pieces disjoint/nonadjacent")}
  let ref=ST.find(p=>p.some(v=>U.has(v)));ck(ref,"through piece");
  let j=ref.findIndex(v=>U.has(v)),k=ref.findLastIndex(v=>U.has(v));
  ck(U.has(ref[j])&&U.has(ref[k])&&ref.slice(j,k+1).every(v=>U.has(v)),"one traverse");
  let a=ref[j-1],b=ref[k+1];ck(B.includes(a)&&B.includes(b)&&a!==b,"true ports");
  for(let p of paths(a,b,new Set([...U,a,b]),true)){
   if(p.length===2)continue;
   let full=[...ref.slice(0,j-1),...p,...ref.slice(k+2)];ck(new Set(full).size===full.length,"fixed flank simple");
   ck(full.length-1<=P,"through cap");traversals++;
  }
 }
 for(let v=0;v<n;v++)for(let Q of paths(s,v,new Set([...V].filter(x=>x!==t)),true)){
  let a=C.find(z=>z.U.has(v));if(!a)continue;
  let j=Q.length-1;while(j>0&&a.U.has(Q[j-1]))j--;ck(j>0&&Q.slice(j).every(w=>a.U.has(w))&&a.B.includes(Q[j-1]),"last endpoint tail");tails++;
 }
 hosts++;
}
// Distinct physical labels with connected ordinary chain; exact maximum triangle.
for(let k=0;k<500;k++){
 let g=Array.from({length:7},()=>[]);
 function e(a,b){if(!g[a].includes(b)){g[a].push(b);g[b].push(a)}}
 for(let i=0;i<3;i++)e(i,i+1);for(let i=0;i<4;i++)for(let j=i+2;j<4;j++)if(rand()%3===0)e(i,j);
 for(let l=4;l<7;l++){e(l,rand()%4);if(rand()%3===0)e(l,rand()%4)}
 let M={};for(let a=4;a<7;a++)for(let b=a+1;b<7;b++){
  let p=0;const dfs=(v,P)=>{if(v===b){p=Math.max(p,P.length-1);prices++;return}for(let w of g[v])if(!P.includes(w)&&(w===b||w<4))dfs(w,[...P,w])};dfs(a,[a]);M[[a,b]]=p;
 }
 for(let a=4;a<7;a++)for(let b=a+1;b<7;b++){let c=15-a-b;const p=(x,y)=>M[[Math.min(x,y),Math.max(x,y)]];ck(p(a,b)<=p(a,c)+p(b,c),"maximum triangle");triangles++}
}
console.log(JSON.stringify({hosts,parts,traversals,tails,triangles,prices}));
