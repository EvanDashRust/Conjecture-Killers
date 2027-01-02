"use strict";
let fixtures=0,bandChecks=0,transitivity=0,pairUniform=0,metricMST=0,crossCuts=0,mixedTransitions=0,treeClasses=0;
function ok(x){if(!x)throw Error("failed")}
function inspect(sets,capA){
 let k=sets.length;
 let p=sets.map((row,i)=>row.map((s,j)=>i===j?0:Math.max(...s))),d=sets.map((row,i)=>row.map((s,j)=>i===j?0:Math.min(...s)));
 let P=Math.max(...p.flat());
 for(let a=2;a<=Math.min(capA,P-1);a++){
 let b=2*a-1;
 if(b<=a||P<b||sets.some((row,i)=>row.some((s,j)=>i!==j&&s.some(x=>x>a&&x<b))))continue;
 bandChecks++;
 let cls=Array(k).fill(-1),groups=[];
 for(let i=0;i<k;i++)if(cls[i]<0){let g=[];for(let j=0;j<k;j++)if(p[i][j]<=a){ok(cls[j]<0);cls[j]=groups.length;g.push(j)}groups.push(g)}
 for(let i=0;i<k;i++)for(let j=0;j<k;j++){ok((cls[i]===cls[j])===(p[i][j]<=a));transitivity++}
 for(let i=0;i<k;i++)for(let j=0;j<k;j++)if(i!==j)for(let x of groups[cls[i]])for(let y of groups[cls[j]])if(cls[i]!==cls[j]){ok(Math.abs(p[i][j]-p[x][y])<=2*a&&Math.abs(d[i][j]-d[x][y])<=2*a);pairUniform++}
 // Low-min edges connecting different low-max classes are actual mixed-price pairs.
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)if(cls[i]!==cls[j]&&d[i][j]<=a){ok(p[i][j]>=b);mixedTransitions++}
 let h=groups.length,R=3;if(h<2)continue;
 if(groups.some((g,i)=>g.some(x=>groups.some((f,j)=>i!==j&&f.some(y=>p[x][y]>R*d[x][y])))))continue;
 // The precise theorem requires b>R*a, not just b>2*a-2.
 let realB=Math.min(...sets.flatMap((row,i)=>row.flatMap((s,j)=>i!==j?s.filter(x=>x>a):[])));
 if(realB<=R*a)continue;
 let w=Array.from({length:h},(_,i)=>Array.from({length:h},(_,j)=>i===j?0:Math.min(...groups[i].flatMap(x=>groups[j].map(y=>d[x][y])))));
 ok(w.every((row,i)=>row.every((v,j)=>i===j||v>=realB)));
 let reached=new Set([0]),t=0;
 while(reached.size<h){let v=Infinity,best=-1;for(let i of reached)for(let j=0;j<h;j++)if(!reached.has(j)&&w[i][j]<v){v=w[i][j];best=j}ok(best>=0);reached.add(best);t=Math.max(t,v)}
 ok(P<=R*(h-1)*t+h*a);metricMST++;
 let C=new Set([0]);for(let changed=true;changed;){changed=false;for(let i of [...C])for(let j=0;j<h;j++)if(!C.has(j)&&w[i][j]<t){C.add(j);changed=true}}ok(C.size<h);for(let i of C)for(let j=0;j<h;j++)if(!C.has(j)){ok(w[i][j]>=t);crossCuts++}
 }
}
let rng=1381;function rnd(n){rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng%n}
for(let it=0;it<3500;it++){
 let n=3+rnd(5),k=3+rnd(3),a=Array.from({length:n+k},()=>new Set);function edge(i,j){a[i].add(j);a[j].add(i)}
 for(let i=1;i<n;i++)edge(i,rnd(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(5)===0)edge(i,j);
 for(let i=n;i<n+k;i++){edge(i,rnd(n));for(let j=0;j<n;j++)if(rnd(5)===0)edge(i,j)}
 let sets=Array.from({length:k},(_,i)=>Array.from({length:k},(_,j)=>{let result=new Set;if(i===j)return result;function dfs(v,len,seen){if(v===n+j){result.add(len);return}for(let z of a[v])if((z<n||z===n+j)&&!seen.has(z)){seen.add(z);dfs(z,len+1,seen);seen.delete(z)}}dfs(n+i,0,new Set([n+i]));return [...result]}));
 inspect(sets,9);fixtures++;
}
// Actual tree metric: repeated twin contact labels attached to each site of a
// long evenly spaced spine (subdivide to the indicated integer distances).
for(let h=2;h<=14;h++)for(let gap=7;gap<=35;gap++){
 let k=2*h;let ss=Array.from({length:k},(_,i)=>Array.from({length:k},(_,j)=>i===j?[]:[2+gap*Math.abs(Math.floor(i/2)-Math.floor(j/2))]));
 inspect(ss,2);treeClasses++;
}
console.log(JSON.stringify({fixtures,bandChecks,transitivity,pairUniform,metricMST,crossCuts,mixedTransitions,treeClasses}));
