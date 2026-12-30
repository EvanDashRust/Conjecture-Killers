// Pass 524: synthetic near-return geometry, parity and robust row controls.
let seed=52430;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(v,s){if(!v)throw Error(s)}
let stats={sectorFixtures:0,turns:0,evenTurns:0,fullTurns:0,pathVertices:0,discardedShortening:0,cyclePriceProfiles:0,pureParityProfiles:0,rowProfiles:0,rowNonzeroWitnesses:0};
// Construct a shortening witness using the reserve argument.
function chooseReductions(p,L,target){
 let unit=p.map((x,i)=>x.delta===1?i:-1).filter(i=>i>=0),r,odd=-1,z=0,step;
 if(unit.length>=L){r=unit.slice(0,L);step=1}
 else{
  odd=p.findIndex(x=>x.b%2||(x.b-x.delta)%2);
  r=p.map((x,i)=>x.delta===2&&i!==odd?i:-1).filter(i=>i>=0).slice(0,L);step=2;
  ok(r.length===L,"reserve supply");if(odd>=0)z=p[odd].b%2?p[odd].b:p[odd].b-p[odd].delta;
 }
 let a=r.reduce((s,i)=>s+p[i].b-p[i].delta,0),hi=a+L*step,lo=a;
 if(odd>=0)lo=a+z;
 let reserved=new Set(r);if(odd>=0)reserved.add(odd);
 let rest=p.map((x,i)=>!reserved.has(i)?i:-1).filter(i=>i>=0),
 sum=rest.reduce((s,i)=>s+p[i].b,0),out=Array(p.length).fill(0);
 ok(target>=lo&&target<=hi+sum,"target not covered");
 // Backtrack intervals; if there is no odd menu target uses even parity.
 for(let j=rest.length-1;j>=0;j--){let i=rest[j];sum-=p[i].b;if(target>hi+sum){out[i]=p[i].b;target-=p[i].b}}
 ok(target>=lo&&target<=hi,"backtrack");
 if(odd>=0&&(target-a)%2!==0){out[odd]=z;target-=z}
 let k=(target-a)/step;ok(Number.isInteger(k)&&k>=0&&k<=L,"reserve count");
 for(let j=0;j<r.length;j++){let i=r[j];out[i]=p[i].b-p[i].delta+(j<k?p[i].delta:0)}
 return out
}
// Physical rim, disjoint return arcs, sector, and explicit simple turn route.
for(let t=0;t<100;t++){
 let L=7+R(4),rho=0.2,P=Math.ceil(128*(L*L+L+1)/rho),n=P+R(Math.max(1,Math.floor(rho*P/16))),w=Math.floor(rho*P/16);
 let pure=t%3===0,ret=[],T=0,uid=n;
 for(let a=0;a+6<n;a+=7){let d=6,p=pure?2:2+R(2),delta=pure?2:1+R(2);if(p+delta>d)p=d-delta;let b=d-p;
  // Two alternative actual paths on private interior sites.
  function path(k){let q=[a];for(let j=1;j<k;j++)q.push(uid++);q.push(a+d);return q}
  ret.push({a,d,b,delta,p,short:path(p),long:path(p+delta)});T+=b
 }
 ok(T>=rho*n,"rich supply");
 let start=R(n),inSector=v=>(v-start+n)%n<w;
 let rest=ret.filter(x=>!Array.from({length:x.d+1},(_,i)=>x.a+i).some(inSector)),Tp=rest.reduce((s,x)=>s+x.b,0);
 ok(T-Tp<=w+2*L&&rest.length>=2*L,"sector loss");
 let p1=R(w),p2=R(w);if(p1===p2)p2=(p2+1)%w;if(pure&&(p1-p2)%2!==0)p2=p2+1<w?p2+1:p2-1;if(p1===p2)p2=p2+2<w?p2+2:p2-2;
 if(p2<p1)[p1,p2]=[p2,p1];ok(p1>=0&&p2<w&&p1<p2&&(!pure||(p2-p1)%2===0),"sector tips");
 let x=(start+p1)%n,y=(start+p2)%n,lo=Math.ceil((1-3*rho/4)*P),hi=Math.floor((1-rho/4)*P),want=lo+R(hi-lo+1);
 if(pure&&want%2!==n%2)want+=want<hi?1:-1;
 let delta=p2-p1,target=n-delta-want,red=chooseReductions(rest,L,target);
 ok(red.reduce((s,v)=>s+v,0)===target,"shortening total");
 let by=new Map();for(let i=0;i<rest.length;i++)by.set(rest[i].a,[rest[i],red[i]]);
 let v=y,path=[v],actualEdges=new Set(),edge=(a,b)=>a<b?a+","+b:b+","+a;
 for(let i=0;i<n;i++)actualEdges.add(edge(i,(i+1)%n));
 for(let r of ret)for(let p of [r.short,r.long])for(let j=1;j<p.length;j++)actualEdges.add(edge(p[j-1],p[j]));
 while(v!==x){let item=by.get(v);if(item&&item[1]){
  let [r,z]=item,p=z===r.b?r.short:r.long;ok(z===r.b||z===r.b-r.delta,"local menu");
  path.push(...p.slice(1));v=p.at(-1)
 }else{v=(v+1)%n;path.push(v)}if(path.length>n+1)throw Error("rim traversal")}
 ok(path.length===want+1&&new Set(path).size===path.length,"actual turn length/simple");
 for(let i=1;i<path.length;i++)ok(actualEdges.has(edge(path[i-1],path[i])),"missing turn edge");
 stats.sectorFixtures++;stats.turns++;if(pure)stats.evenTurns++;else stats.fullTurns++;stats.pathVertices+=path.length;stats.discardedShortening+=T-Tp;
}
// Sum turn intervals on actual dyadic quotient lengths. Every seam chosen in inner window.
for(let trial=0;trial<1800;trial++){
 let k=4<<R(4),lo=50+R(30),hi=lo+8+R(15),D=128,sParity=R(2),xor=R(2),p0=R(2),lists=[],need=D*k;
 for(let j=0;j<k;j++){
  let parity=p0^(xor*(j%2)),full=trial%3===0&&j===0,s=D-(lo+2+R(hi-lo-3));if(s%2!==sParity)s+=(D-s-1>=lo+2)?1:-1;
  ok(D-s>=lo+2&&D-s<=hi-2,"seam price margin");need-=s;
  let a=[];for(let p=lo;p<=hi;p++)if(full||p%2===parity)a.push(p);lists.push(a)
 }
 let have=1n;for(let list of lists){let q=0n;for(let x of list)q|=have<<BigInt(x);have=q}
 ok(((have>>BigInt(need))&1n)===1n,"dyadic price parity sum");stats.cyclePriceProfiles++;if(trial%3!==0)stats.pureParityProfiles++
}
// Binary row/cell polynomial test with bad pairs. No physical fixture asserted here.
for(let trial=0;trial<2000;trial++){
 let k=3+R(5),r=2+R(4),rows=Array.from({length:r},()=>[]),cell=[];
 // Force each cell to have 3 or 4 candidate incidences.
 for(let c=0;c<k;c++)for(let j=0,d=3+R(2);j<d;j++){rows[R(r)].push(cell.length);cell.push(c)}
 rows=rows.filter(a=>a.length);let e=cell.length,dim=e-rows.length;if(dim>16)continue;
 let bad=[];for(let a of rows)for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)if(R(17)===0)bad.push([a[i],a[j]]);
 if(dim<=2*k-2+2*bad.length)continue;let free=R(k),found=false;
 for(let z=1;z<(1<<dim);z++){
  let sel=Array(e).fill(0),at=0;
  for(let a of rows){let p=0;for(let i=0;i<a.length-1;i++){let v=(z>>at++)&1;sel[a[i]]=v;p^=v}sel[a.at(-1)]=p}
  if(bad.some(([a,b])=>sel[a]&&sel[b]))continue;
  let degree=Array(k).fill(0);for(let i=0;i<e;i++)degree[cell[i]]+=sel[i];
  // Polynomial factor not zero: 1+d+choose(d,2) odd. Guarantees not degree1/2.
  if(degree.some((d,c)=>c!==free&&(1+d+d*(d-1)/2)%2===0))continue;
  ok(degree.every((d,c)=>c===free||d===0||d>=3),"cell lower degree");found=true;break
 }
 ok(found,"polynomial witness absent");stats.rowProfiles++;stats.rowNonzeroWitnesses++
}
console.log(JSON.stringify(stats));console.log("All synthetic actual-turn, parity and incomplete-row polynomial controls passed. No dyadic-free fixture, cell supply or unrestricted theorem claimed.");