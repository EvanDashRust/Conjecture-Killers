// Pass 920: exact small literal incidence graphs, vertex covers, and actual path extension.
const assert=(b,m)=>{if(!b)throw Error(m)};
let tests=0,covers=0,components=0,paths=0,stars=0,matchingCases=0;
function check(n,k,edges){
 const g=Array.from({length:n+k},()=>[]);
 for(const [x,y] of edges){g[x].push(y);g[y].push(x);}
 const color=x=>x<n?-1:((x-n)&1);
 function enumerate(adj,labels,col){
  let p=[];const set=new Set(labels);
  function dfs(a,q){let x=q[q.length-1]; if(q.length>1&&set.has(x)){if(col(a)!==col(x))p.push(q);return;}
   for(const y of adj[x])if(!q.includes(y))dfs(a,q.concat(y));}
  for(const a of labels)if(col(a)===0)dfs(a,[a]);return p;
 }
 const labs=Array.from({length:k},(_,i)=>n+i);
 if(labs.some(x=>!g[x].length))return;
 const old=enumerate(g,labs,color);
 if(!old.length)return;
 const D=Math.min(...old.map(q=>q.length-1)),P=Math.max(...old.map(q=>q.length-1));
 if(D<4)return;tests++;
 const inc=edges.filter(([x,y])=>x<n&&y>=n);
 let min=n+k;
 for(let mask=0;mask<1<<(n+k);mask++){
  const C=x=>!!(mask&(1<<x));
  if(inc.some(([x,y])=>!C(x)&&!C(y)))continue;
  // remove useless promoted cover vertices
  if(g.slice(0,n).some((a,x)=>C(x)&&!a.some(y=>y>=n)))continue;
  covers++;
  const V=Array.from({length:n},(_,i)=>i).filter(C);
  const U=labs.filter(C);
  min=Math.min(min,V.length+U.length);
  const newLabs=[...V,...U],isLab=new Set(newLabs);
  const co=new Map(U.map(x=>[x,color(x)])), anchor=new Map(U.map(x=>[x,x]));
  for(const x of V){const l=g[x].filter(y=>y>=n);assert(l.every(y=>color(y)===color(l[0])),"mixed foot");
   co.set(x,color(l[0]));anchor.set(x,l[0]);}
  const keep=x=>x<n||C(x);
  const a2=g.map((a,x)=>keep(x)?a.filter(y=>keep(y)&&!(isLab.has(x)&&isLab.has(y))):[]);
  for(let x=0;x<n;x++)if(!C(x)){assert(a2[x].length===g[x].length,"lost star");stars++;}
  const np=enumerate(a2,newLabs,x=>co.get(x));
  assert(np.length>0,"no transverse component");components++;
  for(const q of np){assert(q.length>=3,"no open interior");
   const a=q[0],b=q.at(-1);
   const lift=[...(a<n?[anchor.get(a)]:[]),...q,...(b<n?[anchor.get(b)]:[])];
   assert(new Set(lift).size===lift.length,"not simple");
   assert(lift.every((x,i)=>i===0||g[x].includes(lift[i-1])),"not old path");
   assert(lift.slice(1,-1).every(x=>x<n),"not proper");
   const length=q.length-1;
   assert(length>=D-2&&length<=P,"price bound");paths++;
  }
 }
 // independent exhaustive matching test
 function match(i,used){if(i===k)return 0;let best=match(i+1,used);for(const v of g[n+i])if(!(used&(1<<v)))best=Math.max(best,1+match(i+1,used|(1<<v)));return best;}
 assert(match(0,0)===min,"Konig control");matchingCases++;
}
// Connected rails of 4 to 6 open vertices, with exhaustive two-label incidences;
// extra label and chord fixtures use seeded deterministic choices.
for(let n=4;n<=6;n++){
 const base=Array.from({length:n-1},(_,i)=>[i,i+1]);
 for(let a=1;a<(1<<n);a++)for(let b=1;b<(1<<n);b++){
  const e=base.slice();for(let v=0;v<n;v++){if(a&(1<<v))e.push([v,n]);if(b&(1<<v))e.push([v,n+1]);}check(n,2,e);
 }
}
let seed=43;const next=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;};
for(let j=0;j<2000;j++){const n=5+next()%3,k=3+next()%2;
 const e=Array.from({length:n-1},(_,i)=>[i,i+1]);
 for(let u=0;u<n;u++)for(let v=u+2;v<n;v++)if(next()%11===0)e.push([u,v]);
 for(let l=0;l<k;l++){const allowed=l%2===0?[0,1]:[n-2,n-1];let mask=1+next()%3;for(let i=0;i<2;i++)if(mask&(1<<i))e.push([allowed[i],n+l]);}
 check(n,k,e);
}
console.log(JSON.stringify({tests,covers,components,paths,stars,matchingCases}));