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
 if(C<=8){let pairs=new Map;
 for(let u=0;u<n;u++)if(adj[u].length===2)for(let v of adj[u])if(v>u&&adj[v].length===2){let a=adj[u].find(i=>i!==v),b=adj[v].find(i=>i!==u);if(a===b)continue;let key=Math.min(a,b)+","+Math.max(a,b);if(!pairs.has(key))pairs.set(key,[]);pairs.get(key).push([u,v]);}
 for(let arr of pairs.values()){let used=new Set,k=0;for(let [u,v] of arr)if(!used.has(u)&&!used.has(v)){used.add(u);used.add(v);k++}if(k>=14)bundleBad=true}
 }
 let badGroup=bundleBad;for(let arr of groups.values()){let used=new Set(),k=0;for(let [u,v] of arr)if(!used.has(u)&&!used.has(v)){used.add(u);used.add(v);k++}if(k>=4)badGroup=true}
 return {ears,bv,fr,good:cover(bv),frozenOK:cover(fr),badGroup}}
 let counters={assignments:0,residueReject:0,mergeReject:0,subsetReject:0,dpll:0},maxNodes=0;
 function templates(adj,armed){let n=adj.length,edges=adj.flatMap((a,i)=>a.filter(j=>i<j).map(j=>[i,j])),idx=new Map(edges.map(([i,j],k)=>[i+","+j,k])),id=(i,j)=>idx.get(Math.min(i,j)+","+Math.max(i,j));
 let arm=new Map(armed.map((s,i)=>[s,edges.length+i])),ts=new Map;
 function add(a){let b=a.slice().sort((x,y)=>x-y);ts.set(b.join(","),b)}
 for(let s=0;s<n;s++){let seen=new Set([s]);function cyc(v,path){for(let w of adj[v]){let e=id(v,w);if(w===s&&path.length>=2)add([...path,e]);else if(w>s&&!seen.has(w)&&path.length<C-1){seen.add(w);cyc(w,[...path,e]);seen.delete(w)}}}cyc(s,[])}
 for(let [s,as] of arm)for(let [t,at]of arm)if(s<t){let seen=new Set([s]);function dfs(v,p){if(v===t){add([...p,as,at]);return}if(p.length>=C+4)return;for(let w of adj[v])if(!seen.has(w)){seen.add(w);dfs(w,[...p,id(v,w)]);seen.delete(w)}}dfs(s,[])}
 return {ts:[...ts.values()],nvar:edges.length+arm.size,edges,arm:[...arm]}}
 const power=x=>x>=4&&(x&(x-1))===0;
 function avoids(l,u){let d=4;while(d<l)d*=2;return d>u}
 function priceTest(t,as){counters.assignments++;
 let groups=new Map;for(let ids of t.ts){let act=ids.filter(i=>as[i]===1),b=ids.length-act.length;if(!act.length){if(power(b))return false;continue;}let key=act.join(",");if(!groups.has(key))groups.set(key,{act,bs:new Set});groups.get(key).bs.add(b)}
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
 return true}
 function feasible(adj,bv){for(let ex of bv.length?bv:[-1]){
 let t=templates(adj,bv.filter(v=>v!==ex));let constraints=t.ts.map(a=>({a,lo:power(a.length)?1:0,hi:Math.floor((a.length-3)/2)}));
 let as=Array(t.nvar).fill(-1),freq=Array(t.nvar).fill(0);for(let c of constraints)for(let x of c.a)freq[x]+=1;
 function dfs(A){counters.dpll++;while(true){let change=false;for(let {a,lo,hi} of constraints){let y=0,u=0;for(let i of a){if(A[i]===1)y++;if(A[i]===-1)u++}if(y>hi||y+u<lo)return null;if(u&&(y===hi||y+u===lo)){let v=y===hi?0:1;for(let i of a)if(A[i]===-1){A[i]=v;change=true}}}if(!change)break}
 let v=-1;for(let i=0;i<A.length;i++)if(A[i]<0&&(v<0||freq[i]>freq[v]))v=i;if(v<0)return priceTest(t,A)?A:null;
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
 let count=0,pruned=0,groupPruned=0,pricePruned=0,candidateRejected=0,seen=new Set,st=roots.map(build),maxN=0;
 while(st.length&&count<cap){let adj=st.pop(),key=keyOf(adj);if(seen.has(key))continue;seen.add(key);count++;maxN=Math.max(maxN,adj.length);
 if(adj.length>70)return {C,count,pruned,groupPruned,pricePruned,candidateRejected,maxN,overflow:adj,counters,remaining:st.length};
 let x=calc(adj);if(!x.frozenOK){pruned++;continue}if(x.badGroup){groupPruned++;continue}
 if(!feasible(adj,x.fr)){pricePruned++;continue}
 if(x.good){let z=feasible(adj,x.bv);if(z)return {C,count,pruned,groupPruned,pricePruned,candidateRejected,maxN,candidate:{adj,...z},counters,remaining:st.length};candidateRejected++}
 for(let [a,b,l] of x.ears){let h=adj.map(x=>x.slice()),v=a;for(let i=1;i<l;i++){let w=h.length;h.push([v]);h[v].push(w);v=w}h[v].push(b);h[b].push(v);st.push(h)}
 }
 return {C,count,pruned,groupPruned,pricePruned,candidateRejected,maxN,counters,remaining:st.length}}

function initialRoots(C){
 const e=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],cyc=[];
 for(let mask=1;mask<64;mask++){let d=[0,0,0,0],k=0;for(let i=0;i<6;i++)if(mask>>i&1){k++;for(let v of e[i])d[v]++}if(k>=3&&d.every(x=>x===0||x===2))cyc.push(e.map((_,i)=>i).filter(i=>mask>>i&1))}
 const perm=a=>a.length===0?[[]]:a.flatMap(v=>perm(a.filter(x=>x!==v)).map(p=>[v,...p]));const ps=perm([0,1,2,3]),roots=new Set;let weights=0,weightSurvivors=0,W=C-2;
 for(let z=0;z<W**6;z++){weights++;let x=z,a=[];for(let i=0;i<6;i++){a.push(x%W+1);x=Math.floor(x/W)}if(cyc.some(c=>{let l=c.reduce((s,i)=>s+a[i],0);return l>C||l===4}))continue;weightSurvivors++;roots.add(ps.map(p=>e.map(([i,j])=>a[e.findIndex(([u,v])=>u===Math.min(p[i],p[j])&&v===Math.max(p[i],p[j]))]).join(",")).sort()[0])}
 return {weights,weightSurvivors,roots:[...roots].map(x=>x.split(",").map(Number))}
}
const init=initialRoots(8),result={...init,...study(8,init.roots,100000)};
if(result.remaining||result.overflow||result.candidate)throw Error("incomplete: "+JSON.stringify(result));
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
