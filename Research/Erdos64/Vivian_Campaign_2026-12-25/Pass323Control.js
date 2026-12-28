// Pass 323: low-size mixed exchange and physical contact parity controls.
// Run with node Pass323Control.js; no dependencies.
function assert(x,m){if(!x)throw Error(m);}
let seed=323;function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;seed>>>=0;return seed%n;}
function edgeKey(a,b){return a<b?a+":"+b:b+":"+a;}
function graph(n,E){let A=Array.from({length:n},()=>[]);for(let [u,v] of E){A[u].push(v);A[v].push(u);}return A;}
function comps(A,skip=new Set()){let left=new Set(A.map((_,i)=>i).filter(i=>!skip.has(i))),out=[];while(left.size){let v=left.values().next().value,q=[v];left.delete(v);let a=[];while(q.length){let w=q.pop();a.push(w);for(let u of A[w])if(left.delete(u))q.push(u);}out.push(a);}return out;}
function square(A){for(let a=0;a<A.length;a++)for(let b=a+1;b<A.length;b++){if(A[a].filter(x=>A[b].includes(x)).length>=2)return true;}return false;}
let redShapes=0,blueShapes=0,squareFree=[0,0,0,0,0],bowties=0,trianglePairs=0;
function parts(n,lo=1){if(n===0)return [[]];let o=[];for(let k=lo;k<=n;k++)for(let t of parts(n-k,k))o.push([k,...t]);return o;}
for(let r=1;r<=4;r++)for(let lens of parts(r)){let R=[],v=0;for(let l of lens){for(let i=0;i<l;i++)R.push([v+i,v+i+1]);v+=l+1;}let RA=graph(v,R),need=RA.map(L=>L.length),B=[],rk=new Set(R.map(e=>edgeKey(...e)));redShapes++;
 function gen(i){if(i===v){if(need.some(x=>x))return;blueShapes++;let A=graph(v,[...R,...B]);if(square(A))return;squareFree[r]++;let high=A.map((a,i)=>a.length===4?i:-1).filter(x=>x>=0);
 // For r=4, a single 8-cycle is dyadic on expansion. Detect it physically.
 function has8(){if(v<8)return false;function dfs(s,w,path){if(path.length===8)return A[w].includes(s);for(let u of A[w])if(u>s&&!path.includes(u)&&dfs(s,u,[...path,u]))return true;return false;}for(let s=0;s<v;s++)if(dfs(s,s,[s]))return true;return false;}
 if(r<=2)throw Error("small exchange survived");
 if(r===3&&high.length){assert(high.length===1,"r3 overlap count");trianglePairs++;}
 if(r===4&&!has8()){assert(high.length===1,"r4 sole overlap");let C=comps(A,new Set(high));assert(C.length===2&&C.map(a=>a.length).sort((a,b)=>a-b).join(",")==="2,4","3+5 bowtie");bowties++;}
 return;}
 if(need[i]===0){gen(i+1);return;}
 let cand=[];for(let j=i+1;j<v;j++)if(need[j]>0&&!rk.has(edgeKey(i,j)))cand.push(j);
 if(need[i]===1){for(let j of cand){need[i]--;need[j]--;B.push([i,j]);gen(i+1);B.pop();need[i]++;need[j]++;}}
 else if(need[i]===2){for(let a=0;a<cand.length;a++)for(let b=a+1;b<cand.length;b++){let j=cand[a],k=cand[b];need[i]-=2;need[j]--;need[k]--;B.push([i,j],[i,k]);gen(i+1);B.pop();B.pop();need[i]+=2;need[j]++;need[k]++;}}
 }
 gen(0);
}
// Exact boundary parity assignment vs perfect matching.
let assignments=0,hallTests=0;
function perfect(A,mask){if(!mask)return true;let i=0;while(!(mask>>i&1))i++;for(let j of A[i])if(mask>>j&1&&perfect(A,mask&~(1<<i)&~(1<<j)))return true;return false;}
for(let k=1;k<=4;k++)for(let it=0;it<1600;it++){
 let s=1+rand(6),links=Array.from({length:k},()=>[]);for(let i=0;i<k;i++){for(let j=0;j<s;j++)if(rand(3)!==0)links[i].push(j);if(!links[i].length)links[i].push(rand(s));}
 let p=rand(1<<s);function rec(i,m){if(i===k)return m===p;for(let j of links[i])if(rec(i+1,m^(1<<j)))return true;return false;}
 const truth=rec(0,0);let O=Array.from({length:s},(_,i)=>i).filter(i=>p>>i&1),E=[];for(let i=0;i<k;i++){for(let j=i+1;j<k;j++)if(links[i].some(x=>links[j].includes(x)))E.push([i,j]);for(let j=0;j<O.length;j++)if(links[i].includes(O[j]))E.push([i,k+j]);}
 assert(truth===perfect(graph(k+O.length,E),(1<<(k+O.length))-1),"parity matching");assignments++;if(!truth)hallTests++;
}
// Auxiliary incidence graph, including parallel physical boundary incidences.
// Projection of uniformly enumerated parity solutions at a noncut site is uniform over odd subsets.
let uniformCases=0,uniformProjections=0;
for(let it=0;it<300;it++){
 let n=4+rand(4),h=2+rand(3),E=[];for(let u=0;u<n;u++)E.push([u,n+rand(h)]);for(let j=0;j<h;j++)if(!E.some(e=>e[1]===n+j))E.push([rand(n),n+j]);
 for(let j=0;j<4;j++)E.push([rand(n),n+rand(h)]);
 if(E.length>15)continue;let A=graph(n+h,E);let all=comps(A);if(all.length!==1)continue;
 let target=Array(n+h).fill(0);for(let u=0;u<n-1;u++)target[u]=rand(2);target[n-1]=target.slice(0,n-1).reduce((a,b)=>a^b,0);
 let masks=[];for(let mask=0;mask<(1<<E.length);mask++){let p=Array(n+h).fill(0);for(let i=0;i<E.length;i++)if(mask>>i&1){p[E[i][0]]^=1;p[E[i][1]]^=1;}if(p.every((v,i)=>v===target[i]))masks.push(mask);}
 assert(masks.length>0,"parity existence");uniformCases++;
 for(let b=0;b<n;b++)if(target[b]&&comps(A,new Set([b])).length===1){let inc=E.map((e,i)=>e[0]===b?i:-1).filter(i=>i>=0),counts=new Map();for(let m of masks){let sub=0;inc.forEach((e,j)=>{if(m>>e&1)sub|=1<<j;});counts.set(sub,(counts.get(sub)||0)+1);}assert(counts.size===1<<(inc.length-1),"all odd subsets");assert(new Set(counts.values()).size===1,"uniform marginal");uniformProjections++;}
}
// Contact graph clique-union fixtures: all odd components have >=3 noncut vertices.
// The conflict graph of selected triples, avoiding adjacency and distance2 across a cut vertex,
// is a subgraph of a cycle in their circular order; find an independent transversal directly.
let contactCases=0,tripleCases=0,potentialOverlaps=0,cutVertices=0;
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rand(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
for(let it=0;it<900;it++){
 let sizes=Array.from({length:2+rand(4)},()=>3+rand(5)),n=sizes.reduce((a,b)=>a+b,0),A=Array.from({length:n},()=>new Set()),p=shuffle(Array.from({length:n},(_,i)=>i)),offset=0;
 function clique(S){for(let u of S)for(let v of S)if(u!==v)A[u].add(v);}
 for(let size of sizes){let S=p.slice(offset,offset+size);offset+=size;clique(S.slice(0,3));let i=3;while(i<size){if(i+1<size&&rand(2)===0){clique([S[rand(i)],S[i],S[i+1]]);i+=2;}else{let a=rand(i),b=rand(i-1);if(b>=a)b++;clique([S[a],S[b],S[i++]]);}}}
 A=A.map(s=>[...s]);let groups=comps(A),cut=new Set();for(let i=0;i<n;i++)if(comps(A,new Set([i])).length>groups.length)cut.add(i);cutVertices+=cut.size;let O=groups.filter(g=>g.length%2);let lists=O.map(g=>shuffle(g.filter(v=>!cut.has(v))).slice(0,3));assert(lists.every(L=>L.length===3),"noncut triples");contactCases++;if(!O.length)continue;
 let chosen=new Set(lists.flat()),order=[...chosen].sort((a,b)=>a-b),F=new Set();for(let i=0;i<order.length;i++){let a=order[i],b=order[(i+1)%order.length],d=(b-a+n)%n;if(d===1||d===2&&cut.has((a+1)%n))F.add(edgeKey(a,b));}
 function conflict(a,b){let d=(b-a+n)%n;return d===1||d===n-1||d===2&&cut.has((a+1)%n)||d===n-2&&cut.has((b+1)%n);}
 for(let a of chosen)for(let b of chosen)if(a<b&&conflict(a,b))assert(F.has(edgeKey(a,b)),"cycle conflict containment");
 function rec(i,Z){if(i===lists.length)return Z;for(let a of lists[i])if(Z.every(b=>!conflict(a,b))){let r=rec(i+1,[...Z,a]);if(r)return r;}return null;}
 let Z=rec(0,[]);assert(Z,"independent transversal");tripleCases++;
 for(let i=0;i<Z.length;i++)for(let j=i+1;j<Z.length;j++){let d=(Z[j]-Z[i]+n)%n;if(d===2||d===n-2){let b=d===2?(Z[i]+1)%n:(Z[j]+1)%n;assert(!cut.has(b),"overlap not cut");potentialOverlaps++;}}
}
// Weighted mixed chord/gap Hamiltonian control. Distinct matching paths are physical.
let mixedFixtures=0,mixedCycles=0,zeroSlackMixed=0;
for(let it=0;it<850;it++){
 let c=9+rand(9),Z=[];for(let v of shuffle(Array.from({length:c},(_,i)=>i)))if(Z.length<3&&Z.every(w=>((v-w+c)%c)!==1&&((w-v+c)%c)!==1)&&rand(3)===0)Z.push(v);if((c-Z.length)%2)continue;
 const L=Array.from({length:c},(_,v)=>v).filter(v=>!Z.includes(v)),n=L.length,base=L.map((v,i)=>({v:i,w:(i+1)%n,p:(L[(i+1)%n]-v+c)%c})),q=[],pending=shuffle(Array.from({length:n},(_,i)=>i));
 function safe(i){return Z.every(z=>((L[i]-z+c)%c)!==1&&((z-L[i]+c)%c)!==1);}
 while(pending.length){let a=pending.pop(),b=pending.pop(),p=2+rand(3);if(safe(a)&&safe(b)&&!base.some(e=>edgeKey(e.v,e.w)===edgeKey(a,b))&&rand(2)===0)p=1;q.push({v:a,w:b,p});}
 mixedFixtures++;
 for(let mask=1;mask<(1<<q.length);mask++){
 const Q=q.filter((_,i)=>mask>>i&1),ends=new Set(Q.flatMap(e=>[e.v,e.w]));let es=base.filter(e=>ends.has(e.v)&&ends.has(e.w));
 function matching(left,removed){if(!left.size){const E=[...base.filter(e=>!removed.includes(e)),...Q],A=graph(n,E.map(e=>[e.v,e.w]));if(comps(A).length>1)return;if(A.some(a=>a.length!==2))throw Error("cycle degree");mixedCycles++;let len=E.reduce((s,e)=>s+e.p,0);if(len>c)return;zeroSlackMixed++;
 let r=removed.filter(e=>e.p===2).length,j=removed.length-r,u=Q.filter(e=>e.p===1).length,k=Q.length-u,x=Q.reduce((s,e)=>s+e.p-1,0);
 assert(j===u&&k===r&&x===r,"mixed zero slack");let chordEnds=new Set(Q.filter(e=>e.p===1).flatMap(e=>[e.v,e.w]));assert(removed.every(e=>e.p===1?chordEnds.has(e.v)&&chordEnds.has(e.w):!chordEnds.has(e.v)&&!chordEnds.has(e.w)),"mixed separation");return;}
 let v=left.values().next().value;for(let e of es)if((e.v===v&&left.has(e.w))||(e.w===v&&left.has(e.v))){let next=new Set(left);next.delete(e.v);next.delete(e.w);matching(next,[...removed,e]);}}
 matching(ends,[]);
 }
}
console.log(JSON.stringify({redShapes,blueShapes,squareFree,bowties,trianglePairs,assignments,hallTests,uniformCases,uniformProjections,contactCases,tripleCases,potentialOverlaps,cutVertices,mixedFixtures,mixedCycles,zeroSlackMixed},null,2));