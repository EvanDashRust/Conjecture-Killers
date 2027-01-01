// Pass 707: synthetic cut/forest geometry, not dyadic-cycle avoidance.
let seed=707;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(p,s){if(!p)throw Error(s);}
function adj(n,es){let g=Array.from({length:n},()=>[]);es.forEach(([u,v],i)=>{g[u].push([v,i]);g[v].push([u,i]);});return g;}
function reach(g,s,allowV=()=>true,allowE=()=>true){let d=Array(g.length).fill(-1),p=Array(g.length).fill(-1),q=[];if(!allowV(s))return {d,p};d[s]=0;q.push(s);for(let j=0;j<q.length;j++)for(let [v,i]of g[q[j]])if(d[v]<0&&allowV(v)&&allowE(i)){d[v]=d[q[j]]+1;p[v]=q[j];q.push(v);}return {d,p};}
function components(g,allowE=()=>true){let lab=Array(g.length).fill(-1),cs=[];for(let i=0;i<g.length;i++)if(lab[i]<0){let d=reach(g,i,()=>true,allowE).d,c=[];for(let j=0;j<d.length;j++)if(d[j]>=0){lab[j]=cs.length;c.push(j);}cs.push(c);}return {lab,cs};}

function blocks(n,es){
 let g=adj(n,es),disc=Array(n).fill(-1),low=Array(n).fill(0),stack=[],time=0,B=[];
 function dfs(u,pe){disc[u]=low[u]=time++;for(let[v,e]of g[u]){
  if(e===pe)continue;
  if(disc[v]<0){stack.push(e);dfs(v,e);low[u]=Math.min(low[u],low[v]);if(low[v]>=disc[u]){let a=[],f;do{f=stack.pop();a.push(f);}while(f!==e);B.push(a);}}
  else if(disc[v]<disc[u]){stack.push(e);low[u]=Math.min(low[u],disc[v]);}
 }}
 for(let u=0;u<n;u++)if(disc[u]<0)dfs(u,-1);
 return B;
}
function decompose(Ges,n,marks){
 let be=blocks(n,Ges),bs=be.map(es=>new Set(es.flatMap(e=>Ges[e]))),inc=Array.from({length:n},()=>[]),eid=Array(Ges.length);
 for(let i=0;i<be.length;i++){for(let u of bs[i])inc[u].push(i);for(let e of be[i])eid[e]=i;}
 let rel=new Set([...marks]);for(let u=0;u<n;u++)if(inc[u].length>=2)rel.add(u);
 let t=Array.from({length:n+be.length},()=>[]);
 for(let u of rel)for(let i of inc[u]){t[u].push(n+i);t[n+i].push(u);}
 let special=new Set();for(let i=0;i<be.length;i++)if(t[n+i].length!==2||t[n+i].some(u=>marks.has(u)||t[u].length>=3))special.add(i);
 let seen=new Set(),chains=[];
 for(let i=0;i<be.length;i++)if(!special.has(i)&&!seen.has(i)){
  let cq=[i];seen.add(i);
  for(let z=0;z<cq.length;z++)for(let u of t[n+cq[z]])if(!marks.has(u)&&t[u].length===2)for(let x of t[u])if(x>=n&&!special.has(x-n)&&!seen.has(x-n)){seen.add(x-n);cq.push(x-n);}
  let nodes=new Set(cq.flatMap(x=>[...bs[x]])),ends=[...nodes].filter(u=>rel.has(u)&&inc[u].filter(i=>cq.includes(i)).length===1);
  ck(ends.length===2,'clean chain exactly two real ends');
  if(cq.length===1){special.add(cq[0]);continue;}
  chains.push({blocks:cq,nodes,ends,open:new Set([...nodes].filter(u=>!ends.includes(u)))});
 }
 return {be,bs,inc,eid,special,chains,t};
}

let menus=0,gapWitnesses=0,marginTests=0,cycles=0,chainVisits=0,outsidePortionChecks=0;
for(let tr=0;tr<4000;tr++){
 let n=1+rng(5),A=3+rng(15),B=A+1+rng(6),sets=[];
 for(let i=0;i<n;i++){let z=new Set(),k=2+rng(6);for(let j=0;j<k;j++)z.add(1+rng(32));sets.push([...z].sort((a,b)=>a-b));}
 let sums=new Set([0]);for(let s of sets){let next=new Set();for(let a of sums)for(let b of s)next.add(a+b);sums=next;}
 let lo=Math.min(...sums)+A,hi=Math.max(...sums)+B,ds=[];
 for(let d=4;d<=hi;d*=2)if(d>=lo&&![...sums].some(x=>x+A<=d&&d<=x+B))ds.push(d);
 for(let d of ds){
  let cur=sets.map(s=>s[0]),total=cur.reduce((a,b)=>a+b,0),found=false;
  for(let j=0;j<sets.length&&!found;j++)for(let i=1;i<sets[j].length;i++){
   let old=total,total2=total+sets[j][i]-sets[j][i-1];
   if(old+B<d&&d<total2+A){ck(sets[j][i]-sets[j][i-1]>=B-A+2,'consecutive actual menu gap');let f=old-sets[j][i-1];ck(d-f-B>sets[j][i-1]&&d-f-A<sets[j][i],'entire translated missing band');found=true;gapWitnesses++;break;}
   total=total2;cur[j]=sets[j][i];
  }
  ck(found,'missing hull power yields actual single-menu jump');
 }
 menus++;
}
for(let tr=0;tr<100;tr++){
 let n=2,es=[],s=0,t=1;
 function arm(k){let prev=s,path=[s];for(let i=0;i<k;i++){
  let end=i===k-1?t:n++,x=n++,y=n++;es.push([prev,x],[x,end],[prev,y],[y,end]);path.push(x,end);prev=end;
 }return path;}
 let Q=arm(6+rng(6)),P=arm(15+rng(20)),W=arm(15+rng(20)),C=P.concat(W.slice(1,-1).reverse());
 let H=adj(n,es),root=Q[2+rng(Q.length-4)],dep=reach(H,root).d,D=Math.max(...dep),j=2+rng(D-2);
 let Gset=new Set(dep.map((d,u)=>d<=j?u:-1).filter(u=>u>=0)),Ges=es.filter(([a,b])=>Gset.has(a)&&Gset.has(b));
 let marks=new Set([root,...[...Gset].filter(u=>H[u].some(([v])=>!Gset.has(v))),...[s,t].filter(u=>Gset.has(u))]);
 let {chains}=decompose(Ges,n,marks);
 if(C.every(u=>Gset.has(u)))continue;
 let cset=new Set(C),outer=0;for(let i=0;i<C.length;i++)if(!Gset.has(C[i])||!Gset.has(C[(i+1)%C.length]))outer++;
 ck(outer<=2*C.filter(u=>!Gset.has(u)).length,'outer cycle edges charge real outside vertices');outsidePortionChecks++;
 for(let Qc of chains){
  let ids=C.map((u,i)=>Qc.open.has(u)?i:-1).filter(i=>i>=0);
  if(!ids.length)continue;
  let starts=ids.filter(i=>!Qc.open.has(C[(i+C.length-1)%C.length])),ends=ids.filter(i=>!Qc.open.has(C[(i+1)%C.length]));
  ck(starts.length===1&&ends.length===1,'cycle with outside vertex visits open two-ended region exactly once');
  ck(Qc.ends.includes(C[(starts[0]+C.length-1)%C.length])&&Qc.ends.includes(C[(ends[0]+1)%C.length]),'cycle visits through real ends');
  chainVisits++;
 }
 cycles++;
}
for(let j=0;j<5000;j++){
 let P=1000+rng(1000000),c=.05,C=20,eta=c/(16*C),U=eta*P*rng(1001)/1000,S=c*P/(8*C)*rng(1001)/1000;
 let margin=c*P-C*S-C*U;
 ck(margin>c*P/2,'large block circumference absorption');
 let ell=100+rng(100000),outer=rng(ell),err=.001*ell,nu=.1;
 if(outer>=nu*(ell-outer)-err)ck(outer>=(nu-.001)/(1+nu)*ell-1e-8,'cycle outer fraction rearrangement');marginTests++;
}
console.log(JSON.stringify({menus,gapWitnesses,marginTests,cycles,chainVisits,outsidePortionChecks}));
