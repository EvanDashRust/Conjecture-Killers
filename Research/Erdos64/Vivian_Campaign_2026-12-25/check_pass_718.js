// Pass 718: actual power-path projection geometry. Generic fixtures
// may contain forbidden cycles; no assumption they are true minima.
let seed=718;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(x,msg){if(!x)throw Error(msg);}
function adj(n,es){let g=Array.from({length:n},()=>new Set());for(let[u,v]of es){g[u].add(v);g[v].add(u);}return g;}
function isCycle(G,P){return P.length>=3&&new Set(P).size===P.length&&P.every((u,i)=>G[u].has(P[(i+1)%P.length]));}
let twoStage=0,twoStagePrivate=0,strongDensity=0,fixtures=0,duplicateWitnesses=0,loops=0,liftChecks=0,triples=0,smallComponents=0,arithmetic=0,boundaryArithmetic=0;
for(let k of [1,2,3,4])for(let tr=0;tr<90;tr++){
 let len=2**k,L=4+rng(7),q=4+rng(15),n=L,es=[],paths=[];
 for(let i=0;i<q;i++){
  let a=rng(L),b=rng(L);if(len===2&&a===b)b=(b+1)%L;let path=[a],prev=a;
  for(let j=1;j<len;j++){let u=n++;path.push(u);es.push([prev,u]);prev=u;}path.push(b);es.push([prev,b]);paths.push(path);
 }
 let G=adj(n,es),P=adj(L,[]),map=new Map();
 for(let route of paths){
  let a=route[0],b=route.at(-1);
  if(a===b){ck(isCycle(G,route.slice(0,-1))&&route.length-1===len,'same-label power cycle');loops++;continue;}
  let key=Math.min(a,b)+','+Math.max(a,b);
  if(map.has(key)){
   let p=map.get(key);if(p[0]!==b)p=[...p].reverse();let C=[...route.slice(0,-1),...p.slice(0,-1)];ck(C.length===2*len&&isCycle(G,C),'duplicate endpoints genuine doubled power');duplicateWitnesses++;continue;
  }
  map.set(key,route);P[a].add(b);P[b].add(a);
 }
 let checked=0;
 function dfs(start,u,path){for(let v of P[u]){
  if(v===start&&path.length>=4&&(path.length&(path.length-1))===0){
   let physical=[];for(let j=0;j<path.length;j++){let a=path[j],b=path[(j+1)%path.length],p=map.get(Math.min(a,b)+','+Math.max(a,b));if(p[0]!==a)p=[...p].reverse();physical.push(...p.slice(0,-1));}
   ck(physical.length===len*path.length&&isCycle(G,physical),'projected power cycle lifts simple');liftChecks++;checked++;
  }else if(v>start&&!path.includes(v)&&path.length<8&&checked<25)dfs(start,v,[...path,v]);
 }}
 for(let i=0;i<L&&checked<25;i++)dfs(i,i,[i]);fixtures++;
}
for(let tr=0;tr<1000;tr++){
 let n=3+rng(40);ck(Math.floor(n/3)>=n/5,'disjoint triples on long path/cycle');triples++;
 let u=1+rng(100),b=1+rng(100),L=rng(2*b+2),Tlong=rng(10*b+6),X=rng(u+1),H=rng(X+1),Tsmall=rng(2*(L+H+b)+2);
 let sum=L+Tlong+H+Tsmall;ck(sum<=3*X+18*b+9,'low-density decomposition count');let deficit=2*L,e=sum+(X-deficit)/2;ck(e+1e-8>=7*sum/6-5*b-2.5,'density-vs-boundary arithmetic');boundaryArithmetic++;
}
for(let i=0;i<5000;i++){let A=1+rng(1000),b=Math.max(1,Math.ceil((A-6)/12));ck(b>=A/24-1e-10,'max-degree-two expansion constant');
 let eta=.001+rng(100)/1000,u=1+rng(10000),bb=Math.max(1,(eta*u-2.5)/5);ck(bb>=eta*u/10-1e-8,'sparse induced set fixed-factor');
 arithmetic++;}

for(let tr=0;tr<150;tr++){
 let b=3+rng(12),Y=4+rng(12),n=b+Y,rows=[],es=[],seen=new Set();
 for(let y=b;y<b+Y;y++)for(let x=0;x<b;x++)if(rng(3)===0&&!seen.has(x+','+y)){seen.add(x+','+y);let t=n++;rows.push([x,t,y]);es.push([x,t],[t,y]);}
 let G=adj(n,es),chosen=[],used=new Set();
 for(let y=b;y<b+Y;y++){let L=rows.filter(v=>v[2]===y);if(L.length<2)continue;let [a,c]=L,route=[a[0],a[1],y,c[1],c[0]];
  ck(route[0]!==route.at(-1)&&new Set(route).size===5,'actual second-stage endpoints and interiors');
  for(let i=1;i<route.length;i++)ck(G[route[i-1]].has(route[i]),'actual second-stage power length');
  for(let x of route.slice(1,-1)){ck(x>=b&&!used.has(x),'private second-stage route interior');used.add(x);twoStagePrivate++;}
  chosen.push(route);twoStage++;
 }
 let byPair=new Map();for(let p of chosen){let k=[p[0],p[4]].sort((a,b)=>a-b).join(',');if(byPair.has(k)){let q=byPair.get(k);if(q[0]!==p[4])q=[...q].reverse();ck(isCycle(G,[...p.slice(0,-1),...q.slice(0,-1)]),'second-stage repeat octagon');}else byPair.set(k,p);}
}
for(let j=0;j<5000;j++){
 let b=1+rng(100),l=rng(2*b+2),h=rng(300),X=h+rng(200),tl=rng(10*b+6),ts=rng(l+h+4*b+2),u=l+h+tl+ts;
 ck(u<=2*X+18*b+8,'two-stage internal excess charge');
 let D=2*l,e=u+(X-D)/2;ck(e+1e-8>=1.25*u-7*b-3,'stronger density inequality');
 let eta=.001+rng(100)/1000,n=1+rng(10000),bound=Math.max(1,(eta*n-3)/7);
 ck(bound>=eta*n/14-1e-8,'stronger fixed factor');strongDensity++;
}
console.log(JSON.stringify({twoStage,twoStagePrivate,strongDensity,fixtures,duplicateWitnesses,loops,liftChecks,triples,boundaryArithmetic,arithmetic}));
