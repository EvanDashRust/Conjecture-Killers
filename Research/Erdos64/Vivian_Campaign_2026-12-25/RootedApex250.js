/* Pass 250: rooted admissible-path and arbitrary-apex gcd finite controls.
   Deterministic, no packages. The mathematical results in Pass-250.md are not inferred from samples. */
let seed=250064;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
function assert(x,m){if(!x)throw Error(m);}
function gcd(a,b){while(b){let r=a%b;a=b;b=r;}return a;}
function cubic(n){for(;;){let g=Array.from({length:n},()=>new Set()),edge=(a,b)=>{g[a].add(b);g[b].add(a);};for(let i=0;i<n;i++)edge(i,(i+1)%n);let p=shuffle([...g.keys()]),ok=true;for(let i=0;i<n;i+=2){if(g[p[i]].has(p[i+1])){ok=false;break;}edge(p[i],p[i+1]);}if(ok)return g.map(x=>[...x]);}}
function menu(g,a,b){let seen=new Uint8Array(g.length),L=new Set();seen[a]=1;function dfs(u,k){if(u===b){L.add(k);return;}for(let v of g[u])if(!seen[v]){seen[v]=1;dfs(v,k+1);seen[v]=0;}}dfs(a,0);return [...L].sort((a,b)=>a-b);}
function connected(g,a=-1,b=-1){let seen=new Uint8Array(g.length),s=g.findIndex((_,i)=>i!==a&&i!==b);if(s<0)return false;let q=[s],count=1;seen[s]=1;while(q.length){for(let y of g[q.pop()])if(y!==a&&y!==b&&!seen[y]){seen[y]=1;count++;q.push(y);}}return count===g.length-(a>=0?1:0)-(b>=0?1:0);}
function apex(g,P){let h=g.map(a=>a.slice()),z=h.length;h.push(P.slice());for(let p of P)h[p].push(z);return h;}
function threeConnected(g){if(g.length<4||g.some(a=>a.length<3))return false;for(let a=0;a<g.length;a++)for(let b=a+1;b<g.length;b++)if(!connected(g,a,b))return false;return true;}
let out={twoPortFixtures:0,twoPortGap1:0,twoPortGap2Only:0,apexFixtures:0,apexRejected:0,apexGcd:{},subdivisionFixtures:0,portPairMenus:0,smallPruningNumeric:{},cutBounds:{}};
for(let i=0;i<600;i++){let g=cubic(6+2*rnd(8)),a=rnd(g.length),b=g[a][rnd(3)];g[a]=g[a].filter(x=>x!==b);g[b]=g[b].filter(x=>x!==a);let L=menu(g,a,b).filter(x=>x>=2),g1=L.some(x=>L.includes(x+1)),g2=L.some(x=>L.includes(x+2));assert(g1||g2,'two-port admissible paths');out.twoPortFixtures++;if(g1)out.twoPortGap1++;else out.twoPortGap2Only++;}
function check(g,P,sub=false){if(!threeConnected(apex(g,P))){out.apexRejected++;return;}let h=0;for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let L=menu(g,P[i],P[j]);assert(L.length>0,'connected ports');for(let l of L)h=gcd(h,l-L[0]);out.portPairMenus++;}assert(h===1||h===2,'universal apex gcd');out.apexFixtures++;out.apexGcd[h]=(out.apexGcd[h]||0)+1;if(sub)out.subdivisionFixtures++;}
for(let i=0;i<500;i++){let n=4+rnd(7),g=Array.from({length:n},()=>[]);for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rnd(100)<20+rnd(60)){g[a].push(b);g[b].push(a);}let P=[...g.keys()].filter(a=>g[a].length===2||rnd(2)===0);check(g,P);}
for(let i=0;i<120;i++){let n=4+2*rnd(4),b=cubic(n),g=Array.from({length:n},()=>[]),P=[];for(let u=0;u<n;u++)for(let v of b[u])if(v>u){if(rnd(4)!==0){let w=g.length;g.push([u,v]);P.push(w);g[u].push(w);g[v].push(w);}else{g[u].push(v);g[v].push(u);}}check(g,P,true);}
const f=s=>s/(100*Math.log2(2*s));
for(let k=1;k<=4;k++){let s=1;while(f(s)<k)s++;out.cutBounds[k]={last:s-1,fLast:f(s-1),fNext:f(s)};}
let s0=65536,w0=s0/(300*Math.log2(16*s0));out.smallPruningNumeric={s0,w0,ratio:w0/(w0-8),asymptoticSample:[]};for(let ell of [2**52,2**56,2**60,2**64]){let lam=Math.log2(ell),A=Math.ceil(Math.sqrt(ell)),largeW=A/(100000*lam),logEMax=Math.log2(2*A)+3*A*Math.log2(2)+390*A*lam;out.smallPruningNumeric.asymptoticSample.push({Llog2:lam,A,largeW,exponentOverL:logEMax/ell});}
console.log(JSON.stringify(out,null,2));
