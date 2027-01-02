// Pass840: zero-reversal permutation component controls.
const ck=(x,s)=>{if(!x)throw Error(s)},pow=x=>x>0&&(x&(x-1))===0;
let componentChecks=0,goodEdges=0,largeCases=0,results=[];
function audit(b,p,c,upper){let n=b.length,f=b.map(x=>x+c),M0=Math.max(...p);
 for(let M of [1,2,4,8,16,32,64]){
  let h=p.filter(x=>x>M).length,L=new Set(),R=new Set();
  for(let i=0;i<n;i++)if(p[i]<=M){L.add(upper[i]?i:f[i]);R.add(upper[i]?f[i]:i);}
  for(let x of L)ck(!R.has(x+2*M),"shift disjoint");
  let good=f.map((j,i)=>0<=j&&j<n&&p[i]<=M&&p[j]<=M&&upper[i]!==upper[j]);
  let g=good.filter(Boolean).length;goodEdges+=g;
  ck(g>=n-2*h-Math.abs(c)-2*M,"good arrow count");
  for(let i=0;i<n;i++)if(good[i]&&good[f[i]])ck(p[f[i]]<p[i],"price descent");
  let seen=new Set(),maxChain=0;
  for(let i=0;i<n;i++){let j=i,k=0;safety:while(good[j]){j=f[j];k++;ck(k<=Math.log2(M)+1,"good chain length");if(k>n)break safety;}maxChain=Math.max(maxChain,k);}
  ck(n<=(2*h+Math.abs(c)+2*M)*(Math.log2(M)+2),"effective count");
  componentChecks++;
 }
}
for(let n=2;n<=12;n++){let counts={conn:0,pair:0,noncomplete:0},examples=[];const powers=[1,2,4,8,16,32,64],isp=new Set(powers);let cur=[];
function dfs(used,high,lower){let i=cur.length;if(i===n){counts.conn++;let deg=[],upper=[];for(let j=0;j<n;j++){let a=0,b=0;for(let t=0;t<j;t++)if(cur[t]>cur[j])a++;for(let t=j+1;t<n;t++)if(cur[t]<cur[j])b++;ck(!(a&&b),"bipartite");upper[j]=b>0;deg[j]=a+b;}let ctU=upper.filter(Boolean).length,ctL=n-ctU,isComplete=deg.every((d,j)=>d===(upper[j]?ctL:ctU));for(let pp of powers){let c=pp-deg[0],p=deg.map((d,j)=>upper[j]?d+c:d-c);if(!p.every(x=>isp.has(x)))continue;let ok=true;for(let x=0;x<n&&ok;x++)for(let y=x+1;y<n;y++)if(pow(p[x]+p[y]+y-x+Math.abs(cur[y]-cur[x]))){ok=false;break}if(!ok)continue;counts.pair++;audit(cur,p,c,upper);if(!isComplete){counts.noncomplete++;if(examples.length<5)examples.push({b:[...cur],p,c,deg})}}return}
for(let b=0;b<n;b++)if(!(used>>b&1)&&b>=lower){let hi=Math.max(high,b);if(i<n-1&&hi===i)continue;cur.push(b);dfs(used|1<<b,hi,high>b?Math.max(lower,b):lower);cur.pop();}}dfs(0,-1,-1);results.push({n,...counts,examples})}
let completeCases=0,turnTests=0;
function turn(p,q){let n=p+q,G=Array.from({length:2*n},()=>[]);function edge(x,y){G[x].push(y);G[y].push(x)}for(let i=0;i<n-1;i++){edge(i,i+1);edge(n+i,n+i+1)}for(let i=0;i<n;i++){let b=i<p?i+q:i-p,price=i<p?p:q,v=i;for(let k=1;k<price;k++){let w=G.length;G.push([]);edge(v,w);v=w}edge(v,n+b)}
function get(s,t){let S=new Set(),used=new Set([s]);function d(v,k){if(v===t){S.add(k);return}for(let w of G[v])if(!used.has(w)){used.add(w);d(w,k+1);used.delete(w)}}d(s,0);return S}
let A=get(0,n),B=get(n-1,2*n-1);for(let j=0;j<n;j++){ck(A.has(n+2*j)&&B.has(n+2*j),"turn progression");turnTests+=2}completeCases++;
let b=Array.from({length:n},(_,i)=>i<p?i+q:i-p),labels=Array.from({length:n},(_,i)=>i<p?p:q);audit(b,labels,p-q,b.map((_,i)=>i<p));
}
for(let p of [1,2,4,8])for(let q of [1,2,4,8])if(p!==q)turn(p,q);
console.log(JSON.stringify({results,componentChecks,goodEdges,completeCases,turnTests}));
let bounds=[];for(let A of [1,2,4,8,16,100]){
 let T=1;while(T<4*A)T*=2;let M=T;while(M<4*A*T||M<4*A*(Math.log2(M)+2))M*=2;
 let K=6*M*(Math.log2(M)+2);ck(K>=2*T,"combined threshold");bounds.push({A,T,M,K});}
console.log(JSON.stringify({bounds}));
