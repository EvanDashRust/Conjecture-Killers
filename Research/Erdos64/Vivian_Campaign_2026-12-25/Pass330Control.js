// Pass 330 clean finite controls: route-to-hub detours, over-mean forests,
// and degree-tail radius propagation. Synthetic logical weights, not candidates.
let seed=33020261228>>>0;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function chk(x,m){if(!x)throw Error(m)}
function graph(n,E){let a=Array.from({length:n},()=>new Set());for(let [u,v] of E){a[u].add(v);a[v].add(u)}return a}
function shortest(a,x,H,e){let prev=Array(a.length).fill(-2),q=[x];prev[x]=-1;for(let u of q){if(H.has(u)){let p=[];for(let v=u;v!==-1;v=prev[v])p.push(v);return p.reverse()}for(let v of a[u]){if(e&&((u===e[0]&&v===e[1])||(u===e[1]&&v===e[0])))continue;if(prev[v]===-2){prev[v]=u;q.push(v)}}}return null}
function key(u,v){return u<v?u+":"+v:v+":"+u}
let c={graphs:0,endpointDetours:0,sameLabelCycles:0,hubReturns:0,overMeanForests:0,neighborhoodCases:0,tailPropagation:0};
for(let trial=0;trial<2500;trial++){
 let n=4+Math.floor(rnd()*18),E=[];for(let u=1;u<n;u++)E.push([u,Math.floor(rnd()*u)]);for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(rnd()<.15)E.push([u,v]);let a=graph(n,E),H=new Set([0]);for(let u=1;u<n;u++)if(rnd()<.22)H.add(u);
 let r=0;for(let u=0;u<n;u++)if(!H.has(u)){let p=shortest(a,u,H,null);r=Math.max(r,p.length-1)}c.graphs++;
 for(let u=0;u<n;u++)for(let v of a[u])if(u<v&&!(H.has(u)&&H.has(v))){
 let e=[u,v],p=shortest(a,u,H,e),q=shortest(a,v,H,e);if(!p||!q)continue;
 chk(p.length-1<=2*r+1&&q.length-1<=2*r+1,"avoiding-edge radius");c.endpointDetours++;
 let common=p.find(z=>q.includes(z));if(common!==undefined){let path=[...p.slice(0,p.indexOf(common)+1),...q.slice(0,q.indexOf(common)).reverse()];chk(path[0]===u&&path.at(-1)===v&&new Set(path).size===path.length,"simple detour");chk(path.length<=4*r+3,"cycle cap");c.sameLabelCycles++}else{let path=[...p].reverse().concat(q);chk(new Set(path).size===path.length&&H.has(path[0])&&H.has(path.at(-1))&&path.slice(1,-1).every(z=>!H.has(z)),"private hub path");chk(path.length-1<=4*r+3,"return cap");c.hubReturns++}
 }
 // Synthetic private paths over a projected forest; all can violate mean on the paths
 // without creating a circuit. Adding any projected cycle yields an exact over-mean cycle.
 let m=2+Math.floor(rnd()*12),L=1+Math.floor(rnd()*7),tree=[];for(let u=1;u<m;u++)tree.push([u,Math.floor(rnd()*u)]);
 let used=new Set(tree.map(([u,v])=>key(u,v))),pa=graph(m,tree);
 for(let k=0;k<5;k++){let u=Math.floor(rnd()*m),v=Math.floor(rnd()*m);if(u===v)continue;let p=shortest(pa,u,new Set([v]),null);let len=0,w=0;for(let j=0;j<p.length;j++){let l=2+Math.floor(rnd()*6);len+=l;w+=L*l+1+Math.floor(rnd()*8)}chk(w>L*len,"strict cycle mean violation if add projected link");c.overMeanForests++}
}
for(let trial=0;trial<4000;trial++){
 let n=5+Math.floor(rnd()*45),E=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(rnd()<.1)E.push([u,v]);let a=graph(n,E),D=1+Math.floor(rnd()*12),H=new Set(Array.from({length:n},(_,u)=>u).filter(u=>a[u].size>D||rnd()<.1)),F=[...Array(n).keys()].filter(u=>!H.has(u)),T=new Set(F.filter(()=>rnd()<.14)),b=Math.floor(rnd()*(D+1));
 let Nb=new Set(T);for(let u of T)for(let v of a[u])if(!H.has(v))Nb.add(v);
 let tail=F.filter(u=>a[u].size>b).reduce((s,u)=>s+a[u].size,0);
 chk(Nb.size<=(b+1)*T.size+tail,"tail neighborhood bound");c.neighborhoodCases++;
 // exact scaled mass arithmetic for a passing backward threshold ledger.
 let k=1+Math.floor(rnd()*4),eps=1/32,a0=eps, bs=[], budgets=[eps];for(let j=k-1;j>=0;j--){let b=3+Math.floor(rnd()*20);bs.unshift(b);a0=a0/(4*(b+1));budgets.unshift(a0)}
 let x=budgets[0];for(let j=0;j<k;j++){x=(bs[j]+1)*x+budgets[j+1]/4;chk(x<=budgets[j+1]+1e-15,"tail budget propagate")}c.tailPropagation++;
}
console.log(JSON.stringify({seed:33020261228,counts:c,status:"PASS",scope:"finite route and degree-charge controls only; no radius LP evaluation or proof of underlying marked-law theorem"}));