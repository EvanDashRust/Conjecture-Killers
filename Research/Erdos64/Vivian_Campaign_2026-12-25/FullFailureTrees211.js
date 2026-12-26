function enumerateFailureShapes() {
 const forbidden=k=>[2,6,14].includes(k);
 const shapes=new Map(); let nTests=0;
 const add=(ch,d,w)=>{
  nTests++; if(ch.length+d+w<2)return false;
  let wc=ch.reduce((a,s)=>a+s.w,0);
  if(wc>2||w&&ch.some(s=>s.w||s.wc>=2))return false;
  if(d&&ch.some(s=>s.depths.some(x=>forbidden(x+1))))return false;
  if(ch.some((s,i)=>ch.slice(i+1).some(t=>s.depths.some(x=>t.depths.some(y=>forbidden(x+y+2))))))return false;
  let depths=[...new Set([...(d?[0]:[]),...ch.flatMap(s=>s.depths.map(x=>x+1))])].sort((a,b)=>a-b);
  let shape=d+''+w+'('+ch.map(s=>s.shape).sort().join(',')+')';
  if(shapes.has(shape))return false;
  const state={shape,d,w,wc,depths,height:ch.length?Math.max(...ch.map(s=>s.height))+1:0,
    order:1+ch.reduce((a,s)=>a+s.order,0),leaves:ch.length?ch.reduce((a,s)=>a+s.leaves,0):1,
    D:d+ch.reduce((a,s)=>a+s.D,0),W:w+ch.reduce((a,s)=>a+s.W,0),
    branch:ch.length===2?1+ch.reduce((a,s)=>a+s.branch,0):ch.reduce((a,s)=>a+s.branch,0),
    maxChildren:Math.max(ch.length,...ch.map(s=>s.maxChildren))};
  if(!depths.some(x=>x===0||x===2||x===6))throw Error('depth lemma failed');
  shapes.set(shape,state);return true;
 };
 let rounds=[];
 while(true){const ss=[...shapes.values()];let before=ss.length;
  for(let d=0;d<=1;d++)for(let w=0;w<=1;w++){
   add([],d,w);
   for(let i=0;i<ss.length;i++){add([ss[i]],d,w);
    for(let j=i;j<ss.length;j++){
     add([ss[i],ss[j]],d,w);
     for(let k=j;k<ss.length;k++)add([ss[i],ss[j],ss[k]],d,w);
    }
   }
  }
  rounds.push(shapes.size);
  if(before===shapes.size)break;
  if(rounds.length>20)throw Error('nonclosure');
 }
 const all=[...shapes.values()]; return {rounds,nTests,all, maxima:Object.fromEntries(['height','order','leaves','D','W','branch','maxChildren'].map(k=>[k,Math.max(...all.map(s=>s[k]))]))};
}
function auditCatalogue(catalogue){
 function parse(s){let pos=0,vs=[],edges=[];function rec(p){const d=+s[pos++],w=+s[pos++];if(s[pos++]!=='(')throw Error('open');const id=vs.length;vs.push({d,w,children:0});if(p>=0){edges.push([p,id]);vs[p].children++}while(s[pos]!==')'){rec(id);if(s[pos]===',')pos++}pos++}rec(-1);if(pos!==s.length)throw Error('end');return{vs,edges}}
 function inspect(s){const {vs,edges}=parse(s);const n=vs.length,adj=vs.map(()=>[]);for(const[a,b]of edges){adj[a].push(b);adj[b].push(a)}const dist=adj.map((_,a)=>{const d=Array(n).fill(-1),q=[a];d[a]=0;for(let i=0;i<q.length;i++)for(const b of adj[q[i]])if(d[b]<0){d[b]=d[q[i]]+1;q.push(b)}return d});
 let valid=true;for(let i=0;i<n;i++){if(vs[i].children+vs[i].d+vs[i].w<2||adj[i].filter(j=>vs[j].w).length>2)valid=false;
 for(let j=i+1;j<n;j++)if(vs[i].d&&vs[j].d&&[2,6,14].includes(dist[i][j])||vs[i].w&&vs[j].w&&dist[i][j]===1)valid=false;}
 const w2=[];let isolated=0;for(let i=0;i<n;i++)if(vs[i].w){let neighbors=vs.map((v,j)=>v.w&&dist[i][j]===2?j:-1).filter(j=>j>=0);if(!neighbors.length)isolated++;for(const j of neighbors)if(i<j)w2.push([i,j]);}
 const deficitWitness=vs.some((v,i)=>v.d&&[0,2,6].includes(dist[0][i]));
 return {valid,order:n,height:Math.max(...dist[0]),leaves:vs.filter(v=>!v.children).length,D:vs.filter(v=>v.d).length,W:vs.filter(v=>v.w).length,isolated,W2:w2,nearD:Math.min(...vs.map((v,i)=>v.d?dist[0][i]:Infinity)),nearW:Math.min(...vs.map((v,i)=>v.w?dist[0][i]:Infinity)),nearLeaf:Math.min(...vs.map((v,i)=>!v.children?dist[0][i]:Infinity)),maxChildren:Math.max(...vs.map(v=>v.children)),deficitWitness, allExact:vs.every(v=>v.children+v.d+v.w===2)};
 }
 const set=new Set(catalogue),recv=new Set(),rows=catalogue.map(s=>({shape:s,...inspect(s)}));let tests=0,valid=0,missing=[];
 function check(ch,d,w){tests++;const shape=d+''+w+'('+ch.slice().sort().join(',')+')';const r=inspect(shape);if(r.valid){valid++;recv.add(shape);if(!set.has(shape))missing.push(shape)}}
 for(let d=0;d<=1;d++)for(let w=0;w<=1;w++){check([],d,w);for(let i=0;i<catalogue.length;i++){check([catalogue[i]],d,w);for(let j=i;j<catalogue.length;j++){check([catalogue[i],catalogue[j]],d,w);for(let k=j;k<catalogue.length;k++)check([catalogue[i],catalogue[j],catalogue[k]],d,w)}}}
 const max=Object.fromEntries(['order','height','leaves','D','W','isolated','maxChildren'].map(k=>[k,Math.max(...rows.map(r=>r[k]))]));
 max.labelEdges=Math.max(...rows.map(r=>r.D+2*r.W));return{tests,valid,missing,unproduced:catalogue.filter(s=>!recv.has(s)),rows,max,allExact:rows.every(r=>r.allExact),allDeficitWitness:rows.every(r=>r.deficitWitness),allValid:rows.every(r=>r.valid)};
}
const shapes=enumerateFailureShapes();const verify=auditCatalogue(shapes.all.map(s=>s.shape));if(verify.missing.length||verify.unproduced.length||!verify.allValid||!verify.allDeficitWitness||!verify.allExact)throw Error('closure mismatch');console.log(JSON.stringify({shapes,verify},null,2));
