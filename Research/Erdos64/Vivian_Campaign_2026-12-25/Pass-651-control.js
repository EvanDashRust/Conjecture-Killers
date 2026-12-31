// Pass 651: elementary finite controls for four-bivalent window obstruction.
// Exhaustive finite span packing + all unresolved small cycle/chord supports.
// No external libraries. A forbidden cycle length is a power >=4 or in W.
function assert(x){if(!x)throw Error("assertion")}
function bad(l){if(l<4)return false;let D=2**Math.ceil(Math.log2(l));return l===D||3*l<2*D}
function spanBad(d){return d<4||bad(d+2)}
function maxSpan(n){
 let best=0,vis=0;
 function rec(A,start){vis++;best=Math.max(best,A.length);
  if(A.length+Math.ceil((n-start)/4)<=best)return;
  for(let j=start;j<n;j++)if(A.every(i=>!spanBad(j-i)))rec([...A,j],j+4)}
 rec([0],4);return [best,vis]
}
const span=[3,7,18,32].map(n=>[n,...maxSpan(n)]);
assert(span.find(x=>x[0]===32)[1]===4);
function cycleEdges(offset,m){return Array.from({length:m},(_,i)=>[offset+i,offset+(i+1)%m])}
const chord11=Array.from({length:11},(_,i)=>[i,(i+5)%11]);
function choose(A,k,fn,cur=[],start=0){
 if(!k){fn(cur);return}
 for(let i=start;i<=A.length-k;i++)choose(A,k-1,fn,[...cur,A[i]],i+1)
}
function deg(n,E){let d=Array(n).fill(0);for(const [u,v] of E){d[u]++;d[v]++}return d}
function forbidden(n,E){
 let adj=Array.from({length:n},()=>[]);
 for(const [u,v] of E){adj[u].push(v);adj[v].push(u)}
 for(let s=0;s<n;s++){
  function rec(v,mask,len){for(const u of adj[v]){
   if(u===s&&len>=3&&bad(len))return true;
   if(u>s&&!(mask>>u&1)&&rec(u,mask|(1<<u),len+1))return true
  }return false}
  if(rec(s,1<<s,1))return true;
 }return false;
}
function connected(n,E){let A=Array.from({length:n},()=>[]);for(const [u,v] of E){A[u].push(v);A[v].push(u)}
 let q=[0],s=new Set(q);for(let j=0;j<q.length;j++)for(const u of A[q[j]])if(!s.has(u)){q.push(u);s.add(u)}return s.size===n}
let results={};
function test(label,n,E,max=3){
 let d=deg(n,E);if(d.some(x=>x<2||x>max)||d.filter(x=>x===2).length!==4||!connected(n,E))return;
 let r=results[label]??=( {tested:0,survivors:0});r.tested++;if(!forbidden(n,E)){r.survivors++;if(!r.example)r.example=E}
}
// One 11-cycle + one outside vertex, degree 2 or 3.
for(let k of [2,3]){
 choose(chord11,k===2?3:2,C=>{
  choose(Array.from({length:11},(_,i)=>i),k,NN=>test("11+vertex_d"+k,12,[...cycleEdges(0,11),...C,...NN.map(i=>[i,11])]))
 })
}
// Spanning 11-cycle with one degree-4 site (four bivalents).
choose(chord11,4,C=>test("11_one_degree4",11,[...cycleEdges(0,11),...C],4));
// One 11-cycle + triangle. Cross pairs only at big distance 3.
choose(chord11,3,C=>{for(let i=0;i<11;i++)for(let j=i+1;j<11;j++)
 if(Math.min(j-i,11-(j-i))===3)
 for(let a=11;a<14;a++)for(let b=11;b<14;b++)if(a!==b)
 test("11+3",14,[...cycleEdges(0,11),...cycleEdges(11,3),...C,[i,a],[j,b]])});
// Arbitrary degree: the two extremal cycles of lengths 11 and 3
// may share t vertices. Every shared site has degree 4; all extra edges
// are a matching on the remaining sites.
for(let t=1;t<=3;t++){
 choose(Array.from({length:11},(_,i)=>i),t,shared=>{
  let tri=[...shared,...Array.from({length:3-t},(_,i)=>11+i)],n=14-t;
  const CE=[...cycleEdges(0,11),[tri[0],tri[1]],[tri[1],tri[2]],[tri[2],tri[0]]];
  if(new Set(CE.map(([a,b])=>Math.min(a,b)+":"+Math.max(a,b))).size!==CE.length)return;
  // Triangle edges that are themselves chords of the 11-cycle must have span five.
  for(const [a,b] of CE.slice(11))if(a<11&&b<11&&Math.min(Math.abs(a-b),11-Math.abs(a-b))!==5)return;
  let cand=chord11.filter(([a,b])=>!shared.includes(a)&&!shared.includes(b));
  for(let a=0;a<11;a++)if(!shared.includes(a))for(let b=11;b<n;b++)cand.push([a,b]);
  function matching(E,start,used){if(E.length===5-t){test("11+3_shared"+t,n,[...CE,...E],4);return}
   for(let j=start;j<cand.length;j++){let [a,b]=cand[j];if((used>>a&1)||(used>>b&1))continue;matching([...E,cand[j]],j+1,used|(1<<a)|(1<<b))}
  }matching([],0,0);
 })
}
// Two triangles connected by one edge.
test("3+3",6,[...cycleEdges(0,3),...cycleEdges(3,3),[0,3]]);
test("3+3_shared",5,[...cycleEdges(0,3),[0,3],[3,4],[4,0]],4);
// Small residual cases where any outside vertex attached to both ends of a triangle makes square.
choose([0,1,2],2,NN=>test("3+vertex",4,[...cycleEdges(0,3),...NN.map(i=>[i,3])]));
function chordCap(a,g){
 const m=g===1?4n*a-1n:4n*a+2n;
 if(g===2&&a===1n)return 0n;
 const W=(a+(g===1?13n:15n))/4n+1n;
 const T=a>=9n?(a-7n)/2n:0n;
 let q=T===0n?0n:4n*((T+31n)/32n);
 if(T<=3n&&T>0n)q=1n;
 if(T===7n)q=2n;
 const ordinary=m*q/W,long=2n*m/(a+3n);return ordinary+long;
}
let arithmetic=[];
for(let j=2;j<=48;j++){
 let D=1n<<BigInt(j),g=j%2===0?1:2,a=g===1?(D+2n)/6n:(D-2n)/6n;
 if(g===1&&a>=11n){let m=4n*a-1n,cap=chordCap(a,g);
  assert(2n*cap<m-4n-(m+1n)/4n);arithmetic.push(j)}
 if(g===2&&a>=1n){let m=4n*a+2n,cap=chordCap(a,g);assert(2n*cap<m-4n);arithmetic.push(j)}
}
console.log(JSON.stringify({span,results,arithmeticRows:arithmetic.length}));

