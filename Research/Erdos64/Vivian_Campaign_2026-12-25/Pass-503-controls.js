// Pass 503: odd bill at P=3g, no component meeting all four feet.
const assert=(b,m)=>{if(!b)throw Error(m)};
const X=[0,1],Y=[2,3],a=4,b=5;
let count={bases:0,baseReject:0,direct:0,final:0,degree:0,conn:0,cover:0,surv:0},samples=[];
const pow=x=>x>=4&&(x&(x-1))===0;
let adj=Array.from({length:50},()=>[]);
function add(u,v,w){adj[u].push([v,w]);adj[v].push([u,w])}
function del(u,v){assert(adj[u].at(-1)[0]===v&&adj[v].at(-1)[0]===u,"undo");adj[u].pop();adj[v].pop()}
add(a,0,1);add(a,1,1);add(b,2,1);add(b,3,1);
function badCycle(u,v,w){let hit=false,seen=new Set([u]);function f(x,c){if(hit)return;if(x===v){if(pow(c+w))hit=true;return;}for(let [y,p] of adj[x])if(!seen.has(y)){seen.add(y);f(y,c+p);seen.delete(y)}}f(u,0);return hit}
function goodPaths(){let ok=true,seen=new Set([a]);function f(x,c){if(!ok)return;if(x===b){if(c!==4&&c!==8&&c!==12)ok=false;return;}for(let [y,p] of adj[x])if(!seen.has(y)){seen.add(y);f(y,c+p);seen.delete(y)}}f(a,0);return ok}
function conn(lim,u,v){let s=0;while(s===u||s===v)s++;let seen=new Set([s]),q=[s];for(let l=0;l<q.length;l++){let x=q[l],ng=adj[x].map(z=>z[0]);if(x===a)ng.push(b);if(x===b)ng.push(a);for(let y of ng)if(y!==u&&y!==v&&!seen.has(y)){seen.add(y);q.push(y)}}return seen.size===lim-2}
const pairs=[];for(let u=0;u<4;u++)for(let v=u+1;v<4;v++)pairs.push([u,v,u<2&&v>=2?[0,2,6,10]:[0,4,8]]);
function direct(i,lim,label){
 count.direct++;
 if(i===pairs.length){count.final++;
  if(Array.from({length:lim},(_,u)=>u).some(u=>adj[u].length+((u===a||u===b)?1:0)<3)){count.degree++;return}
  for(let u=0;u<lim;u++)for(let v=u+1;v<lim;v++)if(!conn(lim,u,v)){count.conn++;return}
  let seen=new Set([a]),ps=[a],f1=new Set(),f2=new Set();
  function f(x,c){if(x===b){if(c===4||c===8){f1.add(ps[1]);f2.add(ps.at(-2))}return}
    for(let [y,w] of adj[x])if(!seen.has(y)){seen.add(y);ps.push(y);f(y,c+w);ps.pop();seen.delete(y)}}
  f(a,0);if(f1.size<2||f2.size<2){count.cover++;return}
  count.surv++;if(samples.length<5)samples.push({label,lim,adj:adj.slice(0,lim).map(x=>x.slice())});return;
 }
 let [u,v,W]=pairs[i];for(let w of W){if(!w){direct(i+1,lim,label);continue}if(badCycle(u,v,w))continue;add(u,v,w);if(goodPaths())direct(i+1,lim,label);del(u,v)}
}
function base(edges,lim,label){count.bases++;let k=0,ok=true;
 for(let [u,v,w0] of edges){let w=2*w0;if(adj[u].some(z=>z[0]===v)||badCycle(u,v,w)){ok=false;break}add(u,v,w);k++}
 if(ok&&goodPaths())direct(0,lim,label);else count.baseReject++;
 for(let i=k-1;i>=0;i--)del(edges[i][0],edges[i][1]);
}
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
console.log(JSON.stringify(count));console.log('Survivor samples '+JSON.stringify(samples));assert(count.surv===0,'a restricted odd-bill root survived');console.log('No admissible root with no all-four-foot component.');
