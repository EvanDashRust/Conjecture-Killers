// Pass 599 independent finite bookkeeping controls (Node 22+).
"use strict";
const ok=(x,s)=>{if(!x)throw Error(s);};
let seed=5991234;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function components(adj,allowed){
 let unseen=new Set(allowed),cs=[];
 while(unseen.size){let a=unseen.values().next().value;unseen.delete(a);let p=[a];for(let i=0;i<p.length;i++)for(let v of adj[p[i]])if(unseen.delete(v))p.push(v);cs.push(p);}
 return cs;
}
function exposed(adj,R,marks){let s=0;for(let v of R)if(marks.has(v)||adj[v].size<3||[...adj[v]].some(w=>!R.has(w)))s++;return s;}
function twoGroups(cs,n){
 let A=[],B=[];
 if(cs.reduce((a,b)=>a+b.length,0)<n/3)return [cs.flat(),[]];
 let j=cs.findIndex(c=>c.length>=n/3);
 if(j>=0){A=cs[j];B=cs.filter((_,i)=>i!==j).flat();}
 else{for(let c of cs)if(A.length<n/3)A.push(...c);else B.push(...c);}
 ok(A.length<=2*n/3+1e-9&&B.length<=2*n/3+1e-9,"balanced grouping");
 return [A,B];
}
let peel={trials:0,steps:0,checks:0,components:0,groupings:0};
for(let trial=0;trial<6000;trial++){
 const n=4+rand(100),adj=Array.from({length:n},()=>new Set());
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(10)<2){adj[i].add(j);adj[j].add(i);}
 const V=new Set(Array.from({length:n},(_,i)=>i).filter(i=>rand(6)!==0));
 if(V.size<4)continue;
 const marks=new Set([...V].filter(()=>rand(12)===0)),h=exposed(adj,V,marks);
 let R=new Set(V),Z=new Set(),parts=[],z=0;
 while(R.size>2*V.size/3){
   let order=[...R],size=1+rand(Math.floor(R.size/2)),A=new Set();
   while(A.size<size)A.add(order.splice(rand(order.length),1)[0]);
   let B=new Set();for(let u of A)for(let v of adj[u])if(R.has(v)&&!A.has(v))B.add(v);
   for(let v of A)R.delete(v);for(let v of B)Z.add(v);z+=B.size;
   ok(exposed(adj,R,marks)<=h+z,"new exposure charge");ok(Z.size<=z,"separator count");
   parts.push(A);peel.steps++;peel.checks+=2;
 }
 parts.push(R);
 let owner=new Map();parts.forEach((p,i)=>p.forEach(v=>owner.set(v,i)));
 let remain=[...V].filter(v=>!Z.has(v)),cs=components(adj,remain);
 for(let c of cs){ok(c.every(v=>owner.get(v)===owner.get(c[0])),"old piece crossing");ok(c.length<=2*V.size/3+1e-9,"balanced component");}
 twoGroups(cs,V.size);peel.components+=cs.length;peel.groupings++;peel.trials++;
}
// Construct a tree of genuine overlapping induced vertex sets with marked
// separators. Edges are allowed only when the ends occur together in a leaf.
let tree={trials:0,nodes:0,vertices:0,edges:0,bags:0,weightedCuts:0,boundaryChecks:0};
for(let trial=0;trial<1500;trial++){
 const depth=2+rand(5);let nv=0;
 function newNodes(k){return Array.from({length:k},()=>nv++);}
 function build(d,shared){
   if(!d){let own=newNodes(1+rand(8)),V=new Set([...own,...shared]);tree.nodes++;return {V,Z:new Set(),own,children:[]};}
   const Z=new Set(newNodes(1+rand(3)));
   // A true ancestor label may survive in both children, or in just one.
   let sa=[],sb=[];for(let u of shared){const x=rand(3);if(x!==2)sa.push(u);if(x!==1)sb.push(u);}
   let a=build(d-1,[...sa,...Z]),b=build(d-1,[...sb,...Z]);
   let V=new Set([...a.V,...b.V]);ok([...a.V].filter(v=>b.V.has(v)).every(v=>Z.has(v)||shared.includes(v)),"only shared marks overlap");
   tree.nodes++;return {V,Z,own:[],children:[a,b]};
 }
 // For the decomposition proof child intersection must equal the current
 // separator, so include any inherited shared vertices that are passed to
 // both children in the current actual separator as well.
 let root=build(depth,[]);
 function normalize(t){
   if(!t.children.length)return;
   for(let v of t.children[0].V)if(t.children[1].V.has(v))t.Z.add(v);
   t.children.forEach(normalize);
 }
 normalize(root);
 let adj=Array.from({length:nv},()=>new Set()),leaves=[],allZ=new Set();
 function connect(t,anc){
   if(!t.children.length){let v=[...t.V];for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++)if(rand(4)===0){adj[v[i]].add(v[j]);adj[v[j]].add(v[i]);}
     leaves.push({V:t.V,bag:new Set([...t.V,...anc])});return;
   }
   for(let v of t.Z)allZ.add(v);
   t.children.forEach(c=>connect(c,[...anc,...t.Z]));
 }
 connect(root,[]);
 let interval=new Map();
 for(let k=0;k<leaves.length;k++)for(let v of leaves[k].bag){if(!interval.has(v))interval.set(v,[k,k]);else {let r=interval.get(v);ok(r[1]===k-1||r[1]===k,"contiguous vertex interval");r[1]=k;}}
 ok(interval.size===nv,"all vertices");
 for(let v=0;v<nv;v++)for(let w of adj[v])if(v<w){let a=interval.get(v),b=interval.get(w);ok(Math.max(a[0],b[0])<=Math.min(a[1],b[1]),"edge in bag");tree.edges++;}
 let partition=new Set(),sumBoundary=0;
 for(let leaf of leaves){let U=[...leaf.V].filter(v=>!allZ.has(v)),S=new Set(U),bd=new Set();
   for(let v of U){ok(!partition.has(v),"disjoint interiors");partition.add(v);for(let w of adj[v])if(!S.has(w))bd.add(w);}
   ok([...bd].every(v=>allZ.has(v)&&leaf.V.has(v)),"actual boundary located in same leaf");sumBoundary+=bd.size;tree.boundaryChecks++;
 }
 ok(partition.size+allZ.size===nv,"all unremoved vertices covered");
 ok(sumBoundary<=leaves.reduce((a,b)=>a+[...b.V].filter(v=>allZ.has(v)).length,0),"boundary multiplicity");
 // Arbitrary weights, including concentrated demand; assign each vertex to its first bag.
 let weights=Array.from({length:nv},()=>rand(20)),bucket=Array(leaves.length).fill(0),W=weights.reduce((a,b)=>a+b,0);
 for(let [v,r]of interval)bucket[r[0]]+=weights[v];
 let t=0,prefix=0;while(t+1<bucket.length&&prefix+bucket[t]<W/2){prefix+=bucket[t];t++;}
 let rem=Array.from({length:nv},(_,i)=>i).filter(v=>!leaves[t].bag.has(v));
 for(let c of components(adj,rem))ok(c.reduce((a,v)=>a+weights[v],0)<=W/2+1e-9,"weighted median separator");
 tree.trials++;tree.vertices+=nv;tree.bags+=leaves.length;tree.weightedCuts++;
}
let arithmetic=0;
for(let j=0;j<15000;j++){
 let C=1+rand(100000),gamma=0.001,delta=gamma/(8*(1+Math.log(2*(C+1))/Math.log(4/3)));
 let x=delta*Math.log(2*(C+1))/Math.log(4/3);
 ok(delta<=gamma/8&&x<=gamma/8,"recursive exponent");arithmetic++;
}
let recurrence=0;
for(let j=0;j<3000;j++){
 let n=100+rand(100000),P=1+rand(Math.floor(n/10)+1),a0=1+rand(50),z=0,removed=0;
 while(removed<n/3){let a=1+rand(Math.floor((n-removed)/2));let B=Math.min(n,Math.floor(a0*(P+z)*a/n));z+=B;removed+=a;ok(Math.log((P+z)/P)<=a0*removed/n+1e-10,"discrete Gronwall");recurrence++;}
}
console.log(JSON.stringify({peel,tree,arithmetic,recurrence},null,2));
