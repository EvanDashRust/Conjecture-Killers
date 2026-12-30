// Pass 578: independent controls of three-projection spread, approximate power-tree,
// and approximate pendant budget. Synthetic graphs only.
let seed=578;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
function paths(A,s,t){let R=[];function f(v,P){if(v===t){R.push(P);return;}for(let w of A[v])if(!P.includes(w))f(w,[...P,w]);}f(s,[s]);return R;}
let graphs=0,triples=0,cyclesChecked=0,linkCases=0,smallSpread=0,tight=0;
for(let z=0;z<500;z++){let n=4+rnd(5),A=Array.from({length:n},()=>[]);function e(x,y){if(!A[x].includes(y)){A[x].push(y);A[y].push(x);}}for(let i=0;i<n;i++)e(i,(i+1)%n);for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(rnd(5)===0)e(i,j);graphs++;
 const M=Array.from({length:n},()=>Array(n));for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){let P=paths(A,a,b),ls=P.map(p=>p.length-1),lo=Math.min(...ls),hi=Math.max(...ls),C=0;for(let p of P)for(let q of P){if(p.length===2&&q.length===2)continue;if(p.slice(1,-1).every(v=>!q.slice(1,-1).includes(v)))C=Math.max(C,p.length+q.length-2);}M[a][b]=M[b][a]={lo,hi,w:hi-lo,C};}
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++){triples++;let z=[M[a][b],M[a][c],M[b][c]],W=z.reduce((s,x)=>s+x.w,0);for(let x of z){cyclesChecked++;if(x.C>W)throw Error("triple cycle width");if(x.C===W)tight++;}if(2*Math.max(...z.map(x=>x.lo))>W)throw Error("triple min");if(z.every(x=>3*x.w<2*x.lo))smallSpread++;}
 const P=paths(A,0,1),m=M[0][1].hi;for(let i=0;i<Math.min(15,P.length);i++)for(let j=i+1;j<Math.min(15,P.length);j++){let p=P[i],q=P[j],U=p.slice(1,-1),V=q.slice(1,-1);if(!U.length||!V.length||U.some(x=>V.includes(x)))continue;for(let u of U)for(let v of V)for(let r of paths(A,u,v)){if(r.slice(1,-1).some(x=>p.includes(x)||q.includes(x)))continue;linkCases++;if(2*(r.length-1)>2*m-(p.length-1)-(q.length-1))throw Error("connector bound");}}
}
const spreadReceipt={graphs,triples,cyclesChecked,tight,smallSpreadTriples:smallSpread,linkCases};
// Synthetic block trees, each block an actual randomly chorded cycle. Verify rooted star of local minima.
let blockTests=0,pairTests=0,strictErrors=0,largestError=0,branchBlockTests=0;
for(let z=0;z<450;z++){let n=1,E=[],blocks=[],nb=2+rnd(4);
 for(let j=0;j<nb;j++){let p=rnd(n),size=3+rnd(3),V=[p];for(let i=1;i<size;i++)V.push(n++);let edges=[];for(let i=0;i<size;i++)edges.push([V[i],V[(i+1)%size]]);for(let a=0;a<size;a++)for(let b=a+2;b<size;b++)if(!(a===0&&b===size-1)&&rnd(4)===0)edges.push([V[a],V[b]]);E.push(...edges);blocks.push({V,edges});}
 let J=Array.from({length:n},()=>[]);for(let [u,v]of E){J[u].push(v);J[v].push(u);}
 let S=[];for(let v=0;v<n;v++)if(rnd(2)===0)S.push(v);if(S.length<3)S=[0,1,2];let root=S[0];
 // Full block incidence tree and its marked-spanning active subtree.
 let I=Array.from({length:n+nb},()=>[]);blocks.forEach((b,i)=>{for(let v of b.V){I[v].push(n+i);I[n+i].push(v);}});let pr=Array(n+nb).fill(-1),Q=[root];pr[root]=root;for(let v of Q)for(let w of I[v])if(pr[w]<0){pr[w]=v;Q.push(w);}
 let active=new Set([root]);for(let s of S)for(let x=s;x!==root;x=pr[x])active.add(x);
 let T=Array.from({length:n},()=>[]);blocks.forEach((b,i)=>{let id=n+i;if(!active.has(id))return;let p=pr[id],B=Array.from({length:n},()=>[]);for(let [u,v]of b.edges){B[u].push(v);B[v].push(u);}let children=b.V.filter(v=>pr[v]===id&&active.has(v));if(children.length>=2)branchBlockTests++;for(let v of children){let d=Math.min(...paths(B,p,v).map(P=>P.length-1));T[p].push([v,d]);T[v].push([p,d]);}});
 let M=Array.from({length:n},()=>[]),W=0;for(let a of S)for(let b of S)if(a<b){let l=paths(J,a,b).map(P=>P.length-1),d=Math.min(...l),p=Math.max(...l);M[a][b]=M[b][a]={d,w:p-d};W=Math.max(W,p-d);}M[root][root]={d:0,w:0};
 for(let a of S){let dist=Array(n).fill(-1),todo=[a];dist[a]=0;for(let v of todo)for(let [b,w]of T[v])if(dist[b]<0){dist[b]=dist[v]+w;todo.push(b);}
 for(let b of S)if(a<b){let {d,w}=M[a][b],err=dist[b]-d,bound=M[root][a].w+M[root][b].w+w;if(err<0||err>bound||err>3*W)throw Error("approximate tree");pairTests++;if(err>0)strictErrors++;largestError=Math.max(largestError,err);}}
 blockTests++;}
const treeReceipt={blockTests,pairTests,strictErrors,largestError,branchBlockTests};
// Perturb exact dyadic-tree metrics, then verify leaf/center and pendant bound.
let cases=0,centerCases=0,powerPairs=0,leafChecks=0,maxW=0,smallerEdges=0;
for(let z=0;z<600;z++){
 let n=1,E=[],marked=[],D=2**(9+rnd(3)),depth=2+rnd(3);
 function build(v,h,lev){if(lev===0){marked.push(v);return;}let k=2+rnd(2);for(let i=0;i<k;i++){let child=n++,h2=lev===1?0:h/2,base=h-h2,delta=rnd(5)-2;E.push([v,child,base,base+delta]);if(delta<0)smallerEdges++;build(child,h2,lev-1);}}
 build(0,D,depth);if(z%2===0){marked.push(0);centerCases++;}
 let A=Array.from({length:n},()=>[]);for(let [u,v,w,w2]of E){A[u].push([v,w,w2]);A[v].push([u,w,w2]);}
 let M=Array.from({length:n},()=>[]),P=Array.from({length:n},()=>[]),H=Infinity,W=0;
 for(let a of marked){let da=Array(n).fill(-1),db=Array(n).fill(-1),Q=[a];da[a]=db[a]=0;for(let u of Q)for(let [v,w,w2]of A[u])if(da[v]<0){da[v]=da[u]+w;db[v]=db[u]+w2;Q.push(v);}for(let b of marked)if(a<b){let d=da[b],e=db[b];if(d<=0||(d&(d-1)))throw Error("not power");M[a][b]=M[b][a]=d;P[a][b]=P[b][a]=e;H=Math.min(H,d);W=Math.max(W,Math.abs(d-e));powerPairs++;}}
 if(H<=48*W+8)continue;
 maxW=Math.max(maxW,W);let center=marked.includes(0)?0:-1;
 for(let a of marked){if(a===center)continue;if(A[a].length!==1)throw Error("outer mark not leaf");let v=a,prev=-1,len=0;do{let [w,_,l]=A[v].find(z=>z[0]!==prev);prev=v;v=w;len+=l;}while(v!==center&&A[v].length===2);if(2*len<H-7*W)throw Error("pendant");leafChecks++;}
 cases++;
}
const metricReceipt={cases,centerCases,powerPairs,leafChecks,maxW,smallerEdges};
// Arithmetic weighted-ratio selection from a low-defect pendant.
let budgets=0,lowCases=0,selectedNarrow=0;
for(let z=0;z<10000;z++){let W=1+rnd(20),H=48*W+9+rnd(3000),star=1.5*W*rnd(100)/100,ell=(H-7*W)/2+rnd(20);
 let q=1+rnd(W),ds=Array.from({length:q},()=>1+rnd(Math.ceil(ell/q))),ws=Array(q).fill(1);for(let j=0;j<W-q;j++)ws[rnd(q)]++;
 let F=ds.reduce((a,b)=>a+b,0),Exact=Math.max(0,ell-star-F),charge=Math.max(0,Exact-q-1)+rnd(4);
 budgets++;if(charge<H/8){lowCases++;if(F<H/4-1e-9)throw Error("mass");let i=ds.findIndex((d,j)=>ws[j]*H<=4*W*d);if(i<0||ds[i]*4*W<H)throw Error("narrow");selectedNarrow++;}
}
console.log(JSON.stringify({spreadReceipt,treeReceipt,metricReceipt,budgets,lowCases,selectedNarrow}));