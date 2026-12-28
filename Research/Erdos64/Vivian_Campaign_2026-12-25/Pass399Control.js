// Pass399 independent menu pressure, graph path and count controls.
function run(){
let seed=39901;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
function uq(a){return [...new Set(a)].sort((a,b)=>a-b)}
const rng=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i);
function sum(a,b){let s=new Set;for(let x of a)for(let y of b)s.add(x+y);return [...s].sort((a,b)=>a-b)}
const rel=(a,R)=>a.every((x,i)=>!i||x-a[i-1]<=R*a[i-1]);
function prefix(a,w){let j=0;while(j+1<a.length&&a[j+1]-a[j]<=w+1)j++;return a.slice(0,j+1)}
function menu(d,R){let a=[d],l=d+rand(d+1);while(a.at(-1)<l){let z=a.at(-1);a.push(Math.min(l,z+1+rand(Math.min(10,R*z))))}
let u=Math.max(2*l+1,Math.ceil((2*d-1.25)/.75));
a=uq(a.concat(rng(l,u)));for(let j=rand(3);j>0;j--){let z=a.at(-1);a.push(z+1+rand(Math.min(10,R*z)))}
ok(rel(a,R),"relative");ok(a.at(-1)-2*d>=.25*a.at(-1)-1.25,"margin");return {a,d,l}}
let rows=0,pressure=0,exact=0,graphs=0,paths=0,gaps=0,exchanges=0,options=0,gates=0,cuts=0,children=0;
for(let t=0;t<6000;t++){
let R=1+rand(5),b=rand(100),V=Array.from({length:1+rand(10)},()=>menu(1+rand(35),R)),eta=1/9;
let S=V.reduce((s,e)=>s+e.d,0),D=Math.max(...V.map(e=>e.d)),w=0,lo=b,hi=b,W=0;
for(let e of V){let a,p;if(w+1>=4*R*e.d){let I=prefix(e.a,w);a=I[0];p=I.at(-1);ok(p-2*a>=eta*e.d,"prefix margin")}else{a=e.l;p=2*e.l+1;W+=e.d}
lo+=a;hi+=p;w=hi-lo}
ok(W<=(4*R+1)*D,"weak mass");ok(hi-2*lo+1e-8>=eta*(S-W)-b,"excess");
if(hi-2*lo<=-3){ok(S+b<=(1+1/eta)*b+(4*R+1)*D-3/eta+1e-8,"cycle pressure");pressure++}rows++;
}
for(let t=0;t<300;t++){
let R=1+rand(4),A=[10],lo=10,hi=10;
for(let j=0;j<4;j++){let e=menu(1+rand(10),R),w=hi-lo,p=w+1>=4*R*e.d?prefix(e.a,w):rng(e.l,2*e.l+1);
A=sum(A,p);lo+=p[0];hi+=p.at(-1);ok(rng(lo,hi).every(x=>A.includes(x)),"exact interval");exact++}
}
for(let t=0;t<600;t++){
let n=4+rand(3),R=1+rand(4),E=[];
function add(u,v,m){if(u>v)[u,v]=[v,u];if(!E.some(e=>e[0]===u&&e[1]===v))E.push([u,v,m])}
for(let v=1;v<n;v++)add(v,rand(v),[1]);
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(4)<2){let d=rand(5)<2?50+rand(50):1+rand(5);add(i,j,rand(5)<2?[1]:menu(d,R).a)}
// Force some low direct routes and expensive distinct high routes.
if(t%2===0){add(0,n-1,[1]);if(!E.some(e=>e[0]===1&&e[1]===n-1))add(1,n-1,menu(90,R).a)}
let A=Array.from({length:n},()=>[]),ids=new Map;
E.forEach(([i,j],k)=>{A[i].push([j,k]);A[j].push([i,k]);ids.set(i+","+j,k)});
let P=[];
function dfs(v,mask,vs,es){if(v===n-1){P.push({vs,es});return}for(let [u,i] of A[v])if(!(mask>>u&1))dfs(u,mask|1<<u,vs.concat(u),es.concat(i))}
dfs(0,1,[0],[]);if(P.length>50)continue;
const edge=(i,j)=>ids.get(Math.min(i,j)+","+Math.max(i,j));
const price=es=>es.reduce((a,i)=>sum(a,E[i][2]),[0]);
let pv=P.map(p=>price(p.es)),all=uq(pv.flat());for(let v of pv)ok(rel(v,R),"route relative");
graphs++;paths+=P.length;let checks=0;
for(let h=1;h<all.length;h++){
let L=all[h-1],G=all[h]-L;if(G<=R*L)continue;gaps++;
let low=[],high=[];for(let i=0;i<P.length;i++){let v=pv[i];if(v[0]<=L){ok(v.at(-1)<=L,"low class");low.push(i)}else{ok(v[0]>=L+G,"high class");high.push(i)}}
for(let i of low)for(let e of P[i].es)for(let x of E[e][2]){ok(x+P[i].es.filter(k=>k!==e).reduce((s,k)=>s+E[k][2][0],0)<=L,"full low slot");options++}
let cur=P[low[0]].vs,target=P[high[0]].vs;
for(let step=0;cur.join()!=target.join();step++){
ok(step<n,"termination");
let k=0;while(cur[k+1]===target[k+1])k++;
let j=k+1;while(!cur.includes(target[j]))j++;
let hit=cur.indexOf(target[j]);ok(hit>k,"first return");
let old=cur.slice(k,hit+1),next=target.slice(k,j+1),now=cur.slice(0,k+1).concat(target.slice(k+1,j+1),cur.slice(hit+1));
ok(new Set(now).size===now.length,"simple");
const es=v=>v.slice(1).map((x,i)=>edge(v[i],x));
if(price(es(cur)).at(-1)<=L&&price(es(now))[0]>=L+G){
let aa=es(old),bb=es(next);
ok(G<=bb.reduce((s,i)=>s+E[i][2][0],0)-aa.reduce((s,i)=>s+E[i][2].at(-1),0),"crossing cost");exchanges++}
cur=now}
if(++checks>=2)break;
}
}
for(let t=0;t<5000;t++){
let r=BigInt(1+rand(10000)),D=BigInt(1+rand(100000)),K=2000000002n*D,G=1000000n*(r+1n)*K+1n,H=100n*K;
ok(G/3n-K-D-H>r*H,"nested gap scale");gates++;
let z=2+rand(9999),T=1300*z;ok(20*T/1e9<1&&21*T/1e9<1,"integer cuts");cuts++;
let B=5+rand(200),k=1+rand(Math.floor((B-3)/2)),m=Array.from({length:k},()=>1+rand(10000)),slot=m.reduce((s,x)=>s+x,0)+rand(k+2),path=slot+B-2;
ok(Math.max(...m)>=path/(B*B)-2,"child min");children++;
}
return {rows,pressure,exact,graphs,paths,gaps,exchanges,options,gates,cuts,children,note:"Synthetic menus/logical path exchanges and count arithmetic; not Lean or actual unrestricted graph proof."}
}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
