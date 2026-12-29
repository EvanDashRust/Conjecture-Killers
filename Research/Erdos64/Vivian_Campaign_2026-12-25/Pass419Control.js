// Pass 418 experimental verifier: genuine octagons retained.
function study(C,roots,cap=200000){
 const assert=(x,m)=>{if(!x)throw Error(m)},E0=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
 function build(a){let adj=Array.from({length:4},()=>[]);function add(i,j){adj[i].push(j);adj[j].push(i)}
 E0.forEach(([u,v],k)=>{let p=u;for(let i=1;i<a[k];i++){let w=adj.length;adj.push([]);add(p,w);p=w}add(p,v)});return adj}
 function calc(adj){let n=adj.length,ls=Array.from({length:n},()=>Array(n).fill(0));for(let a=0;a<n;a++){let seen=new Set([a]);function dfs(v,l){if(l)ls[a][v]|=1<<l;if(l===C)return;for(let u of adj[v])if(!seen.has(u)){seen.add(u);dfs(u,l+1);seen.delete(u)}}dfs(a,0)}
 let ears=[],at=Array.from({length:n},()=>[]);for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){let lens=ls[a][b],max=31-Math.clz32(lens);for(let l=adj[a].includes(b)?2:1;l+max<=C;l++)if(!(l<4&&lens&(1<<(4-l)))){ears.push([a,b,l]);at[a].push([b,l]);at[b].push([a,l])}}
 let bv=adj.map((x,i)=>x.length===2?i:-1).filter(i=>i>=0),fr=bv.filter(v=>!at[v].length);
 function cover(vs){let es=[];for(let i=0;i<vs.length;i++)for(let j=i+1;j<vs.length;j++)if(ls[vs[i]][vs[j]]&4)es.push([vs[i],vs[j]]);return es.length===0||es[0].some(v=>es.every(e=>e.includes(v)))}
 let groups=new Map;for(let u of bv)for(let v of adj[u])if(v>u&&adj[v].length===2){let a=adj[u].find(i=>i!==v),b=adj[v].find(i=>i!==u);if(a===b||a===u||a===v||b===u||b===v)continue;if(at[u].every(([w,l])=>w===b&&l===1)&&at[v].every(([w,l])=>w===a&&l===1)){let key=Math.min(a,b)+","+Math.max(a,b);if(!groups.has(key))groups.set(key,[]);groups.get(key).push([u,v])}}
 // Any pair of poles with >=14 disjoint clean length-three paths is forbidden in C<=8.
 let bundleBad=false;
 if(C<=9){let pairs=new Map;
 for(let u=0;u<n;u++)if(adj[u].length===2)for(let v of adj[u])if(v>u&&adj[v].length===2){let a=adj[u].find(i=>i!==v),b=adj[v].find(i=>i!==u);if(a===b)continue;let key=Math.min(a,b)+","+Math.max(a,b);if(!pairs.has(key))pairs.set(key,[]);pairs.get(key).push([u,v]);}
 for(let arr of pairs.values()){let used=new Set,k=0;for(let [u,v] of arr)if(!used.has(u)&&!used.has(v)){used.add(u);used.add(v);k++}if(k>=(C===8?12:21))bundleBad=true}
 }
 let badGroup=bundleBad;for(let arr of groups.values()){let used=new Set(),k=0;for(let [u,v] of arr)if(!used.has(u)&&!used.has(v)){used.add(u);used.add(v);k++}if(k>=4)badGroup=true}
 return {ears,bv,fr,good:cover(bv),frozenOK:cover(fr),badGroup}}
 let counters={assignments:0,residueReject:0,modularReject:0,mergeReject:0,subsetReject:0,dpll:0,partial:0},maxNodes=0;
 function templates(adj,armed){let n=adj.length,edges=adj.flatMap((a,i)=>a.filter(j=>i<j).map(j=>[i,j])),idx=new Map(edges.map(([i,j],k)=>[i+","+j,k])),id=(i,j)=>idx.get(Math.min(i,j)+","+Math.max(i,j));
 let arm=new Map(armed.map((s,i)=>[s,edges.length+i])),ts=new Map;
 function add(a){let b=a.slice().sort((x,y)=>x-y);ts.set(b.join(","),b)}
 for(let s=0;s<n;s++){let seen=new Set([s]);function cyc(v,path){for(let w of adj[v]){let e=id(v,w);if(w===s&&path.length>=2)add([...path,e]);else if(w>s&&!seen.has(w)&&path.length<C-1){seen.add(w);cyc(w,[...path,e]);seen.delete(w)}}}cyc(s,[])}
 for(let [s,as] of arm)for(let [t,at]of arm)if(s<t){let seen=new Set([s]);function dfs(v,p){if(v===t){add([...p,as,at]);return}if(p.length>=C+4)return;for(let w of adj[v])if(!seen.has(w)){seen.add(w);dfs(w,[...p,id(v,w)]);seen.delete(w)}}dfs(s,[])}
 return {ts:[...ts.values()],nvar:edges.length+arm.size,edges,arm:[...arm]}}
 const power=x=>x>=4&&(x&(x-1))===0;
 function avoids(l,u){let d=4;while(d<l)d*=2;return d>u}
 function priceTest(t,as,partial=false){if(partial)counters.partial++;else counters.assignments++;
 let groups=new Map,modConstraints=[];for(let ids of t.ts){if(ids.some(i=>as[i]<0))continue;let act=ids.filter(i=>as[i]===1),b=ids.length-act.length;if(!act.length){if(power(b))return false;continue;}let key=act.join(",");if(!groups.has(key))groups.set(key,{act,bs:new Set});groups.get(key).bs.add(b);let mod=Math.min(8,2**Math.floor(Math.log2(ids.length))),J=Math.floor((b-act.length-1)/2),res=0;for(let r=0;r<8;r++)for(let j=1;j<=J;j++)if(((r+b-j)%mod+mod)%mod===0)res|=1<<r;modConstraints.push({act,res})}
 let domains=Array(t.nvar).fill(255),graph=Array.from({length:t.nvar},()=>[]);
 for(let {act,bs} of groups.values()){
 let k=act.length,B=[...bs].sort((a,b)=>a-b),min=B[0],hi=min;for(let b of B){if(b-hi>2*k+1){if(2*min-hi-k<=2){counters.mergeReject++;return false}min=b}hi=b}if(2*min-hi-k<=2){counters.mergeReject++;return false}
 if(!bs.has(8-k)||k>2)continue;
 let permissible=0;
 for(let r of k===1?[5,6]:[5]){
 // Two possible lower sums D-r (one active), one for two active. Beyond
 // 4*(max bare+16), only D and 2D can hit; signs then stabilize.
 let possible=false,limit=4*(B[B.length-1]+16);
 for(let D=8;;D*=2){let L=D-r;if(B.every(b=>avoids(L+b,2*L+k+b)))possible=true;if(D>limit)break}
 if(possible)permissible|=1<<((8-r)%8);
 }
 if(!permissible){counters.subsetReject++;return false}
 if(k===1)domains[act[0]]&=permissible;else {let [x,y]=act;graph[x].push(y);graph[y].push(x)}
 }
 let colors=Array(t.nvar).fill(-1);
 for(let i=0;i<t.nvar;i++){
 if(!domains[i]){counters.residueReject++;return false}if(colors[i]>=0)continue;
 let q=[i];colors[i]=0;let ok=255;for(let j=0;j<q.length;j++){let x=q[j];let dom=domains[x];if(colors[x]){let d=0;for(let r=0;r<8;r++)if(dom>>((3-r+8)%8)&1)d|=1<<r;dom=d}ok&=dom;for(let y of graph[x])if(colors[y]<0){colors[y]=1-colors[x];q.push(y)}else if(colors[y]===colors[x]){counters.residueReject++;return false}}
 if(!ok){counters.residueReject++;return false}
 }
 // Every template also constrains the sum of its active lower-price residues
 // modulo the largest power <= logical template size (capped at eight).
 // A bit mask records residues modulo 8. Generalized arc consistency is only
 // a necessary condition; no residue solution is treated as an actual price.
 function sumMasks(a,b){let out=0;for(let i=0;i<8;i++)if(a>>i&1)for(let j=0;j<8;j++)if(b>>j&1)out|=1<<((i+j)&7);return out}
 while(true){let change=false;for(let {act,res} of modConstraints){
  let pre=[1],suf=Array(act.length+1);suf[act.length]=1;
  for(let i=0;i<act.length;i++)pre.push(sumMasks(pre[i],domains[act[i]]));
  for(let i=act.length-1;i>=0;i--)suf[i]=sumMasks(suf[i+1],domains[act[i]]);
  if(!(pre[act.length]&res)){counters.modularReject++;return false}
  for(let i=0;i<act.length;i++){let other=sumMasks(pre[i],suf[i+1]),x=act[i],newDom=0;for(let r=0;r<8;r++)if(domains[x]>>r&1){for(let q=0;q<8;q++)if((other>>q&1)&&(res>>((q+r)&7)&1)){newDom|=1<<r;break}}if(!newDom){counters.modularReject++;return false}if(newDom!==domains[x]){domains[x]=newDom;change=true}}
 }if(!change)break}
 return true}
 function feasible(adj,bv){for(let ex of bv.length?bv:[-1]){
 let t=templates(adj,bv.filter(v=>v!==ex));let constraints=t.ts.map(a=>({a,lo:power(a.length)?1:0,hi:Math.floor((a.length-3)/2)}));
 let as=Array(t.nvar).fill(-1),freq=Array(t.nvar).fill(0);for(let c of constraints)for(let x of c.a)freq[x]+=1;
 function dfs(A){counters.dpll++;while(true){let change=false;for(let {a,lo,hi} of constraints){let y=0,u=0;for(let i of a){if(A[i]===1)y++;if(A[i]===-1)u++}if(y>hi||y+u<lo)return null;if(u&&(y===hi||y+u===lo)){let v=y===hi?0:1;for(let i of a)if(A[i]===-1){A[i]=v;change=true}}}if(!change)break}
 let v=-1;for(let i=0;i<A.length;i++)if(A[i]<0&&(v<0||freq[i]>freq[v]))v=i;if(v<0)return priceTest(t,A)?A:null;if(counters.dpll%4===0&&!priceTest(t,A,true))return null;
 for(let x of [0,1]){let B=A.slice();B[v]=x;let z=dfs(B);if(z)return z}return null}
 let z=dfs(as);if(z)return {ex,active:t.edges.filter((_,i)=>z[i]),arms:t.arm.filter(([_,i])=>z[i])}
 }
 return null}
 function keyOf(adj){
 const B=adj.map((x,i)=>x.length>=3?i:-1).filter(i=>i>=0),n=B.length,idx=new Map(B.map((v,i)=>[v,i]));
 let mat=Array.from({length:n},()=>Array.from({length:n},()=>[]));
 for(let i=0;i<n;i++)for(let w of adj[B[i]]){let p=B[i],v=w,l=1;while(!idx.has(v)){let z=adj[v].find(q=>q!==p);p=v;v=z;l++;}let j=idx.get(v);if(i<j){mat[i][j].push(l);mat[j][i].push(l)}else if(i===j)mat[i][i].push(l)}
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)mat[i][j].sort((a,b)=>a-b);
 let col=Array(n).fill(0);function canonColor(sig){let keys=[...new Set(sig)].sort(),map=new Map(keys.map((s,i)=>[s,i]));return sig.map(s=>map.get(s))}
 for(let z=0;z<n+1;z++){let sig=col.map((c,i)=>c+"|"+mat[i].map((v,j)=>v.length?col[j]+":"+v.join("."):"").filter(Boolean).sort().join(";"));let nc=canonColor(sig);if(nc.every((c,i)=>c===col[i]))break;col=nc}
 let classes=Array.from({length:Math.max(...col)+1},()=>[]);for(let i=0;i<n;i++)classes[col[i]].push(i);
 let count=1;for(let c of classes)for(let i=2;i<=c.length;i++)count*=i;
 if(count>30000)return "L:"+adj.map(a=>a.slice().sort((a,b)=>a-b).join(",")).join(";");
 let best=null;
 function visit(k,order){if(k===classes.length){let s=n+":"+order.flatMap((a,i)=>order.slice(i).map(b=>mat[a][b].join("."))).join(";");if(best===null||s<best)best=s;return}
 function perm(prefix,rest){if(!rest.length){visit(k+1,order.concat(prefix));return}for(let x of rest)perm(prefix.concat(x),rest.filter(y=>y!==x));}perm([],classes[k]);}
 visit(0,[]);return "C:"+best;
}
 function bundleOrOctagon(adj,C){
 const n=adj.length,limit=C===8?12:21;
 // Greedy witnesses for the proven parallel-three-path limit; absence of
 // a greedy witness does not certify absence of a larger bundle.
 let bank=new Map;
 for(let u=0;u<n;u++)for(let v of adj[u])if(u<v)for(let a of adj[u])if(a!==v)for(let b of adj[v])if(b!==u&&b!==a){
  const key=Math.min(a,b)+","+Math.max(a,b);if(!bank.has(key))bank.set(key,{used:new Set(),k:0});let q=bank.get(key);if(!q.used.has(u)&&!q.used.has(v)){q.used.add(u);q.used.add(v);if(++q.k>=limit)return true}
 }
 // Three internally disjoint length-four paths are impossible at any scale.
 // Store just greedily disjoint witnesses, a sufficient safe topology prune.
 let four=new Map;
 for(let a=0;a<n;a++)for(let u of adj[a])for(let v of adj[u])if(v!==a)for(let w of adj[v])if(w!==a&&w!==u)for(let b of adj[w])if(b>a&&b!==u&&b!==v){
  let key=a+","+b;if(!four.has(key))four.set(key,{used:new Set(),k:0});let q=four.get(key);if(!q.used.has(u)&&!q.used.has(v)&&!q.used.has(w)){q.used.add(u);q.used.add(v);q.used.add(w);if(++q.k>=3)return true}
 }
 return false}

 let count=0,pruned=0,groupPruned=0,pricePruned=0,repairBlocked=0,maxN=0,seen=new Set,st=roots.map(build),cores=0,maxCore=0,coreTotal=0;
while(st.length&&count<cap){let adj=st.pop(),key=keyOf(adj);if(seen.has(key))continue;seen.add(key);count++;maxN=Math.max(maxN,adj.length);if(adj.length>120)return {C,count,pruned,groupPruned,pricePruned,repairBlocked,maxN,overflow:adj,counters,remaining:st.length,cores,maxCore,coreTotal};
if(bundleOrOctagon(adj,C)){groupPruned++;continue}
let x=calc(adj);if(!x.frozenOK){pruned++;continue}if(x.badGroup){groupPruned++;continue}
if(!feasible(adj,x.fr)){pricePruned++;continue}
let z=x.good?feasible(adj,x.bv):null;
if(z)return {C,count,pruned,groupPruned,pricePruned,repairBlocked,maxN,candidate:{adj,...z},counters,remaining:st.length,cores,maxCore,coreTotal};
// In every true extension, at least one member of this unsatisfiable arm
// set must gain degree. Keep frozen members, and shrink the other members
// only when the same necessary test still rejects. Branch only at the core.
let core=x.bv.slice();for(const v of x.bv.filter(v=>!x.fr.includes(v))){let next=core.filter(u=>u!==v);if(!feasible(adj,next))core=next}
let target=core.filter(v=>!x.fr.includes(v)),set=new Set(target),opts=x.ears.filter(([a,b])=>set.has(a)||set.has(b));
cores++;maxCore=Math.max(maxCore,target.length);coreTotal+=target.length;
if(!opts.length){repairBlocked++;continue}
for(let [a,b,l] of opts){let h=adj.map(x=>x.slice()),v=a;for(let i=1;i<l;i++){let w=h.length;h.push([v]);h[v].push(w);v=w}h[v].push(b);h[b].push(v);st.push(h)}
}
return {C,count,pruned,groupPruned,pricePruned,repairBlocked,maxN,counters,remaining:st.length,cores,maxCore,coreTotal}
}

function initialRoots(C){
 const e=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],cyc=[];
 for(let mask=1;mask<64;mask++){let d=[0,0,0,0],k=0;for(let i=0;i<6;i++)if(mask>>i&1){k++;for(let v of e[i])d[v]++}if(k>=3&&d.every(x=>x===0||x===2))cyc.push(e.map((_,i)=>i).filter(i=>mask>>i&1))}
 const perm=a=>a.length===0?[[]]:a.flatMap(v=>perm(a.filter(x=>x!==v)).map(p=>[v,...p]));const ps=perm([0,1,2,3]),roots=new Set;let weights=0,weightSurvivors=0,W=C-2;
 for(let z=0;z<W**6;z++){weights++;let x=z,a=[];for(let i=0;i<6;i++){a.push(x%W+1);x=Math.floor(x/W)}if(cyc.some(c=>{let l=c.reduce((s,i)=>s+a[i],0);return l>C||l===4}))continue;weightSurvivors++;roots.add(ps.map(p=>e.map(([i,j])=>a[e.findIndex(([u,v])=>u===Math.min(p[i],p[j])&&v===Math.max(p[i],p[j]))]).join(",")).sort()[0])}
 return {weights,weightSurvivors,roots:[...roots].map(x=>x.split(",").map(Number))}
}
const init=initialRoots(9),result={...init,...study(9,init.roots,100000)};

if(result.remaining||result.overflow||result.candidate)throw Error("incomplete "+JSON.stringify(result));
function residueControl(){
 let cases=0,avoiding=0,seed=4192026;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8};
 for(let i=0;i<200000;i++){
   const r=3+rnd()%13,k=1+rnd()%r,b=r-k;let L=0;
   for(let j=0;j<k;j++)L+=1+rnd()%2048;
   const l=L+b,u=2*L+k+b;let D=4;while(D<l)D*=2;if(D>u){avoiding++;let preceding=D/2,mod=Math.min(8,2**Math.floor(Math.log2(r))),J=Math.floor((b-k-1)/2),ok=false;for(let j=1;j<=J;j++)if(((L+b-j)%mod+mod)%mod===0)ok=true;if(!ok||preceding%mod!==0)throw Error("failed exact residue implication");}cases++;
 }return{cases,avoiding}
}
result.residueControl=residueControl();
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
