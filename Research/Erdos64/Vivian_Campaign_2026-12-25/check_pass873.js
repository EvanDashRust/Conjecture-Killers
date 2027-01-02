// Pass 873 finite interface controls. Run: node check_pass873.js
// No external dependencies; the fixtures are not claimed to be true minima.
const assert = (x,m)=>{if(!x)throw Error(m)};
const power=n=>n>=4&&(n&(n-1))===0;
function partitions(a,s){
 if(!a.length)return [[]];
 const ret=[];
 function choose(i,left,b){
   if(!left){const used=new Set(b), rest=a.slice(1).filter(x=>!used.has(x));
     for(const p of partitions(rest,s))ret.push([[a[0],...b],...p]);return;}
   for(let j=i;j<=a.length-left;j++)choose(j+1,left-1,[...b,a[j]]);
 }
 choose(1,s-1,[]);return ret;
}
const range=n=>Array.from({length:n},(_,i)=>i);
const key=(a,b)=>a<b?a+":"+b:b+":"+a;
let S=873;function rnd(n){S=(Math.imul(S,1664525)+1013904223)>>>0;return S%n}
function makeArms(k,menus){
 let n=k+1,e=[];const hub=k;
 for(let x=0;x<k;x++)for(const p of menus[x]){
  let v=x;for(let j=1;j<p;j++){e.push([v,n]);v=n++}e.push([v,hub]);
 }
 return {n,e};
}
function dyadicCycles(n,e,fn=()=>{}){
 const adj=Array.from({length:n},()=>[]);
 e.forEach(([a,b],id)=>{assert(a!==b,"loop");adj[a].push([b,id]);adj[b].push([a,id])});
 let count=0;
 for(let a=0;a<n;a++){
  const seen=new Set([a]), verts=[a], path=[];
  function dfs(v){
   for(const [w,id] of adj[v]){
    if(w===a){
      if(verts.length>=3&&verts[1]<verts.at(-1)&&power(verts.length)){count++;fn([...path,id]);}
    }else if(w>a&&!seen.has(w)){
      seen.add(w);verts.push(w);path.push(id);dfs(w);path.pop();verts.pop();seen.delete(w);
    }
   }
  }
  dfs(a);
 }
 return count;
}
function closure(base,k,part,mask){
 const map=range(base.n), additions=[];
 part.forEach((g,i)=>{
  if((mask>>i)&1){for(let j=0;j<g.length-(g.length===2?1:0);j++)additions.push([g[j],g[(j+1)%g.length]]);}
  else for(const x of g)map[x]=g[0];
 });
 const e=base.e.map(([a,b])=>[map[a],map[b]]).concat(additions);
 assert(new Set(e.map(([a,b])=>key(a,b))).size===e.length,"parallel");
 return e;
}
function proper(menus,x,y){return menus[x].flatMap(a=>menus[y].map(b=>a+b))}
let mixed=0,dy=0,armcases=0;
const options=[[2,3],[3,3],[2,5],[4,5],[3,6],[5,5],[4,7],[6,7]];
for(const [k,s,trials] of [[2,2,18],[4,2,20],[6,2,20],[3,3,20],[6,3,16],[9,3,3]]){
 for(let t=0;t<trials;t++){
  const menus=range(k).map(()=>options[rnd(options.length)]);
  const base=makeArms(k,menus);
  assert(!dyadicCycles(base.n,base.e),"old dyadic");
  armcases++;
  for(const part of partitions(range(k),s))for(let mask=0;mask<(1<<part.length);mask++){
   let expected=false;
   part.forEach((g,i)=>{
    for(let j=0;j<g.length;j++)for(let z=j+1;z<g.length;z++){
     const shifts=(mask>>i)&1?(s===2?[1]:[1,2]):[0];
     if(proper(menus,g[j],g[z]).some(p=>shifts.some(h=>power(p+h))))expected=true;
    }
   });
   const got=dyadicCycles(base.n,closure(base,k,part,mask))>0;
   assert(got===expected,"mixed single-excursion prediction");mixed++;dy+=Number(got);
  }
 }
}
let blockers=0,graphs=0;
for(const k of [2,4,6]){
 const edges=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)edges.push([i,j]);
 const index=new Map(edges.map(([a,b],i)=>[key(a,b),i]));
 const masks=partitions(range(k),2).map(p=>p.reduce((m,[a,b])=>m|(1<<index.get(key(a,b))),0));
 for(let m=0;m<(1<<edges.length);m++){
  graphs++;if(!masks.every(p=>p&m))continue;blockers++;
  const d=range(k).map(()=>0);let cnt=0;
  edges.forEach(([a,b],i)=>{if(m>>i&1){d[a]++;d[b]++;cnt++}});
  assert(Math.max(...d)>=k/2&&cnt>=k-1,"matching blocker lower bound");
 }
}
let tripleControls=0,tripleBlockers=0;
for(let t=0;t<6000;t++){
 const k=6,A=new Set(),B=new Set();
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){if(rnd(7)<rnd(7))A.add(key(i,j));if(rnd(7)<rnd(7))B.add(key(i,j))}
 const robust=g=>{let a=false,b=false;for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++){a||=A.has(key(g[i],g[j]));b||=B.has(key(g[i],g[j]))}return a&&b};
 let count=0;for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)for(let l=j+1;l<k;l++)count+=Number(robust([i,j,l]));
 if(partitions(range(k),3).every(p=>p.some(robust))){
  tripleBlockers++;assert(count>=(k-1)*(k-2)/2,"robust triple count");
  const da=range(k).map(()=>0),db=range(k).map(()=>0);
  let overlap=0;
  for(const x of A){const [i,j]=x.split(":").map(Number);da[i]++;da[j]++;if(B.has(x))overlap++}
  for(const x of B){const [i,j]=x.split(":").map(Number);db[i]++;db[j]++}
  assert((k-2)*overlap+da.reduce((v,d,i)=>v+d*db[i],0)>=count,"overlap wedge bill");
 }
 tripleControls++;
}
let patternCases=0,patternMatchings=0,patterns=0;
function df(n){let a=1;for(let x=n;x>0;x-=2)a*=x;return a;}
for(const k of [4,6,8])for(let trial=0;trial<30;trial++){
 // Independent physical path owners (not full-star and not presumed connected).
 let n=k,e=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)if(rnd(5)<2){
   const p=2+rnd(5);let v=i;for(let z=1;z<p;z++){e.push([v,n]);v=n++}e.push([v,j]);
 }
 if(dyadicCycles(n,e))continue;patternCases++;
 const all=partitions(range(k),2), seen=new Map(), bad=[];
 for(const p of all){
   const additions=p.map(([a,b])=>[a,b]),keys=additions.map(([a,b])=>key(a,b));
   const num=dyadicCycles(n,e.concat(additions),ids=>{
      const r=ids.filter(id=>id>=e.length).map(id=>keys[id-e.length]).sort();
      assert(r.length>0,"old cycle");seen.set(r.join(","),r);
   });
   bad.push(num>0);patternMatchings++;
 }
 let union=0,bill=0;
 for(const r of seen.values()){bill+=df(k-2*r.length-1);patterns++}
 all.forEach((p,i)=>{
   const keys=new Set(p.map(([a,b])=>key(a,b)));
   const got=[...seen.values()].some(r=>r.every(x=>keys.has(x)));
   assert(got===bad[i],"exact matching pattern cover");union+=Number(got);
 });
 assert(bill>=union,"counting bound");
}
console.log("hub fixtures "+armcases+", mixed closures "+mixed+", dyadic-positive "+dy);
console.log("matching blocker graphs "+graphs+", blockers "+blockers);
console.log("triple controls "+tripleControls+", blockers "+tripleBlockers);
console.log("general physical pattern fixtures "+patternCases+", matching closures "+patternMatchings+", recorded patterns "+patterns);
console.log("PASS: all mixed-closure, overlap and matching-cover controls");
