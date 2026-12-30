// Pass 501: finite weighted root census in the first phase-zero price range.
// For bill=h, all internal path prices in units h are 1 or 3, terminal leads h/2.
// All reported graphs are logical necessary-condition fixtures, not counterexamples.
const assert=(b,m)=>{if(!b)throw Error(m)};
const pop=x=>{let c=0;for(;x;x&=x-1)c++;return c};
const X=[0,1],Y=[2,3],basePhase=[0,0,1,1],cat=[];
for(let k=1;k<=2;k++)for(let m=0;m<1<<k;m++){
 const phase=[...basePhase,...Array.from({length:k},(_,i)=>(m>>i)&1)];
 const masks=Array.from({length:16},(_,i)=>i).filter(x=>pop(x)>=4-k);
 for(let A of masks)for(let B of k===1?[0]:masks){
  if(pop(A|B)<3)continue;
  if(k===2&&(A>B||A===B&&phase[4]>phase[5]))continue;
  let ed=[],nm=[A,B],resources=0,overlap=false;
  for(let j=0;j<k;j++){
   for(let s=0;s<2;s++)if((nm[j]&(3<<(2*s)))===(3<<(2*s))){
    const w=phase[4+j]===s?2:1,key=1<<(2*s+w-1);
    if(resources&key)overlap=true;resources|=key;
   }
   for(let u=0;u<4;u++)if(nm[j]>>u&1)ed.push([u,4+j,phase[u]===phase[4+j]?2:1]);
  }
  if(overlap)continue;
  if(k===2)ed.push([4,5,phase[4]===phase[5]?2:1]);
  let adj=Array.from({length:4+k},()=>[]);ed.forEach(([u,v,w],i)=>{adj[u].push([v,w,i]);adj[v].push([u,w,i])});
  let bad=false,ue=new Set();
  for(let x of X){let seen=new Set([x]);function dfs(u,L,ss){for(let [v,w,i] of adj[u])if(!seen.has(v)){
   if(v<4){if(Y.includes(v)){if(L+w>3||(L+w)%2===0)bad=true;else for(let j of [...ss,i])ue.add(j)}}
   else{seen.add(v);dfs(v,L+w,[...ss,i]);seen.delete(v)}
  }}dfs(x,0,[])}
  if(bad)continue; assert(ue.size===ed.length,"catalog edge coverage");
  assert(resources!==0,"component lacks pair resource");
  cat.push({k,phase:phase.slice(4),A,B,ed,resources});
 }
}
const counts={componentNodes:0,componentReject:0,directNodes:0,cycleReject:0,pathReject:0,finalGraphs:0,lowDegree:0,not3conn:0,survivors:0};
const samples=[];
let adj=Array.from({length:14},()=>[]); // 4 feet, a=4,b=5, at most 8 nonports
const a=4,b=5;
function add(u,v,w){adj[u].push([v,w]);adj[v].push([u,w])}
function del(u,v){assert(adj[u].at(-1)[0]===v&&adj[v].at(-1)[0]===u,"undo order");adj[u].pop();adj[v].pop()}
add(a,0,1);add(a,1,1);add(b,2,1);add(b,3,1);
function isPow(x){return x>=4&&(x&(x-1))===0}
function wouldCycle(u,v,w,limit){
 let found=false;
 function dfs(x,d,seen){
  if(found)return;
  if(x===v){if(isPow(d+w))found=true;return;}
  for(let [y,p] of adj[x])if(y<limit&&y!==a&&y!==b&&!(seen&(1<<y)))dfs(y,d+p,seen|(1<<y));
 }
 dfs(u,0,1<<u);return found;
}
function goodPaths(limit){
 let good=true;
 function dfs(x,d,seen){
  if(!good)return;
  if(x===b){if(d!==4&&d!==8)good=false;return}
  for(let [y,p] of adj[x])if(y<limit&&!(seen&(1<<y)))dfs(y,d+p,seen|(1<<y));
 }
 dfs(a,0,1<<a);return good;
}
function connWithout(limit,u,v){
 let s=0;while(s===u||s===v)s++;
 let seen=new Set([s]),q=[s];
 for(let i=0;i<q.length;i++){
  let x=q[i],nb=adj[x].map(z=>z[0]);if(x===a)nb.push(b);if(x===b)nb.push(a);
  for(let y of nb)if(y<limit&&y!==u&&y!==v&&!seen.has(y)){seen.add(y);q.push(y)}
 }
 return seen.size===limit-2;
}
const pairs=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)pairs.push([i,j,basePhase[i]===basePhase[j]?[0,4]:[0,2,6]]);
function direct(i,lim,chosen){
 counts.directNodes++;
 if(i===pairs.length){
  counts.finalGraphs++;
  // cap adds one degree to each terminal only; interior all >=3.
  if(Array.from({length:lim},(_,u)=>u).some(u=>adj[u].length+((u===a||u===b)?1:0)<3)){counts.lowDegree++;return}
  for(let u=0;u<lim;u++)for(let v=u+1;v<lim;v++)if(!connWithout(lim,u,v)){counts.not3conn++;return}
  counts.survivors++;if(samples.length<5)samples.push({lim,chosen,adj:adj.slice(0,lim).map(z=>z.slice())});return;
 }
 let [u,v,ws]=pairs[i];
 for(let w of ws){
  if(!w){direct(i+1,lim,chosen);continue}
  if(wouldCycle(u,v,w,lim)){counts.cycleReject++;continue}
  add(u,v,w);
  if(goodPaths(lim))direct(i+1,lim,chosen);else counts.pathReject++;
  del(u,v);
 }
}
function comp(start,lim,mask,chosen){
 counts.componentNodes++;
 direct(0,lim,chosen);
 if(chosen.length>=4)return;
 for(let j=start;j<cat.length;j++){
  let z=cat[j];if(z.resources&mask)continue;
  const map=u=>u<4?u:lim+(u-4),ee=z.ed.map(([u,v,w])=>[map(u),map(v),2*w]);
  let m=0,ok=true;
  for(let [u,v,w] of ee){
   if(wouldCycle(u,v,w,lim+z.k)){ok=false;counts.cycleReject++;break}
   add(u,v,w);m++;
  }
  if(ok&&goodPaths(lim+z.k))comp(j+1,lim+z.k,mask|z.resources,[...chosen,j]);
  else if(ok)counts.pathReject++;
  if(!ok)counts.componentReject++;
  for(let i=m-1;i>=0;i--)del(ee[i][0],ee[i][1]);
 }
}
comp(0,6,0,[]);
console.log("Component catalogue: "+cat.length+" (singleton "+cat.filter(z=>z.k===1).length+", pair "+cat.filter(z=>z.k===2).length+")");
console.log(JSON.stringify(counts));
console.log("Survivor samples "+JSON.stringify(samples));
assert(counts.survivors===0,"first-range root remains");
console.log("No admissible odd local-band graph (only genuine interior cycles checked).");

{
// Investigative census of the even internal bill for P=3g, with skeleton necessary conditions.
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
 function wouldCycle(u,v,w){let hit=false;const seen=new Set([u]);function f(x,c){if(hit)return;if(x===v){if(pow(c+w))hit=true;return;}for(let [y,p] of adj[x])if(!seen.has(y)){seen.add(y);f(y,c+p);seen.delete(y)}}f(u,0);return hit}
 function goodPaths(){let ok=true,seen=new Set([a]);function f(x,c){if(!ok)return;if(x===b){if(c!==2&&c!==4&&c!==6)ok=false;return}for(let [y,p] of adj[x])if(!seen.has(y)){seen.add(y);f(y,c+p);seen.delete(y)}}f(a,0);return ok}
 function conn(lim,u,v){let s=0;while(s===u||s===v)s++;let seen=new Set([s]),q=[s];for(let l=0;l<q.length;l++){let x=q[l],ng=adj[x].map(z=>z[0]);if(x===a)ng.push(b);if(x===b)ng.push(a);for(let y of ng)if(y!==u&&y!==v&&!seen.has(y)){seen.add(y);q.push(y)}}return seen.size===lim-2}
 const pairs=[];for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)pairs.push([i,j]);
 function dir(i,lim,chosen){
  count.direct++;
  if(i===pairs.length){count.final++;
   if(Array.from({length:lim},(_,u)=>u).some(u=>adj[u].length+((u===a||u===b)?1:0)<3)){count.degree++;return;}
   for(let u=0;u<lim;u++)for(let v=u+1;v<lim;v++)if(!conn(lim,u,v)){count.conn++;return}
   // no proper arm needs each boundary lead on a power terminal route (price 2 or4)
   let first=new Set(),last=new Set(),seen=new Set([a]),vs=[a];
   function cover(x,c){if(x===b){if(c===2||c===4){first.add(vs[1]);last.add(vs.at(-2))}return}for(let [y,p] of adj[x])if(!seen.has(y)){seen.add(y);vs.push(y);cover(y,c+p);vs.pop();seen.delete(y)}}cover(a,0);
   if(first.size<2||last.size<2)return;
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

for(let overlap of [false,true]){let d=census(overlap),r=globalEnum(d,overlap);console.log("Even band foot overlap="+overlap+"; component catalogue "+d.cat.length+"; count by size "+JSON.stringify(d.cat.reduce((s,c)=>(s[c.verts.length]=(s[c.verts.length]||0)+1,s),{}))+"; catalogue tests "+d.calls);console.log(JSON.stringify(r.count));assert(r.count.surv===0,"even bill higher range survived");}
console.log("No admissible phase-zero single-band even bill at P=3g in either foot configuration.");
}

{
let seed=502;function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n}
let eligible=0,cheap=0;
for(let q=0;q<15000;q++){
 let n=2+rnd(5),a=n,b=n+1,adj=Array.from({length:n+2},()=>[]),ed=[];
 function add(u,v,w){adj[u].push([v,w]);adj[v].push([u,w]);ed.push([u,v,w])}
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(2))add(i,j,1+rnd(3));
 function feet(){let u=rnd(n),v=rnd(n-1);if(v>=u)v++;return[u,v]}
 let X=feet(),Y=feet();for(let x of X)add(a,x,0);for(let y of Y)add(b,y,0);add(a,b,0);
 let good=true;
 for(let u=0;u<n+2&&good;u++)for(let v=u+1;v<n+2&&good;v++){let s=0;while(s===u||s===v)s++;let seen=new Set([s]),Q=[s];for(let i=0;i<Q.length;i++)for(let [x] of adj[Q[i]])if(x!==u&&x!==v&&!seen.has(x)){seen.add(x);Q.push(x)}if(seen.size!==n)good=false}
 if(!good)continue;
 // Reject real internal dyadic cycles, before testing a cheap column.
 for(let s=0;s<n&&good;s++){let seen=new Set([s]);function f(u,d,len){for(let [v,w] of adj[u])if(v<n){if(v===s){if(len>=3&&d+w>=2&&((d+w)&(d+w-1))===0)good=false;}else if(v>s&&!seen.has(v)){seen.add(v);f(v,d+w,len+1);seen.delete(v)}}}f(s,0,1)}
 if(!good)continue;eligible++;
 for(let y of Y){let arr=[];for(let x of X){let seen=new Set([x]);function f(u,d){if(u===y){arr.push(d);return;}for(let [v,w] of adj[u])if(v<n&&!seen.has(v)){seen.add(v);f(v,d+w);seen.delete(v)}}f(x,0)}
 if(arr.length&&Math.max(...arr)===2&&arr.every(v=>v%2===0)){assert(n===2&&X.every(x=>Y.includes(x))&&ed.some(([u,v,w])=>u<n&&v<n&&w===2),"cheap column not thin");cheap++}}
}
console.log("Cheap-column local fixtures meeting 3-connectivity and internal cycle checks "+eligible+"; thin certifications "+cheap);
}
