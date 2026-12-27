// Pass 292 independent combinatorial controls: loopless multiplicity <=2.
// No dyadic-freeness is inferred from these synthetic signed graphs.
function forbidden(n,g){for(let m=1;m<(1<<n);m++){let good=true,low=0;for(let i=0;i<n;i++)if(m>>i&1){let d=0;for(let j=0;j<n;j++)if(m>>j&1)d+=g[i][j];if(d<2){good=false;break;}if(d===2&&++low>1){good=false;break;}}if(good)return true;}return false;}
function doubleComponents(n,g){let id=Array(n).fill(-1),count=0,forestEdges=0;for(let i=0;i<n;i++)if(id[i]<0){const q=[i];id[i]=count;for(const v of q)for(let w=0;w<n;w++)if(g[v][w]===2&&id[w]<0){id[w]=count;q.push(w);}count++;}for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(g[i][j]===2)forestEdges++;return {id,count,forestEdges};}
let tested=0,valid=0,saturated=0,quotients=0;
for(let n=2;n<=5;n++){const e=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)e.push([i,j]);const g=Array.from({length:n},()=>Array(n).fill(0));for(let c=0;c<3**e.length;c++){let x=c,edges=0;for(const [i,j] of e){let v=x%3;x=(x-v)/3;g[i][j]=g[j][i]=v;edges+=v;}tested++;if(forbidden(n,g))continue;valid++;let {id,count,forestEdges}=doubleComponents(n,g);if(forestEdges!==n-count)throw Error("double cycle");
if(edges>2*n-2)throw Error("degeneracy bound");
if(edges===2*n-2){saturated++;if(count!==1||forestEdges!==n-1)throw Error("saturation not doubled tree");}
const q=Array.from({length:count},()=>Array(count).fill(0));for(const [i,j] of e)if(g[i][j]===1){if(id[i]===id[j])throw Error("simple edge internal");if(++q[id[i]][id[j]]>1)throw Error("quotient duplicate");q[id[j]][id[i]]++;}
if(forbidden(count,q))throw Error("quotient inherited condition");quotients++;}}
function ladder(k){const n=2*k+2,s=0,t=n-1,es=[];for(let j=0;j<k;j++)es.push([1+2*j,2+2*j,0]);es.push([s,1,1],[s,2,1]);for(let j=0;j<k-1;j++)es.push([1+2*j,3+2*j,1],[2+2*j,4+2*j,1]);es.push([n-3,t,1],[n-2,t,1]);const g=Array.from({length:n},()=>new Set());for(const [a,b] of [...es,[s,t,1]]){g[a].add(b);g[b].add(a);}for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let x=g.findIndex((_,u)=>u!==i&&u!==j),seen=new Set([x]);for(const v of seen)for(const u of g[v])if(u!==i&&u!==j)seen.add(u);if(seen.size!==n-2)throw Error("R not 3conn");}
 // Alternate through each rung and choose the matching rail between consecutive pairs.
 const P=[s];let u=1;for(let j=0;j<k;j++){P.push(u);let other=(u===1+2*j)?2+2*j:1+2*j;P.push(other);u=other+2;}P.push(t);
 if(P.length!==n||new Set(P).size!==n)throw Error("route");
 const lookup=new Map(es.map(([a,b,w])=>[Math.min(a,b)+","+Math.max(a,b),w]));let rung=0,rail=0;for(let i=1;i<P.length;i++){let w=lookup.get(Math.min(P[i-1],P[i])+","+Math.max(P[i-1],P[i]));if(w===0)rung++;else if(w===1)rail++;else throw Error("route edge");}
 if(rung!==k||rail!==k+1)throw Error("route bill");return {n,rung,rail};}
const examples=[];for(let k=1;k<=40;k++)examples.push(ladder(k));console.log(JSON.stringify({tested,valid,saturated,quotients,ladderExamples:examples.length,last:examples.at(-1)}));
