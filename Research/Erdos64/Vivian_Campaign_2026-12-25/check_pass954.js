// Pass954: local locking contact age bound; artificial graph controls, not minimum tests.
const assert=(x,s)=>{if(!x)throw Error(s)};let seed=954,rnd=()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/4294967296,hosts=0,hulls=0,locks=0,returns=0,late=0,shared=0,exclusive=0,early=0;
function paths(adj,s,t,L,allow){let out=[];const dfs=(v,U,p)=>{if(v===t){out.push(p);return}for(let w of adj[v])if(!U.has(w)&&(!L.has(w)||w===t)&&(!allow||allow.has(w))){U.add(w);dfs(w,U,[...p,w]);U.delete(w)}};dfs(s,new Set([s]),[s]);return out}
function run(adj){let n=adj.length,L=new Set([0,1]),pp=paths(adj,0,1,L);if(!pp.length)return;hosts++;
 let mu=Array(n).fill(Infinity);mu[0]=mu[1]=0;for(let p of pp)for(let v of p)mu[v]=Math.min(mu[v],p.length-1);
 for(let a of [...new Set(pp.map(p=>p.length-1))]){let F=new Set(pp.filter(p=>p.length-1<=a).flat()),out=pp.filter(p=>p.some(v=>!F.has(v)));if(!out.length)continue;hulls++;let m=Math.min(...out.map(p=>p.length-1)),D=m-a,left=new Set(Array.from({length:n},(_,i)=>i).filter(v=>!F.has(v)));
 while(left.size){let x=[...left][0],Z=new Set([x]),q=[x];left.delete(x);for(let v of q)for(let w of adj[v])if(left.has(w)){left.delete(w);q.push(w);Z.add(w)}let M=new Set([...Z].flatMap(v=>adj[v].filter(w=>F.has(w))));if(M.size<2)continue;
 for(let c of M){if(L.has(c)||adj[c].filter(v=>F.has(v)).length!==2||adj[c].some(v=>!F.has(v)&&!Z.has(v)))continue;locks++;let r=mu[c],Pc=pp.find(p=>p.includes(c)&&p.length-1===r);
 for(let d of M){if(d===c)continue;for(let P of paths(adj,c,d,M,new Set([...M,...Z])).filter(p=>p.length>=3)){let s=P.length-1;assert(2*s>=2*m-a-r,"lock age bound");assert(r>=a-2*(s-D),"late lock");if(r<a)late++;returns++;if(L.has(d)||mu[d]<=r||Pc.includes(d))early++;else if(pp.some(p=>p.includes(d)&&p.length-1<=a&&!p.includes(c)))exclusive++;else shared++}}
 }
 }}
}
for(let tr=0;tr<1600;tr++){let n=8+tr%3,adj=Array.from({length:n},()=>[]);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<.27){adj[i].push(j);adj[j].push(i)}run(adj)}
for(let tr=0;tr<21;tr++){let adj=Array.from({length:5},()=>[]);const edge=(x,y)=>{adj[x].push(y);adj[y].push(x)},node=()=>{adj.push([]);return adj.length-1},rail=(x,y,len)=>{for(let i=1;i<len;i++){let w=node();edge(x,w);x=w}edge(x,y)};for(let i=2;i<5;i++){rail(0,i,1+i%2);edge(i,1)}let h=node();for(let i=2;i<5;i++)rail(i,h,5+tr%6+i-2);run(adj)}
console.log(JSON.stringify({hosts,hulls,locks,returns,late,shared,exclusive,early}));
