console.log(JSON.stringify((()=>{
// Independent finite arithmetic/lifting controls for Pass 657
function demand(A){return A.reduce((s,row)=>s+2-Math.ceil(row.filter(Boolean).length/2),0)}
function degrees(A){return A.map(row=>row.filter(Boolean).length)}
function edges(A){let e=[];for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)if(A[i][j])e.push([i,j]);return e}
function graph(n,E){let A=Array.from({length:n},()=>Array(n).fill(false));for(let [i,j] of E) A[i][j]=A[j][i]=true;return A}
function noSquare(A){for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){let z=0;for(let k=0;k<A.length;k++)if(A[i][k]&&A[j][k]&&++z>=2)return false}return true}
function triangle(A,x,y){return A[x].some((a,z)=>a&&A[y][z])}
function boundary(E){let s=new Set();for(let [x,y]of E)for(let v of [x,y])s.has(v)?s.delete(v):s.add(v);return s}
function symmetric(A,B){return new Set([...A].filter(x=>!B.has(x)).concat([...B].filter(x=>!A.has(x))))}
function times(A){return Array.from({length:A},(_,i)=>i)}
function check(x,label){if(!x)throw Error(label)}
let rec={graphs:0,eligible:0,densityIdentities:0,deletionSuppression:0,forestParity:0,matchingContractions:0,cycleLifts:0,nonemptyX:0,nonemptyS:0,forestCycles:0};
let seed=0x54cdbb17;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function cycles(A,fn){let path=[],used=new Set();for(let s=0;s<A.length;s++){path=[s];used=new Set([s]);function dfs(v){for(let w=s;w<A.length;w++)if(A[v][w]){if(w===s&&path.length>=3&&path[1]<v)fn(path.slice());else if(w>s&&!used.has(w)){used.add(w);path.push(w);dfs(w);path.pop();used.delete(w)}}}dfs(s)}}
function inspect(A,allMasks){if(!noSquare(A))return;rec.graphs++;let n=A.length,d=degrees(A),E=edges(A);
let O=times(n).filter(i=>d[i]%2), B=times(n).filter(i=>d[i]===2&&A[i].every((a,z)=>!a||d[z]%2));
let F=B.map(b=>times(n).filter(i=>A[b][i]));
let Xall=E.filter(([i,j])=>d[i]%2&&d[j]%2);
let h=times(n).filter(i=>d[i]>=4&&d[i]%2===0).length, EE=times(n).filter(i=>d[i]>=4&&d[i]%2===0).reduce((s,i)=>s+(d[i]-4)/2,0);
if(d.every(x=>x>=2)&&E.every(([i,j])=>d[i]%2||d[j]%2))rec.eligible++;
// Exact identity without requiring c=2: 4h+4EE+2mOO=3o-2c.
// Hence 4n=11o-4(o-b)-2c-4EE-2mOO.
if(d.every(x=>x>=2)&&E.every(([i,j])=>d[i]%2||d[j]%2)){
 check(4*h+4*EE+2*Xall.length===3*O.length-2*demand(A),'degree identity');
 check(4*n===11*O.length-4*(O.length-B.length)-2*demand(A)-4*EE-2*Xall.length,'density identity');rec.densityIdentities++;
}
let trials=allMasks?Math.min(40,Math.max(1,3**B.length*2**Xall.length)):8;
for(let t=0;t<trials;t++){
 let S=[],T=[],X=[];for(let i=0;i<B.length;i++){let z=Math.floor(rnd()*3);if(z===1&&!A[F[i][0]][F[i][1]])S.push(i);else if(z===2)T.push(i)}
 for(let e of Xall)if(rnd()<0.5)X.push(e);
 let del=new Set([...S,...T].map(i=>B[i]));let A2=A.map(row=>row.slice());for(let [i,j] of X)A2[i][j]=A2[j][i]=false;
 for(let i of S){let [x,y]=F[i];check(!A2[x][y],'duplicate suppression');A2[x][y]=A2[y][x]=true}
 A2=A2.filter((_,i)=>!del.has(i)).map(row=>row.filter((_,j)=>!del.has(j)));
 let bd=symmetric(boundary(T.map(i=>F[i])),boundary(X));
 check(demand(A2)===demand(A)-S.length+X.length+bd.size/2,'deletion/suppression');
 rec.deletionSuppression++;if(X.length)rec.nonemptyX++;if(S.length)rec.nonemptyS++;
 // forest parity optimum via unique child edge; compare all possible T when small
 let avail=times(B.length).filter(i=>!S.includes(i));let p=times(n),root=x=>p[x]===x?x:root(p[x]);
 let forest=true;for(let i of avail){let [x,y]=F[i],u=root(x),v=root(y);if(u===v){forest=false;break}p[u]=v}
 if(!forest){rec.forestCycles++;continue}
 let base=boundary(X),componentParity=new Set();for(let x of base){let r=root(x);componentParity.has(r)?componentParity.delete(r):componentParity.add(r)}
 if(avail.length<=12){let min=Infinity,count=0;for(let mask=0;mask<2**avail.length;mask++){let t2=avail.filter((_,i)=>mask>>i&1).map(i=>F[i]);let b2=symmetric(boundary(t2),base).size;if(b2<min){min=b2;count=1}else if(b2===min)count++}check(min===componentParity.size,'forest parity optimum');if(min===0)check(count===1,'unique zero-boundary deletion');rec.forestParity++}
}
let candidates=E.filter(([i,j])=>!triangle(A,i,j));
for(let t=0;t<(allMasks?3:6);t++){
 let M=[],used=new Set();for(let [i,j]of candidates)if(!used.has(i)&&!used.has(j)&&rnd()<0.5){M.push([i,j]);used.add(i);used.add(j)}
 if(!M.length)continue;let blocks=M.concat(times(n).filter(i=>!used.has(i)).map(i=>[i])),id=Array(n);blocks.forEach((L,i)=>L.forEach(v=>id[v]=i));let newE=[],map=new Map();for(let [u,v]of E){let i=id[u],j=id[v];if(i===j)continue;let key=[Math.min(i,j),Math.max(i,j)].join(',');check(!map.has(key),'parallel contraction');map.set(key,[u,v]);newE.push([i,j])}
 let Q=graph(blocks.length,newE);check(demand(Q)===demand(A)-M.filter(([u,v])=>!(d[u]%2&&d[v]%2)).length,'matching contraction');rec.matchingContractions++;
 if(n<=10)cycles(Q,C=>{let walk=[];for(let j=0;j<C.length;j++){let i=C[j],k=C[(j+1)%C.length], [u,v]=map.get([Math.min(i,k),Math.max(i,k)].join(','));if(id[u]!==i)[u,v]=[v,u];if(!walk.length)walk.push(u,v);else{let last=walk[walk.length-1];if(last!==u){check(A[last][u]&&id[last]===id[u],'lift internal');walk.push(u)}walk.push(v)}}let first=walk[0],last=walk[walk.length-1];if(last===first)walk.pop();else check(A[last][first]&&id[last]===id[first],'closing lift');check(new Set(walk).size===walk.length,'lift simplicity');check(walk.every((u,i)=>A[u][walk[(i+1)%walk.length]]),'lift edges');check(walk.length>=C.length&&walk.length<=C.length+M.length,'lift lengths');rec.cycleLifts++})
}
}
for(let n=3;n<=6;n++){let ep=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)ep.push([i,j]);for(let mask=0;mask<2**ep.length;mask++)inspect(graph(n,ep.filter((_,i)=>mask>>i&1)),true)}
for(let t=0;t<1500;t++){let n=7+Math.floor(rnd()*12),E=[],A=graph(n,E),ep=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)ep.push([i,j]);for(let i=ep.length-1;i>0;i--){let j=Math.floor(rnd()*(i+1));[ep[i],ep[j]]=[ep[j],ep[i]]}for(let [i,j]of ep)if(rnd()<0.55){A[i][j]=A[j][i]=true;if(!noSquare(A))A[i][j]=A[j][i]=false}inspect(A,false)}
// Deliberately subdivided forest+odd-edge fixtures, attach leaves to make old sites odd.
// Some fixtures contain forbidden cycles; they test arithmetic, not the conjecture.
for(let t=0;t<150;t++){let n=4+Math.floor(rnd()*5),E=[],N=n;for(let i=1;i<n;i++)if(rnd()<0.8){let j=Math.floor(rnd()*i);E.push([i,N],[j,N++])}for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<0.18){let Q=graph(N,E.concat([[i,j]]));if(noSquare(Q))E.push([i,j])}let d=degrees(graph(N,E));for(let i=0;i<n;i++)if(d[i]%2===0)E.push([i,N++]);inspect(graph(N,E),false)}
return rec;
})(),null,2));
