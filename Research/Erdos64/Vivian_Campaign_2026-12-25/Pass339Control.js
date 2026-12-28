// Pass 339: exact integer dyadic-theta and admissible-tree controls.
// Run with node. Pure logical interval controls, not physical graph witnesses.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const ispow=x=>x>=2 && Number.isInteger(Math.log2(x));
function misses(l,u){for(let d=4;d<=u;d*=2)if(d>=l)return false;return true}
const powers=[2,4,8,16,32,64,128,256];
let theta={pairTests:0,accepted:0,distinct:0,equal:0,smallK:0,tripleTests:0,triples:0,mixedTriples:0};
for(let l=1;l<=128;l++)for(let k=0;k<=128;k++){
 const ds=powers.filter(d=>d>=l+k+2);
 const valid=(d,e)=>misses(d+e+2-2*l,2*(d+e-2*l)-2-2*k);
 for(let i=0;i<ds.length;i++)for(let j=i;j<ds.length;j++){
  let d=ds[i],e=ds[j];theta.pairTests++;if(!valid(d,e))continue;theta.accepted++;
  if(d<e){theta.distinct++;assert(2*l<=d&&d<=2*l+k,"distinct shared power");}
  else {theta.equal++;assert(d<=2*l+k,"same-scale overlap");}
  if(k<=1){theta.smallK++;if(d<e)assert(d===2*l,"half smaller");else assert(ispow(d-l),"same scale dyadic remainder");}
 }
 for(let i=0;i<ds.length;i++)for(let j=i;j<ds.length;j++)for(let z=j;z<ds.length;z++){
   const d=ds[i],e=ds[j],f=ds[z];theta.tripleTests++;
   if(!valid(d,e)||!valid(d,f)||!valid(e,f))continue;
   theta.triples++;
   assert(!(d<e&&e<f)&&!(d<e&&e===f),"multiple large outliers");
   if(d!==f)theta.mixedTriples++;
 }
}
let stats={inputs:0,accepted:0,roots:0,paths:0,chords:0,heavyChords:0,overlapPairs:0,mixedOverlaps:0,multipleExitClasses:0,singleHeavyPairs:0};
const edge=(u,v,l=1,a=-1)=>({u,v,l,U:2*l+a,a});
const treePlaceholder=p=>new Set([...p.values()].flat());
const check=(n,edges,required=false)=>{
 stats.inputs++;
 const adj=Array.from({length:n},()=>[]);
 edges.forEach((e,i)=>{adj[e.u].push([e.v,i]);adj[e.v].push([e.u,i]);});
 const cycles=[];
 for(let r=0;r<n;r++){
  const dfs=(v,seen,L,U,nv)=>{
   for(const [w,i] of adj[v]){
    const e=edges[i];
    if(w===r&&nv>=3){if(!misses(L+e.l,U+e.U))return false;cycles.push([L+e.l,U+e.U]);}
    else if(w>r&&!(seen&(1<<w))){if(!dfs(w,seen|(1<<w),L+e.l,U+e.U,nv+1))return false;}
   }return true;
  };if(!dfs(r,1<<r,0,0,1)){assert(!required,"fixture dyadic");return;}
 }
 stats.accepted++;
 for(let r=0;r<n;r++){
  stats.roots++;const paths=new Map([[r,[]]]),verts=new Map([[r,[r]]]);
  const todo=[r];
  while(todo.length){const v=todo.pop(),p=paths.get(v),vs=verts.get(v);
   for(const [w,i] of adj[v]){
    if(p.at(-1)===i||(p.length&&edges[p.at(-1)].a<0&&edges[i].a<0))continue;
    assert(!vs.includes(w),"nonbacktracking repeat");
    assert(!paths.has(w),"admissible uniqueness");
    paths.set(w,[...p,i]);verts.set(w,[...vs,w]);todo.push(w);
   }
  }
  stats.paths+=paths.size;
   // Bridge thresholds and outside-label separation (no restored-marker assumption).
   for(const threshold of [2,3]){
    const component=new Map();let cnt=0;
    for(const u of paths.keys())if(!component.has(u)){
      component.set(u,cnt);const stack=[u];while(stack.length){const x=stack.pop();for(const [v,i] of adj[x])if(paths.has(v)&&edges[i].a<threshold&&!component.has(v)){component.set(v,cnt);stack.push(v)}}cnt++;
    }
    assert(cnt===1+[...treePlaceholder(paths)].filter(i=>edges[i].a>=threshold).length,"expensive bridges");
    for(let v=0;v<n;v++)if(!paths.has(v)){
      const labels=new Set();for(const [w,i] of adj[v])if(paths.has(w)){assert(edges[i].a===-1,"heavy exterior edge");labels.add(component.get(w));}
      assert(labels.size<=(threshold===3?1:2),"outside labels");
    }
   }
  const tree=new Set([...paths.values()].flat()),ch=[];
  for(let i=0;i<edges.length;i++){
   const e=edges[i];if(tree.has(i)||!paths.has(e.u)||!paths.has(e.v))continue;
   assert(e.a===-1,"heavy chord");
   const p=paths.get(e.u),q=paths.get(e.v);let j=0;while(j<p.length&&j<q.length&&p[j]===q[j])j++;
   const arms=[p.slice(j),q.slice(j)];
   for(const arm of arms){assert(arm.length>0&&arm.length%2===1,"arm parity");arm.forEach((x,z)=>assert(edges[x].a===(z%2===0?-1:1),"strict alternation"));}
   const ids=arms.flat(),D=ids.reduce((s,x)=>s+edges[x].l,0);assert(ispow(D),"tight tree price");
   stats.chords++;const h=ids.filter(x=>edges[x].a>0);if(h.length)stats.heavyChords++;
   ch.push({i,D,ids,arms,first:arms.map(a=>a[0]).sort((a,b)=>a-b).join("/"),h});
  }
  for(let i=0;i<ch.length;i++)for(let j=i+1;j<ch.length;j++){
   const p=ch[i],q=ch[j],I=p.ids.filter(x=>q.ids.includes(x));
   if(!I.length)continue;stats.overlapPairs++;
   let l=I.reduce((s,x)=>s+edges[x].l,0),k=I.reduce((s,x)=>s+edges[x].a,0);
   assert(k===0||k===1,"shared signed margin");
   if(p.D!==q.D){stats.mixedOverlaps++;assert(2*l===Math.min(p.D,q.D),"mixed tree overlap");}
   else assert(ispow(p.D-l),"same tree remainder");
   if(p.first===q.first){stats.multipleExitClasses++;assert(k===0,"same exit overlap");
    for(const a of p.arms){const b=q.arms.find(b=>b[0]===a[0]);let z=0;while(z<a.length&&z<b.length&&a[z]===b[z])z++;
     assert(z<a.length&&z<b.length&&edges[a[z-1]].a===1,"matching / heavy fork");}
   }
   if(p.h.length===1&&q.h.length===1&&p.h[0]===q.h[0]){
    stats.singleHeavyPairs++;assert(p.D===q.D&&I.length===2,"single-heavy shared edge plus bare");
   }
  }
 }
};
check(7,[edge(0,1,5,1),edge(0,2),edge(2,3),edge(3,4),edge(4,1),edge(2,5),edge(5,6),edge(6,1)],true);
check(9,[edge(0,1),edge(0,2),edge(1,3,6,1),edge(2,4,6,1),edge(3,5),edge(3,6),edge(4,7),edge(4,8),edge(5,7),edge(6,8)],true);
let fixture=[edge(0,1),edge(0,2),edge(1,3,3,1),edge(2,4,3,1)];let next=5;
for(let l of [2,10]){const ends=[];for(let v of [3,4]){fixture.push(edge(v,next),edge(next,next+1,l,1),edge(next+1,next+2));ends.push(next+2);next+=3;}fixture.push(edge(...ends));}
check(next,fixture,true);
let seed=641339;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let z=0;z<9000;z++){
 const n=5+rand(8),e=[],seen=new Set();
 const add=(u,v)=>{if(u>v)[u,v]=[v,u];if(u===v||seen.has(u+":"+v))return;seen.add(u+":"+v);const heavy=rand(5)===0;e.push(heavy?edge(u,v,2+rand(10),1+rand(3)):edge(u,v));};
 for(let i=1;i<n;i++)add(i,rand(i));
 for(let j=0,k=rand(7);j<k;j++)add(rand(n),rand(n));
 check(n,e);
}
assert(stats.multipleExitClasses>0&&stats.singleHeavyPairs>0,"targeted cases");
console.log(JSON.stringify({theta,stats},null,2));
