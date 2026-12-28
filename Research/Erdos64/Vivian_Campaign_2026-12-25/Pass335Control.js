/* Pass 335 exact multipole gluing and independent controls. */
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m||"assertion failed")};
const uniq=a=>[...new Set(a)].sort((a,b)=>a-b);
const pow=x=>x>=4&&Number.isInteger(Math.log2(x));
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
function makeGraph(n,E){let g=Array.from({length:n},()=>[]);for(let [x,y] of E){assert(x!==y&&!g[x].includes(y),"not simple");g[x].push(y);g[y].push(x)}return g}
function cycles(g){let out=[];for(let a=0;a<g.length;a++){function dfs(x,S,len,first){for(let y of g[x]){if(y===a){if(len>=2&&first<x)out.push(len+1)}else if(y>a&&!(S>>y&1))dfs(y,S|1<<y,len+1,first<0?y:first)}}dfs(a,1<<a,0,-1)}return {len:uniq(out),n:out.length}}
function matchings(I){if(I.length===0)return [[]];let a=I[0],out=[];for(let i=1;i<I.length;i++)for(let m of matchings(I.filter((_,j)=>j!==0&&j!==i)))out.push([[a,I[i]],...m]);return out}
function profile(n,E,P){
 const g=makeGraph(n,E),k=P.length,paths=new Map();
 for(let a=0;a<k;a++)for(let b=a+1;b<k;b++){let R=[];
  function dfs(x,M,len){if(x===P[b]){let visited=0;P.forEach((v,i)=>{if(M>>v&1)visited|=1<<i});R.push({M,len,visited});return}for(let y of g[x])if(!(M>>y&1))dfs(y,M|1<<y,len+1)}
  dfs(P[a],1<<P[a],0);paths.set(a*k+b,R)
 }
 let routes=Array.from({length:1<<k},()=>[]);
 routes[0]=[{pairs:[],options:[[0,0]]}];
 for(let U=1;U<1<<k;U++)if(pop(U)%2===0){
  let I=Array.from({length:k},(_,i)=>i).filter(i=>U>>i&1);
  for(let M of matchings(I)){
   let op=new Set();
   function dfs(j,seen,len,mask){
    if(j===M.length){op.add(len*16+(mask&~U));return}
    let [a,b]=M[j];for(let p of paths.get(a*k+b))if(!(seen&p.M))dfs(j+1,seen|p.M,len+p.len,mask|p.visited)
   }
   dfs(0,0,0,0);
   if(op.size)routes[U].push({pairs:M,options:[...op].sort((a,b)=>a-b).map(x=>[x>>4,x&15])})
  }
 }
 let adjMask=0;for(let a=0;a<k;a++)for(let b=a+1;b<k;b++)if(g[P[a]].includes(P[b]))adjMask|=1<<(a*k+b);
 return {n,E,P,k,g,routes,adjMask,internal:cycles(g).len}
}
function connectorMatch(B,C){
 let offsets=[],N=0;for(let b of B){offsets.push(N);N+=b.k}
 let token=C.map(e=>[offsets[e.a]+e.i,offsets[e.b]+e.j]),all=token.flat();
 assert(new Set(all).size===N&&all.length===N,"connector matching covers ports");
 for(let e of C)assert(e.a!==e.b&&0<=e.c&&e.c<=2);
 assert(C.filter(e=>e.c===2).length<=1);
 return {offsets,N,token}
}
function invalidDuplicate(B,C){
 for(let i=0;i<C.length;i++)if(C[i].c===0)for(let j=i+1;j<C.length;j++)if(C[j].c===0){
  let e=C[i],f=C[j],fi,fj;
  if(e.a===f.a&&e.b===f.b){fi=f.i;fj=f.j}
  else if(e.a===f.b&&e.b===f.a){fi=f.j;fj=f.i}
  else continue;
  if(B[e.a].g[B[e.a].P[e.i]].includes(B[e.a].P[fi])&&B[e.b].g[B[e.b].P[e.j]].includes(B[e.b].P[fj]))return true;
 }
 return false
}
function predicted(B,C,ignoreUnused=false){
 if(invalidDuplicate(B,C))return null;
 const {offsets,N,token}=connectorMatch(B,C);
 let prices=B.flatMap(b=>b.internal),cross=new Set(),systems=0;
 for(let bits=1;bits<1<<C.length;bits++){
  let active=Array(B.length).fill(0),usedLinks=[],cost=0;
  C.forEach((e,i)=>{if(bits>>i&1){active[e.a]|=1<<e.i;active[e.b]|=1<<e.j;usedLinks.push(token[i]);cost+=e.c}});
  if(active.some(x=>pop(x)%2))continue;
  let chosen=[];
  function select(j){
   if(j<B.length){for(let r of B[j].routes[active[j]]){chosen.push(r);select(j+1);chosen.pop()}return}
   let adj=Array.from({length:N},()=>[]);function edge(x,y){adj[x].push(y);adj[y].push(x)}
   usedLinks.forEach(([x,y])=>edge(x,y));
   chosen.forEach((r,i)=>r.pairs.forEach(([x,y])=>edge(offsets[i]+x,offsets[i]+y)));
   let V=adj.map((r,i)=>r.length?i:-1).filter(x=>x>=0);
   assert(V.every(i=>adj[i].length===2),"transition degree");
   let seen=new Set([V[0]]),todo=[V[0]];while(todo.length)for(let y of adj[todo.pop()])if(!seen.has(y)){seen.add(y);todo.push(y)}
   if(seen.size!==V.length)return;
   systems++;let masks=[];
   function opts(i,total){
    if(i===B.length){
     if(!ignoreUnused)for(let k=0;k<C.length;k++)if(!(bits>>k&1)&&C[k].c===0){let e=C[k];if((masks[e.a]>>e.i&1)&&(masks[e.b]>>e.j&1))return}
     cross.add(total+cost);return
    }
    for(let [len,mask] of chosen[i].options){masks.push(mask);opts(i+1,total+len);masks.pop()}
   }
   opts(0,0)
  }
  select(0)
 }
 return {len:uniq(prices.concat([...cross])),cross:uniq([...cross]),systems}
}
function physicallyGlue(B,C){
 if(invalidDuplicate(B,C))return null;
 let off=[],n=0,E=[];for(let b of B){off.push(n);for(let [x,y] of b.E)E.push([n+x,n+y]);n+=b.n}
 const par=Array.from({length:n+1},(_,i)=>i);function find(i){while(par[i]!==i)i=par[i];return i}
 let extra=0,ids=0;
 for(let e of C){let x=off[e.a]+B[e.a].P[e.i],y=off[e.b]+B[e.b].P[e.j];if(e.c===0){assert(find(x)!==find(y));par[find(y)]=find(x);ids++}else if(e.c===1)E.push([x,y]);else{E.push([x,n],[n,y]);extra=1}}
 let roots=uniq(Array.from({length:n+extra},(_,i)=>find(i))),index=new Map(roots.map((v,i)=>[v,i])),g=makeGraph(roots.length,E.map(([x,y])=>[index.get(find(x)),index.get(find(y))]));
 assert(g.length===n+extra-ids,"physical order");
 for(let e of C){let x=off[e.a]+B[e.a].P[e.i],y=off[e.b]+B[e.b].P[e.j];assert(g[index.get(find(x))].length=== (e.c===0?4:3));assert(g[index.get(find(y))].length=== (e.c===0?4:3))}
 for(let i=0;i<B.length;i++)for(let x=0;x<B[i].n;x++)if(!B[i].P.includes(x))assert(g[index.get(find(off[i]+x))].length===B[i].g[x].length);
 return {g,cycles:cycles(g)}
}
let seed=3350600;const rnd=n=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
function randomPole(k){let n=k+rnd(7-k),E=Array.from({length:n},(_,i)=>[i,(i+1)%n]),P=shuffle(Array.from({length:n},(_,i)=>i)).slice(0,k);
 for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(!(i===0&&j===n-1)&&!P.includes(i)&&!P.includes(j)&&rnd(3)===0)E.push([i,j]);
 return profile(n,E,P)
}
function randomLinks(B){let V=B.flatMap((b,a)=>Array.from({length:b.k},(_,i)=>({a,i})));
 for(let attempt=0;attempt<200;attempt++){let X=shuffle(V.slice()),C=[];for(let j=0;j<X.length;j+=2){if(X[j].a===X[j+1].a)break;C.push({a:X[j].a,i:X[j].i,b:X[j+1].a,j:X[j+1].i,c:rnd(2)})}
  if(C.length*2===V.length){if(rnd(3)===0)C[rnd(C.length)].c=2;return C}}
 throw Error("no matching")
}
let physical=0,duplicates=0,cyc=0,naiveExtra=0,naivePower=0,control=null;
for(let t=0;t<900;t++){
 let h=t%4===0?3:2,B=h===3?[randomPole(4),randomPole(4),randomPole(4)]:rnd(2)?[randomPole(3),randomPole(3)]:[randomPole(4),randomPole(4)];
 let C=randomLinks(B),a=predicted(B,C),b=physicallyGlue(B,C);
 if(a===null){assert(b===null);duplicates++;continue}
 assert(b&&JSON.stringify(a.len)===JSON.stringify(b.cycles.len),"exact physical lengths");
 physical++;cyc+=b.cycles.n;
 let wrong=predicted(B,C,true),extra=wrong.len.filter(x=>!a.len.includes(x));
 if(extra.length)naiveExtra++;
 if(extra.some(pow)){naivePower++;if(!a.len.some(pow)&&!control)control={B:B.map(b=>({n:b.n,E:b.E,P:b.P})),C,actual:a.len,naive:wrong.len,extra}}
}

function enumerateFull(k,n){
 let deg=Array.from({length:n},(_,i)=>i<k?2:3),adj=Array.from({length:n},()=>[]),E=[],out=[],st={nodes:0,pruned:0,complete:0,connected:0,twoConnected:0};
 function bad(x,y){let seen=1<<x,hit=false;function dfs(v,M,l){if(hit)return;if(v===y){if(pow(l+1))hit=true;return}if(l>=n-1)return;for(let w of adj[v])if(!(M>>w&1))dfs(w,M|1<<w,l+1)}dfs(x,seen,0);return hit}
 function connected(skip=-1){let s=skip===0?1:0,todo=[s],seen=1<<s;while(todo.length){let v=todo.pop();for(let w of adj[v])if(w!==skip&&!(seen>>w&1)){seen|=1<<w;todo.push(w)}}return pop(seen)===n-(skip>=0?1:0)}
 function step(i){st.nodes++;while(i<n&&deg[i]===0)i++;
  if(i===n){st.complete++;if(!connected())return;st.connected++;for(let v=0;v<n;v++)if(!connected(v))return;st.twoConnected++;
   let p=profile(n,E.map(([x,y])=>[x,y]),Array.from({length:k},(_,j)=>j));assert(!p.internal.some(pow));
   let key=JSON.stringify([p.adjMask,p.routes]);
   if(!out.some(x=>x.key===key))out.push({key,p});return}
  let d=deg[i],cand=[];for(let j=i+1;j<n;j++)if(deg[j]>0)cand.push(j);
  if(cand.length<d)return;
  function pick(from,left){if(left===0){assert(deg[i]===0);step(i+1);return}
    for(let j=from;j<=cand.length-left;j++){let y=cand[j];if(bad(i,y)){st.pruned++;continue}deg[i]--;deg[y]--;adj[i].push(y);adj[y].push(i);E.push([i,y]);pick(j+1,left-1);E.pop();adj[i].pop();adj[y].pop();deg[i]++;deg[y]++}
  }pick(0,d)
 }
 step(0);return {out,st}
}

function perms(k){let out=[];function walk(P){if(P.length===k){out.push(P);return}for(let i=0;i<k;i++)if(!P.includes(i))walk(P.concat(i))}walk([]);return out}
function remapMask(m,p){let r=0;for(let i=0;i<p.length;i++)if(m>>i&1)r|=1<<p[i];return r}
function adjBit(P,i,j){return !!(P.adjMask>> (Math.min(i,j)*P.k+Math.max(i,j))&1)}
function fastPair(A,B,P,c){
 let k=A.k,inv=[];P.forEach((x,i)=>inv[x]=i);let zeros=0;for(let i=0;i<k;i++)if(!c[i])zeros|=1<<i;
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)if(c[i]===0&&c[j]===0&&adjBit(A,i,j)&&adjBit(B,P[i],P[j]))return -1;
 // Exact single-turn menus with unused-port compatibility.
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){let U=(1<<i)|(1<<j),V=(1<<P[i])|(1<<P[j]);
  for(let a of (A.routes[U][0]?.options||[]))for(let b of (B.routes[V][0]?.options||[]))
   if(!(a[1]&remapMask(b[1],inv)&zeros)&&pow(a[0]+b[0]+c[i]+c[j]))return 1;
 }
 if(k===4){
  let all=c.reduce((a,b)=>a+b,0);
  const code=(r,map)=>r.pairs.map(([i,j])=> (1<<map[i])|(1<<map[j])).sort((a,b)=>a-b).join(",");
  for(let a of A.routes[15])for(let b of B.routes[15])if(code(a,[0,1,2,3])!==code(b,inv))
   for(let x of a.options)for(let y of b.options)if(pow(x[0]+y[0]+all))return 1;
 }
 return 0;
}
function allCosts(k){let arr=[];for(let mask=0;mask<1<<k;mask++){
 let c=Array.from({length:k},(_,i)=>mask>>i&1);arr.push(c);for(let i=0;i<k;i++)if(c[i]){let d=c.slice();d[i]=2;arr.push(d)}
}return arr}
let crossCheck=0;
for(let t=0;t<250;t++){let k=rnd(2)+3,A=randomPole(k),B=randomPole(k),P=shuffle(Array.from({length:k},(_,i)=>i)),cs=allCosts(k),c=cs[rnd(cs.length)];
 let X=fastPair(A,B,P,c),C=P.map((j,i)=>({a:0,i,b:1,j,c:c[i]})),Y=predicted([A,B],C);
 // Fast returns only crossing hit; these controls may already have internal dyadic cycles.
 assert(X===(Y===null?-1:Y.cross.some(pow)?1:0),"fast two-pole comparison");crossCheck++}
let census=[],bank={3:[],4:[]};
for(let [k,n] of [[3,3],[3,5],[3,7],[3,9],[4,4],[4,6],[4,8],[4,10]]){let x=enumerateFull(k,n);
 let hist={};for(let e of x.out){let p=e.p,sets=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)sets.push(new Set(p.routes[(1<<i)|(1<<j)][0].options.map(x=>x[0])));
  let common=[...sets[0]].filter(v=>sets.every(s=>s.has(v))).sort((a,b)=>a-b);
  let key=common.join(",");hist[key]=(hist[key]||0)+1;bank[k].push(p)
 }
 census.push({k,n,...x.st,profiles:x.out.length,commonTurnHistogram:hist});
}
let comparisons=[];
for(let k of [3,4]){let V=bank[k],Pset=perms(k),costs=allCosts(k),n=0,invalid=0,miss=0;
 for(let i=0;i<V.length;i++)for(let j=i;j<V.length;j++)for(let P of Pset)for(let c of costs){let x=fastPair(V[i],V[j],P,c);if(x===-1)invalid++;else {n++;if(x===0)miss++}}
 assert(miss===0,"full small pole gluing always dyadic");comparisons.push({k,profiles:V.length,comparisons:n,invalid,miss})
}
const receipt={physical:{fixtures:900,physical,duplicates,cycles:cyc,naiveExtra,naivePower},unusedPortControl:control,fastCrossCheck:crossCheck,census,comparisons};
console.log(JSON.stringify(receipt,null,2));if(typeof returnResult!=="undefined")returnResult(receipt);
