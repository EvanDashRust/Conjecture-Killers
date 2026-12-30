// Pass 507: exhaustive local necessary-condition controls, followed by finite exact root fixtures.
{
// Collect the complete P503/P504 odd cap-five shapes, with topology and genuine cycles retested.
let bases=[];{
function base(E,lim,label){bases.push({E,lim,label})}
base([],6,"empty");
// All singleton/pair components with exactly boundary {x1,x2,y1}.
// Every nonfoot incident weight <=4, parity via the phase.
function types(){
 let out=[];for(let ph=0;ph<2;ph++){let w=[0,0,0];function f(j){if(j===3){out.push({ph,w:[...w],nr:w.filter(x=>x).length});return}
 let p=[0,0,1][j];for(let z of ph===p?[0,2,4]:[0,1,3]){w[j]=z;f(j+1)}}f(0)}return out
}
const ty=types();
for(let T of ty)if(T.nr===3)base(T.w.map((v,i)=>[i,6,v]),7,"singleton");
for(let i=0;i<ty.length;i++)for(let j=i;j<ty.length;j++){
 let u=ty[i],v=ty[j];if(u.nr<2||v.nr<2||u.w.some((w,k)=>!w&&!v.w[k]))continue;
 let e=[];u.w.forEach((w,k)=>{if(w)e.push([k,6,w])});v.w.forEach((w,k)=>{if(w)e.push([k,7,w])});
 for(let w of u.ph===v.ph?[2,4]:[1,3])base([...e,[6,7,w]],8,"pair")
}
// Exact x1-x2 network price four: serial path, or one price-three parallel part with a unit flank.
function comps(n){if(n===0)return [[]];let L=[];for(let k=1;k<=n;k++)for(let r of comps(n-k))L.push([k,...r]);return L}
function yOptions(t){return t%2?[2]:[1,3]}
for(let C of comps(4))if(C.length>1){
 let edges=[],mid=[],u=0,t=0;
 for(let j=0;j<C.length;j++){let v=j===C.length-1?1:6+mid.length;edges.push([u,v,C[j]]);t+=C[j];if(v!==1)mid.push([v,t]);u=v}
 function rec(i,E){if(i===mid.length){base(E,6+mid.length,"path4");return}for(let w of yOptions(mid[i][1]))rec(i+1,[...E,[2,mid[i][0],w]])}rec(0,edges);
}
for(let flank of [0,1]){
 // parallel left/right endpoints: x1 or x2, plus junction node 6 at global t=1 or3.
 let p=flank===1?6:0,q=flank===1?1:6,jt=flank===1?1:3,types=[];
 for(let C of comps(3)){
  let pos=[],t=flank;for(let j=0;j+1<C.length;j++){t+=C[j];pos.push(t)}
  function rec(i,prices){if(i===pos.length){types.push({C,prices});return}for(let w of yOptions(pos[i]))rec(i+1,[...prices,w])}rec(0,[]);
 }
 // Components of identical price shape + y1 incidences repeat a dyadic resource; at most one.
 function select(start,list){
  if(list.length>=2){
   let E=[flank===1?[0,6,1]:[6,1,1]],lim=7;
   for(let T of list){let u=p;for(let j=0;j<T.C.length;j++){let v=j===T.C.length-1?q:lim++;E.push([u,v,T.C[j]]);if(v!==q)E.push([2,v,T.prices[j]]);u=v}}
   for(let w of [0,...yOptions(jt)])base(w?[...E,[2,6,w]]:E,lim,"parallel3+1");
  }
  for(let j=start;j<types.length;j++)select(j+1,[...list,types[j]]);
 }select(0,[]);
}

}
let resultTypes,resultCat;
{
// Pass 504: all-four-foot odd-price tree, exhaustive bounded-diameter catalogue.
let types=[],keys=[],X=[0,1],Y=[2,3],P=[0,0,1,1];
function key(a){let s=a.join(",");let i=keys.indexOf(s);if(i<0){keys.push(s);i=keys.length-1}return 1n<<BigInt(i)}
for(let ph=0;ph<2;ph++){
 let w=Array(4).fill(0);
 function f(i){if(i===4){
  let nr=w.filter(Boolean).length,U=w[0]>0||w[1]>0,V=w[2]>0||w[3]>0;
  if(U!==V&&w.some(v=>v>3))return; // pure contact must have path to opposite via at least two links
  if(U&&V&&X.some(x=>w[x]&&Y.some(y=>w[y]&&w[x]+w[y]!==3&&w[x]+w[y]!==5)))return;
  let R=0n;for(let p=0;p<4;p++)for(let q=p+1;q<4;q++)if(w[p]&&w[q]){
    let s=w[p]+w[q];if(p<2&&q>=2||s===2||s===4||s===8||U!==V&&w[p]===3&&w[q]===3)R|=key([p,q,w[p],w[q]]);
  }
  types.push({id:types.length,ph,w:[...w],nr,U,V,R});return
 }for(let k of P[i]===ph?[0,2,4]:[0,1,3]){w[i]=k;f(i+1)}}f(0)
}
let leaves=types.filter(t=>t.nr>=2&&t.R!==0n);
function compat(t,u,d){
 for(let x of X)for(let y of Y){
  if(t.w[x]&&u.w[y]&&t.w[x]+d+u.w[y]!==3&&t.w[x]+d+u.w[y]!==5)return false;
  if(u.w[x]&&t.w[y]&&u.w[x]+d+t.w[y]!==3&&u.w[x]+d+t.w[y]!==5)return false;
 }
 for(let p=0;p<4;p++)if(t.w[p]&&u.w[p]){let z=t.w[p]+d+u.w[p];if(z>=2&&(z&(z-1))===0)return false;}
 return true;
}
let candCount=0,starCount=0,doubleCount=0,stable=[];
for(let c of types){let options=[];
 for(let L of leaves)for(let w of L.ph===c.ph?[2]:[1,3])if(!(c.R&L.R)&&compat(c,L,w))options.push({L,w});
 stable.push(options);}

function comp(t,u,d){
 for(let x of X)for(let y of Y){if(t.w[x]&&u.w[y]&&t.w[x]+d+u.w[y]!==3&&t.w[x]+d+u.w[y]!==5)return false;if(u.w[x]&&t.w[y]&&u.w[x]+d+t.w[y]!==3&&u.w[x]+d+t.w[y]!==5)return false;}
 for(let p=0;p<4;p++)if(t.w[p]&&u.w[p]){let z=t.w[p]+d+u.w[p];if(z>=2&&(z&(z-1))===0)return false}return true;
}
let options=stable.map(L=>L.map(({L:t,w})=>({t,w}))),cat=[],stat={starNodes:0,doubleNodes:0,centers:0,stars:0,doubles:0,single:0,maxLeaves:0};
let allFeet=V=>Array.from({length:4},(_,i)=>V.some(t=>t.w[i])).every(Boolean);
function save(V,E,kind){
 if(!allFeet(V))return;
 let deg=V.map(t=>t.nr);
 for(let [a,b,w] of E){deg[a]++;deg[b]++}
 if(deg.some(d=>d<3))return;
 cat.push({V:V.map(t=>t.id),E,kind});stat[kind]++;
}
for(let c of types){save([c],[],"single");
 let L=options[c.id];
 function dfs(j,A,R){
  stat.starNodes++;stat.maxLeaves=Math.max(stat.maxLeaves,A.length);
  if(A.length>=1&&(A.length!==1||c.id<=A[0].t.id))save([c,...A.map(e=>e.t)],A.map((e,i)=>[0,i+1,e.w]),"stars");
  for(let k=j;k<L.length;k++){
   let e=L[k];if(e.t.R&R || !A.every(a=>comp(a.t,e.t,a.w+e.w)))continue;
   dfs(k+1,[...A,e],R|e.t.R);
  }
 }
 dfs(0,[],c.R)
}

for(let c of types)for(let d of types)if(c.id<=d.id&&!(c.R&d.R))for(let s of c.ph===d.ph?[2]:[1,3]){
 if(!comp(c,d,s))continue;let L=options[c.id].filter(e=>!(e.t.R&d.R)&&comp(d,e.t,s+e.w)),R=options[d.id].filter(e=>!(e.t.R&c.R)&&comp(c,e.t,s+e.w));if(!L.length||!R.length)continue;
 stat.centers++;
 function left(j,A,mask){
  stat.doubleNodes++;
  if(A.length){
   function right(k,B,rm){
    stat.doubleNodes++;
    if(B.length){
     let V=[c,d,...A.map(e=>e.t),...B.map(e=>e.t)],E=[[0,1,s],...A.map((e,i)=>[0,i+2,e.w]),...B.map((e,i)=>[1,i+2+A.length,e.w])];
     save(V,E,"doubles");
    }
    for(let i=k;i<R.length;i++){let e=R[i];if(e.t.R&rm||!B.every(b=>comp(b.t,e.t,b.w+e.w))||!A.every(a=>comp(a.t,e.t,a.w+s+e.w)))continue;right(i+1,[...B,e],rm|e.t.R)}
   }
   right(0,[],mask)
  }
  for(let k=j;k<L.length;k++){let e=L[k];if(e.t.R&mask||!A.every(a=>comp(a.t,e.t,a.w+e.w)))continue;left(k+1,[...A,e],mask|e.t.R)}
 }
 left(0,[],c.R|d.R)
}

console.log("Vertex types "+types.length+"; leaf types "+leaves.length+"; resource keys "+keys.length);console.log("Tree catalogue "+cat.length+"; counts "+JSON.stringify(stat));console.log("Component sizes "+JSON.stringify(cat.reduce((s,x)=>(s[x.V.length]=(s[x.V.length]||0)+1,s),{})));resultTypes=types;resultCat=cat;
}

for(let C of resultCat){let E=[];C.V.forEach((id,i)=>resultTypes[id].w.forEach((w,j)=>{if(w)E.push([j,6+i,w])}));for(let [u,v,w] of C.E)E.push([6+u,6+v,w]);bases.push({E,lim:6+C.V.length,label:C.kind})}
// At most two components, if both exist then both are singletons with exact port pairs 1,1 and other incidence 2.
for(let i of [2,3])for(let j of [0,1])bases.push({E:[[0,6,1],[1,6,1],[i,6,2],[2,7,1],[3,7,1],[j,7,2]],lim:8,label:"two-singletons"});
let maps=[];for(let flip of [0,1])for(let x of [0,1])for(let y of [0,1])maps.push(flip?[2+x,3-x,y,1-y]:[x,1-x,2+y,3-y]);
let uniq=new Map();
for(let B of bases)for(let map of maps){const E=B.E.map(([u,v,w])=>[u<4?map[u]:u,v<4?map[v]:v,w]).map(([u,v,w])=>u<v?[u,v,w]:[v,u,w]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]);let k=JSON.stringify(E);if(!uniq.has(k))uniq.set(k,{E,lim:B.lim,label:B.label})}
console.log("Combined cap-five component catalogue "+uniq.size);
function run(e0,e1){
let a=4,b=5,adj=Array.from({length:100},()=>[]),counts={bases:0,baseReject:0,direct:0,final:0,degree:0,conn:0,surv:0},samples=[];
let pow=p=>p>0&&(p&(p-1))===0;
function add(u,v,w){adj[u].push([v,w]);adj[v].push([u,w])}
function del(u,v){adj[u].pop();adj[v].pop()}
add(a,0,0);add(a,1,0);add(b,2,e0);add(b,3,e1);
function badCycle(u,v,w){let hit=false,S=new Set([u]);function f(x,c){if(hit)return;if(x===v){if(S.has(a)===S.has(b)&&pow(c+w))hit=true;return}for(let [y,p] of adj[x])if(!S.has(y)){S.add(y);f(y,c+p);S.delete(y)}}f(u,0);return hit}
function goodPaths(){let ok=true,S=new Set([a]);function f(x,c){if(!ok)return;if(x===b){if(c!==2&&c!==4&&c!==6)ok=false;return}for(let [y,p] of adj[x])if(!S.has(y)){S.add(y);f(y,c+p);S.delete(y)}}f(a,0);return ok}
function conn(lim,u,v){let s=0;while(s===u||s===v)s++;let seen=new Set([s]),q=[s];for(let l=0;l<q.length;l++){let x=q[l],ng=adj[x].map(z=>z[0]);if(x===a)ng.push(b);if(x===b)ng.push(a);for(let y of ng)if(y!==u&&y!==v&&!seen.has(y)){seen.add(y);q.push(y)}}return q.length===lim-2}
const pairs=[];for(let u=0;u<4;u++)for(let v=u+1;v<4;v++)pairs.push([u,v,u<2&&v>=2?[0,1,3,5]:[0,2,4]]);
function dir(i,lim,label){counts.direct++;if(i===pairs.length){counts.final++;
if(Array.from({length:lim},(_,u)=>u).some(u=>adj[u].length+((u===a||u===b)?1:0)<3)){counts.degree++;return}
for(let u=0;u<lim;u++)for(let v=u+1;v<lim;v++)if(!conn(lim,u,v)){counts.conn++;return}
counts.surv++;if(samples.length<20)samples.push({label,lim,adj:adj.slice(0,lim).map(L=>L.slice())});return}
let [u,v,W]=pairs[i];for(let w of W){if(!w){dir(i+1,lim,label);continue}if(badCycle(u,v,w))continue;add(u,v,w);if(goodPaths())dir(i+1,lim,label);del(u,v)}
}
for(let B of uniq.values()){counts.bases++;let k=0,ok=true;for(let [u,v,w] of B.E){if(adj[u].some(z=>z[0]===v)||badCycle(u,v,w)){ok=false;break}add(u,v,w);k++}if(ok&&goodPaths())dir(0,B.lim,B.label);else counts.baseReject++;for(let i=k-1;i>=0;i--)del(B.E[i][0],B.E[i][1]);}
return {e0,e1,counts,samples}
}
for(let e of [1,3]){let r=run(1,e);console.log("Odd-cap thin-end root "+JSON.stringify(r));if(r.counts.surv!==0)throw Error("odd root survived")}

}
{
// Complete mixed even/odd 4h/5h cap tree catalogue; genuine interior and double-terminal cycles only.
function mixed(overlap,doBoth=true){
const m=overlap?3:4,X=[0,1],Y=overlap?[0,2]:[2,3],y0=Y[0],y1=Y[1],a=m,b=m+1,P=Array(m).fill(0);P[y1]=1;
let types=[],keys=[];
function key(a){let s=a.join(","),i=keys.indexOf(s);if(i<0){keys.push(s);i=keys.length-1}return 1n<<BigInt(i)}
function ok(x,y,p){return y===y1?(p===1||p===3||p===5):(x===y?p===0:p===2||p===4)}
const pow=p=>p>0&&(p&(p-1))===0;
for(let ph=0;ph<2;ph++){let w=Array(m).fill(0);function f(i){
 if(i!==m){for(let z of ph===P[i]?[0,2,4]:[0,1,3]){w[i]=z;f(i+1)}return}
 for(let x of X)for(let y of Y)if(x!==y&&w[x]&&w[y]&&!ok(x,y,w[x]+w[y]))return;
 let nr=w.filter(Boolean).length, R=0n;
 for(let p=0;p<m;p++)for(let q=p+1;q<m;q++)if(w[p]&&w[q]){
  let s=w[p]+w[q];
  if(pow(s))R|=key(["power",p,q,w[p],w[q]]);
  if(X.includes(p)&&q===y1||X.includes(q)&&p===y1)R|=key(["crossOdd",p,q,w[p],w[q]]);
  if(p===0&&q===1&&w[p]===3&&w[q]===3&&(!overlap?!Y.some(y=>w[y]):!w[y1]))R|=key(["heavyX",p,q,3,3]);
  if(!overlap&&p===y0&&q===y1&&((w[p]===1&&w[q]===2)||(w[p]===2&&(w[q]===1||w[q]===3))))R|=key(["Ypair",p,q,w[p],w[q]]);
 }
 types.push({id:types.length,ph,w:[...w],nr,R});
}f(0)}
let leaves=types.filter(t=>t.nr>=2&&t.R!==0n);
// Explicitly check every phase-compatible locally plausible leaf with the proven pure-side price bounds has a resource.
for(let t of types)if(t.nr>=2){
 let Xc=overlap?!!t.w[1]:X.some(x=>t.w[x]),Yc=overlap?!!t.w[y1]:Y.some(y=>t.w[y]);
 if(!Xc&&!Yc)continue;
 if(Xc&&!Yc&&X.every(x=>t.w[x])&&X.some(x=>t.w[x]>3))continue;
 if(Yc&&!Xc&&Y.every(y=>t.w[y])&&(t.w[y0]>2||t.w[y1]>3))continue;
 if(!t.R)throw Error("unresourced leaf "+JSON.stringify({w:t.w,ph:t.ph}));
}
function compatible(t,u,d){
 for(let x of X)for(let y of Y)if(x!==y){
  if(t.w[x]&&u.w[y]&&!ok(x,y,t.w[x]+d+u.w[y]))return false;
  if(u.w[x]&&t.w[y]&&!ok(x,y,u.w[x]+d+t.w[y]))return false;
 }
 for(let p=0;p<m;p++)if(t.w[p]&&u.w[p]&&pow(t.w[p]+d+u.w[p]))return false;
 return true
}
let opts=types.map(c=>{let z=[];for(let l of leaves)for(let w of c.ph===l.ph?[2]:[1,3])if(!(c.R&l.R)&&compatible(c,l,w))z.push({t:l,w});return z});
let cat=[],stats={single:0,stars:0,doubles:0,starNodes:0,doubleNodes:0,maxLeaves:0};
function save(V,E,kind){
 let contacts=new Set();for(let t of V)t.w.forEach((v,i)=>{if(v)contacts.add(i)});if(contacts.size<3)return;
 let deg=V.map(t=>t.nr);for(let [u,v] of E){deg[u]++;deg[v]++}if(deg.some(d=>d<3))return;
 let side=(X.every(x=>contacts.has(x))?1:0)|(Y.every(x=>contacts.has(x))?2:0);
 cat.push({V:V.map(t=>t.id),E,side});stats[kind]++;
}
for(let c of types){
 save([c],[],"single");let L=opts[c.id];
 function dfs(j,A,R){stats.starNodes++;stats.maxLeaves=Math.max(stats.maxLeaves,A.length);if(A.length>=1&&(A.length!==1||c.id<=A[0].t.id))save([c,...A.map(e=>e.t)],A.map((e,i)=>[0,i+1,e.w]),"stars");
 for(let k=j;k<L.length;k++){let e=L[k];if(e.t.R&R||!A.every(a=>compatible(a.t,e.t,a.w+e.w)))continue;dfs(k+1,[...A,e],R|e.t.R)}}
 dfs(0,[],c.R)
}
for(let c of types)for(let d of types)if(c.id<=d.id&&!(c.R&d.R))for(let s of c.ph===d.ph?[2]:[1,3]){
 if(!compatible(c,d,s))continue;let L=opts[c.id].filter(e=>!(e.t.R&d.R)&&compatible(d,e.t,s+e.w)),R=opts[d.id].filter(e=>!(e.t.R&c.R)&&compatible(c,e.t,s+e.w));if(!L.length||!R.length)continue;
 function left(j,A,mask){stats.doubleNodes++;
  if(A.length){
   function right(k,B,rm){stats.doubleNodes++;if(B.length){let V=[c,d,...A.map(e=>e.t),...B.map(e=>e.t)],E=[[0,1,s],...A.map((e,i)=>[0,i+2,e.w]),...B.map((e,i)=>[1,i+2+A.length,e.w])];save(V,E,"doubles")}
    for(let i=k;i<R.length;i++){let e=R[i];if(e.t.R&rm||!B.every(b=>compatible(b.t,e.t,b.w+e.w))||!A.every(a=>compatible(a.t,e.t,a.w+s+e.w)))continue;right(i+1,[...B,e],rm|e.t.R)}}
   right(0,[],mask)}
  for(let k=j;k<L.length;k++){let e=L[k];if(e.t.R&mask||!A.every(a=>compatible(a.t,e.t,a.w+e.w)))continue;left(k+1,[...A,e],mask|e.t.R)}}
 left(0,[],c.R|d.R)
}
let adj=Array.from({length:200},()=>[]),count={bases:0,direct:0,final:0,degree:0,conn:0,seamCut:0,surv:0,cycles:0,paths:0},samples=[];
function add(u,v,w){adj[u].push([v,w]);adj[v].push([u,w])}
function del(u,v){if(adj[u].at(-1)[0]!==v||adj[v].at(-1)[0]!==u)throw Error("undo");adj[u].pop();adj[v].pop()}
for(let x of X)add(a,x,0);add(b,y0,2);add(b,y1,1);
function badCycle(u,v,w){let hit=false,S=new Set([u]);function f(x,c){if(hit)return;if(x===v){if((!S.has(a)&&!S.has(b)||doBoth&&S.has(a)&&S.has(b))&&pow(c+w))hit=true;return}for(let [y,p] of adj[x])if(!S.has(y)){S.add(y);f(y,c+p);S.delete(y)}}f(u,0);return hit}
function goodPaths(){let okp=true,S=new Set([a]);function f(x,c){if(!okp)return;if(x===b){if(c!==2&&c!==4&&c!==6)okp=false;return}for(let [y,p] of adj[x])if(!S.has(y)){S.add(y);if(y===b){if(!((x===y0&&(c===0||c===2||c===4))||(x===y1&&(c===1||c===3||c===5)))||c+p>6||((c+p)&1))okp=false;}else f(y,c+p);S.delete(y)}}f(a,0);return okp}
function conn(lim,u,v){let s=0;while(s===u||s===v)s++;let seen=new Set([s]),q=[s];for(let l=0;l<q.length;l++){let x=q[l],ng=adj[x].map(z=>z[0]);if(x===a)ng.push(b);if(x===b)ng.push(a);for(let y of ng)if(y!==u&&y!==v&&!seen.has(y)){seen.add(y);q.push(y)}}return seen.size===lim-2}
const pairs=[];for(let u=0;u<m;u++)for(let v=u+1;v<m;v++)pairs.push([u,v,P[u]===P[v]?[0,2,4]:[0,1,3,5]]);
function dir(i,lim,ids){count.direct++;if(i===pairs.length){count.final++;
 if(Array.from({length:lim},(_,u)=>u).some(u=>adj[u].length+((u===a||u===b)?1:0)<3)){count.degree++;return}
 for(let u=0;u<lim;u++)for(let v=u+1;v<lim;v++)if(!conn(lim,u,v)){count.conn++;return}
 let cut=false;function subsets(i,S){if(cut)return;if(i===lim){if(S.size<2||lim-S.size<2)return;let k=0;for(let u of S)for(let [v] of adj[u])if(!S.has(v))k++;if(k===2)cut=true;return}if(i===a||i===b){subsets(i+1,S);return}subsets(i+1,S);S.add(i);subsets(i+1,S);S.delete(i)}subsets(0,new Set([a]));if(cut){count.seamCut++;return}
 count.surv++;if(samples.length<10)samples.push({ids,lim,adj:adj.slice(0,lim).map(L=>L.slice())});return}
 let [u,v,W]=pairs[i];for(let w of W){if(!w){dir(i+1,lim,ids);continue}if(badCycle(u,v,w)){count.cycles++;continue}add(u,v,w);if(goodPaths())dir(i+1,lim,ids);else count.paths++;del(u,v)}
}
function rec(start,lim,mask,ids){count.bases++;dir(0,lim,ids);if(ids.length>=(overlap?1:2))return;
 for(let j=start;j<cat.length;j++){let C=cat[j];if(mask&C.side)continue;
 let E=[];C.V.forEach((id,i)=>types[id].w.forEach((w,k)=>{if(w)E.push([k,lim+i,w])}));for(let [u,v,w] of C.E)E.push([lim+u,lim+v,w]);
 let k=0,valid=true;for(let [u,v,w] of E){if(badCycle(u,v,w)){count.cycles++;valid=false;break}add(u,v,w);k++}
 if(valid&&goodPaths())rec(j+1,lim+C.V.length,mask|C.side,[...ids,j]);else if(valid)count.paths++;
 for(let i=k-1;i>=0;i--)del(E[i][0],E[i][1])
 }
}
rec(0,m+2,0,[]);
return {overlap,types:types.length,leaves:leaves.length,resources:keys.length,cat:cat.length,stats,count,samples}
}
for(let overlap of [false,true]){let r=mixed(overlap);console.log("Mixed 4/5 "+JSON.stringify(r));if(r.count.surv!==(overlap?1:2)||r.samples.some(s=>s.ids.length!==0))throw Error("unexpected mixed-root survivor")}

}
{
// Exact physical root graphs from the classified band normal forms.
const pow=v=>v>=4&&Number.isInteger(Math.log2(v));
function routes(n,E,a,b){
 let G=Array.from({length:n},()=>[]);for(let [u,v,w] of E){G[u].push([v,w]);G[v].push([u,w])}
 let cycles=new Set(),paths=new Set(),cover=[new Set(),new Set()];
 for(let start=0;start<n;start++){
  let S=new Set([start]);function cycDfs(u,p,k){for(let [v,w] of G[u]){
    if(v===start){if(k>=3)cycles.add(p+w)}else if(v>start&&!S.has(v)){S.add(v);cycDfs(v,p+w,k+1);S.delete(v)}
  }}cycDfs(start,0,1)
 }
 let S=new Set([a]),P=[a];function pathDfs(u,p){if(u===b){paths.add(p);if(pow(p)){cover[0].add(P[1]);cover[1].add(P.at(-2))}return}for(let [v,w] of G[u])if(!S.has(v)){S.add(v);P.push(v);pathDfs(v,p+w);P.pop();S.delete(v)}}pathDfs(a,0);
 return {cycles:[...cycles].sort((a,b)=>a-b),paths:[...paths].sort((a,b)=>a-b),covered:cover.every(s=>s.size===2)};
}
function root(h,A,B,kind,s){
 const d=A+B,g=2*h;
 if(kind==="q3"){let t=2*h-d-s;if(s<1||t<1)return null;return [8,[[0,1,A],[0,2,A],[1,2,g],[1,3,s],[2,4,s+h],[3,4,h],[3,5,t],[4,6,t+h],[5,6,g],[5,7,B],[6,7,B]],0,7]}
 if(kind==="q2thin"){let u=2*h-d,v=4*h-d;if(u<1)return null;return[6,[[0,1,A],[0,2,A],[1,2,g],[1,3,u],[2,4,v],[3,4,g],[3,5,B],[4,5,B]],0,5]}
 if(kind==="q2evenTriangle"){let u=2*h-d;if(u<1)return null;return[7,[[0,1,A],[0,2,A],[1,2,g],[1,3,u],[2,4,u],[3,4,g],[3,5,g],[4,5,g],[3,6,B],[5,6,B]],0,6]}
 if(kind.startsWith("q2mixed")){let u=2*h-d,v=h-d;if(v<1)return null;
  if(kind==="q2mixedTriangle"){return[7,[[0,1,A],[0,2,A],[1,2,g],[1,3,u],[2,4,v],[3,4,h],[3,5,g],[4,5,3*h],[3,6,B],[5,6,B]],0,6]}
  let E=[[0,1,A],[0,2,A],[1,2,g],[1,3,u],[2,4,v],[3,5,g],[3,6,g],[4,5,h],[4,6,h],[5,7,B],[6,7,B]];
   if(kind==="q2mixedK33plus")E.push([3,4,3*h]);return[8,E,0,7]
 }
 throw Error(kind)
}
let tally={};
for(let h of [2,4,8,16,32,64]){
 let row={};for(let A of [1,2])for(let B of [1,2])for(let kind of ["q2thin","q2evenTriangle","q2mixedTriangle","q2mixedK33","q2mixedK33plus","q3"]){
  let c=0,N=0,ex=[];for(let s=kind==="q3"?1:0;s<=(kind==="q3"?2*h-A-B-1:0);s++){let R=root(h,A,B,kind,s);if(!R)continue;N++;let z=routes(...R);if(z.paths.some(p=>p%(2*h)!==0||p>8*h)||Math.max(...z.paths)!==8*h||!z.covered)throw Error("bad root "+JSON.stringify({h,A,B,kind,s,z}));if(z.cycles.some(pow))continue;c++;if(ex.length<5)ex.push(s)}
  if(N)row[[A,B,kind]]=[c,N,ex]
 } tally[h]=row;
}
for(let h of [2,4,8,16,32,64]){let rows=tally[h],total=0,surv=0;for(let [k,[c,N]] of Object.entries(rows)){let [A,B,kind]=k.split(","),d=Number(A)+Number(B);let predicted=d>=h?0:kind==="q3"?N-1:N;if(c!==predicted)throw Error("root test count "+k);total+=N;surv+=c}console.log("Exact root fixtures h="+h+" candidates="+total+" surviving weighted cycles="+surv)}


}
