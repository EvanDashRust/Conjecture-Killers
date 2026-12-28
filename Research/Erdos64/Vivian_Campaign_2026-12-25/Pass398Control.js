// Pass 398 independent synthetic menu and physical block-chain controls.
function run(){
let seed=39801;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ok(b,m){if(!b)throw Error(m)}
function uniq(a){return [...new Set(a)].sort((a,b)=>a-b)}
function sum(A,B){return uniq(A.flatMap(a=>B.map(b=>a+b)))}
const rbound=(a,R)=>a.every((x,i)=>!i||x-a[i-1]<=R*a[i-1]);
const prefix=(a,w)=>{let j=0;while(j+1<a.length&&a[j+1]-a[j]<=w+1)j++;return a.slice(0,j+1)};
const range=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i);
let rows=0,gapChecks=0,cheap=0,bad=0,markLocalization=0,seedCost=0,explicit=0;
function clean(m,R){let a=[m],l=m+rand(3*m+1);while(a.at(-1)<l){let x=a.at(-1);a.push(Math.min(l,x+1+rand(Math.min(R*x,30))))}
let u=Math.max(2*l+3,Math.ceil(2.25*m+2.5));a=uniq(a.concat(range(l,u)));let n=rand(4);while(n--){let x=a.at(-1);a.push(x+1+rand(Math.min(R*x,100)))}
ok(rbound(a,R),"clean gap");return {a,l,m,z:0}}
function marked(m){let z=1+rand(4),a=[m];let b=Math.max(m,Math.ceil(2.25*m-5*z))+rand(35);if(b>m)a.push(b);for(let j=0;j<4;j++){let k=m+rand(b-m+1);a.push(k)}return {a:uniq(a),m,z}}
for(let t=0;t<6000;t++){
let R=1+rand(5),w0=rand(150),w=w0,min=rand(20)+1,max=min+w,delta=.25,K=5;
let C=Array.from({length:rand(9)},()=>clean(1+rand(80),R));
let D=Array.from({length:rand(9)},()=>marked(1+rand(80)));
let Dc=Math.max(0,...C.map(x=>x.m)),S=C.reduce((v,x)=>v+x.m,0),T=D.reduce((v,x)=>v+x.m,0),Z=D.reduce((v,x)=>v+x.z,0);
let W=0,B=0,selected=[];
for(let x of C){
let p=prefix(x.a,w),a=p[0],b=p.at(-1);
if(w+1>=6*R*x.m){ok(b-2*a>=delta*x.m+2.5,"paid clean margin");}
else{a=x.l;b=2*x.l+3;W+=x.m;}
selected.push([a,b]);min+=a;max+=b;w=max-min;
}
ok(W<=(6*R+1)*Dc,"weak seed weight");seedCost=Math.max(seedCost,W);
ok(w>=w0+S,"width supply");
for(let x of D){
let p=prefix(x.a,w),a=p[0],b=p.at(-1);
if(w+1<6*R*x.m||b-2*a<delta*x.m-K*x.z){
if(w+1>=6*R*x.m){ok(p.length<x.a.length,"damaged true gap");ok(x.a[p.length]-b>R*b,"damaged relative gap");bad++}
B+=x.m;a=b=x.m;
}else{cheap++}
selected.push([a,b]);min+=a;max+=b;w=max-min;
}
let E=max-2*min;let E0=w0-(min-selected.reduce((v,x)=>v+x[0],0));
ok(E+1e-8>=E0+delta*(S+T)+2.5*C.length-delta*(6*R+1)*Dc-K*Z-(1+delta)*B,"total excess");
rows++;
}
// Force the damaged-gap branch, independently of seed-driven random widths.
for(let t=0;t<1000;t++){let R=1+rand(4),m=20+rand(40),z=1,w=6*R*m, a=[m,m+1,100*w,100*w+1],p=prefix(a,w);ok(p.at(-1)-2*m<.25*m-5*z,"short damaged prefix");ok(a[p.length]-p.at(-1)>R*p.at(-1),"forced relative gap");bad++}
// Exact sumset localization: a true aggregate large gap forces each R-bounded
// coordinate already maximal in every representation of its lower endpoint.
for(let t=0;t<1000;t++){
let R=1+rand(4),f=rand(5),Cs=Array.from({length:rand(3)},()=>clean(1+rand(4),R).a),Ds=Array.from({length:1+rand(2)},()=>marked(1+rand(12)).a);
let all=Cs.concat(Ds),A=[f];for(let a of all)A=sum(A,a);
for(let i=1;i<A.length;i++){let x=A[i-1],g=A[i]-x;gapChecks++;
if(g>R*x){
let vals=[];function rec(j,v){if(j===all.length){if(v===x){
ok(Cs.every((a,h)=>vals[h]===a.at(-1)),"clean not maximal at relative gap");
ok(Ds.some((a,h)=>{let k=a.indexOf(vals[Cs.length+h]);return k+1<a.length&&a[k+1]-a[k]>=g}),"no damaged origin");
markLocalization++}return}
for(let k of all[j])if(v+k<=x&&v+k+all.slice(j+1).reduce((s,a)=>s+a.at(-1),0)>=x){vals[j]=k;rec(j+1,v+k)}}
rec(0,f)
}
}
}
// Explicit independent integer intervals: run actual sums, validate every output price.
for(let t=0;t<500;t++){
let R=1+rand(3),w=rand(8),A=range(7,7+w),M=A;
for(let j=0;j<3;j++){
let x=clean(1+rand(8),R),p=prefix(x.a,w);
let a,b,B;
if(w+1>=6*R*x.m){a=p[0];b=p.at(-1);B=p}
else{a=x.l;b=2*x.l+3;B=range(a,b)}
M=sum(M,B);A=range(A[0]+a,A.at(-1)+b);w=A.length-1;
ok(A.every(k=>M.includes(k)),"unrealized interval");explicit++
}
}
// Small physical graphs independent of numerical menus.  Reject all dyadic
// cycles and every induced one-defect witness, then compare path decompositions.
function adj(n,E){let A=Array.from({length:n},()=>[]);for(let [u,v] of E){A[u].push(v);A[v].push(u)}return A}
function cycle(A,k){let n=A.length;for(let s=0;s<n;s++){function go(v,seen,len){if(len===k)return A[v].includes(s);for(let u of A[v])if(u>s&&!(seen>>u&1)&&go(u,seen|1<<u,len+1))return true;return false}if(go(s,1<<s,1))return true}return false}
function witness(A){let n=A.length;for(let mask=1;mask<1<<n;mask++){let low=0,valid=true;for(let v=0;v<n;v++)if(mask>>v&1){let d=A[v].filter(u=>mask>>u&1).length;if(d<2||d===2&&++low>1){valid=false;break}}if(valid)return true}return false}
function blocks(A){let n=A.length,t=0,tin=Array(n).fill(-1),lo=Array(n),stack=[],bs=[];function dfs(v,p){lo[v]=tin[v]=t++;for(let u of A[v])if(u!==p){if(tin[u]<0){stack.push([v,u]);dfs(u,v);lo[v]=Math.min(lo[v],lo[u]);if(lo[u]>=tin[v]){let B=[],e;do{e=stack.pop();B.push(e)}while(e[0]!==v||e[1]!==u);bs.push(B)}}else if(tin[u]<tin[v]){stack.push([v,u]);lo[v]=Math.min(lo[v],tin[u])}}}dfs(0,-1);return bs}
function paths(A,s,t){let lengths=new Set;function dfs(v,mask,d){if(v===t){lengths.add(d);return}for(let u of A[v])if(!(mask>>u&1))dfs(u,mask|1<<u,d+1)}dfs(s,1<<s,0);return [...lengths].sort((a,b)=>a-b)}
let graphs=0,pairs=0,branches=0,physicalMarks=0;
for(let it=0;it<5000;it++){
let n=5+rand(7),E=[];for(let v=1;v<n;v++)E.push([v,rand(v)]);
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(10)<2&&!E.some(([u,v])=>u===i&&v===j||u===j&&v===i))E.push([i,j]);
let A=adj(n,E);if(cycle(A,4)||cycle(A,8)||witness(A))continue;graphs++;
let bs=blocks(A),bc=Array.from({length:n+bs.length},()=>[]);
for(let i=0;i<bs.length;i++)for(let v of new Set(bs[i].flat())){bc[v].push(n+i);bc[n+i].push(v);}
for(let s=0;s<n;s++)for(let t=s+1;t<n;t++){
let par=Array(bc.length).fill(-1),q=[s];par[s]=s;for(let v of q)for(let u of bc[v])if(par[u]<0){par[u]=v;q.push(u)}
let P=[t];while(P.at(-1)!==s)P.push(par[P.at(-1)]);P.reverse();
let all=[0],nc=0,br=0,Z=0,k=A.filter((a,i)=>i!==s&&i!==t&&a.length<3).length;
for(let h=1;h<P.length;h+=2){let B=bs[P[h]-n],bA=adj(n,B),a=P[h-1],b=P[h+1];
all=sum(all,paths(bA,a,b));if(B.length===1){br++;continue}nc++;
let z=bA.filter((p,i)=>i!==a&&i!==b&&p.length===2).length;Z+=z;
if(!z)ok(bA[a].length===2&&bA[b].length===2,"clean ends");
}
ok(JSON.stringify(all)===JSON.stringify(paths(A,s,t)),"block-chain menu");
ok(Z<=k,"defect charge");
ok(br<=nc+1+k-Z,"simultaneous bridge charge");
if(P.length<bc.length)branches++;
physicalMarks+=Z;pairs++;
}
}
let ledger=0;for(let z0=2;z0<=10000;z0+=13)for(let B=0;B<=50;B+=5){let T=(596*z0+16092500*B)/(.5-16092500/1e9);let T2=23500*(T/1e9+B);ok(T+T2<=1300*z0+35000000*B,"marked chamber count");ledger++}
return {rows,gapChecks,cheap,bad,markLocalization,seedCost,explicit,graphs,pairs,branches,physicalMarks,ledger,note:"Synthetic menu arithmetic, small actual graph block-chain checks, and marked-count arithmetic only; not Lean or an unrestricted ceiling."}
}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
