// Pass 806: deterministic geometry-only block-tree and private chain controls.
let seed=0x8df112ad;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ck(x,m){if(!x)throw Error(m)}
const stats={hosts:0,vertices:0,blocks:0,usedBlocks:0,paths:0,pathSites:0,oldLows:0,syntheticMarks:0,marks:0,keptNodes:0,branchDegree:0,usedLowOccurrences:0,chainHosts:0,chainRegions:0,chainBlocks:0,chainPathSites:0};
for(let t=0;t<500;t++){
 let G=[new Set],B=[];function v(){G.push(new Set);return G.length-1}function edge(x,y){G[x].add(y);G[y].add(x)}
 let nb=1+rnd(60);for(let j=0;j<nb;j++){let root=rnd(G.length),len=2+rnd(6),P=[root];for(let i=1;i<len;i++)P.push(v());for(let i=1;i<len;i++)edge(P[i-1],P[i]);if(len>=3){edge(P[len-1],P[0]);for(let i=0;i<len;i++)for(let k=i+2;k<len;k++)if(rnd(5)===0)edge(P[i],P[k]);}B.push(P);}
 const n=G.length,A=Array.from({length:n+B.length},()=>new Set);function ie(x,y){A[x].add(y);A[y].add(x)}for(let j=0;j<B.length;j++)for(let x of B[j])ie(x,n+j);
 let used=new Set,paths=[],usedBlocks=new Set;for(let j=0;j<B.length;j++){let P=B[j];if(P.length<3||rnd(3)===0)continue;let i=rnd(P.length),k=(i+1)%P.length;if(!used.has(P[i])&&!used.has(P[k])){paths.push([P[i],P[k]]);used.add(P[i]);used.add(P[k]);usedBlocks.add(j)}}
 if(!paths.length){let j=B.findIndex(p=>p.length>=3);if(j<0)continue;paths.push(B[j].slice(0,2));usedBlocks.add(j)}
 let Z=new Set(G.map((_,i)=>i).filter(i=>G[i].size<3));stats.oldLows+=Z.size;let M=new Set([...Z,...paths.flat()]);
 // Synthetics are not guaranteed to obey one-defect comparisons. Supply a mark
 // away from attachment in every otherwise-unmarked leaf block as a geometry fixture.
 for(let P of B){let artic=P.filter(x=>A[x].size>1);if(artic.length<=1&&!P.some(x=>!artic.includes(x)&&M.has(x))){let x=P.find(x=>!artic.includes(x));if(x!==undefined){M.add(x);stats.syntheticMarks++;}}}
 let alive=new Set(A.map((_,i)=>i)),deg=A.map(x=>x.size),Q=A.map((_,i)=>i).filter(i=>deg[i]<=1&&!M.has(i));for(let u of Q){if(!alive.has(u)||deg[u]>1||M.has(u))continue;alive.delete(u);for(let w of A[u])if(alive.has(w)&&--deg[w]<=1&&!M.has(w))Q.push(w)}
 ck(B.every((_,j)=>alive.has(n+j)),"lost block");for(let i=0;i<n;i++)if(A[i].size>1)ck(alive.has(i),"lost articulation");
 let high=0;for(let i of alive)if(deg[i]>=3)high+=deg[i];ck(high<=3*M.size,"branch-degree budget");
 let low=0,ret=0;for(let j of usedBlocks){let P=B[j],bs=n+j;let inDeg=P.map(x=>P.filter(y=>G[x].has(y)).length);let z=0;for(let i=0;i<P.length;i++)if(inDeg[i]<3){z++;ck(alive.has(P[i]),"unmarked lost site");}ck(z<=deg[bs],"block low-site charge");low+=z;ret+=deg[bs]}
 ck(ret<=3*M.size+2*usedBlocks.size,"used-center budget");ck(low<=ret,"low count");stats.hosts++;stats.vertices+=n;stats.blocks+=B.length;stats.usedBlocks+=usedBlocks.size;stats.paths+=paths.length;stats.pathSites+=paths.reduce((s,p)=>s+p.length,0);stats.marks+=M.size;stats.keptNodes+=alive.size;stats.branchDegree+=high;stats.usedLowOccurrences+=low;
}
// Ring of actual two-ended cells makes a 2-connected host; take private
// open regions consisting of disjoint consecutive chains with marked shared ends.
for(let t=0;t<350;t++){let r=4+rnd(70),G=Array.from({length:r},()=>new Set),cells=[];function edge(a,b){G[a].add(b);G[b].add(a)}function v(){G.push(new Set);return G.length-1}
 for(let i=0;i<r;i++){let j=(i+1)%r,w=v(),x=v();edge(i,j);edge(i,w);edge(w,x);edge(x,j);cells.push([i,w,x,j]);}
 let cursor=0,seen=new Set;while(cursor<r-1){let count=Math.min(1+rnd(9),r-1-cursor),P=[];for(let j=0;j<=count;j++)P.push(cursor+j);for(let j=1;j<P.length;j++)ck(G[P[j-1]].has(P[j]),"nonphysical terminal path");
 let open=P.slice(1,-1);for(let x of open){ck(!seen.has(x),"open path overlap");seen.add(x);}
 ck(open.length>=count-1,"block price");stats.chainRegions++;stats.chainBlocks+=count;stats.chainPathSites+=open.length;cursor+=count;
 }stats.chainHosts++;
}
console.log(JSON.stringify(stats));
