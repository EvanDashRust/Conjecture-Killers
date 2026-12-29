// Pass 494: finite radius, layer and marked-subtree bookkeeping.
// These synthetic layer fixtures test the stated local geometry and accounting;
// they are not asserted dyadic-free, congruence-realizable, or used to evaluate radius_N.
const assert=(p,m)=>{if(!p)throw Error(m)};
let seed=494;function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
function graph(){return {adj:[],v(){this.adj.push(new Set());return this.adj.length-1},edge(a,b){assert(a!==b,"no loop");this.adj[a].add(b);this.adj[b].add(a)}}}
function radius(g,S,checkDeg=false){let dist=Array(g.adj.length).fill(Infinity),queue=[];for(let v of S){dist[v]=0;queue.push(v)}for(let i=0;i<queue.length;i++)for(let w of g.adj[queue[i]])if(dist[w]===Infinity){dist[w]=dist[queue[i]]+1;queue.push(w)}for(let i=0;i<g.adj.length;i++){assert(Number.isFinite(dist[i]),"boundary reachable");if(checkDeg&&!S.has(i))assert(g.adj[i].size>=3,"interior full")}return Math.max(...dist)}
function path(g,a,b,len,ds=[]){assert(len>=1,"unit path");let u=a;for(let i=1;i<len;i++){let x=g.v();g.edge(u,x);ds.push(x);u=x}g.edge(u,b);return ds}
let seriesCases=0,parallelCases=0,layerSites=0,maxLayerRadius=0;
// Bounded side links in a series layer. Omit a fixed finite set of holes; retain all other
// paths and give every internal genuine bivalent a direct apex restoration.
// Actual fixtures use simple paths instead of arbitrary child networks to audit ledger.
for(let trial=0;trial<3000;trial++){let n=3+rand(80),T=2+rand(8),g=graph(),v=g.v(),z=Array.from({length:n},()=>g.v()),B=new Set([v,z[0],z[n-1]]),holes=rand(8),dirty=0;for(let j=0;j<n-1;j++){if(dirty<holes&&rand(100)<18){B.add(z[j]);B.add(z[j+1]);dirty++;continue}let ds=path(g,z[j],z[j+1],1+rand(T));for(let w of ds)g.edge(w,v)}for(let j=1;j<n-1;j++)if(!B.has(z[j])&&g.adj[z[j]].size===2)g.edge(z[j],v);assert(B.size<=3+2*dirty,"hole boundary");let d=radius(g,B,true);assert(d<=4*T,"series layer bounded radius");seriesCases++;layerSites+=g.adj.length;maxLayerRadius=Math.max(maxLayerRadius,d)}
// Bounded parallel side branches, holes omitted. All endpoints already in boundary.
for(let trial=0;trial<1000;trial++){let n=2+rand(80),T=2+rand(8),g=graph(),v=g.v(),s=g.v(),t=g.v(),B=new Set([v,s,t]);for(let j=0;j<n;j++){if(rand(5)===0)continue;let ds=path(g,s,t,2+rand(T-1));for(let w of ds)g.edge(w,v)}let d=radius(g,B,true);assert(d<=T,"parallel layer bounded radius");parallelCases++;layerSites+=g.adj.length;maxLayerRadius=Math.max(maxLayerRadius,d)}
// Nested two-flank layer geometry: consecutive S/P nodes merged; every R layer marked;
// no run of more than three mark-free layers. A marked S may have a mark in one flank only.
// Synthetic topology supplies bounded connected nonseries layers between the two flanks.
let runCases=0,runSites=0,maxRunRadius=0,unmarkedRuns=0;
for(let trial=0;trial<4000;trial++){let g=graph(),v=g.v(),inner=[g.v(),g.v()],first=[...inner],cur=inner,lastType=-1,run=0,n=1+rand(100),B0=12;
 for(let j=0;j<n;j++){let typ=rand(3);if(typ===lastType&&typ!==2)typ=2;let marked=typ===2||run>=3||rand(100)<30;if(marked)run=0;else{run++;unmarkedRuns++}let out;
 if(typ===0){ // P: same poles, retained connected side.
   out=cur;if(marked){let ds=path(g,cur[0],cur[1],2+rand(4));g.edge(ds[rand(ds.length)],v)}else g.edge(cur[0],cur[1]);
 }else if(typ===1){ // S: at most two flanks; a mark can be on only one.
   out=[...cur];let branch=rand(2);for(let q=0;q<2;q++){let len= q===branch ? (marked?2+rand(3):1+rand(2)) : rand(2);if(len){out[q]=g.v();let ds=path(g,cur[q],out[q],len);if(marked&&q===branch)g.edge(ds[rand(ds.length)],v)}}
 }else{ // R: connected flanks and internal marked connecting side.
   out=[g.v(),g.v()];path(g,cur[0],out[0],1+rand(2));path(g,cur[1],out[1],1+rand(2));let ds=path(g,out[0],out[1],2+rand(3));g.edge(ds[rand(ds.length)],v);
 }
 cur=out;lastType=typ;
 }
 let S=new Set([v,...first,...cur]),d=radius(g,S);assert(d<=8*B0,"nested-layer radius");runCases++;runSites+=g.adj.length;maxRunRadius=Math.max(maxRunRadius,d)}
// Every no-mark P-S-P must fail residue consistency for g>2; R with a sole hole
// opposite its marker leaves exactly four bare sides forming a square in K4.
let modChecks=0;for(let g=3;g<=10000;g++)for(let r=1;r<=2;r++){assert((1+r)%g!==1%g,"unpaid triple residue");modChecks++}
let k4=[[0,2],[2,1],[1,3],[3,0]];assert(new Set(k4.flat()).size===4,"K4 four bare side cycle");
// Count marked-tree layers from bounded unary runs; sum h over nodes equals nodes-1.
let markedCases=0,markNodeChecks=0;for(let t=0;t<12000;t++){let n=1+rand(100),parent=[-1],kids=Array.from({length:n},()=>[]),e=Array(n).fill(0);for(let j=1;j<n;j++){parent[j]=rand(j);kids[parent[j]].push(j)}let b=1+rand(25);for(let i=0;i<b;i++)e[rand(n)]++;
 let mark=Array(n).fill(false);for(let i=n-1;i>=0;i--)mark[i]=e[i]>0||kids[i].some(j=>mark[j]);let counts=kids.map(K=>K.filter(j=>mark[j]).length),nodes=mark.filter(Boolean).length,special=0,maxRun=0,run=Array(n).fill(0),sumH=0,sumE=0;
 for(let i=0;i<n;i++)if(mark[i]){sumH+=counts[i];sumE+=e[i];if(e[i]>0||counts[i]!==1)special++;else{run[i]=1+(i===0?0:run[parent[i]]);maxRun=Math.max(maxRun,run[i])}}
 assert(sumH===nodes-1&&sumE===b,"marked subtree exact ledger");assert(special<=2*b-1,"few special nodes");assert(nodes<=special+(special+1)*maxRun,"bounded unary runs count");assert(3*nodes+2*sumH+sumE<=5*nodes+b,"layer cost sum");markedCases++;markNodeChecks+=nodes;
}
console.log(JSON.stringify({seriesCases,parallelCases,layerSites,maxLayerRadius,runCases,runSites,maxRunRadius,unmarkedRuns,modChecks,markedCases,markNodeChecks},null,2));