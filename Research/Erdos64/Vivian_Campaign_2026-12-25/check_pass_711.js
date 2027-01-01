// Pass 707: synthetic cut/forest geometry, not dyadic-cycle avoidance.
let seed=707;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(p,s){if(!p)throw Error(s);}
function adj(n,es){let g=Array.from({length:n},()=>[]);es.forEach(([u,v],i)=>{g[u].push([v,i]);g[v].push([u,i]);});return g;}
function reach(g,s,allowV=()=>true,allowE=()=>true){let d=Array(g.length).fill(-1),p=Array(g.length).fill(-1),q=[];if(!allowV(s))return {d,p};d[s]=0;q.push(s);for(let j=0;j<q.length;j++)for(let [v,i]of g[q[j]])if(d[v]<0&&allowV(v)&&allowE(i)){d[v]=d[q[j]]+1;p[v]=q[j];q.push(v);}return {d,p};}
function components(g,allowE=()=>true){let lab=Array(g.length).fill(-1),cs=[];for(let i=0;i<g.length;i++)if(lab[i]<0){let d=reach(g,i,()=>true,allowE).d,c=[];for(let j=0;j<d.length;j++)if(d[j]>=0){lab[j]=cs.length;c.push(j);}cs.push(c);}return {lab,cs};}
function setup(g,es,deleted){
 let {lab,cs}=components(g,i=>!deleted.has(i)),terms=cs.map(()=>new Set()),qes=[],ce=[];
 for(let i of deleted){let [u,v]=es[i];terms[lab[u]].add(u);terms[lab[v]].add(v);qes.push([lab[u],lab[v]]);ce.push([u,v]);}
 let forest=[],byComp=cs.map(()=>[]);
 for(let j=0;j<cs.length;j++){
  let ts=[...terms[j]];if(ts.length<2)continue;
  let {p}=reach(g,ts[0],()=>true,i=>!deleted.has(i)),used=new Set();
  for(let u of ts)while(p[u]>=0){if(used.has(u))break;used.add(u);u=p[u];}
  for(let u of used){byComp[j].push(forest.length);forest.push([u,p[u]]);}
 }
 let Q=adj(cs.length,qes),T=adj(g.length,forest),C=adj(g.length,[...forest,...ce]);
 return {lab,cs,terms,Q,T,C,forest,byComp};
}

let fixtures=0,seedCount=0,spanChecks=0,cutCountChecks=0,multiReuse=0,pureChecks=0,unionLayerChecks=0,collarChecks=0,arith=0;
for(let tr=0;tr<100;tr++){
 let q=2+rng(5),r=4+rng(8),g=6+rng(12),stride=2*r+g,L=q*stride,n=2*L,es=[];
 for(let i=0;i<L;i++){es.push([i,(i+1)%L],[L+i,L+(i+1)%L]);if(rng(3)!==0)es.push([i,L+i]);}
 // Guarantee connections between rails without changing circular coordinate.
 if(!es.some(([u,v])=>u<L&&v>=L)){es.push([0,L],[stride,L+stride]);}
 let G=adj(n,es),roots=Array.from({length:q},(_,i)=>i*stride),rs=roots.map((_,i)=>tr%2?r:r-rng(3)),ds=roots.map(u=>reach(G,u).d),label=Array(n).fill(-1);
 for(let j=0;j<q;j++)for(let u=0;u<n;u++)if(ds[j][u]<=rs[j]){ck(label[u]===-1,'balls disjoint');label[u]=j;}
 for(let u=0;u<n;u++)for(let [v]of G[u])ck(label[u]===-1||label[v]===-1||label[u]===label[v],'no cross-ball edges');
 let D=new Set(),H=0,h0=0,hs=Array(q).fill(0);
 for(let i=0;i<es.length;i++){
  let[u,v]=es[i],a=label[u],b=label[v];
  if(a!==b&&(a>=0||b>=0)){D.add(i);H++;hs[a>=0?a:b]++;}
  else if(roots.includes(u)||roots.includes(v)){D.add(i);h0++;}
 }
 ck(h0<=3*q&&H>=2*q&&D.size===H+h0,'actual cut charges');cutCountChecks++;
 let {lab,cs,terms,T,C,forest,byComp}=setup(G,es,D),active=forest.map(([u,v],i)=>reach(C,u,()=>true,j=>j!==i).d[v]>=0);
 let closure=components(C,i=>i>=forest.length||active[i]);
 let Lend=Array(closure.cs.length).fill(0),touch=closure.cs.map(()=>new Set());
 for(let i=0;i<forest.length;i++)if(active[i]){
  let[u,v]=forest[i];ck(label[u]===label[v],'tree stays in its true region');
  if(label[u]<0)Lend[closure.lab[u]]++;else touch[closure.lab[u]].add(label[u]);
 }
 for(let i of D){let[u,v]=es[i];if(label[u]>=0)touch[closure.lab[u]].add(label[u]);if(label[v]>=0)touch[closure.lab[v]].add(label[v]);}
 let k=Math.floor((g-1)/2);
 for(let c=0;c<touch.length;c++)if(touch[c].size>=2){
  ck(Lend[c]>=touch[c].size*(k-1),'remote reuse receiver length');multiReuse++;
 }else if(touch[c].size===1){
  let j=[...touch[c]][0];
  for(let u of closure.cs[c])if(label[u]===-1&&terms[lab[u]].has(u)&&G[u].some(([v,i])=>D.has(i)))ck(G[u].every(([v,i])=>!D.has(i)||label[v]===j),'pure receiver terminal attaches to its unique ball');
  pureChecks++;
 }
 for(let j=0;j<q;j++){
  let P=reach(G,roots[j]),w=P.d.findIndex(d=>d===rs[j]+1);ck(w>=0,'root geodesic extends to outside');let chain=[];for(let u=w;u>=0;u=P.p[u])chain.push(u);chain.reverse();
  let a=chain[1],b=chain[rs[j]],td=reach(T,a).d;ck(lab[a]===lab[b]&&td[b]>=rs[j]-1,'one independent middle span per ball');spanChecks++;
 }
 let collars=roots.map((_,i)=>ds[i].map((x,u)=>x<=rs[i]+k?u:-1).filter(u=>u>=0)),seen=new Set();
 for(let c of collars)for(let u of c){ck(!seen.has(u),'radius-separated physical collars');seen.add(u);collarChecks++;}
 if(tr%2){for(let b=2;b<=r;b++){
  let u0=new Set(),u1=new Set(),sum=0,hb=0;for(let j=0;j<q;j++){
   for(let u=0;u<n;u++)if(ds[j][u]<=b-1)u0.add(u);for(let u=0;u<n;u++)if(ds[j][u]<=b+1)u1.add(u);
   sum+=ds[j].filter(t=>t===b||t===b+1).length;
   hb+=es.filter(([u,v])=>Math.min(ds[j][u],ds[j][v])===b&&Math.max(ds[j][u],ds[j][v])===b+1).length;
  }
  ck(u1.size-u0.size===sum&&hb<=3*sum&&hb>=2*q,'union ordinary two-layer count');unionLayerChecks++;
 }}
 fixtures++;seedCount+=q;
}

// Explicit pure closure groups on odd many ears of a large circle.
// The antipodal omitted tree edge lies between ears rather than inside an ear's
// terminal pair; each pair then has its own local closure.
let pureFixtures=0;
for(let tr=0;tr<35;tr++){
 let q=3+2*rng(3),r=4+rng(6),stride=20+2*rng(6),L=q*stride,n=L,es=[];
 for(let i=0;i<L;i++)es.push([i,(i+1)%L]);
 let roots=[];
 for(let j=0;j<q;j++){let prev=j*stride;for(let i=1;i<2*r+4;i++){let u=n++;es.push([prev,u]);prev=u;if(i===r+2)roots.push(u);}es.push([prev,j*stride+1]);}
 let G=adj(n,es),ds=roots.map(u=>reach(G,u).d),label=Array(n).fill(-1);
 for(let j=0;j<q;j++)for(let u=0;u<n;u++)if(ds[j][u]<=r){ck(label[u]<0,'pure fixture separated balls');label[u]=j;}
 let D=new Set(es.map(([u,v],i)=>label[u]!==label[v]&&(label[u]>=0||label[v]>=0)||roots.includes(u)||roots.includes(v)?i:-1).filter(i=>i>=0));
 let {lab,cs,terms,T,C,forest}=setup(G,es,D),active=forest.map(([u,v],i)=>reach(C,u,()=>true,j=>j!==i).d[v]>=0),cl=components(C,i=>i>=forest.length||active[i]),touch=cl.cs.map(()=>new Set());
 for(let f of D){let[u,v]=es[f];if(label[u]>=0)touch[cl.lab[u]].add(label[u]);if(label[v]>=0)touch[cl.lab[v]].add(label[v]);}
 let ct=0;for(let j=0;j<touch.length;j++)if(touch[j].size===1){let i=[...touch[j]][0];for(let u of cl.cs[j])if(label[u]===-1&&terms[lab[u]].has(u)&&G[u].some(([v,e])=>D.has(e)))ck(G[u].every(([v,e])=>!D.has(e)||label[v]===i),'pure fixture correct receiver terminal');ct++;pureChecks++;}
 ck(ct>=1,'explicit pure component exists');pureFixtures++;
}
let delta=.25,p=1/(1-delta);
for(let j=0;j<5000;j++){
 let q=1+rng(100),d=10+rng(1000),avg=1+rng(100000),ext=1+rng(100000),M=q*avg,Q=q*ext,D=q*d;
 ck(Math.abs(Math.pow(D,1/delta)/Math.pow(M,(1-delta)/delta)/q-Math.pow(d,1/delta)/Math.pow(avg,(1-delta)/delta))<1e-7*Math.max(1,Math.pow(d,1/delta)/Math.pow(avg,(1-delta)/delta)),'normalized thickness derivative');
 ck(Math.abs(D*D/(Q*Math.log(2+d))/q-d*d/(ext*Math.log(2+d)))<1e-7*Math.max(1,d*d/(ext*Math.log(2+d))),'normalized receiver derivative');arith++;
}
console.log(JSON.stringify({fixtures,seedCount,spanChecks,cutCountChecks,multiReuse,pureChecks,unionLayerChecks,collarChecks,pureFixtures,arith}));
