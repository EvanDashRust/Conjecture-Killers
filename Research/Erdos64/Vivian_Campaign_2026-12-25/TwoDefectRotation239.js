function routes239(rows){
 let totals={histories:0,byOrder:{},cases:{}},survivors=[];
 function stats(type){return totals.cases[type]??=( {graphs:0,hamilton:0,initial:0,orbits:0,states:0,accepted:0})}
 function make(n,E){let adj=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++){let [a,b]=E[i];adj[a].push([b,i]);adj[b].push([a,i])}return adj}
 function stateKey(P,L){return P.join(",")+"|"+L.join(",")}
 function test(n,E,x,type,virtual,u,v,tau,physicalCount,history){
   let S=stats(type);S.graphs++;let adj=make(n,E),visited=new Set(),allMask=(1n<<BigInt(physicalCount))-1n;
   function hamilton(P,L,seen){
     if(P.length===n){
       S.hamilton++;let z=P.at(-1);if(type==="terminalTwo"&&z!==tau)return;if(type==="sameOne"&&(z!==v||L.includes(virtual)))return;if(type==="distinct"&&((z!==u&&z!==v)||L.includes(virtual)))return;if(type==="cycle"&&!L.includes(virtual))return;
       S.initial++;let key=stateKey(P,L);if(visited.has(key))return;S.orbits++;
       let queue=[{P:[...P],L:[...L]}],local=new Set(),union=0n,intersection=allMask,ends=[],bad=false;
       for(let i=0;i<queue.length;i++){
        let {P:R,L:M}=queue[i],k=stateKey(R,M);if(local.has(k))continue;local.add(k);visited.add(k);
        let z=R.at(-1),has=M.includes(virtual),mask=0n;
        for(let e of M)if(e<physicalCount)mask|=1n<<BigInt(e);
        union|=mask;intersection&=mask;
        if(type==="cycle"&&!has)bad=true;
        if(type==="sameOne"&&!has&&z!==v)bad=true;
        if(type==="distinct"&&!has&&z!==u&&z!==v)bad=true;
        let choices=adj[z].filter(([w,e])=>!M.includes(e));
        if((type==="sameOne"||type==="distinct")&&!has)choices=choices.filter(([w,e])=>e===virtual);
        // When invalid states are reached, do not explore beyond them.
        if(bad)break;
        if(choices.length===1)ends.push(z);else if(choices.length!==2){bad=true;break}
        for(let [y,e] of choices){let j=R.indexOf(y);if(j<0||j===n-1){bad=true;break}let nextP=[...R.slice(0,j+1),...R.slice(j+1).reverse()],nextL=[...M.slice(0,j),e,...M.slice(j+1).reverse()];queue.push({P:nextP,L:nextL})}
        if(bad)break;
       }
       S.states+=local.size;
       // A prematurely stopped component must not mark states as exhausted for another start.
       if(bad){for(let k of local)visited.delete(k);return}
       let active=union&~intersection;
       let good=active===allMask;
       if(type==="cycle")good=good&&ends.length===0;
       else if(type==="terminalTwo")good=good&&ends.length===2&&ends.every(a=>a===tau);
       else if(type==="sameOne")good=good&&ends.length===2&&ends.every(a=>a===v);
       else if(type==="distinct")good=good&&ends.length===2&&new Set(ends).size===2&&ends.includes(u)&&ends.includes(v);
       if(good){S.accepted++;survivors.push({history,type,x,u,v,tau,n,states:local.size,P,L,ends})}
       return
     }
     let z=P.at(-1);for(let [w,e] of adj[z])if(!(seen>>w&1))hamilton([...P,w],[...L,e],seen|1<<w)
   }
   hamilton([x],[],1<<x)
 }
 for(let [h,row] of rows.entries()){
   let [tag,L,N,...masks]=row.split(" ");N=Number(N);masks=masks.map(Number);
   let n=N-1,E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(masks[i+1]>>(j+1)&1)E.push([i,j]);
   let ports=[];for(let i=0;i<n;i++)if(E.filter(e=>e.includes(i)).length===2)ports.push(i);
   if(ports.length!==3)throw Error("ports");totals.histories++;totals.byOrder[n]=(totals.byOrder[n]||0)+1;
   for(let x of ports){let [u,v]=ports.filter(p=>p!==x);
    let F=[...E,[u,v]],virtual=E.length;
    // Case k=0: the fixed link can never be parallel to a changing edge.
    if(!E.some(e=>e.includes(u)&&e.includes(v)))test(n,F,x,"cycle",virtual,u,v,-1,E.length,h);
    // Case k=2: terminal endpoints distinct, virtual edge may be parallel.
    test(n,F,x,"distinct",virtual,u,v,-1,E.length,h);
    // Case k=1, terminal F-degree one: either port may be the fixed link endpoint.
    test(n,F,x,"sameOne",virtual,u,v,-1,E.length,h);
    test(n,F,x,"sameOne",virtual,v,u,-1,E.length,h);
    // Case k=1, terminal F-degree two: append its two changing edges.
    test(n+1,[...E,[u,n],[v,n]],x,"terminalTwo",-1,u,v,n,E.length+2,h);
   }
 }
 return {totals,survivors}
}
function rooted239(){
 function inspect(E,n){
  let adj=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++){let [a,b]=E[i];adj[a].push([b,i]);adj[b].push([a,i])}
  let q=[{P:Array.from({length:n},(_,i)=>i),L:Array.from({length:n-1},(_,i)=>i)}],seen=new Set(),union=0n,inter=(1n<<BigInt(E.length))-1n,piv=new Set(),ends=[];
  for(let i=0;i<q.length;i++){let {P,L}=q[i],key=P.join(",");if(seen.has(key))continue;seen.add(key);let z=P.at(-1),used=L.reduce((s,e)=>s|1n<<BigInt(e),0n);union|=used;inter&=used;
   let choices=adj[z].filter(([u,e])=>!L.includes(e));if(choices.length===1)ends.push(z);if(choices.length<1||choices.length>2)throw Error("state degree");
   for(let [y,e] of choices){if(y===0||adj[y].length!==3)throw Error("pivot");piv.add(y);let j=P.indexOf(y);q.push({P:[...P.slice(0,j+1),...P.slice(j+1).reverse()],L:[...L.slice(0,j),e,...L.slice(j+1).reverse()]})}
  }
  if(ends.length!==0&&ends.length!==2)throw Error("orbit path parity");
  let F=union&~inter,V=new Set(),fa=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++)if(F>>BigInt(i)&1n){let [a,b]=E[i];V.add(a);V.add(b);fa[a].push([b,i]);fa[b].push([a,i])}
  let T=[...V].filter(v=>adj[v].length===2),K=[...V].filter(v=>adj[v].length===3),Tset=new Set(T),Kset=new Set(K);
  if(K.length%2!==1||new Set(ends).size!==T.length||ends.some(v=>!Tset.has(v)))throw Error("terminal odd core");
  function components(vs){let left=new Set(vs),out=[];while(left.size){let s=left.values().next().value,P=[s];left.delete(s);for(let v of P)for(let [u] of fa[v])if(left.delete(u))P.push(u);out.push(P)}return out}
  if(components(K).length!==1)throw Error("K connectivity");
  let EK=0n;for(let i=0;i<E.length;i++)if(F>>BigInt(i)&1n&&E[i].every(v=>Kset.has(v)))EK|=1n<<BigInt(i);
  let covered=0n,checked=0;for(let {P,L} of q){let z=P.at(-1),used=L.reduce((s,e)=>s|1n<<BigInt(e),0n),omit=F&~used;for(let [y,e] of adj[z])if(!(used>>BigInt(e)&1n)){
   let M=omit&~(1n<<BigInt(e)),deg=Array(n).fill(0);if(M&~EK)throw Error("terminal in matching");
   for(let j=0;j<E.length;j++)if(M>>BigInt(j)&1n){let [u,v]=E[j];deg[u]++;deg[v]++}
   if(K.some(v=>deg[v]!==Number(v!==y)))throw Error("near perfect");covered|=M;checked++;
  }}if(covered!==EK)throw Error("coverage");
  let dK=K.map(v=>3-fa[v].filter(([u])=>Kset.has(u)).length),bK=dK.reduce((a,b)=>a+b,0),fixed=Array(n).fill(0);for(let i=0;i<E.length;i++)if(inter>>BigInt(i)&1n)for(let v of E[i])fixed[v]++;
  for(let v of V)if(fixed[v]!==adj[v].length-fa[v].length)throw Error("fixed degree");
  let bF=[...V].filter(v=>fixed[v]===1).length;if(!(bF&1))throw Error("fixed pairing");
  let expected=bF+(T.length===1&&fa[T[0]].length===2?2:0);if(bK!==expected)throw Error("defect relation");
  let tight=[];for(let mask=0;mask<1<<K.length;mask++){let A=K.filter((v,i)=>mask>>i&1),As=new Set(A),parts=components(K.filter(v=>!As.has(v))),odd=parts.filter(C=>C.length%2).length;
   if(odd>A.length+1)throw Error("matching bound");
   if(odd===A.length+1){if(odd!==parts.length||A.some(v=>piv.has(v)||fa[v].some(([u])=>As.has(u))))throw Error("tight set");tight.push({mask,A,parts})}
  }
  function perfect(vs){if(!vs.length)return true;let [a,...rest]=vs;return fa[a].some(([b])=>rest.includes(b)&&perfect(rest.filter(x=>x!==b)))}
  let maxT=0;for(let {mask,A,parts} of tight){if(tight.some(t=>t.mask!==mask&&(t.mask&mask)===mask))continue;maxT++;
   if(parts.some(C=>C.some(v=>!perfect(C.filter(x=>x!==v)))))throw Error("factor critical");
   let bA=A.reduce((s,v)=>s+dK[K.indexOf(v)],0),sum=0;for(let C of parts){let Cs=new Set(C),r=0;for(let v of C)r+=fa[v].filter(([u])=>Cs.has(u)).length;sum+=3*C.length-r-3}if(bK!==3+2*bA+sum)throw Error("tight defect identity");
  }
  return {k:T.length,bK,bF,states:seen.size,checked,tight:tight.length,maxT}
 }
 let R={};for(let n of [5,6,7,8,9,10]){
  let cases=[];for(let k=0;k<=2;k++)if((n-k)%2===0){let ts=[];for(let a=0;a<(1<<n);a++)if(!(a&1)&&a.toString(2).replace(/0/g,"").length===k)ts.push(a);
   for(let T of ts){let E=Array.from({length:n-1},(_,i)=>[i,i+1]),spare=[];for(let i=1;i<n;i++){let d=(T>>i&1)?2:3;for(let j=(i===n-1?1:2);j<d;j++)spare.push(i)}
    function rec(S){if(!S.length){cases.push(inspect(E,n));return}let a=S[0],used=new Set();for(let j=1;j<S.length;j++){let b=S[j];if(used.has(b)||b===a||E.some(([u,v])=>(u===a&&v===b)||(u===b&&v===a)))continue;used.add(b);E.push([a,b]);rec(S.filter((_,i)=>i!==0&&i!==j));E.pop()}}
    rec(spare)
   }
  }
  let totals={},byB={};for(let c of cases){let key=c.k;totals[key]??={graphs:0,states:0,matched:0,tight:0,maxT:0};let a=totals[key];a.graphs++;a.states+=c.states;a.matched+=c.checked;a.tight+=c.tight;a.maxT+=c.maxT;let k=c.k+":"+c.bK;byB[k]=(byB[k]||0)+1}R[n]={totals,byB}
 }return R
}
function randomSame239(){
 let seed=123456;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
 let checked=0,accepted=0,example=null;
 for(let n of [5,7,9,11])for(let k=0;k<1500;k++){
   let P=[0,...Array.from({length:n-1},(_,i)=>i+1)],ports=[0,n-1,1+rand(n-2)],E=Array.from({length:n-1},(_,i)=>[i,i+1]),stubs=[];for(let i=0;i<n;i++){let want=ports.includes(i)?2:3,deg=i===0||i===n-1?1:2;for(let j=deg;j<want;j++)stubs.push(i)}
   let good=true;while(stubs.length){let a=stubs.shift();let opts=stubs.map((b,i)=>[b,i]).filter(([b])=>b!==a&&!E.some(e=>e.includes(a)&&e.includes(b)));if(!opts.length){good=false;break}let [b,i]=opts[rand(opts.length)];stubs.splice(i,1);E.push([a,b])}if(!good)continue;
   let [x,u,v]=ports.sort((a,b)=>a-b),virtual=E.length,A=[...E,[u,v]],adj=Array.from({length:n},()=>[]);for(let i=0;i<A.length;i++)for(let j=0;j<2;j++)adj[A[i][j]].push([A[i][1-j],i]);
   if(P.at(-1)!==v)continue;
   let queue=[{P,L:Array.from({length:n-1},(_,i)=>i)}],seen=new Set(),mask=0n,inter=(1n<<BigInt(virtual))-1n,ends=[],invalid=false;
   for(let i=0;i<queue.length;i++){let {P,L}=queue[i],key=P.join(",")+"|"+L.join(",");if(seen.has(key))continue;seen.add(key);let z=P.at(-1),has=L.includes(virtual),M=L.reduce((a,b)=>b<virtual?a|1n<<BigInt(b):a,0n);mask|=M;inter&=M;
    if(!has&&z!==v){invalid=true;break}let options=adj[z].filter(([w,e])=>!L.includes(e));if(!has){options=options.filter(([w,e])=>e===virtual);ends.push(z)}for(let [y,e] of options){let j=P.indexOf(y);queue.push({P:[...P.slice(0,j+1),...P.slice(j+1).reverse()],L:[...L.slice(0,j),e,...L.slice(j+1).reverse()]})}
   }checked++;if(!invalid&&ends.length===2&&(mask&~inter)===((1n<<BigInt(virtual))-1n)){accepted++;if(!example)example={n,ports,E,states:seen.size}}
 }
 return {checked,accepted,example}
}
function shorePairs239(rows){
 function dyadic(n){return n>=4&&!(n&(n-1))}
 let reps=[{n:1,P:[0,0,0],menus:[[0],[0],[0]],name:"singleton"}];
 for(let [h,row] of rows.entries()){let [_,L,N,...M]=row.split(" ");N=+N;M=M.map(Number);let n=N-1,A=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>j).filter(j=>M[i+1]>>(j+1)&1)),P=A.map((l,i)=>l.length===2?i:-1).filter(x=>x>=0),menus=[];
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let lengths=new Set(),seen=new Set([P[i]]);function dfs(v,d){if(v===P[j]){lengths.add(d);return}for(let w of A[v])if(!seen.has(w)){seen.add(w);dfs(w,d+1);seen.delete(w)}}dfs(P[i],0);menus.push([...lengths].sort((a,b)=>a-b))}
  reps.push({n,P,menus,name:h})
 }
 const pairs=[[0,1],[0,2],[1,2]],perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
 function menu(R,u,v){return R.menus[pairs.findIndex(([a,b])=>a===Math.min(u,v)&&b===Math.max(u,v))]}
 let tested=0,fail=[],hist={},requirements=[];
 for(let K of reps)for(let x=0;x<3;x++){
   let c=[2,2,2];c[x]=1;
   let req=[];for(let [u,v] of pairs){let k=menu(K,u,v),s=c[u]+c[v];function safe(p){return k.every(d=>!dyadic(d+p+s))}
    let even=null,odd=null;for(let D=4;D<=1024;D*=2){if(even===null&&safe(D-2))even=D-2;if(odd===null&&safe(D-1))odd=D-1}
    req.push({pair:[u,v],even,odd:!safe(1)?odd:null,adjacentAllowed:safe(1)})
   }requirements.push({K:K.name,order:K.n,x,req});
   for(let Q of reps.slice(1))for(let P of perms){let found=null;for(let i=0;i<3&&!found;i++)for(let j=i+1;j<3&&!found;j++)for(let a of menu(K,i,j))for(let b of menu(Q,P[i],P[j]))if(dyadic(a+b+c[i]+c[j])){found=a+b+c[i]+c[j];break}
    tested++;if(!found)fail.push({K:K.name,Q:Q.name,x,P});else hist[found]=(hist[found]||0)+1;
   }
 }
 return {tested,fail,hist,requirements}
}

const rows=["G 4 4 14 13 11 7","G 8 8 162 69 26 148 44 81 162 73","G 8 8 162 13 138 22 104 81 176 69","G 8 8 138 37 138 21 104 82 176 69","G 8 8 146 13 74 22 41 208 164 97","G 8 8 138 69 26 21 44 208 162 97","G 16 16 34818 69 26 32788 44 208 162 352 1664 9472 2816 5121 26624 20992 45056 16393","G 16 16 32802 8197 26 148 44 81 416 328 704 3328 35328 5632 26624 20482 45056 17409","G 16 16 33026 69 26 8212 44 208 162 352 641 3328 35328 5632 26624 20488 45056 17409"];
function main(){return {compressed:routes239(rows),rooted:rooted239(),sameTerminalCountercontrol:randomSame239(),pairedShores:shorePairs239(rows)}}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(main(),null,2));
