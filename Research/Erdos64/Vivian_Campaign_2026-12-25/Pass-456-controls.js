// Pass 456 deterministic controls: node Pass-456-controls.js
// No repository code or external dependencies. Synthetic wiring and ledger
// tests, not a census of ordinary bodies.
let seed=4562026;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)}
function ok(x,label){if(!x)throw Error(label)}
function range(a,b){const v=[],s=a<=b?1:-1;for(let x=a;;x+=s){v.push(x);if(x===b)return v}}
function join(a,b){ok(a[a.length-1]===b[0],"join");a.push(...b.slice(1))}
function ear(x,y,t,id){return [x,...Array.from({length:t-1},(_,i)=>"e"+id+"-"+i),y]}
const results={wiringCases:0,spanningAssignments:0,nontrivialAssignments:0,ledgerCases:0,mergedGaps:0,retainedGaps:0,blockerSets:0,shortcutPairs:0};
for(let trial=0;trial<1800;trial++){
  const k=1+rnd(5), J=[], E=[];let m=0;
  for(let i=0;i<=k;i++){const a=m,b=a+rnd(12);J.push([a,b]);m=b+25+rnd(15)}
  m=J[k][1];
  for(let i=0;i<k;i++){
    const l=J[i][1]+5+rnd(4),r=J[i+1][0]-5-rnd(4);
    const f=(i+1+rnd(k))%(k+1),g=(i+2+rnd(k))%(k+1);
    const A=J[f][0]+rnd(J[f][1]-J[f][0]+1),B=J[g][0]+rnd(J[g][1]-J[g][0]+1);
    E.push({l,r,f,g,A,B,t:1+rnd(4),u:1+rnd(4)});
  }
  let count=0;
  for(let mask=0;mask<(1<<(2*k));mask++){
    const adj=Array.from({length:k+1},()=>[]), paths=[];let removed=0,added=0;
    for(let i=0;i<k;i++){
      const e=E[i],L=Boolean(mask&(1<<(2*i))),R=Boolean(mask&(1<<(2*i+1)));
      const a=L?e.f:i,b=R?e.g:i+1;
      adj[a].push([i,b]);adj[b].push([i,a]);
      const path=L?ear(e.A,e.l,e.t,2*i):range(J[i][1],e.l);
      join(path,range(e.l,e.r));
      join(path,R?ear(e.r,e.B,e.u,2*i+1):range(e.r,J[i+1][0]));
      paths.push({a,b,path});
      if(L){removed+=e.l-J[i][1];added+=e.t}if(R){removed+=J[i+1][0]-e.r;added+=e.u}
    }
    if(adj.some((v,i)=>v.length!==(i===0||i===k?1:2)))continue;
    let v=0,prev=-1,order=[],seen=new Set([0]);
    while(v!==k){const [id,w]=adj[v].find(([id])=>id!==prev)||[-1,-1];if(w<0||seen.has(w))break;order.push([id,v]);seen.add(w);prev=id;v=w}
    if(v!==k||order.length!==k)continue;
    count++;results.spanningAssignments++;
    const walk=[0];let usedWidth=0,oldWidth=J.reduce((s,[a,b])=>s+b-a,0);
    for(const [id,start] of order){let p=paths[id].path;if(paths[id].a!==start)p=p.slice().reverse();let from=walk[walk.length-1];usedWidth+=Math.abs(from-p[0]);join(walk,range(from,p[0]));join(walk,p)}
    usedWidth+=Math.abs(m-walk[walk.length-1]);join(walk,range(walk[walk.length-1],m));
    ok(new Set(walk).size===walk.length,"simple lifted route");ok(usedWidth<=oldWidth,"cluster width");
    const saving=m-(walk.length-1);
    ok(saving===removed-added+oldWidth-usedWidth,"exact ledger");
    if(mask){results.nontrivialAssignments++;ok(saving>0&&saving<=removed+oldWidth,"positive bounded saving")}
  }
  ok(count%2===0&&count>=2,"parity");results.wiringCases++;
}
for(let trial=0;trial<8000;trial++){
  const D=1+rnd(30),m=10*D*(4+rnd(140)),g=1+rnd(m),K=2+rnd(18);
  const points=[0,m];for(let i=2;i<K;i++)points.push(rnd(m+1));
  const ps=[...new Set(points)].sort((a,b)=>a-b);
  // Mark radius around each point; union yields disjoint closed intervals.
  const J=[];for(const x of ps){const a=Math.max(0,x-4*D),b=Math.min(m,x+4*D);if(J.length&&a<=J[J.length-1][1])J[J.length-1][1]=Math.max(b,J[J.length-1][1]);else J.push([a,b])}
  const X=[];for(let c=10*D;c<=m;c+=10*D)X.push(Math.max(0,Math.min(m,c+rnd(2*D+1)-D)));
  for(let i=1;i<X.length;i++)ok(X[i]-X[i-1]>=8*D&&X[i]-X[i-1]<=12*D,"grid spacing");
  const blocked=new Set(),picked=new Set();
  let obstacleCount=0;
  function block(){
    obstacleCount++;results.blockerSets++;
    let prev=-Infinity,n=0;
    for(let i=0;i<X.length;i++)if(X[i]-prev>=g&&rnd(4)===0){blocked.add(i);prev=X[i];n++}
    ok(n<=1+Math.floor(m/g),"blocker capacity");
  }
  for(let i=0;i<K;i++)block();
  let cost=J.reduce((t,[a,b])=>t+b-a,0);
  for(let i=0;i+1<J.length;i++){
    const a=J[i][1],b=J[i+1][0],C=[];
    for(let j=0;j<X.length;j++)if(X[j]>=a+2*D&&X[j]<=b-2*D)C.push(j);
    const l=C.find(j=>!blocked.has(j));
    let r;
    if(l!==undefined){picked.add(l);block();r=C.slice().reverse().find(j=>j!==l&&!blocked.has(j))}
    const nBlocked=C.filter(j=>blocked.has(j)&&!picked.has(j)).length;
    let charge;
    if(r===undefined){charge=b-a;results.mergedGaps++}
    else {ok(X[l]<X[r],"departure order");charge=X[l]-a+b-X[r];picked.add(r);block();results.retainedGaps++}
    ok(charge<=28*D+12*D*nBlocked,"per-gap ledger");cost+=charge;
  }
  const W=J.reduce((t,[a,b])=>t+b-a,0);
  ok(obstacleCount<=3*K,"obstacle budget");
  ok(cost<=W+64*D*K*(1+m/g)+1e-6,"total ledger");
  results.ledgerCases++;
}
for(let trial=0;trial<10000;trial++){
  const D=1+rnd(30),g=100*D+rnd(500*D),L=Math.floor(g/4);
  const x1=rnd(L-4*D-1),x2=x1+4*D+1+rnd(L-x1-4*D-1);
  const y1=2*g+rnd(L-4*D-1),y2=y1+4*D+1+rnd(2*g+L-y1-4*D-1);
  const e1=1+rnd(D),e2=1+rnd(D),m=y2+10;
  const path=range(0,x1);
  join(path,ear(x1,y1,e1,0));join(path,range(y1,x2));join(path,ear(x2,y2,e2,1));join(path,range(y2,m));
  const s=(x2-x1)+(y2-y1)-e1-e2;
  ok(new Set(path).size===path.length&&m-(path.length-1)===s&&s>0&&s<g,"crossing ear switch");
  results.shortcutPairs++;
}
results.note="Synthetic parity, physical path, and budget controls only; not an unrestricted graph proof or Lean replay.";
console.log(JSON.stringify(results,null,2));
