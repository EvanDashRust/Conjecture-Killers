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

let fixtures=0,stripChecks=0,endChecks=0,rootChecks=0,exactDepthChecks=0,arith=0,derivativeChecks=0;
for(let tr=0;tr<150;tr++){
 let D=20+rng(30),L=[0],R=[0],n=1,es=[];
 for(let i=1;i<D;i++){L.push(n++);R.push(n++);}
 L.push(n);R.push(n++);
 for(let i=1;i<=D;i++){es.push([L[i-1],L[i]],[R[i-1],R[i]]);if(i<D&&rng(3)===0)es.push([L[i],R[i]]);}
 let g=adj(n,es),dep=reach(g,0).d;
 for(let trial=0;trial<9;trial++){
  let a=trial===0?0:rng(D-3),b=a+2+rng(D-a-2),d=b-a-1;ck(b<D,'both cuts real');
  let cuts=[a,b],deleted=new Set(es.map(([u,v],i)=>dep[u]!==dep[v]&&cuts.includes(Math.min(dep[u],dep[v]))?i:-1).filter(i=>i>=0));
  let {lab,cs,terms,T,C,forest,byComp}=setup(g,es,deleted);
  let count=c=>es.filter(([u,v])=>Math.min(dep[u],dep[v])===c&&Math.max(dep[u],dep[v])===c+1).length;
  let hm=count(a),hp=count(b),x=lab[L[a+1]];
  ck(lab[L[b]]===x,'true central geodesic lies in residual component');
  ck(reach(T,L[a+1]).d[L[b]]>=d,'real tree span');stripChecks++;
  let active=forest.map(([u,v],i)=>reach(C,u,()=>true,j=>j!==i).d[v]>=0);
  let endSeg=[0,0],endLen=[0,0];
  for(let j=0;j<cs.length;j++){
   let minus=cs[j].every(u=>dep[u]<=a),plus=cs[j].every(u=>dep[u]>b);
   if(!minus&&!plus){ck(cs[j].every(u=>dep[u]>a&&dep[u]<=b),'central compartment');continue;}
   let idx=minus?0:1;
   let marked=u=>terms[j].has(u)||T[u].length!==2,seen=new Set();
   for(let u of cs[j])if(T[u].length&&marked(u))for(let[v,f]of T[u])if(!seen.has(f)){
    let prev=u,y=v;seen.add(f);
    while(!marked(y)){let[z,ff]=T[y].find(([j])=>j!==prev);seen.add(ff);prev=y;y=z;}
    if(active[f])endSeg[idx]++;
   }
   for(let f of byComp[j])if(active[f]){
    endLen[idx]++;let[u,v]=forest[f],reach1=reach(T,u,()=>true,e=>active[e]).d,ts=[...terms[j]].filter(x=>reach1[x]>=0);
    ck(ts.length>0&&ts.every(x=>dep[x]===(minus?a:b+1)),'real end terminals at one face');
    ck(Math.abs(dep[u]-(minus?a:b+1))<=reach1[ts[0]],'true depth bound');exactDepthChecks++;
   }
  }
  ck(endSeg[0]<=2*hm&&endSeg[1]<=2*hp,'only adjacent end cut creates end tree segments');endChecks++;
  if(a===0){ck(hm===2&&endSeg[0]===0&&endLen[0]===0,'root singleton has zero end tree cost');rootChecks++;}
  let s=dep.filter(x=>x===b||x===b+1).length;
  ck(hp<=3*s,'degree-three cut law'); 
 }
 fixtures++;
}
let delta=1/4,p=1/(1-delta),C0=5;
for(let j=0;j<5000;j++){
 let h=2+rng(100),y=100+rng(50000),d=h*y,t=h+1,m=.001*t*Math.pow(d/t,p)*rng(1001)/1000;
 ck(Math.pow(m,1-delta)*Math.pow(t,delta)<=Math.pow(.001,1-delta)*d+1e-7,'exact power inversion');
 let x=1+rng(1000000);
 ck(Math.sqrt(x*Math.log(2+x))<=3*Math.pow(x,1-delta),'square-root-log absorbed in block error');
 let H=h+rng(200),a0=1/(32*C0*C0),V=a0*d*d/(H*Math.log(2+d/H)),M=V*rng(1001)/1000;
 ck(C0*Math.sqrt(H*M*Math.log(2+M/H))<=d/4+1e-7,'receiver threshold square root absorption');
 // Rearrangement of the thick alternative and of the suffix threshold,
 // allowing an arbitrary actual two-layer cut count h.
 let thick=.01*Math.pow(d,p)/Math.pow(h,p-1),h1=Math.pow(.01*Math.pow(d,p)/thick,1/(p-1));
 ck(Math.abs(h1-h)<=1e-7*h,'thick branch derivative inversion');
 let out=.01*d*d/(h*Math.log(2+d/h)),h2=.01*d*d/(out*Math.log(2+d));
 ck(h+1e-8>=h2,'outer branch derivative inversion');derivativeChecks++;
 arith++;
}
console.log(JSON.stringify({fixtures,stripChecks,endChecks,rootChecks,exactDepthChecks,arith,derivativeChecks}));
