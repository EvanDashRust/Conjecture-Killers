/* Pass 333 independent arithmetic / physical ring controls.
   Run: node Pass333Control.js. No imports of collaborator code. */
"use strict";
const assert=(x,msg)=>{if(!x)throw Error(msg||"assertion failed")};
let seed=3330528;
const rnd=n=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
const uniq=a=>[...new Set(a)].sort((a,b)=>a-b);
const sum=(a,b)=>uniq(a.flatMap(x=>b.map(y=>x+y)));
const power=n=>n>=4&&Number.isInteger(Math.log2(n));
const hit=(s,c)=>s.some(x=>power(x+c));
const excess=s=>{let a=s[0],m=-Infinity;for(let i=0;i<s.length;i++){if(i&&s[i]!==s[i-1]+1)a=s[i];m=Math.max(m,s[i]-2*a)}return m};
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const bodyTest=s=>s.at(-1)>=2*s[0]+2&&s.some((x,i)=>i&&x===s[i-1]+1)&&(s.includes(1)||hit(s,1))&&hit(s,2)&&(s.includes(2)||hit(s,0));
function graph(n,E){let adj=Array.from({length:n},()=>[]);for(let [x,y] of E){assert(x!==y&&!adj[x].includes(y),"nonsimple construction");adj[x].push(y);adj[y].push(x)}return adj}
function paths(g,a,b){let out=[];function dfs(x,seen,len){if(x===b){out.push(len);return}for(let y of g[x])if(!seen.has(y)){seen.add(y);dfs(y,seen,len+1);seen.delete(y)}}dfs(a,new Set([a]),0);return uniq(out)}
function cycles(g){let out=[];for(let a=0;a<g.length;a++){function dfs(x,seen,len,first){for(let y of g[x])if(y===a){if(len>=2&&first<x)out.push(len+1)}else if(y>a&&!seen.has(y)){seen.add(y);dfs(y,seen,len+1,first<0?y:first);seen.delete(y)}}dfs(a,new Set([a]),0,-1)}return {set:uniq(out),count:out.length}}
function randomPiece(){let n=3+rnd(3),E=[];for(let i=1;i<n;i++)E.push([i-1,i]);for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(rnd(5)===0)E.push([i,j]);let a=0,b=n-1;if(rnd(3)===0)b=1;let g=graph(n,E);return {n,E,a,b,L:paths(g,a,b),cyc:cycles(g).set}}
function ring(pieces,c){
  const h=pieces.length;assert(h>=2&&0<=c&&c<=h+1);
  if(h===2&&c===0&&pieces.every(p=>p.L.includes(1)))return null;
  let N=pieces.reduce((s,p)=>s+p.n,0),offs=[],z=0;for(let p of pieces){offs.push(z);z+=p.n}
  let parent=Array.from({length:N+1},(_,i)=>i);
  function find(i){while(parent[i]!==i){i=parent[i]}return i}
  function merge(a,b){a=find(a);b=find(b);assert(a!==b);parent[b]=a}
  let E=[];for(let i=0;i<h;i++)for(let [x,y] of pieces[i].E)E.push([offs[i]+x,offs[i]+y]);
  for(let i=0;i<h;i++){let x=offs[i]+pieces[i].b,j=(i+1)%h,y=offs[j]+pieces[j].a;
    if(c===h+1&&i===0){E.push([x,N],[N,y])}
    else if(i<Math.min(c,h))E.push([x,y]);else merge(x,y);
  }
  const total=N+(c===h+1?1:0);
  let roots=uniq(Array.from({length:total},(_,i)=>find(i)));
  let id=new Map(roots.map((v,i)=>[v,i]));
  let g=graph(roots.length,E.map(([x,y])=>[id.get(find(x)),id.get(find(y))]));
  assert(roots.length===pieces.reduce((s,p)=>s+p.n-1,0)+c,"ring order");
  let S=pieces.reduce((s,p)=>sum(s,p.L),[0]);
  let expected=uniq(pieces.flatMap(p=>p.cyc).concat(S.map(x=>x+c)));
  let actual=cycles(g);assert(eq(expected,actual.set),"physical ring menu");return actual.count;
}
let phys=0,pc=0,skips=0;
for(let i=0;i<350;i++){let h=2+rnd(3),P=Array.from({length:h},randomPiece);for(let c=0;c<=h+1;c++){let n=ring(P,c);if(n===null)skips++;else{phys++;pc+=n}}}
function ringTest(M){
  let S=M.reduce((s,a)=>sum(s,a),[0]),h=M.length;
  for(let c=0;c<=h+1;c++)if(!(h===2&&c===0&&M.every(a=>a.includes(1)))&&!hit(S,c))return false;return true;
}
function compatible(F,K){function walk(M,j){if(M.length>=2&&!ringTest(M))return false;if(M.length===K)return true;for(let i=j;i<F.length;i++)if(!walk(M.concat([F[i]]),i))return false;return true}return walk([],0)}
function orderedCompatible(F,K){function walk(M){if(M.length>=2&&!ringTest(M))return false;if(M.length===K)return true;return F.every(a=>walk(M.concat([a])))}return walk([])}
let compatChecks=0,compatPass=0;
for(let i=0;i<250;i++){let C=[];for(let j=0;j<1+rnd(4);j++){let d=1+rnd(12),b=2*d+2+rnd(18),L=uniq([d,b,d+1,...Array.from({length:4+rnd(7)},()=>d+rnd(b-d+1))]);C.push(L)}let K=2+rnd(3);for(let m=0;m<1<<C.length;m++){let F=C.filter((_,j)=>m>>j&1),x=compatible(F,K),y=orderedCompatible(F,K);assert(x===y,"multiset vs ordered");compatChecks++;compatPass+=x}}
let rankChecks=0,subsetChecks=0,globalChecks=0;
for(let i=0;i<1500;i++){
  let k=2+rnd(9),u=rnd(k),p=Array.from({length:k},()=>3+rnd(26)),w=p.map(x=>x+rnd(30));
  let n=1+u+w.reduce((a,b)=>a+b,0);
  let order=w.map((x,j)=>({x,j})).sort((a,b)=>a.x-b.x);
  for(let j=0;j<k;j++){let h=k-j;for(let r=2;r<=h;r++)for(let c=0;c<=Math.min(r+1,3);c++){assert(r*order[j].x+c<=n+2,"repeat rank budget");rankChecks++}}
  let m=1+rnd((1<<k)-1),I=w.filter((_,j)=>m>>j&1),outside=p.filter((_,j)=>!(m>>j&1)).reduce((a,b)=>a+b,0),h=I.length;
  if(h>=2)for(let c=0;c<=Math.min(h+1,u+outside+3);c++){assert(I.reduce((a,b)=>a+b,0)+c<=n+2,"local subset budget");subsetChecks++}
  let K=2+rnd(5),a=2*K+1+rnd(20),bodyNonports=w.map(x=>x-1),parent=a+bodyNonports.reduce((x,y)=>x+y,0)+rnd(20);
  for(let h=2;h<=Math.min(K,k);h++)for(let c=0;c<=h+1;c++){assert(bodyNonports.slice(0,h).reduce((x,y)=>x+y,0)+h+c<=parent,"global subset budget");globalChecks++}
}
const A=[6,7,8,16,17,18], B=[16,17,18,19,20,21,25,31,33,36,41,43,47,52,57,62,64,65];
assert(bodyTest(A)&&bodyTest(B));assert(compatible([A],2)&&compatible([B],2)&&!compatible([A,B],2));
function singletonClosure(L,J,den=10){
 let s=L,rows=[];
 for(let k=1;k<=100;k++){
   let p=k*(L.at(-1)+1)+1,e=excess(s)-(k+1),complete=s.length===s.at(-1)-s[0]+1;
   assert(p<=J||den*e>=p,"singleton closure");
   rows.push({k,min:s[0],max:s.at(-1),size:s.length,p,e,complete});
   if(complete&&den*e>=p&&den*(L.at(-1)-2*L[0]-1)>=(L.at(-1)+1)){
      assert(s.at(-1)-s[0]>=L.at(-1)-L[0],"absorb all future L");
      return rows;
   }
   s=sum(s,L);
 }
 throw Error("not proved");
}
let aRows=singletonClosure(A,77),bRows=singletonClosure(B,77),S=sum(A,B);
assert(!hit(S,2)&&[0,1,3].every(c=>hit(S,c)));
assert(S.at(-1)+3===86&&excess(S)-3===-18);
let L=[6,14,18,31,32,34,39],LS=sum(L,L);
assert(bodyTest(L)&&!hit(LS,3)&&[0,1,2].every(c=>hit(LS,c)));
assert(LS.at(-1)>41&&10*excess(LS)<LS.at(-1));
let control=[6,7,8,14,15,16], CS=sum(control,control);
assert(bodyTest(control)&&CS.at(-1)===32&&excess(CS)===-8);
let rr=control,ringRows=[];
for(let h=2;h<=4;h++){rr=sum(rr,control);assert(ringTest(Array.from({length:h},()=>control)));ringRows.push({h,min:rr[0],max:rr.at(-1),size:rr.length})}
assert(rr.length===rr.at(-1)-rr[0]+1&&rr.at(-1)-2*rr[0]>=5&&control.at(-1)-2*control[0]>=1);
const receipt={physical:{fixtures:350,verifiedRings:phys,simpleCycles:pc,excludedDuplicatedUnit:skips},compatibility:{catalogues:250,subsetsCompared:compatChecks,compatible:compatPass},orderBudget:{cases:1500,rankChecks,subsetChecks,globalChecks},strictRelaxation:{A,B,J:77,delta:"1/10",K:2,aRows,bRows,mixed:{S,missingRingCost:2,slotMax:86,intervalExcess:-18}},localRankExample:{L,J:41,delta:"1/10",missingRingCost:3,badRepeatMax:LS.at(-1),bestExcess:excess(LS)},remainingObstruction:{control,J:18,delta:"1/10",badRepeatMax:32,bestExcess:excess(CS),ringRows,allLargerRings:"full interval [6h,16h], c<=h+1"}};
console.log(JSON.stringify(receipt,null,2));