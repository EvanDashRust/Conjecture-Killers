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
{
// Pass 504: weighted root tests of the complete tree catalogue.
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


for(let C of resultCat){let ed=[];C.V.forEach((id,i)=>resultTypes[id].w.forEach((w,j)=>{if(w)ed.push([j,6+i,w])}));for(let [u,v,w] of C.E)ed.push([6+u,6+v,w]);base(ed,6+C.V.length,C.kind+":"+C.V.join(","));}console.log(JSON.stringify(count));console.log("Survivor samples "+JSON.stringify(samples));assert(count.surv===0,"all-foot root survived");console.log("No admissible root with a single connected all-four-foot component in this price range.");
}
