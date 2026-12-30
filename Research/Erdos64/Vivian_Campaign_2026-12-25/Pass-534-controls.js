// Pass 534: small terminal-partition fixtures, actual tree savings, exact cut arithmetic.
let seed=534;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
const assert=(x,s)=>{if(!x)throw Error(s)};
function graph(n){return Array.from({length:n},()=>new Set())}
function add(g,a,b){g[a].add(b);g[b].add(a)}
let partition={fixtures:0,nonzeroMasks:0,packing:0,cover:0};
for(let it=0;it<1000;it++){
 let n=5+Math.floor(rnd()*5),g=graph(n),A=2+Math.floor(rnd()*(n-2)),phi=Array.from({length:n},(_,i)=>i<A?1+Math.floor(rnd()*3):0);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<.35)add(g,i,j);
 let masks=new Set();
 for(let a=0;a<A;a++){let used=1<<a;function dfs(v,mask,total){
  if(v!==a&&v<A){assert(total===phi[v]-phi[a],"telescoping");if(total!==0)masks.add(mask);return}
  for(let w of g[v])if(!(mask&(1<<w)))dfs(w,mask|(1<<w),total+phi[w]-phi[v])
 }dfs(a,used,0)}
 let E=[...masks],memo=new Map();
 function pack(used){if(memo.has(used))return memo.get(used);let b=0;for(let e of E)if(!(e&used))b=Math.max(b,1+pack(e|used));memo.set(used,b);return b}
 function pc(x){let n=0;while(x){x&=x-1;n++}return n}
 let nu=pack(0),cover=n,Q=0;
 for(let mask=0;mask<(1<<n);mask++)if(pc(mask)<cover&&E.every(e=>e&mask)){cover=pc(mask);Q=mask}
 assert(cover<=2*nu,"partition packing cover sample");
 // Verify that each surviving off-terminal component touches at most one color.
 let seen=new Set();
 for(let x=A;x<n;x++)if(!(Q&(1<<x))&&!seen.has(x)){let q=[x],colors=new Set();seen.add(x);
  for(let j=0;j<q.length;j++)for(let v of g[q[j]])if(!(Q&(1<<v))){if(v<A)colors.add(phi[v]);else if(!seen.has(v)){seen.add(v);q.push(v)}}
  assert(colors.size<=1,"one bin after cut");
 }
 partition.fixtures++;partition.nonzeroMasks+=E.length;partition.packing+=nu;partition.cover+=cover;
}
console.log(JSON.stringify(partition));
let trees=0;
for(let it=0;it<10000;it++){
 let n=3+Math.floor(rnd()*16),g=graph(n+3);
 for(let i=1;i<n;i++)add(g,i,Math.floor(rnd()*i));
 let leaves=[n,n+1,n+2];for(let a of leaves)add(g,a,Math.floor(rnd()*n));
 function path(a,b){let q=[a],prev=new Map([[a,null]]);for(let j=0;j<q.length;j++)for(let v of g[q[j]])if(!prev.has(v)){prev.set(v,q[j]);q.push(v)}
  let p=[];for(let v=b;v!==null;v=prev.get(v))p.push(v);return p.reverse()}
 let A=path(leaves[0],leaves[1]),B=path(leaves[1],leaves[2]),C=path(leaves[0],leaves[2]);
 let da=A.length-1,db=B.length-1,dc=C.length-1,
 sa=Math.floor(rnd()*20),sb=Math.floor(rnd()*20),span=da+sa+db+sb;
 assert(span-dc===sa+sb+da+db-dc&&span-dc>=2,"positive saving from third pendant foot");trees++;
}
console.log(JSON.stringify({trees}));
let params=0,buffers=0;
for(let i=0;i<5000;i++){
 let n=1+Math.floor(rnd()*100000),m=Math.max(1,Math.floor(rnd()*n)),Delta=1+Math.floor(rnd()*150),d=3*Delta+1,
 T=Math.ceil(64*d*n/m),S=Math.ceil(64*d*T);
 assert(T>=2&&S>=T,"valid scales");
 assert(d*T*(m+1)/S+2*d*n/T<=(m+1)/64+m/32+1e-8,"absorb cut fractions");
 assert(S/(Delta*Delta*n/m)<150000,"quadratic coefficient scaling");
 params++;
}
for(let it=0;it<5000;it++){
 let m=1+Math.floor(rnd()*4000),T=2+Math.floor(rnd()*100),S=T+Math.floor(rnd()*300),N=m+1,omitted=0;
 for(let i=0;i<N;i++)if(i%(S+T)>=S)omitted++;
 assert(omitted<=T*N/S+1e-8,"buffer count");
 buffers++;
}
console.log(JSON.stringify({params,buffers}));