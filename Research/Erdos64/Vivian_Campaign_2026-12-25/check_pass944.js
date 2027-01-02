// Pass944 finite actual rail/neutral-site component and closure controls.
const assert=(b,m)=>{if(!b)throw Error(m)};
let fixtures=0,sites=0,children=0,paths=0,stars=0,returns=0,seed=109;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
function bfs(g,s,target,allow){let p=new Map([[s,-1]]),q=[s];for(let i=0;i<q.length;i++){let x=q[i];if(target(x)){let a=[];while(x!==-1){a.push(x);x=p.get(x);}return a.reverse();}for(const y of g[x])if(allow(y)&&!p.has(y)){p.set(y,x);q.push(y);}}return null;}
for(let t=0;t<500;t++){
 const n=8+rnd()%6,w=0,r0=n-2,r1=n-1,R=new Set([r0,r1]),g=Array.from({length:n},()=>new Set()),e=(a,b)=>{if(a!==b){g[a].add(b);g[b].add(a);}};
 // Two internally disjoint actual paths to separate R labels.
 const middle=2+rnd()%3;
 let prev=w;for(let i=1;i<=middle;i++){e(prev,i);prev=i;}e(prev,r0);
 prev=w;for(let i=middle+1;i<n-2;i++){e(prev,i);prev=i;}e(prev,r1);
 for(let i=0;i<n-2;i++)for(let j=i+2;j<n-2;j++)if(rnd()%14===0&&!(i===0&&j===n-1))e(i,j);
 const J=bfs(g,w,x=>R.has(x),()=>true),Jset=new Set(J),t0=J.length-1;assert(t0>=2,"proper initial rail");fixtures++;
 const ordinary=Array.from({length:n-3},(_,i)=>i+1);
 for(let k=1;k<J.length;k++){
  const j=J[k],A=new Set(J.slice(0,k)),B=new Set([...J.slice(k+1),...[...R].filter(x=>!Jset.has(x))]);
  let C=new Set(ordinary.filter(x=>!Jset.has(x))),CC=[];
  while(C.size){let a=C.values().next().value,q=[a];C.delete(a);for(let i=0;i<q.length;i++)for(const x of g[q[i]])if(C.delete(x))q.push(x);CC.push(q);}
  const crosses=[];
  for(const q of CC){let U=new Set(q),L=[...new Set(q.flatMap(x=>[...g[x]].filter(y=>A.has(y)||B.has(y))))];
   if(!L.some(x=>A.has(x))||!L.some(x=>B.has(x)))continue;
   let min=Infinity;
   for(const a of L.filter(x=>A.has(x))){const Q=bfs(g,a,x=>B.has(x),x=>U.has(x)||B.has(x));assert(Q,"no cross route");min=Math.min(min,Q.length-1);}
   crosses.push({U,L,min});
  }
  const direct=[...A].some(a=>[...g[a]].some(b=>B.has(b)));if(direct||!crosses.length)continue;
  const h=Math.min(...crosses.map(x=>x.min));if(h<2)continue;sites++;
  const Q=bfs(g,w,x=>R.has(x)&&x!==j,x=>x!==j);assert(Q,"avoiding route");
  const marks=Q.map((x,i)=>({x,i})).filter(({x})=>A.has(x)||B.has(x));
  let a,b;for(let i=1;i<marks.length;i++)if(A.has(marks[i-1].x)&&B.has(marks[i].x)){a=marks[i-1];b=marks[i];break;}
  assert(a&&b&&b.i-a.i>=h,"selected cross portion");const obj=crosses.find(q=>q.U.has(Q[a.i+1]));assert(obj&&obj.U.size<ordinary.length,"strict rank");children++;
  for(const x of obj.U){assert([...g[x]].every(y=>obj.U.has(y)||obj.L.includes(y)||y===j),"lost incidence");stars++;}
  for(const a of obj.L.filter(x=>A.has(x)))for(const b of obj.L.filter(x=>B.has(x))){
   const x=J.indexOf(a),y=J.indexOf(b);assert(x>=0&&x<k,"prefix");
   if(y>=0){assert(y>k&&x+(J.length-1-y)<=t0,"nonoverlap rail shift");}
   else assert(R.has(b)&&x<=t0,"actual other target prefix");
   returns++;const q=bfs(g,a,z=>z===b,z=>obj.U.has(z)||z===b);assert(q&&q.length-1>=h,"new D");paths++;
  }
 }
}
console.log(JSON.stringify({fixtures,sites,children,paths,stars,returns}));