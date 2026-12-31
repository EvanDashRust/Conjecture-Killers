// Weighted core, leaf-side path exclusions and projection grouping ledger.
// Synthetic graphs are not presumed to obey the minimum or dyadic denial.
let s=596637;function rnd(n){s=(Math.imul(s,1664525)+1013904223)>>>0;return s%n;}function ck(x,m){if(!x)throw Error(m);}
let trials=1000,sets=0,weightedPaths=0,modules=0,groups=0,repeatedPower=0;
for(let tr=0;tr<trials;tr++){
 let h=1+rnd(6),n0=5+rnd(20),n=h+n0,A=Array.from({length:n},()=>new Set()),K=new Set(Array.from({length:h},(_,i)=>i)),core=Array.from({length:n0},(_,i)=>h+i),W=new Map(core.map(z=>[z,[z]])),list=[];
 function vertex(){let v=n++;A.push(new Set());return v;}function add(u,v){if(u!==v){A[u].add(v);A[v].add(u);}}
 for(let i=1;i<n0;i++)add(core[i-1],core[i]);for(let j=0;j<40;j++)add(core[rnd(n0)],core[rnd(n0)]);
 for(let j=0,m=6+rnd(30);j<m;j++){
  let z=core[rnd(n0)],x=rnd(h),p=2**(1+rnd(3)),u=x,path=[x];
  for(let l=1;l<p;l++){let y=vertex();W.get(z).push(y);add(u,y);u=y;path.push(y);}
  path.push(z);add(u,z);list.push({h:x,z,p,unit:1+rnd(8),path});modules++;
 }
 for(let j=0;j<30;j++){
  let S=new Set(core.filter(()=>rnd(3)!==0)),closure=new Set([...S].flatMap(z=>W.get(z))),bd=new Set(),bc=new Set();
  for(let x of closure)for(let v of A[x])if(!K.has(v)&&!closure.has(v))bd.add(v);
  for(let x of S)for(let v of A[x])if(core.includes(v)&&!S.has(v))bc.add(v);
  ck([...bd].every(v=>bc.has(v))&&bc.size===bd.size,"weighted boundary mismatch");sets++;
 }
 const used=new Map(),G=new Map();for(let U of list){
  let key=[U.h,U.z,U.p].join(",");
  if(used.has(key)){let q=used.get(key);ck(q.path.slice(1,-1).every(v=>!U.path.includes(v)),"nonprivate");repeatedPower++;}
  else used.set(key,U);
  let k=[U.h,U.unit].join(",");if(!G.has(k))G.set(k,new Set());G.get(k).add(U.z);
 }
 // Distinct pairs after retaining a single witness per power class.
 let clean=[...used.values()],best=new Map(),multiplicity=new Map();
 for(let U of clean){let a=[U.h,U.z].join(",");multiplicity.set(a,(multiplicity.get(a)||0)+1);let b=[U.h,U.unit].join(",");if(!best.has(b))best.set(b,new Set());best.get(b).add(U.z);}
 ck([...multiplicity.values()].every(x=>x<=3),"power class grouping");
 ck(Math.max(...[...best.values()].map(x=>x.size))*h*8*3>=clean.length,"joint grouping");groups+=best.size;
 // A simple path between core vertices cannot enter a leaf component and
 // return to its only joint; sample actual simple paths.
 for(let j=0;j<10;j++){
  let a=core[rnd(n0)],b=core[rnd(n0)];if(a===b)continue;let p=[a],seen=new Set(p);
  function dfs(v){if(v===b)return p.slice();for(let u of A[v])if(!K.has(u)&&!seen.has(u)){seen.add(u);p.push(u);let q=dfs(u);if(q)return q;p.pop();seen.delete(u);}return null;}
  let path=dfs(a);ck(path&&path.every(v=>core.includes(v)),"leaf revisit");weightedPaths++;
 }
}
const t=45; // exponent comparisons when n>=t^45
let exponents={K:28,otherMarks:30.25,damageThreshold:45-5-0.5,dirtyProduct:45-5-0.5+4+0.25,cycleSupply:45-0.25,sideCount:45-6-0.5,mixedTargetCount:45-35-0.5-0.25};
ck(exponents.otherMarks<exponents.damageThreshold&&exponents.dirtyProduct<exponents.cycleSupply&&exponents.mixedTargetCount>0,"exponent slack");
console.log(JSON.stringify({trials,sets,weightedPaths,modules,groups,repeatedPower,exponents}));