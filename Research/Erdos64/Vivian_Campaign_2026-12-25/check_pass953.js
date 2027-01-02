// Pass953 original two-pole hull controls: exact access, owners, collars, phase.
const assert=(x,s)=>{if(!x)throw Error(s)};let seed=953,rnd=()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/4294967296;
let hosts=0,hulls=0,owners=0,pairs=0,lifts=0,collars=0,phaseChecks=0,unique=0,nonuniqueGuard=0,full=0;
function paths(adj,s,t,L,allow){if(s===t)return [[s]];let out=[];const dfs=(v,U,p)=>{if(v===t){out.push(p);return}for(let w of adj[v])if(!U.has(w)&&(!L.has(w)||w===t)&&(!allow||allow.has(w))){U.add(w);dfs(w,U,[...p,w]);U.delete(w)}};dfs(s,new Set([s]),[s]);return out}
function bfs(adj,x,allow){let q=[x],dist=new Map([[x,0]]);for(let v of q)for(let w of adj[v])if(allow.has(w)&&!dist.has(w)){dist.set(w,dist.get(v)+1);q.push(w)}return dist}
function run(adj){let n=adj.length,L=new Set([0,1]),pp=paths(adj,0,1,L),V=new Set(Array.from({length:n},(_,i)=>i));if(!pp.length||new Set(pp.flat()).size!==n)return;hosts++;
 for(let a of [...new Set(pp.map(p=>p.length-1))].sort((x,y)=>x-y)){let F=new Set(pp.filter(p=>p.length-1<=a).flat()),outside=pp.filter(p=>p.some(x=>!F.has(x)));if(!outside.length){full++;continue}hulls++;
 let m=Math.min(...outside.map(p=>p.length-1)),D=m-a,r=Math.floor((D-2)/2),left=new Set([...V].filter(v=>!F.has(v))),data=[];
 while(left.size){let Z=new Set(bfs(adj,[...left][0],left).keys());for(let x of Z)left.delete(x);
 let M=new Set([...Z].flatMap(v=>adj[v].filter(w=>F.has(w))));assert(M.size>=2,"owner has two contacts");owners++;
 let costs=new Map(),own=new Set([...Z,...M]),spectrum=new Set();let cc=[];
 if(r>=1)for(let x of M){let dist=bfs(adj,x,new Set([...Z,x])),C=new Set([...dist].filter(([v,d])=>v!==x&&d<=r).map(([v])=>v));assert(C.size>=r,"collar reaches r");for(let other of cc){assert([...C].every(v=>!other.has(v)&&adj[v].every(w=>!other.has(w))),"private separated collars")}cc.push(C);collars++}
 for(let x of M)for(let y of M)if(x<y){let tau=Infinity;
 for(let [s,t] of [[0,1],[1,0]]){if((L.has(x)&&x!==s)||(L.has(y)&&y!==t))continue;for(let p of paths(adj,x,s,L,F))for(let q of paths(adj,y,t,L,F))if(p.every(v=>!q.includes(v)))tau=Math.min(tau,p.length+q.length-2)}
 assert(tau<=a,"opposite-pole access");pairs++;let menu=paths(adj,x,y,M,own).filter(p=>p.length>=3);for(let p of menu){let z=p.length-1;assert(z>=D&&outside.some(q=>q.length-1===z+tau),"exact adjusted lift");spectrum.add(z+tau);lifts++}costs.set(x+":"+y,tau)}
 data.push({M,Z,costs,spectrum})
 }
 let xMin=Math.min(...data.flatMap(o=>[...o.spectrum]));
 for(let p of outside.filter(p=>p.length-1===m)){let exc=[],j=0;while(j<p.length-1){if(!F.has(p[j+1])){let k=j+1;while(!F.has(p[k]))k++;exc.push([p[j],p[k],k-j]);j=k}else j++}assert(exc.length<=Math.floor(m/D),"excursion count");phaseChecks++;
 if(m>2*a){assert(exc.length===1&&xMin===m,"exact one-owner minimum");unique++}else nonuniqueGuard++}
 }
}
for(let tr=0;tr<800;tr++){let n=8+tr%3,adj=Array.from({length:n},()=>[]);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<.27){adj[i].push(j);adj[j].push(i)}run(adj)}
// Real disjoint low paths and long high excursions through a 3-contact owner.
for(let tr=0;tr<18;tr++){let adj=Array.from({length:5},()=>[]);const edge=(x,y)=>{adj[x].push(y);adj[y].push(x)},node=()=>{adj.push([]);return adj.length-1},rail=(x,y,len)=>{for(let i=1;i<len;i++){let w=node();edge(x,w);x=w}edge(x,y)};for(let i=2;i<5;i++){edge(0,i);edge(i,1)}let h=node();for(let i=2;i<5;i++)rail(i,h,5+tr%6+i-2);run(adj)}
// Crossover caveat: P and Q share a middle vertex but marked Q edges cannot
// be split into two edge-disjoint simple s-t paths in this path union.
let p=[0,2,4,1,3,5],n=5,adj=Array.from({length:6},()=>[]);for(let i=0;i<n;i++){adj[i].push([i+1,i]);adj[i+1].push([i,i]);let x=p[i],y=p[i+1];adj[x].push([y,n+i]);adj[y].push([x,n+i])}let masks=[];function dfs(v,used,mask){if(v===n){masks.push(mask);return}for(let [w,e] of adj[v])if(!(used&(1<<w)))dfs(w,used|(1<<w),mask|(1<<e))}dfs(0,1,0);assert(!masks.some(x=>(x&2)&&!(x&8)&&masks.some(y=>(y&8)&&!(y&x))),"crossover countercontrol");
console.log(JSON.stringify({hosts,hulls,owners,pairs,lifts,collars,phaseChecks,unique,nonuniqueGuard,full,crossoverPaths:masks.length}));
