// Pass951 deterministic ordinary low-hull geometry and quotient budget controls.
let seed=951;const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/4294967296;
const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
let hosts=0,hulls=0,diamChecks=0,pathChecks=0,forests=0,routeChecks=0,maxDiameter=0,selectedChecks=0,smallFoot=0;
function paths(adj,a,b,L,allowed){let out=[];const dfs=(v,used,p)=>{if(v===b){out.push(p);return}for(let w of adj[v])if(!used.has(w)&&(!L.has(w)||w===b)&&(!allowed||allowed.has(w))){used.add(w);dfs(w,used,[...p,w]);used.delete(w)}};dfs(a,new Set([a]),[a]);return out}
function bfs(adj,x,allow){let q=[x],prev=new Map([[x,null]]);for(let v of q)for(let w of adj[v])if(allow.has(w)&&!prev.has(w)){prev.set(w,v);q.push(w)}return prev}
function route(prev,y){if(!prev.has(y))return null;let out=[];for(let v=y;v!==null;v=prev.get(v))out.push(v);return out.reverse()}
function edgeKey(x,y){return x<y?x+":"+y:y+":"+x}
function run(adj,A,B){
 let n=adj.length,L=new Set([...A,...B]),U=[...Array(n).keys()].filter(v=>!L.has(v));
 let pp=[];for(let x of A)for(let y of B)pp.push(...paths(adj,x,y,L));if(!pp.length)return;hosts++;
 let prices=[...new Set(pp.map(p=>p.length-1))].sort((x,y)=>x-y);
 for(let a of prices){
 let F=new Set(L);for(let p of pp)if(p.length-1<=a)p.forEach(v=>F.add(v));
 if(pp.some(p=>p.length-1>a&&p.every(v=>F.has(v))))continue;hulls++;
 let left=new Set(U.filter(v=>F.has(v))),C=[],comp=new Map();while(left.size){
 let v=[...left][0],prev=bfs(adj,v,left),set=new Set(prev.keys());for(let w of set){left.delete(w);comp.set(w,C.length)}C.push(set)}
 let D0=2*a-4,Q0=2*(a-2)**2+a-2;
 for(let set of C)for(let v of set){let prev=bfs(adj,v,set);for(let w of set){let d=route(prev,w).length-1;assert(d<=D0,"ordinary diameter");maxDiameter=Math.max(maxDiameter,d);diamChecks++}
 const dfs=(x,used,len)=>{assert(len<=Q0,"ordinary path length");pathChecks++;for(let w of adj[x])if(set.has(w)&&!used.has(w)){used.add(w);dfs(w,used,len+1);used.delete(w)}};dfs(v,new Set([v]),0)}
 // Literal low-support quotient: nodes are old labels or ordinary components.
 let k=C.length+n,qadj=Array.from({length:k},()=>[]),foot=new Map();
 for(let j=0;j<C.length;j++)for(let v of C[j])for(let x of adj[v])if(L.has(x)){let y=n+j;if(!qadj[x].includes(y)){qadj[x].push(y);qadj[y].push(x);foot.set(edgeKey(x,y),v)}}
 let rep=x=>L.has(x)?x:n+comp.get(x);let chosen=[...F].filter(v=>rnd()<.6);let repSet=new Set(chosen.map(rep)),todo=new Set(repSet);
 while(todo.size){let root=[...todo][0],qprev=bfs(qadj,root,new Set([...Array(k).keys()])),terminalNodes=[...todo].filter(x=>qprev.has(x));for(let x of terminalNodes)todo.delete(x);let members=chosen.filter(v=>terminalNodes.includes(rep(v))),TE=new Set();
 for(let x of terminalNodes){let q=route(qprev,x);for(let i=1;i<q.length;i++)TE.add(edgeKey(q[i-1],q[i]))}
 let sites=Array.from({length:C.length},()=>new Set()),used=new Set();
 for(let e of TE){let [x,y]=e.split(":").map(Number),label=x<n?x:y,j=(x>=n?x:y)-n,v=foot.get(e);assert(adj[label].includes(v),"literal incidence");used.add(edgeKey(label,v));sites[j].add(v)}
 for(let v of members)if(!L.has(v))sites[comp.get(v)].add(v);
 for(let j=0;j<C.length;j++)if(sites[j].size){let ss=[...sites[j]],p=bfs(adj,ss[0],C[j]);for(let w of ss.slice(1)){let R=route(p,w);for(let i=1;i<R.length;i++)used.add(edgeKey(R[i-1],R[i]))}}
 let fadj=Array.from({length:n},()=>[]);for(let e of used){let [x,y]=e.split(":").map(Number);assert(F.has(x)&&F.has(y)&&adj[x].includes(y),"genuine forest support");fadj[x].push(y);fadj[y].push(x)}
 let mOrd=members.filter(v=>!L.has(v)).length;assert(used.size<=(D0+1)*TE.size+D0*mOrd,"support budget");forests++;
 for(let x of members){let prev=bfs(fadj,x,F);for(let y of members){assert(prev.has(y),"real support connected");routeChecks++}}
 }
 let b=prices.find(p=>p>a);if(!b||b<=3*a+2)continue;
 let rest=new Set(U.filter(v=>!F.has(v)));while(rest.size){let site=[...rest][0],Z=new Set(bfs(adj,site,rest).keys());for(let w of Z)rest.delete(w);
 let M=new Set([...Z].flatMap(v=>adj[v].filter(w=>F.has(w))));
 for(let v of Z){let contacts=adj[v].filter(w=>M.has(w));if(contacts.length>1){assert(contacts.every(w=>L.has(w)&&A.has(w)===A.has(contacts[0])),"same-color multiple feet");smallFoot++}}
 let R=[...M].filter(x=>!L.has(x));for(let color of [A,B]){let x=[...M].find(x=>color.has(x));if(x!==undefined)R.push(x)}
 let LR=new Set(R),allowed=new Set([...Z,...R]);for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++)for(let p of paths(adj,R[i],R[j],LR,allowed)){assert(p.length-1>=b-a&&p.length-1<=prices[prices.length-1],"selected pair lift");selectedChecks++}
 }
 }
}
for(let tr=0;tr<500;tr++){let n=8+tr%3,A=new Set([0,1]),B=new Set([2,3]),adj=Array.from({length:n},()=>[]);const edge=(x,y)=>{adj[x].push(y);adj[y].push(x)};for(let x=0;x<n;x++)for(let y=x+1;y<n;y++)if(!(x<4&&y<4)&&rnd()<.29)edge(x,y);run(adj,A,B)}
// Many ordinary low components in a chain of actual old labels.
for(let m=2;m<=25;m++){let A=new Set(),B=new Set(),n=2*m+1,adj=Array.from({length:n},()=>[]);for(let i=0;i<=m;i++)(i%2?B:A).add(i);
 for(let i=0;i<m;i++)for(let x of [i,i+1]){let v=m+1+i;adj[x].push(v);adj[v].push(x)}run(adj,A,B)}
// Wide-gap corridor controls with same-color redundant old labels.
for(let len=9;len<=17;len++){let n=len+8,adj=Array.from({length:n},()=>[]),A=new Set([0,1]),B=new Set([2,3]);const edge=(x,y)=>{adj[x].push(y);adj[y].push(x)};edge(0,4);edge(2,4);edge(1,5);edge(3,5);edge(4,6);for(let v=6;v<n-1;v++)edge(v,v+1);edge(n-1,5);if(len%2)edge(0,5);run(adj,A,B)}
for(let len=9;len<=19;len++){let n=len+8,adj=Array.from({length:n},()=>[]),A=new Set([0,1]),B=new Set([2,3]);const edge=(x,y)=>{adj[x].push(y);adj[y].push(x)};edge(0,4);edge(2,4);edge(1,5);edge(3,5);edge(0,6);edge(1,6);for(let v=6;v<n-1;v++)edge(v,v+1);edge(n-1,5);run(adj,A,B)}
console.log(JSON.stringify({hosts,hulls,diamChecks,pathChecks,forests,routeChecks,maxDiameter,selectedChecks,smallFoot}));
