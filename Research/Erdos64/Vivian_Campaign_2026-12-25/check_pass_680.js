// Pass 680 structural tests: third-channel trimming and pure-channel rank opening.
// Synthetic graph fixtures need not be dyadic-free or true minima.
let seed=680;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}function A(b,m){if(!b)throw Error(m)}
let trimCases=0,trimBanks=0,trimKept=0,rejected=0;
for(let test=0;test<10000;test++){
 let n=8+R(50),c=2+R(5),word=Array.from({length:n},()=>R(c)),P=Array.from({length:c},()=>[]);
 // Include ordered source banks (reverse target order is allowed).
 if(test%3===0)word.sort((a,b)=>b-a);
 for(let i=0;i<n;i++)P[word[i]].push(i);
 let witness=false;for(let j=0;j<c;j++)for(let k=j+1;k<c;k++)if(P[j].length>=2&&P[k].length>=2&&P[j][1]<P[k].at(-2))witness=true;
 if(witness){rejected++;continue}
 let ranges=[],size=0;for(let j=0;j<c;j++)if(P[j].length>=5){let S=P[j].slice(2,-2);if(S.length){ranges.push([S[0],S.at(-1)]);size+=S.length;trimBanks++}}
 for(let i=0;i<ranges.length;i++)for(let j=i+1;j<ranges.length;j++)A(ranges[i][1]<ranges[j][0]||ranges[j][1]<ranges[i][0],"trimmed source banks disjoint");
 A(size>=n-4*c,"only four losses per bank");trimCases++;trimKept+=size;
}
console.log(JSON.stringify({trimCases,trimBanks,trimKept,rejected,scope:"finite no-four-witness interval trimming"}));
let railCases=0,opCases=0,switchCases=0,sameCases=0,unitSupports=0,stateChecks=0,oddSwap=0;
for(let test=0;test<160;test++){
 const p=600+R(300),G=[],newv=()=>{G.push(new Set());return G.length-1},add=(a,b)=>{G[a].add(b);G[b].add(a)},X=[],Y=[],rung=[];
 for(let i=0;i<p;i++){X.push(newv());Y.push(newv());if(i){add(X[i-1],X[i]);add(Y[i-1],Y[i])}}
 add(X[0],Y[0]);add(X[p-1],Y[p-1]); // two cap edges
 // Actual unit-variant internal routes. Each body's 3 interior vertices are private.
 for(let i=1;i<p-1;i++){let a=newv(),b=newv();add(X[i],a);add(a,Y[i]);add(X[i],b);add(b,a);rung[i]={lo:[X[i],a,Y[i]],hi:[X[i],b,a,Y[i]],body:[a,b]}}
 let ops=[],lo=5;while(lo+110<p-5){let d=80+R(25),hi=lo+d,type=R(3),s=lo+Math.floor(d/2);let z=newv(),witness;
 if(type===0){add(X[lo],z);add(z,X[hi]);witness=[X[lo],z,X[hi]];sameCases++}
 else if(type===1){add(Y[lo],z);add(z,Y[hi]);witness=[Y[lo],z,Y[hi]];sameCases++}
 else {add(Y[lo],z);add(z,X[hi]);witness=[Y[lo],z,X[hi]];switchCases++}
 ops.push({lo,hi,s,type,witness});lo=hi+8;opCases++}
 // Real two tracks from left to right; a cross block swaps lanes and removes opposite rank halves.
 function sub(P,a,b){return P.slice(a,b+1)}
 function cat(a,b){A(a.at(-1)===b[0],"joined path");a.push(...b.slice(1))}
 let tracks=[[X[0]],[Y[0]]],lane=[0,1],last=0,free=[],usedBodies=new Set(),swaps=0;
 for(const e of ops){
  for(let j=0;j<2;j++)cat(tracks[j],sub(lane[j]===0?X:Y,last,e.lo));
  if(e.type<2){
   for(let j=0;j<2;j++)cat(tracks[j],lane[j]===e.type?e.witness:sub(lane[j]===0?X:Y,e.lo,e.hi));
   free.push({a:e.lo+1,b:e.hi-1,removed:e.type});
  }else{
   swaps++;let a=sub(X,e.lo,e.s);cat(a,rung[e.s].lo);cat(a,sub(Y,e.s,e.hi));
   for(let j=0;j<2;j++){cat(tracks[j],lane[j]===0?a:e.witness);lane[j]^=1}
   usedBodies.add(e.s);free.push({a:e.lo+1,b:e.s-1,removed:1},{a:e.s+1,b:e.hi-1,removed:0});
  }last=e.hi;
 }
 for(let j=0;j<2;j++)cat(tracks[j],sub(lane[j]===0?X:Y,last,p-1));
 let cycle=tracks[0].concat(tracks[1].slice().reverse());A(new Set(cycle).size===cycle.length,"base actual simple cycle");for(let j=0;j<cycle.length;j++)A(G[cycle[j]].has(cycle[(j+1)%cycle.length]),"real base cycle edge");
 let C=new Set(cycle),supports=[],all=new Set();
 for(const z of free)for(let i=z.a+1;i<=z.b;i+=2){
  let u=i-1,v=i;let keep=z.removed===0?Y:X,gone=z.removed===0?X:Y;
  A(C.has(keep[u])&&C.has(keep[v])&&!C.has(gone[u])&&!C.has(gone[v]),"freed rank vs retained rank");
  if(usedBodies.has(u)||usedBodies.has(v))continue;
  function directed(P,start){return P[0]===start?P:P.slice().reverse()}
  let lo=directed(rung[u].lo,keep[u]),hi=directed(rung[u].hi,keep[u]),ret=directed(rung[v].lo,gone[v]);cat(lo,sub(gone,u,v));cat(hi,sub(gone,u,v));cat(lo,ret);cat(hi,ret);
  let arc=sub(keep,u,v),S=new Set([...arc,...lo,...hi]);A(hi.length===lo.length+1,"unit price difference");for(const x of S){A(!all.has(x),"independent supports");all.add(x);A(!C.has(x)||arc.includes(x),"meets actual cycle only in own arc")}
  supports.push({arc,lo,hi});
 }
 // Test simultaneous reserve choices by replacing the chosen true cycle edges with all old/new alternatives.
 for(let t=0;t<4;t++){let W=cycle.slice();for(const s of supports)if(t===0||R(2)){
  // Every arc here is a single rail edge.
  let a=s.arc[0],b=s.arc[1],j=W.indexOf(a),k=W.indexOf(b);A(j>=0&&k>=0,"retained endpoints");
  if((j+1)%W.length===k){let path=t%2?s.hi:s.lo;A(j+1===k,"arc not wrap");W.splice(j+1,0,...path.slice(1,-1))}
  else{A((k+1)%W.length===j&&k+1===j,"reverse arc adjacency");let path=(t%2?s.hi:s.lo).slice().reverse();W.splice(k+1,0,...path.slice(1,-1))}
 }A(new Set(W).size===W.length,"simultaneous simple physical cycle");for(let j=0;j<W.length;j++)A(G[W[j]].has(W[(j+1)%W.length]),"real varied cycle edges");stateChecks++}
 railCases++;unitSupports+=supports.length;if(swaps%2)oddSwap++;
}
console.log(JSON.stringify({railCases,opCases,switchCases,sameCases,unitSupports,stateChecks,oddSwap,scope:"actual lane swaps, rank freeing, and simultaneous unit supports; no analytic or forbidden-cycle claim"}));
