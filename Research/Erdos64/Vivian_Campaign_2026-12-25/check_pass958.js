// Pass958: strictly sealed strings, exact module projection and local series edges; physical rank deficits.
const assert=(x,s)=>{if(!x)throw Error(s)};let fixtures=0,slots=0,bridgeChecks=0,prices=0,projections=0,rank=0;
function paths(adj,s,t,allow){let out=[];const dfs=(v,U,p)=>{if(v===t){out.push(p);return}for(let w of adj[v])if(allow.has(w)&&!U.has(w)){U.add(w);dfs(w,U,[...p,w]);U.delete(w)}};dfs(s,new Set([s]),[s]);return out}
function reach(adj,x,allow,drop=null){let q=[x],seen=new Set(q);for(let v of q)for(let w of adj[v])if(allow.has(w)&&!seen.has(w)&&(!drop||!(v===drop[0]&&w===drop[1]||v===drop[1]&&w===drop[0]))){seen.add(w);q.push(w)}return seen}
for(let tr=0;tr<80;tr++){let adj=[[],[],[],[]],edge=(x,y)=>{adj[x].push(y);adj[y].push(x)},node=()=>{adj.push([]);return adj.length-1},rail=(x,y,len)=>{let vs=[];for(let i=1;i<len;i++){let w=node();vs.push(w);edge(x,w);x=w}edge(x,y);return vs};
 edge(0,2);edge(3,1);let S=rail(2,3,6+tr%3);let h=S.length+1,base=[2,...S,3],a=h+2;
 // Connect the original poles by a low alternative route, the same length.
 let R=rail(0,1,a);
 let module=new Set(S),owners=[];
 for(let i=0;i<S.length-1;i++){if((i+tr)%3===0){let j=Math.min(S.length-1,i+1+(tr+i)%3),x=S[i],y=S[j],span=j-i;let Z=rail(x,y,span+4+tr%3);Z.forEach(v=>module.add(v));owners.push([i+1,j+1,Z])}}
 let V=new Set(Array.from({length:adj.length},(_,i)=>i)),M=new Set([...module,2,3]),all=paths(adj,0,1,V),low=all.filter(p=>p.length-1<=a),F=new Set(low.flat());assert(S.every(v=>F.has(v)),"low string");
 let exits=[];for(let x of module)for(let y of adj[x])if(!module.has(y))exits.push([x,y]);assert(exits.length===2,"two real joining edges");
 let outside=new Set([...V].filter(v=>!module.has(v)));assert(reach(adj,2,outside).has(3),"actual complementary bypass");fixtures++;
 let menu=paths(adj,2,3,M).map(p=>p.length-1).sort((x,y)=>x-y);assert(menu[0]===h&&menu.slice(1).every(p=>p>=h+4),"rail minimum and gains");slots++;
 for(let i=1;i<h-1;i++){let covered=owners.some(([x,y])=>x<=i&&y>i),isBridge=!reach(adj,base[1],module,[base[i],base[i+1]]).has(base[h-1]);assert(isBridge===!covered,"exact internal series bridges");bridgeChecks++}
 for(let p of menu){assert(all.some(q=>q.length-1===p+2),"exact attached flanks");prices++}
 // All global paths either use module as one indivisible slot or avoid it.
 for(let p of all){let visits=p.filter(x=>module.has(x));if(visits.length){assert(p[1]===2&&p[p.length-2]===3&&p.length===visits.length+4,"literal module traversal");projections++}}
 // Rank repair checksum between consecutive actual edge hull thresholds.
 let levels=[...new Set(all.map(p=>p.length-1))].sort((x,y)=>x-y),oldE=new Set(),oldV=new Set();
 for(let level of levels){let ps=all.filter(p=>p.length-1<=level),E=new Set(),N=new Set(ps.flat());for(let p of ps)for(let i=1;i<p.length;i++)E.add([p[i-1],p[i]].sort((x,y)=>x-y).join(":"));
 if(oldV.size){let newSites=[...N].filter(x=>!oldV.has(x)),newEdges=[...E].filter(x=>!oldE.has(x)),deg=v=>[...E].filter(e=>e.split(":").map(Number).includes(v)).length,degOld=v=>[...oldE].filter(e=>e.split(":").map(Number).includes(v)).length,Rk=newEdges.length-newSites.length,oldInc=[...oldV].reduce((s,v)=>s+deg(v)-degOld(v),0),newSur=newSites.reduce((s,v)=>s+deg(v)-2,0);assert(2*Rk===oldInc+newSur,"rank-deficit ledger");rank++}
 oldV=N;oldE=E}
}
console.log(JSON.stringify({fixtures,slots,bridgeChecks,prices,projections,rank}));
