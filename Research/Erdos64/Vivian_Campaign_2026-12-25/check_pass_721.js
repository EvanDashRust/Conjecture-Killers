// Pass 721: geometry of three genuine length-eight projection banks.
let seed=721;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(x,s){if(!x)throw Error(s);}
function adj(n,es){let g=Array.from({length:n},()=>new Set());for(let[u,v]of es){g[u].add(v);g[v].add(u);}return g;}
function isPath(G,P){return new Set(P).size===P.length&&P.slice(1).every((v,i)=>G[P[i]].has(v));}
let bankChecks=[0,0,0],vertices=0,duplicates=0,equal=0,arith=0;
for(let ty=0;ty<3;ty++)for(let j=0;j<100;j++){
 let h=4+rng(20),n=h,es=[],routes=[],q=2+rng(20);
 for(let i=0;i<q;i++){
  let x=rng(h),y=rng(h);
  // Label x then seven private actual internal sites then label y.
  let P=[x];for(let z=0;z<7;z++)P.push(n++);P.push(y);
  for(let j=1;j<P.length;j++)es.push([P[j-1],P[j]]);
  // Extra real matched links for bank 1's P3 and bank 2's mates.
  if(ty===0){ // x-T0-G0-a-middle-c-T1-T1-y, plus a to first T1 mate.
    es.push([P[3],P[7]]);
  }else if(ty===1){ // x-Tmate-T-p-left-recipient-p-T-Tmate-y
    let a=n++,c=n++;es.push([P[1],a],[P[7],c]);
  }else{ // x-Tpair-P-G0-T0-G0-P-Tpair-y
    let a=n++,c=n++;es.push([P[1],a],[P[7],c]);
  }
  routes.push(P);bankChecks[ty]++;
 }
 let G=adj(n,es),used=new Set(),pairs=new Map();
 for(let P of routes){
  ck(P.length===9,'power eight route');
  for(let j=1;j<P.length;j++)ck(G[P[j-1]].has(P[j]),'actual edge');
  for(let v of P.slice(1,-1)){ck(v>=h&&!used.has(v),'private true interiors');used.add(v);vertices++;}
  if(P[0]===P[8]){ck(isPath(G,P.slice(0,-1))&&G[P[7]].has(P[0]),'same label forms octagon');equal++;continue;}
  ck(isPath(G,P),'different labels real route');let key=[P[0],P[8]].sort((a,b)=>a-b).join(',');
  if(pairs.has(key)){let Q=pairs.get(key);if(Q[0]!==P[8])Q=[...Q].reverse();let C=[...P.slice(0,-1),...Q.slice(0,-1)];ck(C.length===16&&isPath(G,C)&&G[C.at(-1)].has(C[0]),'duplicate forms real length sixteen cycle');duplicates++;}
  else pairs.set(key,P);
 }
}
for(let j=0;j<5000;j++){
 let b=1+rng(100),p=rng(20000),t0=rng(10000),y=p+rng(10000),X=y+rng(10000),u=p+y+t0+rng(47*b);
 let B=7*X+9*y+5*t0-9*u+820*b,C=21*X-y-3*t0-11*u+1141*b;
 if(B<0||C<0)continue;
 ck(148*X>=82*u-8165*b,'combined exact density inequality');let l=rng(3*b+1),e=u+(X-2*l)/2;ck(e>=189*u/148-31*b-1e-7,'final edge density law');arith++;
}
console.log(JSON.stringify({bankChecks,vertices,duplicates,equal,arith}));
