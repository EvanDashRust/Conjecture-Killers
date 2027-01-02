// Pass967: every private arm has an actual continuation to every other label;
// its whole price spread is therefore tested by every pair incident to x.
const assert=(x,s)=>{if(!x)throw Error(s)};let fixtures=0,arms=0,pairs=0,lifts=0,minWidth=0,graphs=0,stars=0,triangles=0,disjoint=0;
function paths(adj,s,t,L,allow){let out=[];const dfs=(v,U,p)=>{if(v===t){out.push(p);return}for(let w of adj[v])if(!U.has(w)&&allow.has(w)&&(!L.has(w)||w===t)){U.add(w);dfs(w,U,[...p,w]);U.delete(w)}};dfs(s,new Set([s]),[s]);return out}
for(let tr=0;tr<100;tr++){let k=3+tr%5,adj=Array.from({length:4+k},()=>[]),x=0,L=new Set([0,1,2,3]),edge=(v,w)=>{adj[v].push(w);adj[w].push(v)},node=()=>{adj.push([]);return adj.length-1},rail=(v,w,len)=>{let a=[];for(let i=1;i<len;i++){let z=node();edge(v,z);v=z;a.push(z)}edge(v,w);return a};
 for(let i=0;i<k-1;i++)edge(4+i,5+i);edge(1,4);edge(2,4+Math.floor(k/2));edge(3,3+k);let U=[],joints=[];
 for(let i=0;i<k;i++){let v=4+i,branch=rail(x,v,5+(tr+i)%5);if((tr+i)%3===0){let w=branch[0],z=branch[branch.length-1];branch.push(...rail(w,z,7))}U.push(new Set(branch));joints.push(v)}
 let V=new Set(adj.map((_,i)=>i)),K=new Set([1,2,3]);let Vx=new Set([...V].filter(v=>v!==x));for(let y=1;y<=3;y++)for(let z=y+1;z<=3;z++)for(let p of paths(adj,y,z,new Set(),Vx))p.forEach(v=>K.add(v));fixtures++;
 let shift=[0,2+tr%4,5,1];let all=[];for(let y=1;y<=3;y++)for(let p of paths(adj,x,y,L,V))all.push({p,y,padj:p.length-1+shift[y]});let m=Math.min(...all.map(o=>o.padj)),Hx=[1,2,3].map(y=>Math.max(...all.filter(o=>o.y===y).map(o=>o.padj))-m),Hmin=Math.min(...Hx);
 for(let i=0;i<k;i++){let S=U[i],v=joints[i],A=paths(adj,x,v,new Set([x,v]),new Set([...S,x,v])),d=Math.min(...A.map(p=>p.length-1)),P=Math.max(...A.map(p=>p.length-1));arms++;
 for(let y=1;y<=3;y++){let C=paths(adj,v,y,L,K);assert(C.length>0,"actual proper continuation to every other label");let q=C[0],a=d+q.length-1+shift[y],b=P+q.length-1+shift[y];assert(a>=m&&b<=m+Hx[y-1],"same pair exact spread charge");for(let p of A){let joined=[...p,...q.slice(1)];assert(new Set(joined).size===joined.length&&all.some(o=>o.p.join(",")===joined.join(",")),"actual compatible full arm menu");lifts++}pairs++}
 assert(P-d<=Hmin,"all-pair minimum spread");minWidth++}
}
// All 6-vertex simple expensive-pair graphs with no disjoint edges:
let n=6,ed=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)ed.push([i,j]);
for(let mask=1;mask<(1<<ed.length);mask++){let E=ed.filter((_,i)=>mask&(1<<i));graphs++;let match=E.some(([a,b])=>E.some(([c,d])=>a!==c&&a!==d&&b!==c&&b!==d));if(match){disjoint++;continue}
 let hub=Array.from({length:n},(_,i)=>i).find(v=>E.every(e=>e.includes(v)));
 if(hub!==undefined){stars++;let missing=Array.from({length:n},(_,i)=>i).filter(v=>v!==hub&&!E.some(e=>e.includes(v)));if(missing.length){assert(E.every(e=>e.includes(hub))&&missing.every(v=>E.every(e=>!e.includes(v))),"partial star excluded by min-H condition when threshold small")}}
 else{assert(E.length===3&&new Set(E.flat()).size===3,"pairwise-intersecting nonstar triangle");triangles++}
}
console.log(JSON.stringify({fixtures,arms,pairs,lifts,minWidth,graphs,stars,triangles,disjoint}));
