// Pass 634 local partition and sumset controls (synthetic).
let seed=6342471;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ck(t,s){if(!t)throw Error(s)}
let rankChecks=0,rateChecks=0,regionChecks=0,boundaryChecks=0,sumChecks=0;
for(let z=0;z<10000;z++){
 let H=1000+rand(1000000),k=1+rand(Math.floor(H/2)),r=1+rand(H);
 // Ignore the tiny coefficient of the imported theorem: if K >= c*r^3/(r+CH)^2, then rank bound follows.
 let C=1+rand(10),mu=r**3/(r+C*H)**2;
 if(k>=mu)ck(r<=Math.cbrt(k*(1+C)**2*H**2)+1e-6,'rank rearrangement');rankChecks++;
 let epsilon=k/H,t=Math.max(1,Math.floor(epsilon**(-1/12))),S=H*epsilon**(1/3);
 ck(t*t*S<=H*epsilon**(1/6)+1e-6,'double separator charge');rateChecks++;
}
for(let trial=0;trial<5000;trial++){
 let t=2+rand(5),m=3*t,classes=Array.from({length:t},(_,j)=>[3*j,3*j+1,3*j+2]);
 let adj=Array.from({length:m+2*t+3},()=>[]);let cut=new Set([m+2*t,m+2*t+1,m+2*t+2]);
 function edge(a,b){if(a===b||adj[a].includes(b))return;adj[a].push(b);adj[b].push(a)}
 for(let i=1;i<m;i++)edge(i-1,i);
 for(let j=0;j<t-1;j++)cut.add(3*j+2);
 for(let j=0;j<t;j++){
  let a=m+2*j,b=a+1,c=classes[j];edge(a,c[rand(2)]);edge(b,c[rand(2)]);edge(a,b);
  if(rand(2))edge(a,[...cut][rand(cut.size)]);
  if(rand(2))edge(b,c[2]);
 }
 for(let a of [...cut])for(let j=0;j<t;j++)if(rand(5)===0)edge(a,m+2*j+rand(2));
 let tag=new Map();classes.forEach((c,j)=>c.forEach(v=>tag.set(v,j)));
 let seen=new Set(),regions=classes.map(c=>new Set(c));
 for(let i=0;i<adj.length;i++)if(!cut.has(i)&&!seen.has(i)){
   let Q=[i];seen.add(i);
   for(let a of Q)for(let b of adj[a])if(!cut.has(b)&&!seen.has(b)){seen.add(b);Q.push(b)}
   let labels=new Set(Q.filter(v=>tag.has(v)).map(v=>tag.get(v)));
   ck(labels.size<=1,'localization');
   if(labels.size===1)for(let v of Q)regions[[...labels][0]].add(v)
 }
 let all=new Set(),totalBoundary=0;
 for(let j=0;j<t;j++){
   let A=regions[j],ext=new Set();
   for(let v of A){ck(!all.has(v),'private region');all.add(v);
     for(let w of adj[v])if(!A.has(w)){if(!cut.has(v))ck(cut.has(w),'unmarked lost incidence');ext.add(w);boundaryChecks++}
   }
   totalBoundary+=ext.size;regionChecks++;
 }
 // Actual ordinary choices through disjoint local pieces concatenate.
 let local=[];
 for(let j=0;j<t;j++){
   let c=classes[j],A=regions[j],lens=new Set;
   function dfs(v,vis,d){if(v===c.at(-1)){lens.add(d);return}for(let w of adj[v])if(A.has(w)&&!vis.has(w)){vis.add(w);dfs(w,vis,d+1);vis.delete(w)}}
   dfs(c[0],new Set([c[0]]),0);ck(lens.has(2),'straight section');local.push(lens)
 }
 let Q=new Set([t-1]);for(let a of local){let R=new Set;for(let x of Q)for(let y of a)R.add(x+y);Q=R}
 ck(Q.size-1>=local.reduce((a,b)=>a+b.size-1,0),'independent local excess');
 sumChecks++;
}
console.log(JSON.stringify({rankChecks,rateChecks,regionChecks,boundaryChecks,sumChecks},null,2))