// Pass952 exact phase transport through an actual low hull; intentionally finite schematic graphs.
const assert=(x,s)=>{if(!x)throw Error(s)};
let hosts=0,highOffers=0,transported=0,realLifts=0,sharp=0,variants=0;
function paths(adj,s,t,L,allow=null){let out=[];const dfs=(v,U,p)=>{if(v===t){out.push(p);return}for(let w of adj[v])if(!U.has(w)&&(!L.has(w)||w===t)&&(!allow||allow.has(w))){U.add(w);dfs(w,U,[...p,w]);U.delete(w)}};dfs(s,new Set([s]),[s]);return out}
for(let test=0;test<60;test++){
 let adj=Array.from({length:9},()=>[]),A=new Set([0,1,2]),B=new Set([3,4,5]),L=new Set([...A,...B]);const edge=(x,y)=>{adj[x].push(y);adj[y].push(x)},node=()=>{adj.push([]);return adj.length-1},rail=(x,y,n)=>{for(let i=1;i<n;i++){let w=node();edge(x,w);x=w}edge(x,y)};
 for(let i=0;i<3;i++){edge(i,6+i);edge(i+3,6+i)}
 if(test%2){let h=node();for(let i=0;i<3;i++)rail(6+i,h,28+(test+i*4)%9)}
 else{rail(6,7,55+test%8);rail(7,8,55+(test+3)%11);if(test%3===0)rail(6,8,56+(test+4)%9)}
 let T=64,l=10,u=58,Ls=0,Us=3,A0=T-u-1,B0=T-l+1,a=A0-Ls,b=B0-Us;assert(b>3*a+2,"wide gap");
 const e=(x,y)=>((x*7+y*5+test)%4);
 let pp=[];for(let x of A)for(let y of B)for(let p of paths(adj,x,y,L))pp.push({p,pi:p.length-1+e(x,y),shift:e(x,y)});
 assert(pp.every(o=>o.pi<=A0||o.pi>=B0),"actual adjusted gap");
 let low=pp.filter(o=>o.pi<=A0),high=pp.filter(o=>o.pi>=B0),pi0=Math.min(...high.map(o=>o.pi)),delta=12;
 assert(pi0>delta+2*Us+2*a-Ls,"unique owner guard");
 let F=new Set(L);for(let o of low)o.p.forEach(v=>F.add(v));let window=high.filter(o=>o.pi<=pi0+delta),oldSet=new Set(window.map(o=>o.pi)),newSet=new Set();
 for(let o of window){let p=o.p,exc=[],j=0;while(j<p.length-1){if(!F.has(p[j+1])){let k=j+1;while(!F.has(p[k]))k++;exc.push([j,k]);j=k}else j++}
 assert(exc.length===1,"unique narrow-window excursion");let [i,k]=exc[0],c=p[i],d=p[k],q=k-i,shift=o.pi-q;
 assert(q>=pi0-Us-a&&shift>=Ls&&shift<=Us+a+delta,"shift bound");
 let Z=new Set([p[i+1]]),queue=[p[i+1]];for(let v of queue)for(let w of adj[v])if(!F.has(w)&&!Z.has(w)){Z.add(w);queue.push(w)}let M=new Set([...Z].flatMap(v=>adj[v].filter(w=>F.has(w)))),allow=new Set([...Z,...M]);let menu=paths(adj,c,d,M,allow);
 for(let Q of menu){let pi=Q.length-1+shift;assert(pi>=pi0,"no spurious low adjusted offer");if(pi<=pi0+delta){assert(oldSet.has(pi),"transported window contained in original");newSet.add(pi);realLifts++}}
 assert(menu.some(Q=>Q.length-1+shift===o.pi),"exact old offer transported");transported++;variants++;
 }
 assert([...oldSet].every(pi=>newSet.has(pi)),"whole window transport");highOffers+=oldSet.size;hosts++;
}
// Explicit sharp low-hull graphs: exact path and cycle lengths.
for(let a=5;a<=90;a++){let power=x=>x>0&&(x&(x-1))===0;if(power(a)||power(a-1))continue;let m=3*a-4,adj=Array.from({length:m+1},()=>[]),edge=(x,y)=>{adj[x].push(y);adj[y].push(x)};for(let i=1;i<=m;i++)edge(i-1,i);edge(0,2*a-3);edge(a-1,m);let pp=paths(adj,0,m,new Set([0,m]));assert(pp.map(p=>p.length-1).sort((x,y)=>x-y).join(",")===[a,a,a,m].join(","),"sharp hull prices");let F=new Set(pp.filter(p=>p.length-1===a).flat());assert(F.size===m+1,"all sites low-covered");let cycles=new Set();for(let s=0;s<=m;s++){let dfs=(v,used,len)=>{for(let w of adj[v]){if(w===s&&len>=3)cycles.add(len);else if(w>s&&!used.has(w)){used.add(w);dfs(w,used,len+1);used.delete(w)}}};dfs(s,new Set([s]),1)}assert([...cycles].sort((x,y)=>x-y).join(",")===[2*a-2,2*a].join(",")&&[...cycles].every(x=>!power(x)),"dyadic-free sharp control");sharp++}
console.log(JSON.stringify({hosts,highOffers,transported,realLifts,variants,sharp}));
