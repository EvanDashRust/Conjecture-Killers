// Pass 628 controls. Finite capped activation and local separated stems.
const ok=(b,m)=>{if(!b)throw Error(m)};
let seed=627881;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
let stats={graphs:0,connectedShores:0,greenEdgeTests:0,stemSystems:0,stemPairs:0,conflictEdges:0};
function adj(n,E){let A=Array.from({length:n},()=>[]);for(let [u,v] of E){A[u].push(v);A[v].push(u)}return A}
function conn(A,S){let a=-1;for(let i=0;i<A.length;i++)if(S>>i&1){a=i;break}if(a<0)return true;let Q=[a],m=1<<a;for(let i=0;i<Q.length;i++)for(let w of A[Q[i]])if((S>>w&1)&&!(m>>w&1)){m|=1<<w;Q.push(w)}return m==S}
function three(A){let n=A.length,all=(1<<n)-1;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(!conn(A,all^(1<<i)^(1<<j)))return false;return n>=4}
function activation(A,W,x,u,v){let yes=false;function dfs(y,S,used){if(yes)return;for(let z of A[y])if(!(S>>z&1)){let hit=used||(y==u&&z==v)||(y==v&&z==u);if(!(W>>z&1)){if(z!=x&&hit)yes=true;continue}dfs(z,S|1<<z,hit)}}dfs(x,1<<x,false);return yes}
function check(A){if(!three(A))return;stats.graphs++;let n=A.length,all=(1<<n)-1;for(let W=1;W<all;W++){if(!conn(A,W))continue;let B=0;for(let u=0;u<n;u++)if(W>>u&1)for(let v of A[u])if(!(W>>v&1))B|=1<<v;
 if(!B||!(B&(B-1)))continue;stats.connectedShores++;
 for(let x=0;x<n;x++)if(B>>x&1)for(let u=0;u<n;u++)if(W>>u&1)for(let v of A[u])if(!(W>>v&1)||u<v){
 ok(activation(A,W,x,u,v),"green edge belongs to proper foot-to-label path");stats.greenEdgeTests++}}}
for(let n=4;n<=5;n++){let E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);for(let s=0;s<(1<<E.length);s++)check(adj(n,E.filter((_,i)=>s>>i&1)))}
for(let k=0;k<240;k++){let n=6+k%3,E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<0.48)E.push([i,j]);check(adj(n,E))}
function dist(A,a,b){let Q=[a],d=Array(A.length).fill(Infinity);d[a]=0;for(let i=0;i<Q.length;i++){let u=Q[i];if(u==b)return d[u];for(let v of A[u])if(d[v]==Infinity){d[v]=d[u]+1;Q.push(v)}}return Infinity}
// Construct disjoint components, each with one or two feet on its own rail,
// with stems of length b and an optional short connector inside the pair.
// Forbid three distinct feet within a radius 3b of any interior site.
for(let test=0;test<1000;test++){let b=2+test%5,m=4+test%9,feet=Array.from({length:m},(_,i)=>i),E=[],S=[],n=m;
 for(let i=0;i<m;i++){let P=[],last=i;for(let j=0;j<b;j++){P.push(n);E.push([last,n]);last=n++;}S.push(P)}
 for(let i=0;i+1<m;i+=2)if(rnd()<0.5)E.push([S[i][Math.floor(rnd()*b)],S[i+1][Math.floor(rnd()*b)]]);
 let A=adj(n,E);let bad=false;for(let v=m;v<n;v++){let near=feet.filter(x=>dist(A,v,x)<=3*b);if(near.length>2)bad=true}ok(!bad,"fixture fan bound");
 let internal=A.map((Ns,i)=>i<m?[]:Ns.filter(j=>j>=m)),deg=Array(m).fill(0);for(let i=0;i<m;i++)for(let j=i+1;j<m;j++){let d=Infinity;for(let u of S[i])for(let v of S[j])d=Math.min(d,dist(internal,u,v));if(d<=b){deg[i]++;deg[j]++;stats.conflictEdges++}stats.stemPairs++}
 ok(deg.every(x=>x<=1),"stem conflict matching");stats.stemSystems++}
console.log(JSON.stringify(stats));
