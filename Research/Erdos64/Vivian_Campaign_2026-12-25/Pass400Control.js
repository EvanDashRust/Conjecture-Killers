// Pass400 independent finite topology controls.
function run(){
let seed=40001;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
const range=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i);
let matchingRows=0,incRows=0,decRows=0,forests=0,tripods=0,starRows=0,starCenters=0,longRows=0,forceLonger=0,budgetRows=0;
function matchingTests(A){
let n=A.length,ord=A.slice().sort((x,y)=>x[0]-y[0]),r=ord.length;
function subseq(sign){let d=Array(r).fill(1),p=Array(r).fill(-1);
for(let j=0;j<r;j++)for(let i=0;i<j;i++)if(sign*(ord[j][1]-ord[i][1])>0&&d[i]+1>d[j]){d[j]=d[i]+1;p[j]=i}
let i=d.indexOf(Math.max(...d)),out=[];while(i>=0){out.push(ord[i]);i=p[i]}return out.reverse()}
function snake(G){let out=[G[0][0]],ear=0;for(let i=0;i<G.length;i++){let [a,b]=G[i];if(i%2===0){out.push(1000+A.indexOf(G[i]),b);ear++;if(i+1<G.length)out.push(...range(b+1,G[i+1][1]))}
else{out.push(1000+A.indexOf(G[i]),a);ear++;if(i+1<G.length)out.push(...range(a+1,G[i+1][0]))}}
return {out,ear}}
function descSnake(G){let out=[G[0][0]];for(let i=0;i<G.length;i++){let [a,b]=G[i];if(i%2===0){out.push(1000+A.indexOf(G[i]),b);if(i+1<G.length)out.push(...range(G[i+1][1],b-1).reverse())}else{out.push(1000+A.indexOf(G[i]),a);if(i+1<G.length)out.push(...range(a+1,G[i+1][0]))}}
return out}
function verify(P){ok(new Set(P).size===P.length,"path repeats");
for(let i=1;i<P.length;i++){let a=P[i-1],b=P[i];if(a>=1000||b>=1000){let [x,y]=A[Math.max(a,b)-1000];ok(Math.min(a,b)===x||Math.min(a,b)===y,"ear incidence")}
else ok(Math.abs(a-b)===1,"base adjacency")}}
let I=subseq(1),J=subseq(-1);ok(I.length*J.length>=r,"ES product");
let G=[];for(let i=0;i<I.length;){let j=i+1;while(j<I.length&&I[j][0]<I[i][1])j++;let g=I.slice(i,j);if(g.length%2===0)g.pop();G.push(g);i=j}
let w=[0,0];G.forEach((g,i)=>w[i%2]+=g.length);let par=w[0]>=w[1]?0:1;
let P=[],ct=0;for(let i=par;i<G.length;i+=2){let g=snake(G[i]);if(P.length){ok(P.at(-1)<g.out[0],"separated hulls");P.push(...range(P.at(-1)+1,g.out[0]-1))}P.push(...g.out);ct+=g.ear}
verify(P);ok(4*ct>=I.length,"increasing quarter");
let Q=descSnake(J);verify(Q);ok(Q.filter(x=>x>=1000).length===J.length,"nested snake");
ok(r<=4*Math.max(ct,J.length)**2,"quadratic packing");
matchingRows++;incRows+=ct;decRows+=J.length;
}
function enumMatch(a,P){if(!a.length){matchingTests(P);return}for(let i=1;i<a.length;i++){let q=a[0],v=a[i];enumMatch(a.slice(1,i).concat(a.slice(i+1)),P.concat([[q,v]]))}}
for(let r=1;r<=6;r++)enumMatch(range(0,2*r-1),[]);
function adj(n,E){let A=Array.from({length:n},()=>[]);for(let [u,v] of E){A[u].push(v);A[v].push(u)}return A}
function comps(A,allowed){let vis=new Set,res=[];for(let i of allowed)if(!vis.has(i)){let q=[i];vis.add(i);for(let v of q)for(let u of A[v])if(allowed.has(u)&&!vis.has(u)){vis.add(u);q.push(u)}res.push(q)}return res}
for(let it=0;it<90;it++){
let n=6+rand(3),E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(5)<2)E.push([i,j]);if(E.length>15)continue;
let T=new Set(range(0,n-1).filter(i=>rand(3)===0));if(T.size<3)continue;
let G=adj(n,E),best=-1,F=[];
for(let mask=0;mask<1<<E.length;mask++){
let d=Array(n).fill(0),parent=range(0,n-1),valid=true,b=0,e=[];function find(i){while(parent[i]!==i)i=parent[i];return i}
for(let j=0;j<E.length;j++)if(mask>>j&1){let [u,v]=E[j],a=find(u),c=find(v);if(a===c||++d[u]>3||++d[v]>3){valid=false;break}parent[a]=c;e.push([u,v])}
if(!valid)continue;
for(let i=0;i<n;i++)if(d[i]){if(T.has(i)?d[i]!==1:d[i]<2){valid=false;break}if(d[i]===3)b++}
if(valid&&b>best){best=b;F=e}}
let FA=adj(n,F),X=new Set,packed=0;
for(let C of comps(FA,new Set(range(0,n-1).filter(i=>FA[i].length)))){
let b=C.filter(v=>FA[v].length===3).length;if(!b)continue;
for(let v of C)if(FA[v].length===3||T.has(v))X.add(v);
let active=new Set(C),leaves=C.filter(v=>T.has(v));
while(leaves.filter(v=>active.has(v)).length>=3){
let root=leaves.find(v=>active.has(v)),p=new Map([[root,-1]]),q=[root];for(let v of q)for(let u of FA[v])if(active.has(u)&&!p.has(u)){p.set(u,v);q.push(u)}
let counts=new Map;for(let v of [...q].reverse())counts.set(v,(T.has(v)?1:0)+FA[v].filter(u=>p.get(u)===v).reduce((s,u)=>s+counts.get(u),0));
let v=[...q].reverse().find(u=>counts.get(u)>=3),sub=[v];for(let x of sub)for(let u of FA[x])if(p.get(u)===x)sub.push(u);
ok(sub.filter(u=>T.has(u)).length<=4,"greedy subtree leaves");packed++;for(let u of sub)active.delete(u);
let change=true;while(change){change=false;for(let u of active)if(!T.has(u)&&FA[u].filter(v=>active.has(v)).length<=1){active.delete(u);change=true}}
}
}
ok(best<=4*packed&&X.size<=16*packed,"tripod forest size");
let A=new Set([...T].filter(v=>!X.has(v))),outside=new Set(range(0,n-1).filter(v=>!A.has(v)&&!X.has(v)));
for(let C of comps(G,outside)){let tips=new Set(C.flatMap(v=>G[v]).filter(v=>A.has(v)));ok(tips.size<=2,"residual contacts")}
forests++;tripods+=packed;
}
for(let t=0;t<1000;t++){
let n=50+rand(100),E=[],out=Array.from({length:n},()=>[]),T=range(0,9);
for(let i=10;i<n;i++){let a=rand(10),b=rand(10);if(b===a)b=(b+1)%10;out[i]=[a,b];E.push([i,a],[i,b])}
for(let i=0;i<10;i++)if(rand(3)===0&&i+1<10){out[i]=[i+1];E.push([i,i+1])}
let A=adj(n,E),Delta=8,k=Math.floor((Delta-2)/4),TS=new Set(T.filter(v=>A[v].length>Delta));
let centers=[...TS].filter(v=>A[v].filter(u=>TS.has(u)).length<=Delta/2),slots=centers.flatMap(v=>Array(k).fill(v)),mat=new Map;
function dfs(j,seen){let v=slots[j];for(let u of A[v])if(!TS.has(u)&&out[u].includes(v)&&!seen.has(u)){seen.add(u);if(!mat.has(u)||dfs(mat.get(u),seen)){mat.set(u,j);return true}}return false}
for(let j=0;j<slots.length;j++)ok(dfs(j,new Set),"private star Hall");
ok(centers.length>=(1-8/Delta)*TS.size&&mat.size===k*centers.length,"star count");starRows++;starCenters+=centers.length;
}
for(let it=0;it<3000;it++){
let L=2+rand(30),M=7*L,bs=[0,2,4],a=[],b=[];
for(let g of bs){let x=rand(L),y=rand(L-1);if(y>=x)y++;a.push(g*L+x);b.push(g*L+y)}
let i=0,j=1;outer:for(i=0;i<3;i++)for(j=i+1;j<3;j++)if((a[i]<b[i])===(a[j]<b[j]))break outer;
ok(i<3,"orientation pigeonhole");
let la=[L,L,L],lb=[L,L,L];la[rand(3)]=1;lb[rand(3)]=1;
let p=la[i]+la[j]+lb[i]+lb[j],om=Math.abs(a[i]-b[i])+Math.abs(a[j]-b[j]);
ok(M-om+p>M,"longer crossing cycle");longRows++;forceLonger++;
}
for(let m=100;m<100000;m+=137){let t=Math.floor(Math.sqrt((m-2)/33));if(t>=1){ok(2+3*t+30*t*t<=m,"cut budget");budgetRows++}}
return {matchingRows,incRows,decRows,forests,tripods,starRows,starCenters,longRows,forceLonger,budgetRows,note:"Finite matching, tree, star and cyclic order controls only. Not Lean or a solution to Erdős 64."}
}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
