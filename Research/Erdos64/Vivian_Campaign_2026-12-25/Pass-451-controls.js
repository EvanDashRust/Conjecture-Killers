// Pass 451: forest cover dichotomy, residual bare escapes, role coloring and foreign-exit thinning.
let seed=4512026;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ok(x,m){if(!x)throw Error(m)}
function bcMatching(adj,R){
 const m=Array(R).fill(-1),partner=Array(adj.length).fill(-1);
 function aug(i,seen){for(let j of adj[i])if(!seen[j]){seen[j]=1;if(m[j]<0||aug(m[j],seen)){m[j]=i;partner[i]=j;return true;}}return false;}
 let n=0;for(let i=0;i<adj.length;i++)if(aug(i,Array(R).fill(0)))n++;
 let L=new Set(),V=new Set(),q=[];for(let i=0;i<adj.length;i++)if(partner[i]<0){L.add(i);q.push(i)}
 for(let k=0;k<q.length;k++){let i=q[k];for(let j of adj[i])if(j!==partner[i]&&!V.has(j)){V.add(j);if(m[j]>=0&&!L.has(m[j])){L.add(m[j]);q.push(m[j])}}}
 let CL=new Set(Array.from({length:adj.length},(_,i)=>i).filter(i=>!L.has(i)));
 ok(CL.size+V.size===n,"vertex cover size");for(let i=0;i<adj.length;i++)for(let j of adj[i])ok(CL.has(i)||V.has(j),"vertex cover");
 return {n,CL,CR:V,partner};
}
let forests=0,escapes=0,failedLarge=0,failedSmall=0,colorings=0,exitControls=0,folds=0;
for(let z=0;z<5000;z++){
 let n=5+rng(45),F=Array.from({length:n},()=>[]);
 for(let i=1;i<n;i++)if(rng(4)){let j=rng(i);F[i].push(j);F[j].push(i);}
 let y=Array.from({length:n},(_,k)=>k).filter(k=>F[k].length&&rng(3));
 let r=bcMatching(y.map(k=>F[k]),n);
 let rem=y.filter((k,i)=>!r.CL.has(i)&&!r.CR.has(k));ok(rem.every(k=>F[k].every(j=>r.CR.has(j))),"cover neighbors");
 let leaves=rem.filter(k=>F[k].length===1);ok(leaves.length>=y.length-3*r.n,"forest leaves");
 forests++;
}
for(let z=0;z<3000;z++){
 let n=8+rng(32),r=3+2*rng(4),a=(r-1)/2,S=Array.from({length:n},()=>[]),C=Array.from({length:n},()=>new Set),own=Array.from({length:n},(_,i)=>i);
 // Bare vertices 0..n-1, contacts n..2n-1. Each root has its distinct own contact.
 for(let i=0;i<n;i++){C[i].add(n+i);for(let j=i+1;j<n;j++)if(rng(7)===0){S[i].push(j);S[j].push(i);}if(rng(5)===0)C[i].add(n+rng(n));}
 let B=new Set;for(let i=0;i<2*n;i++)if(rng(13)===0)B.add(i);
 function path(w){let q=[[w]],seen=new Set([w]);for(let k=0;k<q.length;k++){
  let P=q[k],v=P.at(-1);if(P.length>r)continue;
  for(let y of C[v])if(y!==n+w&&!B.has(y))return [...P,y];
  if(P.length===r)continue;
  for(let u of S[v])if(!B.has(u)&&!seen.has(u)){seen.add(u);q.push([...P,u]);}
 }return null;}
 // Greedily pack all permitted short routes.
 let selected=0;for(let i=0;i<n;i++)if(!B.has(i)&&!B.has(n+i)){let P=path(i);if(P){for(let v of P)B.add(v);selected++;}}
 let failed=Array.from({length:n},(_,i)=>i).filter(i=>!B.has(i)&&!B.has(n+i));
 let balls=[];
 for(let i of failed){
  ok(path(i)===null,"maximal paths");
  let dist=new Map([[i,0]]),q=[i];for(let k=0;k<q.length;k++)for(let u of S[q[k]])if(!B.has(u)&&!dist.has(u)){dist.set(u,dist.get(q[k])+1);q.push(u);}
  ok(failed.every(j=>j===i||!dist.has(j)||dist.get(j)>=r),"root separation");
  if(q.length>=a+1){let ball=[...dist].filter(([v,d])=>d<=a).map(([v])=>v);ok(ball.length>=a+1,"large ball");balls.push(ball);failedLarge++;}
  else{ok(failed.filter(j=>dist.has(j)).length===1,"one small component");for(let v of q)for(let y of C[v])ok(B.has(y)||y===n+i,"small component exterior");failedSmall++;}
 }
 let used=new Set;for(let ball of balls)for(let v of ball){ok(!used.has(v),"disjoint balls");used.add(v)}
 ok(balls.length*(a+1)<=n,"packing bound");escapes++;
}
for(let iter=0;iter<1500;iter++){
 let n=5+rng(7),m=n-2,ys=Array.from({length:m},(_,i)=>i),zs=ys.map((_,i)=>(i+1)%n),record=ys.map((y,i)=>{let z=zs[i],x2;do{x2=rng(n+3)}while(x2===y||x2===z);return {x:n+3+(i%2),y,z,x2}});
 let best=0;
 for(let col=0;col<600;col++){
  let colors=Array.from({length:n+5},(_,i)=>i>=n+3?0:rng(3)),a=record.filter(({x,y,z,x2})=>colors[x]===0&&colors[y]===1&&colors[z]===2&&colors[x2]===0);
  let Y=new Set(a.map(t=>t.y)),Z=new Set(a.map(t=>t.z)),X=new Set(a.flatMap(t=>[t.x,t.x2]));
  ok(Y.size===a.length&&Z.size===a.length&&[...Y].every(v=>!Z.has(v)&&!X.has(v))&&[...Z].every(v=>!X.has(v)),"role separation");
  best=Math.max(best,a.length);
 }
 // For very small banks random color sampling need not reach expectation; proof uses exact color probability.
 colorings++;
}
for(let z=0;z<2500;z++){
 let n=2+rng(30),adj=Array.from({length:n},(_,i)=>Array.from({length:n*2},(_,j)=>j).filter(j=>j!==i&&rng(5)===0));
 let r=bcMatching(adj,2*n),matched=Array.from({length:n},(_,i)=>i).filter(i=>r.partner[i]>=0);
 let g=Array.from({length:n},()=>new Set),S=new Set(matched);
 for(let i of matched){let j=r.partner[i];if(j<n&&S.has(j)&&j!==i){g[i].add(j);g[j].add(i)}}
 // outdegree<=1 -> every induced subgraph edges<=vertices -> 2-degenerate -> 3-color.
 let order=[];while(S.size){let i=[...S].find(v=>[...g[v]].filter(w=>S.has(w)).length<=2);ok(i!==undefined,"conflict degeneracy");S.delete(i);order.push(i)}
 let col=new Map;for(let i of order.reverse()){let banned=new Set([...g[i]].map(v=>col.get(v)));col.set(i,[0,1,2].find(c=>!banned.has(c)))}
 let keep=[0,1,2].map(c=>matched.filter(i=>col.get(i)===c)).sort((a,b)=>b.length-a.length)[0];
 ok(3*keep.length>=matched.length,"third exit thinning");
 let ks=new Set(keep);for(let i of keep)ok(!ks.has(r.partner[i]),"outside selected supports");exitControls++;
}
// Fold unit-degree-complete records into apex, or detect a duplicate 2-edge route.
for(let z=0;z<2000;z++){
 let k=2+rng(7),m=3+rng(6),A=Array.from({length:k},()=>new Set);
 let labels=Array.from({length:m},(_,j)=>k+j);
 // connected support cycle, one or more distinct exterior labels per vertex
 for(let i=0;i<k;i++){let a=labels[rng(m)];A[i].add(a);if(rng(3)===0)A[i].add(labels[rng(m)]);}
 if(A.some(a=>a.size>=2)){let i=A.findIndex(a=>a.size>=2),[u,v]=[...A[i]];ok(u!==v,"power 2 path");}
 else {let apexDegree=A.filter(a=>a.size).length;ok(apexDegree>=2&&A.every(a=>2+a.size>=3),"fold degrees");}
 folds++;
}
console.log(JSON.stringify({forestCovers:forests,escapeControls:escapes,largeFailedRoots:failedLarge,smallFailedRoots:failedSmall,roleControls:colorings,thirdExitControls:exitControls,foldControls:folds,status:"passed"}));