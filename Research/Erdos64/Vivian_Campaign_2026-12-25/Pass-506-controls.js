// Pass 506: genuine interior band censuses, plus higher-range root arithmetic.
{
// Pass 506: asymmetric local band with even column <=4 and odd column <=3.
const assert=(b,m)=>{if(!b)throw Error(m)};
function run(overlap){
 const m=overlap?3:4,X=[0,1],Y=overlap?[0,2]:[2,3],y0=Y[0],y1=Y[1],a=m,b=m+1;
 const phi=Array(m).fill(0);phi[y1]=1;
 let types=[],keys=[];
 function key(v){let s=v.join(","),i=keys.indexOf(s);if(i<0){keys.push(s);i=keys.length-1}return 1n<<BigInt(i)}
 for(let ph=0;ph<2;ph++){let w=Array(m).fill(0);function f(i){if(i===m){
  let R=0n,nr=w.filter(Boolean).length;
  for(let p=0;p<m;p++)for(let q=p+1;q<m;q++)if(w[p]&&w[q]){
   let s=w[p]+w[q];if(s===2||s===4||s===8)R|=key([p,q,w[p],w[q]]);
   if((X.includes(p)&&q===y1||X.includes(q)&&p===y1)&&s===3)R|=key(["odd",p,q,w[p],w[q]]);
   if(p===y0&&q===y1&&w[p]===2&&w[q]===1)R|=key(["Y",p,q,2,1]);
  }
  types.push({id:types.length,ph,w:[...w],nr,R});return;
 }for(let z of ph===phi[i]?[0,2]:[0,1,3]){w[i]=z;f(i+1)}}f(0)}
 const leaves=types.filter(t=>t.nr>=2&&t.R!==0n);
 const pure=t=>t.w.some((w,i)=>w&&X.includes(i))&&!t.w.some((w,i)=>w&&Y.includes(i))?1:t.w.some((w,i)=>w&&Y.includes(i))&&!t.w.some((w,i)=>w&&X.includes(i))?2:0;
 let cat=[],calls=0;
 function allowed(x,y,v){return y===y1?(v===1||v===3):(v===0||v===2||v===4)}
 function localCheck(V,L,final){
  calls++;let n=m+V.length,adj=Array.from({length:n},()=>[]),ok=true;
  function edge(u,v,w){adj[u].push([v,w]);adj[v].push([u,w])}
  V.forEach((t,i)=>t.w.forEach((w,j)=>{if(w)edge(j,m+i,w)}));L.forEach(([u,v])=>edge(m+u,m+v,V[u].ph===V[v].ph?2:1));
  for(let x of X){let seen=new Set([x]);function dfs(u,c){for(let [v,w] of adj[u])if(!seen.has(v)){if(v<m){if(Y.includes(v)&&v!==x&&!allowed(x,v,c+w))ok=false;}else{seen.add(v);dfs(v,c+w);seen.delete(v)}}}dfs(x,0);if(!ok)return false}
  if(!final)return true;
  let ports=new Set();V.forEach(t=>t.w.forEach((w,i)=>{if(w)ports.add(i)}));if(ports.size<3||V.some((t,i)=>adj[m+i].length<3))return false;
  for(let s=0;s<n&&ok;s++){let seen=new Set([s]);function cyc(u,d,len){for(let [v,w] of adj[u]){
   if(v===s){if(len>=3&&d+w>=2&&((d+w)&(d+w-1))===0)ok=false}
   else if(v>s&&!seen.has(v)){seen.add(v);cyc(v,d+w,len+1);seen.delete(v)}
  }}cyc(s,0,1)}
  return ok;
 }
 function save(V,L){if(localCheck(V,L,true))cat.push({V:V.map(t=>t.id),L})}
 for(let c of types){
  save([c],[]);
  function star(j,V,L,R){for(let k=j;k<leaves.length;k++){let z=leaves[k];if(z.R&R)continue;
   let Xv=[...V,z],Xe=[...L,[0,V.length]];
   if(!localCheck(Xv,Xe,false))continue;
   if(Xv.length!==2||c.id<=z.id)save(Xv,Xe);
   if(!overlap)star(k+1,Xv,Xe,R|z.R);
  }}
  star(0,[c],[],c.R)
 }
 if(!overlap)for(let l of leaves.filter(t=>pure(t)===1))for(let r of leaves.filter(t=>pure(t)===1&&t.ph!==l.ph)){
  if(l.id>=r.id||l.R&r.R)continue;
  for(let u of types.filter(t=>t.nr>=1))for(let v of types.filter(t=>t.nr>=1)){let all=[l,u,v,r],mask=0n,ok=true;for(let t of all){if(mask&t.R)ok=false;mask|=t.R}if(ok)save(all,[[0,1],[1,2],[2,3]])}
 }
 let adj=Array.from({length:80},()=>[]),count={bases:0,direct:0,cycles:0,paths:0,final:0,degree:0,conn:0,surv:0},samples=[];
 function add(u,v,w){adj[u].push([v,w]);adj[v].push([u,w])}
 function del(u,v){assert(adj[u].at(-1)[0]===v&&adj[v].at(-1)[0]===u,"undo");adj[u].pop();adj[v].pop()}
 for(let x of X)add(a,x,0);for(let y of Y)add(b,y,0);
 function cyc(u,v,w){let hit=false,seen=new Set([u]);function f(x,d){if(hit)return;if(x===v){let p=d+w;if(p>=2&&(p&(p-1))===0)hit=true;return}for(let [y,z] of adj[x])if(y!==a&&y!==b&&!seen.has(y)){seen.add(y);f(y,d+z);seen.delete(y)}}f(u,0);return hit}
 function paths(){let ok=true,seen=new Set([a]);function f(x,d){if(!ok)return;for(let [y,z] of adj[x])if(!seen.has(y)){if(y===b){if(!allowed(-1,x,d+z))ok=false}else{seen.add(y);f(y,d+z);seen.delete(y)}}}f(a,0);return ok}
 function conn(lim,u,v){let s=0;while(s===u||s===v)s++;let seen=new Set([s]),q=[s];for(let l=0;l<q.length;l++){let x=q[l],ng=adj[x].map(z=>z[0]);if(x===a)ng.push(b);if(x===b)ng.push(a);for(let y of ng)if(y!==u&&y!==v&&!seen.has(y)){seen.add(y);q.push(y)}}return seen.size===lim-2}
 let pairs=[];for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)pairs.push([i,j,phi[i]===phi[j]?[0,2,4]:[0,1,3]]);
 function direct(i,lim,ids){count.direct++;if(i===pairs.length){count.final++;
  if(Array.from({length:lim},(_,u)=>u).some(u=>adj[u].length+((u===a||u===b)?1:0)<3)){count.degree++;return}
  for(let u=0;u<lim;u++)for(let v=u+1;v<lim;v++)if(!conn(lim,u,v)){count.conn++;return}
  count.surv++;if(samples.length<8)samples.push({ids,lim,adj:adj.slice(0,lim).map(x=>x.slice())});return;}
  let [u,v,W]=pairs[i];for(let w of W){if(!w){direct(i+1,lim,ids);continue}if(cyc(u,v,w)){count.cycles++;continue}add(u,v,w);if(paths())direct(i+1,lim,ids);else count.paths++;del(u,v)}
 }
 function rec(start,lim,mask,ids){count.bases++;direct(0,lim,ids);if(ids.length>=(overlap?1:2))return;
  for(let j=start;j<cat.length;j++){let t=cat[j],V=t.V.map(id=>types[id]),footset=new Set();V.forEach(z=>z.w.forEach((w,i)=>{if(w)footset.add(i)}));
   let side=(X.every(x=>footset.has(x))?1:0)|(Y.every(y=>footset.has(y))?2:0);if(mask&side)continue;
   let ee=[];V.forEach((z,i)=>z.w.forEach((w,k)=>{if(w)ee.push([k,lim+i,w])}));t.L.forEach(([u,v])=>ee.push([lim+u,lim+v,V[u].ph===V[v].ph?2:1]));
   let k=0,ok=true;for(let [u,v,w] of ee){if(cyc(u,v,w)){count.cycles++;ok=false;break}add(u,v,w);k++}
   if(ok&&paths())rec(j+1,lim+V.length,mask|side,[...ids,j]);else if(ok)count.paths++;
   for(let i=k-1;i>=0;i--)del(ee[i][0],ee[i][1])
  }
 }
 rec(0,m+2,0,[]);
 return {overlap,cat:cat.length,calls,sizes:cat.reduce((s,z)=>(s[z.V.length]=(s[z.V.length]||0)+1,s),{}),count,samples};
}
let out=[run(false),run(true)];for(let r of out){console.log("Asymmetric band "+JSON.stringify(r));assert(r.count.surv===0,"asymmetric band survived");}
}
{
const assert=(b,m)=>{if(!b)throw Error(m)};
function census(overlap){
 const m=overlap?3:4,X=overlap?[0,1]:[0,1],Y=overlap?[0,2]:[2,3],a=m,b=m+1;
 const phase0=Array(m).fill(0),types=[],keys=[];
 for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)for(let [p,q] of [[1,1],[1,3],[3,1],[2,2]])keys.push([i,j,p,q]);
 for(let phase=0;phase<2;phase++){
  let w=Array(m).fill(0);
  function gen(i){if(i===m){let nr=w.filter(x=>x).length,R=0;for(let k=0;k<keys.length;k++){let [x,y,p,q]=keys[k];if(w[x]===p&&w[y]===q)R|=1<<k}
   types.push({id:types.length,phase,w:[...w],nr,R});return}
   for(let z of phase?[0,1,3]:[0,2]){w[i]=z;gen(i+1)}
  }gen(0)
 }
 const leaves=types.filter(t=>t.nr>=2&&t.R!==0),pure=t=>overlap?(t.w[1]&&!t.w[2]?1:t.w[2]&&!t.w[1]?2:0):(t.w.some((w,i)=>w&&X.includes(i))&&!t.w.some((w,i)=>w&&Y.includes(i))?1:t.w.some((w,i)=>w&&Y.includes(i))&&!t.w.some((w,i)=>w&&X.includes(i))?2:0);
 let cat=[],seenCat=new Set(),calls=0;
 function check(verts,links,final=false){
  calls++;
  let n=m+verts.length,adj=Array.from({length:n},()=>[]),ed=[];
  function edge(u,v,w){adj[u].push([v,w]);adj[v].push([u,w]);ed.push([u,v,w])}
  verts.forEach((t,i)=>t.w.forEach((w,j)=>{if(w)edge(j,m+i,w)}));
  links.forEach(([u,v])=>edge(m+u,m+v,verts[u].phase===verts[v].phase?2:1));
  // All cross paths in the local component alone must cost 2 or 4.
  let ok=true;for(let x of X){
   function dfs(u,c,seen){if(!ok)return;for(let [v,w] of adj[u])if(!(seen&(1<<v))){
    if(v<m){if(Y.includes(v)&&v!==x&&(c+w!==2&&c+w!==4))ok=false;}
    else dfs(v,c+w,seen|(1<<v));
   }}dfs(x,0,1<<x)
  }
  if(!ok)return false;
  // Genuine interior cycles, including those through feet, never through contracted terminals.
  let pow=z=>z>=2&&(z&(z-1))===0;
  for(let x=0;x<n;x++){
   function cyc(u,c,seen,len){if(!ok)return;for(let [v,w] of adj[u]){
    if(v===x){if(len>=3&&pow(c+w))ok=false}
    else if(v>x&&!(seen&(1<<v)))cyc(v,c+w,seen|(1<<v),len+1)
   }}cyc(x,0,1<<x,1);if(!ok)return false;
  }
  if(!final)return true;
  let ports=new Set();verts.forEach(t=>t.w.forEach((w,i)=>{if(w)ports.add(i)}));if(ports.size<3)return false;
  if(verts.some((t,i)=>adj[m+i].length<3))return false;
  // Every edge with a nonfoot endpoint needs an actual route somewhere; do not require inside this component.
  return true;
 }
 function save(verts,links,mask,key){if(!seenCat.has(key)&&check(verts,links,true)){seenCat.add(key);cat.push({verts:verts.map(t=>t.id),links,mask})}}
 for(let center of types){
  save([center],[],center.R,"S"+center.id);
  function dfs(start,V,L,mask){
   for(let j=start;j<leaves.length;j++){let leaf=leaves[j];if(mask&leaf.R)continue;
    let U=[...V,leaf],K=[...L,[0,V.length]];
    if(!check(U,K))continue;
    let nm=mask|leaf.R;
    if(U.length!==2||center.id<=leaf.id)save(U,K,nm,"T"+U.map(t=>t.id).join(","));
    assert(U.length<=keys.length+1,"pair resource bound");dfs(j+1,U,K,nm);
   }
  }
  dfs(0,[center],[],center.R);
 }
 // diameter-three components have two pure endpoints of the same side and different phases.
 for(let l of leaves.filter(t=>pure(t)))for(let r of leaves.filter(t=>pure(t)===pure(l)&&t.phase!==l.phase)){
  if(l.id>r.id||l.R&r.R)continue;
  for(let u of types.filter(t=>t.nr>=1))for(let v of types.filter(t=>t.nr>=1)){
   let R=[l.R,u.R,v.R,r.R],mask=0,ok=true;for(let z of R){if(z&mask)ok=false;mask|=z}if(!ok)continue;
   let V=[l,u,v,r],L=[[0,1],[1,2],[2,3]];save(V,L,mask,"P"+V.map(t=>t.id).join(","));
  }
 }
 assert(cat.every(c=>c.mask!==0),"component must use a leaf resource");return {m,types,cat,calls,keys};
}

function globalEnum(data,overlap){
 const {m,types,cat}=data, a=m,b=m+1,X=[0,1],Y=overlap?[0,2]:[2,3];
 const adj=Array.from({length:120},()=>[]);
 const count={comp:0,direct:0,cycleReject:0,pathReject:0,final:0,degree:0,conn:0,surv:0},samples=[];
 function add(u,v,w){adj[u].push([v,w]);adj[v].push([u,w])}
 function del(u,v){if(adj[u].at(-1)[0]!==v||adj[v].at(-1)[0]!==u)throw Error("undo");adj[u].pop();adj[v].pop()}
 for(let x of X)add(a,x,1);for(let y of Y)add(b,y,1);
 const pow=z=>z>=2&&(z&(z-1))===0;
 function wouldCycle(u,v,w){let hit=false;const seen=new Set([u]);function f(x,c){if(hit)return;if(x===v){if(pow(c+w))hit=true;return;}for(let [y,p] of adj[x])if(y!==a&&y!==b&&!seen.has(y)){seen.add(y);f(y,c+p);seen.delete(y)}}f(u,0);return hit}
 function goodPaths(){let ok=true,seen=new Set([a]);function f(x,c){if(!ok)return;if(x===b){if(c!==2&&c!==4&&c!==6)ok=false;return}for(let [y,p] of adj[x])if(!seen.has(y)){seen.add(y);f(y,c+p);seen.delete(y)}}f(a,0);return ok}
 function conn(lim,u,v){let s=0;while(s===u||s===v)s++;let seen=new Set([s]),q=[s];for(let l=0;l<q.length;l++){let x=q[l],ng=adj[x].map(z=>z[0]);if(x===a)ng.push(b);if(x===b)ng.push(a);for(let y of ng)if(y!==u&&y!==v&&!seen.has(y)){seen.add(y);q.push(y)}}return seen.size===lim-2}
 const pairs=[];for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)pairs.push([i,j]);
 function dir(i,lim,chosen){
  count.direct++;
  if(i===pairs.length){count.final++;
   if(Array.from({length:lim},(_,u)=>u).some(u=>adj[u].length+((u===a||u===b)?1:0)<3)){count.degree++;return;}
   for(let u=0;u<lim;u++)for(let v=u+1;v<lim;v++)if(!conn(lim,u,v)){count.conn++;return}
   count.surv++;if(samples.length<5)samples.push({lim,chosen,adj:adj.slice(0,lim).map(z=>z.slice())});return;
  }
  let [u,v]=pairs[i];for(let w of [0,2,4]){
   if(w===0){dir(i+1,lim,chosen);continue}
   if(wouldCycle(u,v,w)){count.cycleReject++;continue}
   add(u,v,w);if(goodPaths())dir(i+1,lim,chosen);else count.pathReject++;del(u,v)
  }
 }
 function comp(start,lim,mask,chosen){
  count.comp++;dir(0,lim,chosen);
  for(let j=start;j<cat.length;j++){
   let z=cat[j];if(!z.mask||z.mask&mask)continue;
   let ee=[];z.verts.forEach((id,i)=>types[id].w.forEach((w,k)=>{if(w)ee.push([k,lim+i,w])}));
   z.links.forEach(([u,v])=>ee.push([lim+u,lim+v,types[z.verts[u]].phase===types[z.verts[v]].phase?2:1]));
   let k=0,ok=true;for(let [u,v,w] of ee){if(wouldCycle(u,v,w)){count.cycleReject++;ok=false;break}add(u,v,w);k++}
   if(ok&&goodPaths())comp(j+1,lim+z.verts.length,mask|z.mask,[...chosen,j]);else if(ok)count.pathReject++;
   for(let i=k-1;i>=0;i--)del(ee[i][0],ee[i][1])
  }
 }
 if(!goodPaths())return {count,samples};
 comp(0,m+2,0,[]);
 return {count,samples};
}

for(let overlap of [false,true]){let d=census(overlap),r=globalEnum(d,overlap);console.log("Even intrinsic band "+JSON.stringify({overlap,cat:d.cat.length,count:r.count,samples:r.samples}));assert(r.count.surv===(overlap?1:0),"unexpected even band survivor");if(overlap){let s=r.samples[0];assert(s.lim===5&&s.adj.slice(0,3).every(L=>L.filter(e=>e[0]<3&&e[1]===2).length===2),"even shared triangle structure");}}
}

{
let checked=0,patterns=new Set();
const normal=(u,v)=>!(u===3&&v===3||u===3&&v===4||u===4&&v===3)&&((u===2||v===2)?u===2&&v===2:true);
for(let a0=2;a0<=5;a0++)for(let a1=2;a1<=5;a1++)for(let b0=2;b0<=5;b0++)for(let b1=2;b1<=5;b1++){
 if(!normal(a0,a1)||!normal(b0,b1))continue;
 for(let e0=1;e0<=4;e0++)for(let e1=1;e1<=4;e1++){
  let p0=e0+a0+b0,p1=e1+a1+b1;
  if(p0>8||p1>8||p0%2||p1%2)continue;
  if(a0!==2&&b0!==2)throw Error("both nonthin fourth range");
  checked++;let v=a0===2?[b0,b1]:[a0,a1];patterns.add(v.slice().sort((a,b)=>a-b).join(","));
 }
}
console.log("Two-band admissible price-column inequalities "+checked+"; opposite-end pairs "+[...patterns].sort().join(";"));
}
