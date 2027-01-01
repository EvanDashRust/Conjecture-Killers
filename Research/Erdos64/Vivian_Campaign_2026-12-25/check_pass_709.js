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

let fixtures=0,blocks=0,gaps=0,endCounts=0,activeEndLocations=0,marginChecks=0,arithmetic=0;
for(let tr=0;tr<160;tr++){
 let w=12+rng(12),q=2+rng(5),A=rng(10),D=A+q*w+rng(10),n=1,layers=[[0]],es=[];
 for(let d=1;d<=D;d++){
  let l=[n++,n++];layers.push(l);
  if(d===1)es.push([0,l[0]],[0,l[1]]);
  else {let p=layers[d-1];es.push([p[0],l[0]],[p[1],l[1]]);if(rng(3)===0)es.push([p[0],l[1]]);}
  if(rng(3)===0)es.push(l);
 }
 let g=adj(n,es),d=reach(g,0).d;
 let cuts=[],as=[],bs=[],vol=[];
 for(let i=0;i<q;i++){let start=A+i*w,a=start+1+rng(Math.floor(w/4)),b=start+w-1-rng(Math.floor(w/4));as.push(a);bs.push(b);cuts.push(a,b);vol.push(d.filter(x=>x>start&&x<=start+w).length);}
 let Dset=new Set(es.map(([u,v],i)=>d[u]!==d[v]&&cuts.includes(Math.min(d[u],d[v]))?i:-1).filter(i=>i>=0));
 let {lab,cs,terms,T,C,forest,byComp}=setup(g,es,Dset);
 function cutcnt(a){return es.filter(([u,v])=>Math.min(d[u],d[v])===a&&Math.max(d[u],d[v])===a+1).length;}
 for(let i=0;i<q;i++){let [a,b]=[as[i],bs[i]];ck(b-a-1>=w/3,'central depth span');ck(d.filter(x=>x>a&&x<=b).length<=vol[i],'central volume in its original block');blocks++;}
 for(let i=1;i<q;i++){let [a,b]=[bs[i-1],as[i]];ck(d.filter(x=>x>a&&x<=b).length<=vol[i-1]+vol[i],'internal gap entirely in adjacent original blocks');
  ck(cutcnt(a)+cutcnt(b)<=2*(vol[i-1]+vol[i]),'actual gap interface count in fixture');gaps++;
 }
 let hminus=cutcnt(as[0]),hplus=cutcnt(bs[q-1]),endK=0;
 let active=forest.map(([u,v],i)=>reach(C,u,()=>true,j=>j!==i).d[v]>=0),Lend=[0,0];
 for(let j=0;j<cs.length;j++){
  let minus=cs[j].every(u=>d[u]<=as[0]),plus=cs[j].every(u=>d[u]>bs[q-1]);
  if(!minus&&!plus)continue;
  let intern=new Set(byComp[j]),act=byComp[j].filter(i=>active[i]);Lend[minus?0:1]+=act.length;
  let marks=u=>terms[j].has(u)||T[u].length!==2,seen=new Set();
  for(let u of cs[j])if(T[u].length&&marks(u))for(let[v,f]of T[u])if(!seen.has(f)){
   let prev=u,x=v;seen.add(f);while(!marks(x)){let [y,ff]=T[x].find(([z])=>z!==prev);seen.add(ff);prev=x;x=y;}if(active[f])endK++;
  }
  for(let f of act){let[u,v]=forest[f],ac=reach(T,u,()=>true,e=>active[e]).d,ts=[...terms[j]].filter(x=>ac[x]>=0);ck(ts.length>0,'end active subtree has true cut terminal');
   ck(ts.every(x=>d[x]=== (minus?as[0]:bs[q-1]+1)),'all terminals on one real end face');
   ck(Math.abs(d[u]-(minus?as[0]:bs[q-1]+1))<=ac[ts[0]],'active true depth reach bounded by tree path');
   activeEndLocations++;
  }
 }
 ck(endK<=2*(hminus+hplus),'end forest segment count depends only on end cuts');endCounts++;
 let margin=d.filter(x=>(x>A&&x<=as[0])||(x>bs[q-1]&&x<=A+q*w)).length;
 ck(margin<=vol[0]+vol[q-1],'exact end margins only');
 let endCount=d.filter(x=>x<=as[0]||x>bs[q-1]).length,exterior=d.filter(x=>x<=A||x>A+q*w).length;
 ck(endCount-exterior===margin,'outside full run debt identity');marginChecks++;fixtures++;
}
// Verify the shell inversion with two end counts irrespective of internal cut count,
// and the monotone margin subtraction comparison for the asymptotic exponent range.
for(let j=0;j<5000;j++){
 let w=100+rng(100000),q=1+rng(10000),S=q*w,k=1+rng(100),C0=6,a=1/(32*C0*C0),b=1/(2*C0);
 let m=a*S*S/(k*Math.log(2+S/k))*rng(1001)/1000;
 ck(C0*Math.sqrt(k*m*Math.log(2+m/k))<=S/4+1e-7,'end count absorption');
 ck((S-S/4-C0*Math.sqrt(k*m*Math.log(2+m/k)))/C0>=b*S-1e-7,'end shell increment');
 ck(Math.log(2+q*w)<=q*Math.log(2+w)+1e-9,'uniform margin log comparison');
 // Direct comparison: cost with the two end counts is stronger than the
 // same expression with all q interface counts, when these are larger.
 let h= k+q*(1+rng(50));
 ck(S*S/(k*Math.log(2+S/k))>=S*S/(h*Math.log(2+S/h))-1e-8,'end resource improvement');
 arithmetic++;
}
console.log(JSON.stringify({fixtures,blocks,gaps,endCounts,activeEndLocations,marginChecks,arithmetic}));
