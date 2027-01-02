// Pass945 actual connected controls for neutral-station access recovery.
const assert=(b,m)=>{if(!b)throw Error(m)};
let hosts=0,sets=0,hulls=0,paths=0,damage=0,seed=987;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
function bfs(g,s,target,allow){let pa=new Map([[s,-1]]),q=[s];for(let i=0;i<q.length;i++){let x=q[i];if(target(x)){let p=[];while(x!==-1){p.push(x);x=pa.get(x);}return p.reverse();}for(const y of g[x])if(allow(y)&&!pa.has(y)){pa.set(y,x);q.push(y);}}return null;}
for(let trial=0;trial<600;trial++){
 const n=7+rnd()%10,A=0,B=n-1,j=n,g=Array.from({length:n+1},()=>new Set()),e=(a,b)=>{g[a].add(b);g[b].add(a);};
 for(let i=0;i<n-1;i++)e(i,i+1);
 for(let i=1;i<n-1;i++){if(rnd()%3===0)e(i,j);if(i+2<n-1&&rnd()%16===0)e(i,i+2);}
 const h=bfs(g,A,x=>x===B,x=>x!==j).length-1;if(h<4)continue;hosts++;
 for(let r=1;2*r+1<h;r++){
  const VA=new Set(),VB=new Set(),HA=new Set(),HB=new Set();
  for(const v of g[j]){const a=bfs(g,v,x=>x===A,x=>x!==j&&x!==B),b=bfs(g,v,x=>x===B,x=>x!==j&&x!==A);
   assert(a.length+b.length-2>=h,"triangle lower bound");if(a.length-1<=r){VA.add(v);a.slice(0,-1).forEach(x=>HA.add(x));}
   if(b.length-1<=r){VB.add(v);b.slice(0,-1).forEach(x=>HB.add(x));}sets++;
  }
  for(const x of HA){assert(!HB.has(x)&&![...g[x]].some(y=>HB.has(y)),"cross hull intersection");hulls++;}
  const M=new Set([...g[j]].filter(x=>g[x].size===3));
  for(const [V,far] of [[VA,B],[VB,A]]){const expect=[...M].filter(x=>!V.has(x)).length;
   let got=0;for(const v of g[j]){if(!V.has(v)&&g[v].size>=3&&g[v].size-1<3)got++;
    if(V.has(v)){const q=bfs(g,v,x=>x===far,x=>x!==j&&x!==(far===A?B:A));assert(q.length>=h-r+1,"restored lower");paths++;}}
   assert(got===expect,"damage");damage++;
  }
 }
}
console.log(JSON.stringify({hosts,sets,hulls,paths,damage}));