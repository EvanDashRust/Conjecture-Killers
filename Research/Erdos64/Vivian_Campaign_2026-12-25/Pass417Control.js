// Pass 417: complete finite topology/interval certificate for circumference <=9.
function run(){
 const C=7,assert=(p,m)=>{if(!p)throw Error(m)};
 const edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],cycles=[];
 const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 for(let mask=1;mask<64;mask++){let d=[0,0,0,0];for(let i=0;i<6;i++)if(mask>>i&1)for(let u of edges[i])d[u]++;
   if(pop(mask)>=3&&d.every(x=>x===0||x===2))cycles.push(edges.map((_,i)=>i).filter(i=>mask>>i&1))}
 assert(cycles.length===7,"K4 cycle list");
 const perm=a=>a.length===0?[[]]:a.flatMap(v=>perm(a.filter(x=>x!==v)).map(p=>[v,...p]));
 const ps=perm([0,1,2,3]),roots=new Set;let weights=0,weightSurvivors=0;
 for(let z=0;z<(C-2)**6;z++){
   weights++;let x=z,a=[];for(let i=0;i<6;i++){a.push(x%(C-2)+1);x=Math.floor(x/(C-2))}
   if(cycles.some(c=>{let l=c.reduce((s,i)=>s+a[i],0);return l>C||l===4||l===8}))continue;
   weightSurvivors++;
   const key=ps.map(p=>edges.map(([i,j])=>a[edges.findIndex(([u,v])=>u===Math.min(p[i],p[j])&&v===Math.max(p[i],p[j]))]).join(",")).sort()[0];
   roots.add(key)
 }
 function build(a){let adj=Array.from({length:4},()=>[]);function add(i,j){adj[i].push(j);adj[j].push(i)}
   edges.forEach(([u,v],i)=>{let prev=u;for(let z=1;z<a[i];z++){let w=adj.length;adj.push([]);add(prev,w);prev=w}add(prev,v)});return adj}
 function topology(adj){
   let n=adj.length,ls=Array.from({length:n},()=>new Uint32Array(n));assert(n<30,"label mask limit");
   // Only paths up to C are needed for necessary ear tests. Ignoring longer
   // paths can add invalid branches to the search, never lose a legal ear.
   for(let a=0;a<n;a++){function dfs(v,seen,l){if(l)ls[a][v]|=1<<l;if(l===C)return;for(let u of adj[v])if(!(seen>>u&1))dfs(u,seen|1<<u,l+1)}dfs(a,1<<a,0)}
   let ears=[],at=Array.from({length:n},()=>[]);
   for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){let lengths=ls[a][b],max=31-Math.clz32(lengths);assert(max>=1,"disconnected state");
     for(let l=adj[a].includes(b)?2:1;l+max<=C;l++)if(!(l<4&&lengths&(1<<(4-l)))&&!(l<8&&lengths&(1<<(8-l)))){ears.push([a,b,l]);at[a].push([b,l]);at[b].push([a,l])}}
   let bv=adj.map((x,i)=>x.length===2?i:-1).filter(i=>i>=0),frozen=bv.filter(i=>!at[i].length);
   function exceptionCovers(vs){let es=[];for(let i=0;i<vs.length;i++)for(let j=i+1;j<vs.length;j++)if(ls[vs[i]][vs[j]]&4)es.push([vs[i],vs[j]]);return es.length===0||es[0].some(v=>es.every(e=>e.includes(v)))}
   // For a-b paths a-u-v-b, a remaining bivalent must be adjacent to
   // a or b if each interior can only receive a chord to the opposite pole.
   let groups=new Map;
   for(let u of bv)for(let v of adj[u])if(v>u&&adj[v].length===2){
     let a=adj[u].find(i=>i!==v),b=adj[v].find(i=>i!==u);
     if(a===b||a===u||a===v||b===u||b===v)continue;
     if(at[u].every(([w,l])=>w===b&&l===1)&&at[v].every(([w,l])=>w===a&&l===1)){
       let key=Math.min(a,b)+","+Math.max(a,b);if(!groups.has(key))groups.set(key,[]);groups.get(key).push([u,v])}}
   let badGroup=false;for(let arr of groups.values()){let used=new Set(),k=0;for(let [u,v] of arr)if(!used.has(u)&&!used.has(v)){used.add(u);used.add(v);k++}if(k>=4)badGroup=true}
   return {ears,bv,good:exceptionCovers(bv),frozenOK:exceptionCovers(frozen),badGroup}
 }
 function makeTemplates(adj,exception){
   let n=adj.length,edges=adj.flatMap((a,i)=>a.filter(j=>i<j).map(j=>[i,j])),index=new Map(edges.map(([i,j],k)=>[i+","+j,k])),id=(i,j)=>index.get(Math.min(i,j)+","+Math.max(i,j));
   let arm=new Map;for(let i=0;i<n;i++)if(adj[i].length===2&&i!==exception)arm.set(i,edges.length+arm.size);
   assert(edges.length+arm.size<30,"slot mask limit");let templates=new Set,tri=0;
   function cyc(s,v,seen,mask,len){for(let w of adj[v]){let bit=1<<id(v,w);if(w===s&&len>=2){let c=mask|bit;templates.add(c);if(len===2)tri|=c;}else if(w>s&&!(seen>>w&1))cyc(s,w,seen|1<<w,mask|bit,len+1);}}
   for(let s=0;s<n;s++)cyc(s,s,1<<s,0,0);
   for(let [s,as] of arm)for(let [t,at] of arm)if(s<t){function dfs(v,seen,mask){if(v===t){templates.add(mask|(1<<as)|(1<<at));return;}for(let w of adj[v])if(!(seen>>w&1))dfs(w,seen|1<<w,mask|(1<<id(v,w)))}dfs(s,1<<s,0)}
   return {templates:[...templates],tri,N:edges.length+arm.size}
 }
 function symbolic(adj){
   let tests=0,mergedHits=0,individualHits=0,exceptions=adj.map((a,i)=>a.length===2?i:-1).filter(i=>i>=0);
   if(!exceptions.length)exceptions=[-1];
   for(let ex of exceptions){let t=makeTemplates(adj,ex),allow=((1<<t.N)-1)^t.tri;
     for(let mask=allow;;mask=(mask-1)&allow){
       let map=new Map,hit=false,merged=false;
       for(let x of t.templates){let a=x&mask,b=pop(x&~mask),k=pop(a);if((k===0&&b>=4&&(b&(b-1))===0)||(k>0&&b-k<=2)){hit=true;break}if(!map.has(a))map.set(a,[]);map.get(a).push(b)}
       if(!hit)for(let [a,bs] of map){let k=pop(a);if(!k)continue;bs.sort((a,b)=>a-b);let low=bs[0],hi=low;
         for(let b of bs){if(b-hi>2*k+1){if(2*low-hi-k<=2){hit=true;break}low=b}hi=b}
         if(2*low-hi-k<=2)hit=true;if(hit){merged=true;break}}
       assert(hit,"unresolved active pattern "+ex+" "+mask);tests++;if(merged)mergedHits++;else individualHits++;
       if(!mask)break
     }
   }
   return {tests,mergedHits,individualHits}
 }
 let st=[...roots].map(x=>build(x.split(",").map(Number))),seen=new Set,states=0,frozenPruned=0,triplePruned=0,maxN=0,candidates=[];
 while(st.length){
   let adj=st.pop(),key=adj.map(x=>x.slice().sort((a,b)=>a-b).join(",")).join(";");if(seen.has(key))continue;seen.add(key);states++;maxN=Math.max(maxN,adj.length);
   let t=topology(adj);if(!t.frozenOK){frozenPruned++;continue;}if(t.badGroup){triplePruned++;continue;}
   if(t.good)candidates.push({adj,...symbolic(adj)});
   for(let [a,b,l] of t.ears){let h=adj.map(x=>x.slice()),v=a;for(let i=1;i<l;i++){let w=h.length;h.push([v]);h[v].push(w);v=w}h[v].push(b);h[b].push(v);st.push(h)}
 }
 return {C,weights,weightSurvivors,roots:[...roots].sort(),states,frozenPruned,triplePruned,maxN,candidateCount:candidates.length,candidateTests:candidates.reduce((s,x)=>s+x.tests,0),mergedHits:candidates.reduce((s,x)=>s+x.mergedHits,0),individualHits:candidates.reduce((s,x)=>s+x.individualHits,0),candidates,scope:"Exhaustive finite necessary classification, including overapproximate ear extension and all binary active assignments; arbitrary actual lower prices eliminated symbolically."}
}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
