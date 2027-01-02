// Pass 984: actual root block and arm locality controls.
// Graphs are degree-valid fixtures, not dyadic-free or true minima.
const assert=(x,s)=>{if(!x)throw Error(s)};
function make(n,types){let E=[],N=n+1,x=n,q=0;const add=(a,b)=>E.push([a,b]);for(let i=0;i<n;i++)add(i,(i+1)%n);const slots=[];
 for(let w=1;w<n;w++){let t=types[w-1];if(t===0){add(x,w);slots.push({w,open:[],c:1});continue}
  let a=N++,b=N++,c=N++;if(t===1){let d=N++;for(const [i,j] of [[a,c],[a,d],[b,c],[b,d],[c,d]])add(i,j);add(x,a);add(w,b);slots.push({w,open:[a,b,c,d],c:1})}
  else{for(const [i,j] of [[a,b],[b,c],[c,a],[x,a],[x,b],[w,b],[w,c]])add(i,j);slots.push({w,open:[a,b,c],c:2})}}
 return {N,E,x,q,slots,C:[...Array(n).keys()]}}
function adj(N,E,omit=new Set()){let a=Array.from({length:N},()=>[]);for(const [i,j] of E)if(!omit.has(i)&&!omit.has(j)){a[i].push(j);a[j].push(i)}return a}
function comps(N,E,omit){const a=adj(N,E,omit),seen=new Set(omit),out=[];for(let s=0;s<N;s++){if(seen.has(s))continue;let S=new Set([s]),queue=[s];seen.add(s);for(let i=0;i<queue.length;i++)for(const u of a[queue[i]])if(!seen.has(u)){seen.add(u);S.add(u);queue.push(u)}out.push(S)}return out}
let fixtures=0,branches=0,deletions=0,locChecks=0;
for(let mask=0;mask<729;mask++){
 let t=[],z=mask;for(let i=0;i<6;i++){t.push(z%3);z=Math.floor(z/3)}while(t.length<14)t.push(t[t.length%6]);
 const {N,E,x,q,slots,C}=make(15,t),A=adj(N,E),G=adj(N,E,new Set([x]));
 assert(A[x].length>=14,'high hub');for(let v=0;v<N;v++)assert(v===q?A[v].length===2:A[v].length>=3,'full stars');
 assert(comps(N,E,new Set([x])).length===1,'H-x connected');
 for(let r of C){let cs=comps(N,E,new Set([x,r]));let side=cs.filter(s=>!s.has(q));if(r===q){assert(cs.length===1,'q not articulation');continue}
 assert(side.length<=1,'one rooted branch');
 if(side.length){branches++;let S=side[0],slot=slots.find(z=>z.w===r);assert(S.size===slot.open.length&&slot.open.every(w=>S.has(w)),'entire actual gate branch');let xInc=A[x].filter(v=>S.has(v)).length;assert(xInc<=2,'degree cap');let B=adj(N,E,S);assert(B[r].length===2&&B[x].length>=3&&B[q].length===2,'strict two-defect exterior');deletions++;
  for(const w of slot.open)for(const v of G[w])assert(S.has(v)||v===r,'no other exits');locChecks++}
 }
 // All C vertices remain connected after deleting any one, i.e. actual
 // two-connected root support; deleting any spoke preserves all of C.
 for(const r of C){let s=comps(N,E,new Set([x,r])).find(t=>t.has(r===0?1:0));assert(C.every(v=>v===r||s.has(v)),'root block');}
 for(const V of slots)if(V.open.length){let S=new Set(V.open);let h=comps(N,E,S);assert(h.length===1,'exterior connected');assert(C.every(v=>h[0].has(v)),'core preserved')}
 fixtures++;
}
console.log('High-hub degree-valid rooted fixtures: '+fixtures+'; genuine gate branches '+branches);
console.log('Exact exterior degree and root-block checks: '+deletions+'; exclusive support checks '+locChecks);
// Root branch with many x-incidences: the local q-free test has all
// ordinary sites full and at most its gate low, so a true minimum rejects it.
for(let k=3;k<=20;k++){
 const x=0,r=1,q=2,N=k+3,E=[];for(let i=0;i<k;i++){let v=i+3,u=(i+1)%k+3;E.push([v,u],[x,v])}E.push([r,3],[r,q]);let S=new Set([q]);let B=adj(N,E,S);assert(B[x].length>=3&&B[r].length===1,'large branch with leaf gate');S.add(r);B=adj(N,E,S);for(let v=0;v<N;v++)if(!S.has(v))assert(B[v].length>=3,'pruned branch full')
}
console.log('Large-incidence branch negative degree controls: 18');
console.log('All controls passed; no fixture represents a dyadic-free minimum.');
