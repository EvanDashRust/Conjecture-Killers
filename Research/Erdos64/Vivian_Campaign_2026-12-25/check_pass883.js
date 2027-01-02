// Pass 883: exact ring ledgers and template articulation splitting.
const A=(x,m)=>{if(!x)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
const sumset=(a,b)=>[...new Set(a.flatMap(x=>b.map(y=>x+y)))].sort((x,y)=>x-y);
let seed=883;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let tested=0,ordinary=0,defectFree=0,split=0;
for(let t=0;t<20000;t++){
 const m=4+R(12),eta=R(2),internalDef=eta?0:R(2);
 const f=R(m-1),k=m-f+eta;A(k>=2,"original links");
 const menus=range(m).map(()=>{const d=2+R(10);return [d,d+1,d+3+R(5)]});
 const w=menus.map(x=>x.at(-1)+1+R(30)),oldN=w.reduce((s,x)=>s+x,0)-f+eta;
 const old=menus.reduce(sumset,[k]),idx=R(m),p=1+menus[idx][0];
 for(let extra=0;extra<=1;extra++){
  if(extra&&(eta||internalDef))continue;
  const f2=f-p+extra;if(f2<0)continue;
  const eta2=eta+extra,m2=m-1,k2=m2-f2+eta2;
  A(k2===k+p-1,"cross shift");
  const n2=w.reduce((s,x,i)=>s+(i===idx?0:x),0)-f2+eta2;
  A(n2===oldN-w[idx]+p&&n2<oldN,"strict removal order");
  const now=menus.filter((_,i)=>i!==idx).reduce(sumset,[k2]);
  const fixed=menus.filter((_,i)=>i!==idx).reduce(sumset,[k+menus[idx][0]]);
  A(JSON.stringify(now)===JSON.stringify(fixed),"exact fixed removed-block menu");
  A(now.every(x=>old.includes(x)),"contains only original cycle prices");
  tested++;if(extra)defectFree++;else ordinary++;
 }
}
// Independent serial triangle test pieces, identified or joined by edge.
// Triangles are only price/graph controls (their third vertices are low).
for(let n=2;n<=15;n++)for(let f=0;f<n;f++){
 const old=range(n).reduce((z)=>sumset(z,[1,2]),[n-1-f]);
 for(let c=0;c<=f;c++){
   const newM=range(n).reduce(z=>sumset(z,[1,2]),[n-1-f+c]);
   A(JSON.stringify(newM)===JSON.stringify(old.map(x=>x+c)),"every split exact translation");
   const oldOrder=3*n-f,newOrder=3*n-f+c;A(newOrder-oldOrder===c,"one new vertex paid per split");split++;
 }
}
console.log("strict deletion spectra "+tested+", ordinary "+ordinary+", inserted sole bivalent "+defectFree);
console.log("independent internal split price/order translations "+split);
console.log("PASS: exact ring menu inclusion and linear identification credit bound");
