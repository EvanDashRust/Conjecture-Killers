// Pass 458 finite geometry controls: node Pass-458-controls.js
// Synthetic rail, hub, and path systems. Projection order hypotheses are not tested.
let seed=4582026;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)}
function ok(v,s){if(!v)throw Error(s)}
function range(a,b){let q=[];let d=a<=b?1:-1;for(let x=a;;x+=d){q.push("r"+x);if(x===b)return q}}
const R={imageCases:0,collisions:0,stabbingChecks:0,duplicateBaseOpenings:0,wedgeSystems:0,wedges:0,cleanCubicSites:0,separatorRestorations:0,armFamilies:0,independentBranches:0};
for(let t=0;t<3500;t++){
 const L=5+rnd(150),h=1+rnd(8),O=[];let id=0;
 for(let i=0;i<L;i++) {
   if(rnd(3)===0)O.push({i,e:1,y:"h"+rnd(h),id:id++});
   for(let c=0;c<rnd(4);c++)if(rnd(3)===0)O.push({i,e:2,y:"h"+rnd(h),id:id++});
 }
 const by=new Map();for(const a of O.filter(x=>x.e===2)){if(!by.has(a.i))by.set(a.i,[]);by.get(a.i).push(a)}
 const bad=new Set([...by].filter(([i,a])=>a.length>1).map(([i])=>i));
 function arm(a){return [a.y,...(a.e===2?["c"+a.id]:[]),"r"+a.i]}
 function opening(a,b){let p=arm(a),middle=range(a.i,b.i);p.push(...middle.slice(1),...arm(b).reverse().slice(1));const len=p.length-1;ok(new Set(p.slice(1,-1)).size===p.length-2,"private opening interior");ok(p.slice(1,-1).every(v=>!v.startsWith("h")),"hubs only ends");return len}
 for(const i of bad){const [a,b]=by.get(i);ok(opening(a,b)===4,"duplicate base");R.duplicateBaseOpenings++}
 const A=O.filter(a=>a.e===1||!bad.has(a.i));const maps=new Map(),spans=[];
 for(const a of A)for(const x of [a.i+a.e,a.i-a.e+8]){
   for(const b of maps.get(x)||[]){ok(a.id!==b.id,"distinct resource");let len=opening(a,b);ok([2,4,8].includes(len),"power opening");spans.push([Math.min(a.i,b.i),Math.max(a.i,b.i)]);R.collisions++}
   if(!maps.has(x))maps.set(x,[]);maps.get(x).push(a);
 }
 spans.sort((a,b)=>a[1]-b[1]);let X=[],last=-1;for(const [a,b] of spans)if(a>last){X.push(b);last=b}
 for(const [a,b] of spans)ok(X.some(x=>a<=x&&x<=b),"collision stabbing");
 const removed=A.filter(a=>X.includes(a.i)).length;ok(removed<=2*X.length,"two offers per base");
 const cuts=[-1,...X,L];let sum=0;
 for(let j=0;j<cuts.length-1;j++){let u=cuts[j]+1,v=cuts[j+1]-1;if(u>v)continue;let q=A.filter(a=>u<=a.i&&a.i<=v),images=q.flatMap(a=>[a.i+a.e,a.i-a.e+8]);ok(new Set(images).size===images.length,"collision-free segment");ok(images.length<=v-u+1+8,"image capacity");sum+=q.length}
 ok(sum+removed===A.length&&A.length<=L/2+6*X.length+4,"aggregate image count");
 R.imageCases++;R.stabbingChecks++;
}
function reach(A,V,S){const seen=new Set(),Q=S.filter(v=>V.has(v));for(let i=0;i<Q.length;i++){let v=Q[i];if(seen.has(v))continue;seen.add(v);for(const w of A[v])if(V.has(w)&&!seen.has(w))Q.push(w)}return seen}
function shortest(A,V,S,T){const Q=S.filter(v=>V.has(v)),p=new Map(Q.map(v=>[v,null]));for(let i=0;i<Q.length;i++){let v=Q[i];if(T.has(v)){let path=[v];while(p.get(v)!==null){v=p.get(v);path.push(v)}return path.reverse()}for(const w of A[v])if(V.has(w)&&!p.has(w)){p.set(w,v);Q.push(w)}}return null}
for(let t=0;t<2500;t++){
 let L=3+rnd(7),n=L+6+rnd(9),h=1+rnd(4),N=n+h,A=Array.from({length:N},()=>new Set());
 function add(u,v){if(u!==v){A[u].add(v);A[v].add(u)}}
 for(let i=1;i<L;i++)add(i-1,i);
 // All physical R sites reachable from the rail; cubic targets mixed with arbitrary extra stars.
 for(let v=L;v<n;v++)add(v,rnd(v));
 for(let i=0;i<2*n;i++)add(rnd(n),rnd(n));
 for(let v=0;v<n;v++)if(rnd(2)===0)add(v,n+rnd(h));
 const I=Array.from({length:L},(_,i)=>i),Y=new Set(Array.from({length:h},(_,i)=>n+i)),V=new Set(Array.from({length:n},(_,i)=>i));
 const marks=new Set(Array.from({length:rnd(3)},()=>rnd(n)));
 const C=[...V].filter(v=>v>=L&&!marks.has(v)&&A[v].size===3&&[...A[v]].filter(w=>Y.has(w)).length===1&&[...A[v]].every(w=>w>=L));
 const CS=new Set(C),used=new Set(),W=[];
 for(const v of V){const nei=[...A[v]].filter(w=>CS.has(w)&&!used.has(w));if(!used.has(v)&&nei.length>=2){let [a,b]=nei;W.push([a,v,b]);used.add(a);used.add(v);used.add(b)}}
 const y=v=>[...A[v]].find(w=>Y.has(w));
 for(const [a,v,b] of W){const p=[y(a),a,v,b,y(b)];ok(new Set(p.slice(1,-1)).size===3,"private wedge");for(let j=1;j<p.length;j++)ok(A[p[j-1]].has(p[j]),"wedge edge");R.wedges++}
 const U=new Set([...used,...marks]),clean=C.filter(v=>!U.has(v)&&![...A[v]].some(w=>U.has(w)));
 const seen=new Set();for(const v of clean)for(const w of A[v])if(!Y.has(w)){ok(!seen.has(w)&&w>=L&&!U.has(w),"unique spare neighbor");seen.add(w)}
 R.cleanCubicSites+=clean.length;R.wedgeSystems++;
 // Random separator candidates. Restore marks and X; keep the component of I.
 const target=new Set(clean);
 for(let trial=0;trial<15;trial++){
   let X=new Set([...V].filter(()=>rnd(4)===0)),V0=new Set([...V].filter(v=>!X.has(v))),U0=reach(A,V0,I);
   if([...target].some(v=>U0.has(v)))continue;
   const W0=new Set([...U0,...X,...marks,...I]),H=reach(A,W0,I);
   ok(I.every(v=>H.has(v)),"literal rail restored");
   for(const v of H)if(!X.has(v)&&!marks.has(v)){
      ok(!target.has(v),"no surviving unmarked clean target");
      for(const w of A[v])if(!H.has(w))ok(Y.has(w),"only original omitted hubs");
   }
   R.separatorRestorations++;
 }
 // Greedy disjoint, shortest remaining arms, then independent spare-tip conflict thinning.
 let available=new Set(V),paths=[];
 while(true){const p=shortest(A,available,I,target);if(!p)break;paths.push(p);for(const v of p)available.delete(v)}
 if(paths.length){R.armFamilies++;const owner=new Map();paths.forEach((p,i)=>p.forEach(v=>owner.set(v,i)));const adj=paths.map(()=>new Set()),tips=[];
   paths.forEach((p,i)=>{const c=p[p.length-1],pre=p[p.length-2],s=[...A[c]].find(w=>!Y.has(w)&&w!==pre);ok(s!==undefined&&!p.includes(s),"own spare off route");tips.push(s);const j=owner.get(s);if(j!==undefined){adj[i].add(j);adj[j].add(i)}});
   const S=new Set(paths.map((_,i)=>i)),stack=[];while(S.size){const i=[...S].find(i=>[...adj[i]].filter(j=>S.has(j)).length<=2);ok(i!==undefined,"two-degenerate outdegree-one conflict");S.delete(i);stack.push(i)}
   const color=Array(paths.length).fill(-1);for(const i of stack.reverse()){const usedColor=new Set([...adj[i]].filter(j=>color[j]>=0).map(j=>color[j]));color[i]=[0,1,2].find(c=>!usedColor.has(c))}
   const counts=[0,0,0];for(const c of color)counts[c]++;const b=counts.indexOf(Math.max(...counts));let selected=paths.filter((p,i)=>color[i]===b).flat(),ends=tips.filter((s,i)=>color[i]===b);
   ok(ends.length>=paths.length/3&&new Set(ends).size===ends.length&&ends.every(v=>!selected.includes(v)),"independent spare branches");R.independentBranches+=ends.length;
 }
}
R.note="Tests are synthetic geometry and combinatorial controls, not an exhaustive extremal proof or Lean verification.";
console.log(JSON.stringify(R,null,2));
