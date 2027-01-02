// Pass935 exact physical exterior matrix, closure forest ledger, simultaneous degree cases.
const assert=(a,m)=>{if(!a)throw Error(m)};
const M={p:[[2,5],[3,4]],c:[[3,4],[2,5]],w:[[3,4],[3,4]]};
for(let j=1;j<=7;j++)M["a"+j]=[[j+2,j+5,11-j,12-j],[j+3,j+4,10-j,13-j]];
let paths=0;
const g=Array.from({length:14},()=>[]);const e=(a,b)=>{g[a].push(b);g[b].push(a);};
for(let i=0;i<5;i++)e(i,(i+1)%5);e(0,12);e(4,13);let prev=1;for(let j=1;j<=7;j++){e(prev,4+j);prev=4+j;}e(prev,3);
const ids={p:1,c:3,w:2};for(let j=1;j<=7;j++)ids["a"+j]=4+j;
for(const [x,menus] of Object.entries(M))for(let h=0;h<2;h++){
 let set=new Set(),target=12+h;function dfs(q){if(q.at(-1)===target){set.add(q.length-1);return;}for(const a of g[q.at(-1)])if(!q.includes(a)&&(a<12||a===target))dfs(q.concat(a));}dfs([ids[x]]);
 for(const a of menus[h]){assert(set.has(a),"nonphysical menu");paths++;}
}
let pairs=0;const tally={};for(const x of Object.keys(M))for(const y of Object.keys(M)){
 const E=new Set();for(let h=0;h<2;h++)for(let k=0;k<2;k++)for(const a of M[x][h])for(const b of M[y][k])for(const r of h===k?[0]:[3,6])E.add(a+b+r);
 const a=E.has(7)?7:E.has(15)?15:0,b=E.has(6)?6:E.has(14)?14:0;assert(a&&b,"cross separation");const key=a+","+b;tally[key]=(tally[key]||0)+1;pairs++;
}
let forests=0,cuts=0,sinks=0,siteChecks=0,seed=493;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
for(let t=0;t<1000;t++){
 const base=3+rnd()%8,n=5+rnd()%40,cap=base*(base-1)/2,parents=Array(n).fill(-1),indeg=Array(n).fill(0);
 // Build a directed forest in addition order, each node with at most one later neighbor.
 for(let i=0;i<n-1;i++)if(rnd()%5!==0){const j=i+1+rnd()%(n-i-1);parents[i]=j;indeg[j]++;}
 const sources=indeg.filter(x=>x===0).length;if(sources>cap)continue;
 const ends=parents.filter(x=>x===-1).length;assert(ends<=sources,"sink count");sinks+=ends;forests++;
 for(let k=0;k<=n;k++){const cross=parents.filter((p,i)=>i<k&&p>=k).length;assert(cross<=sources,"frontier");cuts++;}
 // Assign distinct pairs of base roots to sources, illustrating the C4 source bill.
 const B=[];for(let i=0;i<base;i++)for(let j=i+1;j<base;j++)B.push([i,j]);const used=new Set(B.slice(0,sources).map(q=>q.join(",")));assert(used.size===sources,"source allocation");siteChecks+=n;
}
let degreeCases=0,bad=0;
for(let a=0;a<=5;a++)for(let b=0;b<=5;b++)for(let c=0;c<=5;c++)for(let o=0;o<=4;o++){
 const q=[a,b,c],d=a+b+c+o;if(d<3)continue;
 // Individual closure: any closure with >=2 neighbors leaves >=2 outside it.
 if(q.some(k=>k>=2&&d-k<2))continue;
 const newDeg=q.filter(k=>k>0).length+o;
 if(newDeg<3){assert(o===0&&q.filter(k=>k>0).length===2&&q.filter(k=>k>0).every(k=>k>=2),"unclassified simultaneous deficit");bad++;}
 degreeCases++;
}
console.log(JSON.stringify({paths,pairs,tally,forests,cuts,sinks,siteChecks,degreeCases,bad}));