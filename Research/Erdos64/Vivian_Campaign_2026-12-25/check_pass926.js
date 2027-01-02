// Pass926 actual short exterior closures and finite component controls.
const assert=(a,m)=>{if(!a)throw Error(m)};
let fixtures=0,rejected=0,crossings=0,feet=0,trees=0,closures=0,paths=0;
let seed=171;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;};
const m=3,s=0,y=1,v=i=>2+4*i,b=i=>3+4*i,p=i=>4+4*i,c=i=>5+4*i,N=2+4*m;
const A=[s,...Array.from({length:m},(_,i)=>p(i))],B=[y,...Array.from({length:m},(_,i)=>c(i))],labs=A.concat(B);
function edge(g,a,b){if(!g[a].includes(b)){g[a].push(b);g[b].push(a);}}
function base(n){const g=Array.from({length:N+n},()=>[]);for(let i=0;i<m;i++)for(const [a,z] of [[s,v(i)],[v(i),b(i)],[b(i),y],[p(i),v(i)],[c(i),b(i)]])edge(g,a,z);return g;}
const g=base(0);
function allPathLengths(a,b){const r=[];function f(q){if(q.at(-1)===b){r.push(q.length-1);return;}for(const z of g[q.at(-1)])if(!q.includes(z))f(q.concat(z));}f([a]);return r;}
for(const a of A)for(const b of B){assert(Math.min(...allPathLengths(a,b))<=5,"exterior cost");closures++;}
for(const list of [A.slice(1),B.slice(1)])for(let i=0;i<list.length;i++)for(let j=i+1;j<list.length;j++){assert(allPathLengths(list[i],list[j]).includes(6),"length six closure");closures++;}
function cycle(g,len){for(let start=0;start<g.length;start++){function dfs(q){if(q.length===len)return g[q.at(-1)].includes(start);for(const w of g[q.at(-1)])if(w>start&&!q.includes(w)&&dfs(q.concat(w)))return true;return false;}if(dfs([start]))return true;}return false;}
for(let trial=0;trial<1000;trial++){
 const n=4+rnd()%4,G=base(n),ord=Array.from({length:n},(_,i)=>N+i),tree=ord.slice(1).map((x,i)=>[x,N+rnd()%(i+1)]);
 for(const [a,b] of tree)edge(G,a,b);let beta=0;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(!G[N+i].includes(N+j)&&rnd()%13===0){edge(G,N+i,N+j);beta++;}
 for(const x of ord){if(rnd()%4!==0)edge(G,x,labs[rnd()%labs.length]);if(rnd()%5===0)edge(G,x,labs[rnd()%labs.length]);}
 if(cycle(G,4)||cycle(G,8)){rejected++;continue;}fixtures++;
 for(const x of ord){assert(G[x].filter(a=>A.includes(a)).length<=1&&G[x].filter(a=>B.includes(a)).length<=1,"same color cap");}
 const lens=[];function dfs(q){let x=q.at(-1);if(B.includes(x)){lens.push(q.length-1);return;}for(const z of G[x])if(!q.includes(z)&&(z>=N||q.length>1&&B.includes(z)))dfs(q.concat(z));}
 for(const a of A)dfs([a]);if(!lens.length||Math.min(...lens)<3)continue;
 crossings++;const P=Math.max(...lens),z=ord.filter(a=>G[a].length<3).length;
 for(const x of ord){assert(G[x].filter(a=>labs.includes(a)).length<=1,"two-label foot");feet++;}
 const tau=new Set(ord.flatMap(x=>G[x].filter(a=>labs.includes(a)))).size;
 const deg=new Map(ord.map(x=>[x,0]));for(const [a,b] of tree){deg.set(a,deg.get(a)+1);deg.set(b,deg.get(b)+1);}
 assert([...deg.values()].filter(d=>d===1).length<=z+2*beta,"leaf bill");trees++;
 assert(tau<=1+(2*P-4)*(z+2*beta),"matching rank");paths+=lens.length;
}
console.log(JSON.stringify({fixtures,rejected,crossings,feet,trees,closures,paths}));