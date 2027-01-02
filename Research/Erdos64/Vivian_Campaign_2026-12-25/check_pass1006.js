// Pass 1006 finite controls: two-linkage edge access with one-loss metric,
// and exact bare-price bills. Artificial graphs need not be strict minima.
function ck(x,m){if(!x)throw Error(m)}
let graphs=0,access=0,ledger=0,flanks=0;
function bfs(adj,A,B,del=-1){
 let q=[],seen=new Map();for(let a of A)if(a!==del){q.push(a);seen.set(a,null)}
 for(let j=0;j<q.length;j++){let a=q[j];if(B.includes(a)){let p=[];for(let u=a;u!==null;u=seen.get(u))p.push(u);return p.reverse()}
  for(let y of adj[a])if(y!==del&&!seen.has(y)){seen.set(y,a);q.push(y)}
 }return null
}
function diameter(adj,del=-1){
 let d=0;for(let a=0;a<adj.length;a++)if(a!==del)for(let b=0;b<adj.length;b++)if(b!==del){let p=bfs(adj,[a],[b],del);if(!p)return Infinity;d=Math.max(d,p.length-1)}return d
}
let state=64;function rand(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n}
for(let iter=0;iter<180;iter++){
 let n=4+rand(5),adj=Array.from({length:n},()=>[]),es=[];
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(4)<3){adj[i].push(j);adj[j].push(i);es.push([i,j])}
 let S=Math.max(...Array.from({length:n+1},(_,i)=>diameter(adj,i-1)));if(!Number.isFinite(S))continue;graphs++;
 for(let s=0;s<n;s++)for(let t=s+1;t<n;t++)for(let [x,y] of es){
  let p=bfs(adj,[s,t],[x,y]),keep=new Set(p),adj2=Array.from({length:n},()=>[]);
  function add(q){q.forEach(u=>keep.add(u));for(let i=1;i<q.length;i++){let a=q[i-1],b=q[i];if(!adj2[a].includes(b)){adj2[a].push(b);adj2[b].push(a)}}}
  add(p);for(let u of p){let q=bfs(adj,[s,t],[x,y],u);ck(q,'one loss set reachability');add(q)}
  ck(keep.size<=(S+1)*(S+2),'two linkage union order');
  if(!adj2[x].includes(y)){adj2[x].push(y);adj2[y].push(x)}
  let seen=new Set([s]),ok=false;function dfs(a,hit){if(a===t){ok||=hit;return}for(let b of adj2[a])if(!seen.has(b)&&!ok){seen.add(b);dfs(b,hit||((a===x&&b===y)||(a===y&&b===x)));seen.delete(b)}}dfs(s,false);ck(ok,'through actual edge');access++;
 }
}
// gamma=1/4 with explicit bare/nonbare extrema.
for(let bare=0;bare<=35;bare++)for(let nonbare=1;nonbare<=90;nonbare+=2)for(let d=0;d<=nonbare;d++){
 if(4*(nonbare-2*d)<nonbare)continue;
 let D=bare+d,U=bare+nonbare;
 ck(4*(U-2*D)>=U-5*bare,'bare cycle bill');ledger++;
}
for(let b=5;b<=100;b++)for(let D=1;D<=b;D++)for(let gap=2;gap<=D;gap++){
 let S=D-gap,nonBareMin=Math.floor(3*S/5),bareLower=b-D-nonBareMin;
 ck(5*bareLower>=5*b-8*D+3*gap,'exact bare flank charge');
 if(4*D<=b)ck(2*bareLower>=b,'finite either-or');flanks++;
}
console.log(JSON.stringify({graphs,access,ledger,flanks}));