// Pass 818 actual path/locking geometry controls. Synthetic graphs need not avoid dyadic cycles.
let seed=818;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
function paths(adj,s,t){let out=[],v=[s],seen=new Set(v);function dfs(x){if(x===t){out.push(v.slice());return}for(let y of adj[x])if(!seen.has(y)){seen.add(y);v.push(y);dfs(y);v.pop();seen.delete(y)}}dfs(s);return out}
function bfs(adj,s,allow){let d=Array(adj.length).fill(-1),q=[s];d[s]=0;for(let i=0;i<q.length;i++)for(let y of adj[q[i]])if(allow(y)&&d[y]<0){d[y]=d[q[i]]+1;q.push(y)}return {d,q}}
function compatible(P,Q,p,q){if(Q.length<p+q+2)return false;for(let i=0;i<=p;i++)if(P[i]!==Q[i])return false;for(let j=0;j<=q;j++)if(P.at(-1-j)!==Q.at(-1-j))return false;return true}
let T={hosts:0,rootPairs:0,gaps:0,minimalLocks:0,unlockedNeighbors:0,physicalCycles:0,cutoffLocks:0,deficitChecks:0};
function check(adj,s,t){
 let all=paths(adj,s,t);if(all.length===0)return;T.rootPairs++;let lens=[...new Set(all.map(v=>v.length-1))].sort((a,b)=>a-b),D=adj.reduce((x,a)=>x+Math.max(0,3-a.length),0);
 for(let k=1;k<lens.length;k++){
  let a=lens[k-1],b=lens[k];if(b<=a+1)continue;let G=b-a,P=all.find(v=>v.length===b+1),short=all.filter(v=>v.length-1<=a);T.gaps++;
  function checkLock(p,q,minimal){let r=p+q,R=new Set([...P.slice(0,p),...P.slice(b-q+1)]),x=P[p],y=P[b-q],allow=v=>!R.has(v),B=bfs(adj,x,allow),X=new Set(B.q);
   ok(!short.some(Q=>compatible(P,Q,p,q)),"lock feasible");ok(B.d[y]===b-r,"central geodesic");
   let cross=0,sites=new Set,Qex=0;for(let v of R){Qex+=Math.max(0,adj[v].length-3);for(let u of adj[v])if(X.has(u)){cross++;sites.add(u)}}
   let kX=0;for(let v of X){let cap=v===x||v===y?2:3;kX+=Math.max(0,cap-adj[v].filter(u=>X.has(u)).length)}
   ok(kX<=D+cross&&kX<=D+3*sites.size,"exact retained deficit");ok(cross<=r+2*((p>0)+(q>0))+Qex,"edge strip count");T.deficitChecks++;
   if(minimal){
    T.minimalLocks++;
    if(p>0){let Q=short.find(Q=>compatible(P,Q,p-1,q));ok(Q,"released prefix missing");let v=Q[p];ok(v!==x&&X.has(v)&&adj[P[p-1]].includes(v),"left extra contact");ok(B.d[v]>=G,"left contact distance");T.unlockedNeighbors++;T.physicalCycles++}
    if(q>0){let Q=short.find(Q=>compatible(P,Q,p,q-1));ok(Q,"released suffix missing");let v=Q.at(-q-1);ok(v!==y&&X.has(v)&&adj[P[b-q+1]].includes(v),"right extra contact");ok(bfs(adj,y,allow).d[v]>=G,"right contact distance");T.unlockedNeighbors++;T.physicalCycles++}
   }else T.cutoffLocks++;
  }
  let done=false;for(let r=1;r<=a&&!done;r++)for(let p=0;p<=r;p++)if(!short.some(Q=>compatible(P,Q,p,r-p))){checkLock(p,r-p,true);done=true;break}
  ok(done,"lock threshold");for(let p=0;p<=a;p++)checkLock(p,a-p,false);
 }
}
for(let trial=0;trial<250;trial++){
 let n=4+rng(6),adj=Array.from({length:n},()=>[]);function e(u,v){if(u!==v&&!adj[u].includes(v)){adj[u].push(v);adj[v].push(u)}}
 for(let i=0;i<n;i++)e(i,(i+1)%n);for(let i=0;i<rng(n+1);i++)e(rng(n),rng(n));
 for(let i=0;i<8;i++){let s=rng(n),t=rng(n-1);if(t>=s)t++;check(adj,s,t)}T.hosts++;
}
for(let trial=0;trial<80;trial++){
 let n=2,adj=[[],[]];function e(u,v){adj[u].push(v);adj[v].push(u)}
 for(let j=0;j<3;j++){let l=2+rng(10),p=0;for(let k=1;k<l;k++){let v=n++;adj.push([]);e(p,v);p=v}e(p,1)}
 check(adj,0,1);T.hosts++;
}
console.log(JSON.stringify(T));