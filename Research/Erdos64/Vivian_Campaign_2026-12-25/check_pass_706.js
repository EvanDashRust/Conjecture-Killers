// Pass 706: exact shell interfaces only. Deterministic synthetic fixtures,
// not a dyadic-free census or a proof of the signed comparison theorem.
let seed=706;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function check(p,msg){if(!p)throw Error(msg);}
function graph(n){return Array.from({length:n},()=>new Set());}
function edge(g,u,v){if(u!==v){g[u].add(v);g[v].add(u);}}
function bfs(g,s,allow=()=>true){let d=Array(g.length).fill(-1),q=[];for(let u of s){if(allow(u)&&d[u]<0){d[u]=0;q.push(u);}}for(let j=0;j<q.length;j++){let u=q[j];for(let v of g[u])if(d[v]<0&&allow(v)){d[v]=d[u]+1;q.push(v);}}return d;}
let unionChecks=0,prefixChecks=0,frontChecks=0;
for(let trial=0;trial<240;trial++){
 let n=70+rand(90),g=graph(n);for(let i=1;i<n;i++){edge(g,i,i-1);if(i>4&&rand(6)===0)edge(g,i,i-1-rand(Math.min(8,i-1)));}
 let d=bfs(g,[0]),D=Math.max(...d),live=new Set();
 for(let i=0;i<1+rand(6);i++){let a=rand(D+1),b=Math.min(D,a+rand(8));for(let j=a;j<=b;j++)live.add(j);}
 const k=[...live];let b=0;for(let x of k)if(!live.has(x-1))b++;
 let dist=d.map(x=>Math.min(...k.map(y=>Math.abs(x-y))));
 let prev=new Set();
 for(let t=0;t<=Math.max(...dist)+1;t++){
  let U=new Set(d.map((_,i)=>i).filter(i=>dist[i]<=t));let fresh=[...U].filter(i=>!prev.has(i));
  if(t){check(fresh.every(i=>dist[i]===t),'fresh shell depth');check(fresh.length===dist.filter(x=>x===t).length,'fresh cardinality');
   let bad=[...U].filter(i=>[...g[i]].some(j=>!U.has(j)));check(bad.every(i=>fresh.includes(i)),'lost stars outside shell');
   check(new Set(fresh.map(i=>d[i])).size<=2*b,'front count');unionChecks++;frontChecks++;
  }prev=U;
 }
 let a=rand(D+1);for(let t=1;t<=D-a;t++){
  let M=d.filter(x=>x<=a+t).length,old=d.filter(x=>x<a+t).length;check(M-old===d.filter(x=>x===a+t).length,'one-front ball shell');prefixChecks++;
 }
}
let haloChecks=0,halos=0,sites=0,distanceChecks=0;
for(let trial=0;trial<80;trial++){
 let arms=3+rand(4),g=graph(1),proj=[0],isT=[true],segments=[];
 function site(p,t){let i=g.length;g.push(new Set());proj.push(p===undefined?i:p);isT.push(t);return i;}
 for(let a=0;a<arms;a++){
  let R=10+rand(6),l=9*R+rand(25),seg=[0],p=0;
  for(let j=1;j<=l;j++){let u=site(undefined,true);edge(g,p,u);seg.push(u);p=u;}
  segments.push({R,l,seg});
  let rows=[];
  for(let j=0;j<=l;j++){
   let col=[seg[j]],q=seg[j];for(let j2=1;j2<=1+rand(9);j2++){let u=site(seg[j],false);edge(g,q,u);col.push(u);q=u;}
   rows.push(col);
  }
  // Each new edge projects to the same or neighboring tree site; projection
  // certifies the tree's edge minimum for its leaf terminals.
  for(let j=1;j<rows.length;j++)for(let k=1;k<Math.min(rows[j].length,rows[j-1].length);k++)
   if(rand(3)!==0)edge(g,rows[j][k],rows[j-1][k]);
 }
 for(let u=0;u<g.length;u++)for(let v of g[u])check(proj[u]===proj[v]||g[proj[u]].has(proj[v]),'nonexpansive tree projection');
 let claimed=new Set();
 for(let {R,l,seg} of segments){
  let source=seg.slice(3*R,l-3*R+1),central=new Set(seg.slice(2*R,l-2*R+1)),sset=new Set(source),ds=bfs(g,source,u=>!isT[u]||sset.has(u));
  let old=central, max=Math.floor(R/2)-1;
  for(let t=0;t<=max;t++){
   let W=new Set([...central,...ds.map((_,u)=>u).filter(u=>!isT[u]&&ds[u]>=1&&ds[u]<=t)]);
   if(t){
    let fresh=new Set([...W].filter(u=>!old.has(u)));let collars=new Set([...central].filter(u=>!sset.has(u)));
    let defects=[...W].filter(u=>[...g[u]].some(v=>!W.has(v)));
    check(defects.every(u=>collars.has(u)||fresh.has(u)),'halo loss beyond collar/fresh shell');
    check(defects.length<=2*R+fresh.size,'halo lost-star bound');
    check([...fresh].every(u=>ds[u]===t),'exact halo shell');haloChecks++;
   }
   let d=bfs(g,[seg[2*R]],u=>W.has(u));check(d[seg[l-2*R]]===l-4*R,'exact physical central distance');distanceChecks++;old=W;
  }
  for(let u of old){check(!claimed.has(u),'variable guard overlap');claimed.add(u);}halos++;sites+=old.size;
 }
}
let arithmetic=0;const C=8,a=1/(32*C*C),b=1/(2*C);
for(let t=0;t<5000;t++){
 let H=1+rand(100),S=32+rand(100000),m=a*S*S/(H*Math.log(2+S/H))*rand(1001)/1000;
 if(S>=4*C){check(C*Math.sqrt(H*m*Math.log(2+m/H))<=S/4+1e-8,'square root absorption');check((S-C-C*Math.sqrt(H*m*Math.log(2+m/H)))/C>=b*S-1e-8,'fresh shell lower bound');}
 arithmetic++;
}
console.log(JSON.stringify({unionChecks,prefixChecks,frontChecks,haloChecks,halos,sites,distanceChecks,arithmetic}));
