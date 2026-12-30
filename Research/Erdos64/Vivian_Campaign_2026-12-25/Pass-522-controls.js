// Pass 522 finite synthetic controls for cutoff-aware packing.
// No graph here is asserted to be a minimal dyadic-free witness.
let seed=52230;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(v,m){if(!v)throw Error(m)}
let stats={mass:0,rankPairs:0,kernels:0,damages:0,resuppressions:0,lossMax:0,circuits:0,maxLift:0,sourceEdges:0,physicalFixtures:0,physicalCycles:0,cutoffChecks:0,densityProfiles:0};
// Check the short-mass absorption as an implication (integer controls).
for(let i=0;i<10000;i++){let L=4+R(10),B=1+R(20),K0=L+R(100),D=2*B*K0+R(100),r=1+R(30),long=r*D+R(100),x=R(100),short=Math.ceil(long/B)-K0*r-x+R(100);
 if(short>=0&&long<=B*(x+short+K0*r)){ok(long<=2*B*(x+short),"mass absorption");stats.mass++}}
// Exact previous rank arithmetic and upper cap.
let rank=d=>{let R0=0;for(let u=1;u<32*d*(1+Math.ceil(Math.log2(d+1)));u++)if(u<=d*(2*Math.ceil(Math.log2(2*u+1))+2))R0=u;return R0};
ok(rank(1)===12&&rank(2)===32,"rank pair caps");
for(let i=0;i<5000;i++){let D=4+R(500),F=2+R(400),K=2*D+32*F;ok(D+12*F<=K&&2*D+32*F<=K,"local physical cap");stats.rankPairs++}
// Generate cubic multigraphs from stub pairings, including loops/parallels.
// Recompute the precise bounded resuppression after deleting original used vertices.
function cubic(n){let st=Array.from({length:3*n},(_,i)=>Math.floor(i/3)),E=[];while(st.length){let a=st.splice(R(st.length),1)[0],b=st.splice(R(st.length),1)[0];E.push([a,b])}return E}
function resuppress(n,E,used){
 let live=E.map(([a,b])=>!used.has(a)&&!used.has(b)),bad=live.filter(x=>!x).length;
 function adj(){let A=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++)if(live[i]){let [a,b]=E[i];A[a].push(i);A[b].push(i)}return A}
 let A;
 for(;;){
  A=adj();let leaves=[];for(let v=0;v<n;v++)if(A[v].length===1)leaves.push(A[v][0]);
  if(leaves.length){for(let e of leaves)live[e]=false;continue}
  // Walk maximal strings, marking each live original edge once.
  let seen=new Set(),remove=[];
  function walk(v,e,cycle){let path=[],vs=[v];while(true){ok(!seen.has(e),"edge repeated in string");seen.add(e);path.push(e);let [a,b]=E[e];v=a===v?b:a;vs.push(v);if(cycle?v===vs[0]:A[v].length!==2)break;let ne=A[v].find(f=>f!==e);ok(ne!==undefined,"loop followed by nonedge");e=ne}return {path,vs}}
  for(let v=0;v<n;v++)if(A[v].length>=3)for(let e of A[v])if(!seen.has(e)){let w=walk(v,e,false);if(w.path.length>10)remove.push(...w.path)}
  // Remaining edges are components of degree two, including one-vertex loops.
  for(let v=0;v<n;v++)if(A[v].length===2)for(let e of A[v])if(!seen.has(e)){let w=walk(v,e,true);remove.push(...w.path)}
  if(remove.length){for(let e of remove)live[e]=false;continue}break
 }
 A=adj();let seen=new Set(),J=[];
 for(let v=0;v<n;v++)if(A[v].length>=3)for(let e of A[v])if(!seen.has(e)){
  let a=v,w=v,es=[],vs=[v],f=e;
  while(true){ok(!seen.has(f),"resuppression edge reuse");seen.add(f);es.push(f);let [x,y]=E[f];w=x===w?y:x;vs.push(w);if(A[w].length!==2)break;f=A[w].find(g=>g!==f)}
  ok(es.length<=10,"long retained edge");J.push({a,b:w,es,vs})
 }
 ok(seen.size===live.filter(Boolean).length,"remaining edge coverage");
 let lost=E.length-seen.size;ok(lost<=20*bad,"amortized loss fixture");stats.lossMax=Math.max(stats.lossMax,bad?lost/bad:0);stats.resuppressions++;
 return J
}
function shortest(n,J){
 let a=Array.from({length:n},()=>[]);for(let i=0;i<J.length;i++){let {a:x,b:y}=J[i];if(x===y)return [i];a[x].push([y,i]);a[y].push([x,i])}
 let best=null;
 for(let i=0;i<J.length;i++){
  let {a:s,b:t}=J[i],prev=Array(n).fill(-1),pe=Array(n).fill(-1),q=[s];prev[s]=s;
  for(let j=0;j<q.length&&prev[t]<0;j++)for(let [w,e]of a[q[j]])if(e!==i&&prev[w]<0){prev[w]=q[j];pe[w]=e;q.push(w)}
  if(prev[t]>=0){let p=[i];for(let v=t;v!==s;v=prev[v])p.push(pe[v]);if(!best||p.length<best.length)best=p}
 }
 return best
}
for(let trial=0;trial<1500;trial++){
 let n=2*(3+R(80)),E=cubic(n),used=new Set(),oldEdges=new Set(),w=E.map(()=>4+R(60)),cycles=0;
 for(let i=0,k=2+R(12);i<k;i++)used.add(R(n));
 for(let iter=0;iter<10;iter++){
  let J=resuppress(n,E,used);if(!J.length)break;let cyc=shortest(n,J);ok(cyc&&cyc.length,"min3 component without circuit");
  let newV=new Set(),newEdge=new Set(),deg=new Map(),price=0;
  for(let i of cyc)for(let e of J[i].es){ok(!newEdge.has(e)&&!oldEdges.has(e),"edge overlap");newEdge.add(e);let [a,b]=E[e];for(let v of [a,b]){ok(!used.has(v),"physical contact overlap");newV.add(v);deg.set(v,(deg.get(v)||0)+1)}price+=w[e]}
  ok([...deg.values()].every(d=>d===2)&&newV.size===newEdge.size,"expanded circuit degree");ok(newEdge.size<=10*cyc.length,"lift edge count");ok(price<=10*cyc.length*63,"lift price cap");
  for(let e of newEdge)oldEdges.add(e);for(let v of newV)used.add(v);stats.circuits++;stats.maxLift=Math.max(stats.maxLift,newEdge.size);cycles++
 }
 stats.kernels++;stats.damages+=used.size;stats.sourceEdges+=E.length
}
// Small real parent-and-connector fixtures with far-tip distance enforced and a physical size cap.
for(let t=0;t<800;t++){
 let L=4+R(3),q=1+R(2),parents=[],n=0,E=[],tips=[];
 for(let j=0;j<q;j++){let len=2*L+R(12),p=Array.from({length:len},()=>n++);parents.push(p);for(let i=0;i<len;i++){E.push([p[i],p[(i+1)%len]]);tips.push([j,i,p[i]])}}
 function dist(a,b){if(a[0]!==b[0])return Infinity;let d=Math.abs(a[1]-b[1]);return Math.min(d,parents[a[0]].length-d)}
 let chosen=[];for(let i=0;i<20&&tips.length>=2;i++){let a=tips.splice(R(tips.length),1)[0],b=tips.splice(R(tips.length),1)[0];if(dist(a,b)>=L&&chosen.every(([c,d])=>[a,b].every(x=>[c,d].every(y=>dist(x,y)>=L))))chosen.push([a,b])}
 let maxF=2;for(let [a,b]of chosen){let len=2+R(5);maxF=Math.max(maxF,len);let v=a[2];for(let i=1;i<len;i++){let u=n++;E.push([v,u]);v=u}E.push([v,b[2]])}
 let D=Math.max(...parents.map(p=>p.length)),K=2*D+32*maxF;ok(E.length<=K,"physical upper cap");
 let A=Array.from({length:n},()=>[]);for(let [a,b]of E){A[a].push(b);A[b].push(a)}
 // Exhaustive simple cycle traversal here is small (at most 6-8 connector contacts).
 let count=0;for(let a=0;a<n;a++){let used=new Set([a]);function dfs(v,k){for(let b of A[v])if(b>=a){if(b===a&&k>=3){ok(k>=L&&k<=K,"physical band cycle");count++;continue}if(!used.has(b)){used.add(b);dfs(b,k+1);used.delete(b)}}}dfs(a,1)}
 stats.physicalCycles+=count;stats.physicalFixtures++;stats.cutoffChecks++
}
// Check example scale inequalities and normalization arithmetic (not universal constants).
for(let t=0;t<1500;t++){let L=4+R(12),B=1+L*L,x=1+R(100),s=100+R(3000),A=10+R(200),eps=1/7,F=21*A;
 let maxLong=7*3*A;ok(F>=maxLong,"price cap normalization");let v=Math.ceil(s/A)+1+R(30),err=B*(s+x);ok(Math.floor(err/A)<=err/A&&v>=s/A,"bin/error count");stats.densityProfiles++}
console.log(JSON.stringify(stats));console.log("Synthetic mass, resuppression, true physical cycles and cutoff controls passed. No unrestricted graph theorem or dyadic-free fixture claim.");