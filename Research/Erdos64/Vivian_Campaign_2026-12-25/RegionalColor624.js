// Pass 624 independent component colors. Node.js; finite checks only.
const ok=(b,m)=>{if(!b)throw Error(m)};
const pc=n=>{let c=0;while(n){n&=n-1;c++}return c};
function mul(a,b){let v=0;while(b){if(b&1)v^=a;b>>=1;a<<=1;if(a&16)a^=19;}return v}
function pow(a,b){let r=1;while(b){if(b&1)r=mul(r,a);a=mul(a,a);b>>=1;}return r}
function xFor(b){let t=pow(2,15/b);return mul(t,pow(t^1,14))}
function graph(n,es){return {n,es,m:es.length,all:(1<<es.length)-1}}
function comp(G,S){let p=Array.from({length:G.n},(_,i)=>i);const root=v=>{while(p[v]!=v)v=p[v];return v};let r=0;for(let k=0;k<G.m;k++)if(S>>k&1){let [u,v]=G.es[k],a=root(u),b=root(v);if(a==b)r++;else p[a]=b}return {r,p:p.map((_,i)=>root(i))}}
function prep(G,L,mod){let U=G.all;for(let k=0;k<G.m;k++){let [u,v]=G.es[k];if((L>>u&1)||(L>>v&1))U^=1<<k}
 let {p}=comp(G,U),x=G.es.map(([u,v])=>(L>>u&1)&&(L>>v&1)?0:xFor(mod(p[L>>u&1?v:u])));
 let vs=G.es.map(([u,v])=>(1<<u)^(1<<v)),par=new Int32Array(1<<G.m),X=new Uint8Array(1<<G.m),Y=new Uint8Array(1<<G.m);X[0]=Y[0]=1;
 for(let s=1;s<=G.all;s++){let bit=s&-s,i=31-Math.clz32(bit),t=s^bit;par[s]=par[t]^vs[i];X[s]=mul(X[t],x[i]);Y[s]=mul(Y[t],x[i]^1)}
 return {U,p,x,par,X,Y}}
function matching(G,M){let used=0;for(let i=0;i<G.m;i++)if(M>>i&1){let [u,v]=G.es[i],b=(1<<u)|(1<<v);if(used&b)return -1;used|=b}return used}
function coeffs(G,L,P,T=0){let arr=[];for(let s=0;s<=G.all;s++)if(P.par[s]==T){let a=0,t=s;while(true){if(!(P.par[t]&~L))a^=mul(P.X[t],P.Y[s^t]);if(!t)break;t=(t-1)&s}arr.push([s,a])}return arr}
function matchFormula(G,P,T=0){let al=0,alpha=0,nu=0,r=comp(G,G.all).r;for(let M=P.U;;M=(M-1)&P.U){let V=matching(G,M);if(V>=0){let k=pc(M),F=comp(G,G.all^M);nu=Math.max(nu,k);if(F.r==r-k)alpha=Math.max(alpha,k);if(!F.r){let parity=0;for(let i=0;i<G.n;i++)if((V^T)>>i&1)parity^=1<<F.p[i];if(!parity){let z=1;for(let i=0;i<G.m;i++)if(M>>i&1)z=mul(z,mul(P.x[i],P.x[i]^1));al^=z}}}if(!M)break}return {al,alpha,nu,r}}
function degs(G,S){let d=Array(G.n).fill(0);for(let k=0;k<G.m;k++)if(S>>k&1){let [u,v]=G.es[k];d[u]++;d[v]++}return d}
function gapCoeff(G,L,P,S){let adj=Array.from({length:G.n},()=>[]),used=0;for(let k=0;k<G.m;k++)if(S>>k&1){let [u,v]=G.es[k];adj[u].push([v,k]);adj[v].push([u,k])}
 let val=1;function walk(u,i){let j=i,here=u,len=0,x=P.x[i];while(true){ok(!(used>>j&1),"gap repeat");used|=1<<j;len++;let [a,b]=G.es[j];here=(here==a?b:a);if((L>>here&1)||here==u)break;ok(adj[here].length==2,"unmarked degree");j=adj[here].find(t=>t[1]!=j)[1];ok(P.x[j]==x,"gap variable")}val=mul(val,pow(x,len)^pow(x^1,len))}
 for(let u=0;u<G.n;u++)if(L>>u&1)for(let [v,i] of adj[u])if(!(used>>i&1))walk(u,i);
 for(let i=0;i<G.m;i++)if((S>>i&1)&&!(used>>i&1))walk(G.es[i][0],i);
 ok(used==S,"lost gap edge");return val}
function cotree(G){let F=0;for(let i=0;i<G.m;i++){let T=F|1<<i;if(!comp(G,T).r)F=T}return G.all^F}
function simpleCycle(G,S){return S&&degs(G,S).every(x=>x==0||x==2)&&comp(G,S).r==1}
let stats={graphs:0,markings:0,individualGapChecks:0,positiveH:0,strictAlpha:0,erasureChecks:0,secondModulusChecks:0,residueChecks:0,markedHighCases:0};
function test(G,L,mod){stats.markings++;let P=prep(G,L,mod),arr=coeffs(G,L,P),mf=matchFormula(G,P),sum=arr.reduce((s,t)=>s^t[1],0);ok(sum==mf.al,"matching expansion");let h=mf.r-mf.alpha;ok(h>=mf.r-mf.nu,"alpha bound");if(mf.alpha<mf.nu)stats.strictAlpha++;
 let d=degs(G,G.all),good=d.every((x,i)=>x<=3||(L>>i&1)),cycles=[],A=arr.filter(t=>t[1]);
 if(good){if(d.some(x=>x>3))stats.markedHighCases++;for(let [S,a] of arr){ok(a==gapCoeff(G,L,P,S),"gap factorization");stats.individualGapChecks++;if(a&&simpleCycle(G,S))cycles.push(S)}}
 if(h<=0)return;stats.positiveH++;ok(sum==0,"positive quota");if(good)ok(cycles.length>0,"genuine simple cycle");
 let B=cotree(G);ok(pc(B)==mf.r,"cotree size");
 // Check every small erasure, restricted to the observed nonzero supports.
 for(let I=0;I<=G.all;I++)if(pc(I)<h){let s=0;for(let [S,a] of A)if(!(I&S))s^=a;ok(!s,"erasure");stats.erasureChecks++}
 for(let T of [B,G.all]){let coeff=Array(pc(T)+1).fill(0);
 for(let [S,a] of A)coeff[pc(T&S)]^=a;
 ok(coeff[0]==1,"feedback constant");let D=coeff.findLastIndex(x=>x!=0);for(let j=0;j<h;j++){let c=0;for(let k=j;k<=D;k++)if((j&k)==j)c^=coeff[k];ok(!c,"dilation multiplicity")}
 if(good)for(let q of [3,5,7,9])if(h>Math.floor(D/q)){ok(cycles.some(C=>pc(C&T)%q),"second odd modulus");stats.secondModulusChecks++}
 let h2=1;while(2*h2<=h)h2*=2;let residues=Array(h2).fill(0);for(let k=0;k<coeff.length;k++)residues[k%h2]^=coeff[k];ok(residues.every(x=>!x),"power residue");ok(coeff.some((x,i)=>x&&i>0&&i%h2==0),"nonempty residue");stats.residueChecks++;
 }}
for(let n=1;n<=5;n++){let es=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)es.push([i,j]);for(let s=0;s<(1<<es.length);s++){
 let G=graph(n,es.filter((_,i)=>s>>i&1));stats.graphs++;for(let L=0;L<(1<<n);L++)test(G,L,p=>p%2?3:5)}}
let seed=2384921;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
for(let k=0;k<140;k++){let n=6+(k%3),es=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<0.38&&es.length<12)es.push([i,j]);let G=graph(n,es);stats.graphs++;let hi=degs(G,G.all).reduce((m,x,i)=>x>3?m|1<<i:m,0);for(let j=0;j<4;j++)test(G,hi|Math.floor(rnd()*(1<<n)),p=>p%2?5:3)}
let H=graph(7,[[0,1],[1,2],[2,0],[0,3],[3,4],[4,5],[5,6],[6,0]]),L=1;
let compH=prep(H,L,()=>3).p;let A=coeffs(H,L,prep(H,L,p=>p==compH[1]?3:5));
ok(A.filter(t=>t[1]).length==1,"independent filters remove both");
for(let q of [3,5])ok(coeffs(H,L,prep(H,L,()=>q)).filter(t=>t[1]).length>1,"common filter leaves one");
let boundaryStats={pairs:0,positiveHNonzero:0,degreeChecks:0,goodPathChecks:0};
function compress(S,B){let v=0,j=0;while(B){let e=B&-B;if(S&e)v|=1<<j;B^=e;j++}return v}
function boundaryTest(G,L,mod){let P=prep(G,L,mod),B=cotree(G),r=pc(B),d=degs(G,G.all),good=d.every((x,i)=>x<=3||(L>>i&1));
 for(let s=0;s<G.n;s++)if(L>>s&1)for(let t=s+1;t<G.n;t++)if(L>>t&1){let T=(1<<s)|(1<<t),arr=coeffs(G,L,P,T),mf=matchFormula(G,P,T),h=r-mf.alpha;boundaryStats.pairs++;
 ok(arr.reduce((v,w)=>v^w[1],0)==mf.al,"boundary matching formula");
 let f=new Uint8Array(1<<r),A=arr.filter(x=>x[1]),seen=new Set();
 for(let [S,a] of arr){let v=compress(S,B);ok(!seen.has(v),"cotree injection");seen.add(v);f[v]=a;if(good)ok(a==gapCoeff(G,L,P,S),"boundary gap factorization")}
 for(let i=0;i<r;i++)for(let j=0;j<(1<<r);j++)if(j>>i&1)f[j]^=f[j^(1<<i)];
 ok(f.every((x,i)=>!x||pc(i)<=mf.alpha),"Boolean cube degree");boundaryStats.degreeChecks++;
 if(h>0&&A.length){ok(A.length>=2**h,"boundary support quota");boundaryStats.positiveHNonzero++}
 if(good&&A.length){ok(A.some(([S])=>{let dd=degs(G,S);return dd.every((x,i)=>i==s||i==t?x==1:x==0||x==2)&&comp(G,S).r==0}),"real good path");boundaryStats.goodPathChecks++}
 }}
for(let n=2;n<=4;n++){let es=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)es.push([i,j]);for(let a=0;a<(1<<es.length);a++){let G=graph(n,es.filter((_,i)=>a>>i&1));for(let L=0;L<(1<<n);L++)boundaryTest(G,L,p=>p%2?3:5)}}
for(let k=0;k<120;k++){let n=5+k%3,es=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<0.4&&es.length<12)es.push([i,j]);let G=graph(n,es);let hi=degs(G,G.all).reduce((m,x,i)=>x>3?m|1<<i:m,0);boundaryTest(G,hi|Math.floor(rnd()*(1<<n)),p=>p%2?5:3)}
console.log(JSON.stringify({stats,boundaryStats}));
