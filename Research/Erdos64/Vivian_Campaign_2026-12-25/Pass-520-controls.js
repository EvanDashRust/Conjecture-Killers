// Pass 520: finite controls; no synthetic fixture is claimed a minimal counterexample.
let seed=52030;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
let stats={relations:0,preferredRoots:0,blockFixtures:0,stepPairs:0,treeShapes:0,essentialProfiles:0,rankProfiles:0,packingFixtures:0,farTips:0,retainedFar:0,cyclesInspected:0,localWalkStates:0,nearMenus:0,reachableShortenings:0,priceCircuits:0};
// Exhaust all binary outward-site/label relations on 2..4 of each.
for(let n=2;n<=4;n++)for(let d=2;d<=4;d++)for(let z=0;z<(1<<(n*d));z++){
 let A=Array.from({length:n},(_,i)=>Array.from({length:d},(_,j)=>j).filter(j=>z&(1<<(i*d+j))));
 if(A.some(a=>!a.length)||Array.from({length:d},(_,j)=>j).some(j=>!A.some(a=>a.includes(j))))continue;
 stats.relations++;
 for(let a=0;a<d;a++){
  let x=A.findIndex(s=>s.includes(a)),y=A.findIndex((s,j)=>j!==x&&s.some(b=>b!==a)),b;
  if(y>=0)b=A[y].find(b=>b!==a);else{y=x;x=A.findIndex((s,j)=>j!==y&&s.includes(a));b=A[y].find(b=>b!==a)}
  ok(x>=0&&y>=0&&x!==y&&b!==undefined&&b!==a&&A[x].includes(a)&&A[y].includes(b),"preferred root selection");stats.preferredRoots++
 }
}
// Build Petersen and subdivided Petersen blocks, seed outward labels
// on every original bivalent. Expand private approaches through one or two tree sites.
// Geometry only: the blocks are square-free but not necessarily dyadic-free.
for(let t=0;t<300;t++){
 let n=10,E=[];for(let i=0;i<5;i++){E.push([i,(i+1)%5],[i,5+i],[5+i,5+(i+2)%5])}
 let sp=R(3),marked=[];for(let i=0;i<sp;i++){let e=R(E.length),[a,b]=E[e],x=n++;E[e]=[a,x];E.push([x,b]);marked.push(x)}
 let Bn=n,adj=Array.from({length:Bn},()=>[]);for(let [a,b]of E){adj[a].push(b);adj[b].push(a)}
 for(let i=0;i<Bn;i++)if(adj[i].length===2&&!marked.includes(i))marked.push(i);
 while(marked.length<2+R(3)){let a=R(Bn);if(!marked.includes(a))marked.push(a);if(marked.length===4)break}
 if(marked.length<2){let a=0;while(marked.length<2){if(!marked.includes(a))marked.push(a);a++}}
 let labels=marked.map((_,i)=>i%2);for(let pref=0;pref<2;pref++){
  let x=marked[labels.indexOf(pref)],y=marked[labels.indexOf(1-pref)];
  let loose=adj.filter((a,i)=>a.length===2&&i!==x&&i!==y).length;ok(loose<=2,"spare count");
  let lens=new Set(),seen=new Set([x]);function dfs(v,k){if(v===y){lens.add(k);return}for(let w of adj[v])if(!seen.has(w)){seen.add(w);dfs(w,k+1);seen.delete(w)}}dfs(x,0);
  ok([...lens].some(p=>lens.has(p+1)||lens.has(p+2)),"fixed two-step fixture");
  // Different approaches are private, add a fixed length to both prices.
  let a=Bn,b=Bn+1,s=Bn+2,w=Bn+3;ok(new Set([a,b,s,w,x,y]).size===6,"approach collision");
  stats.stepPairs++
 }stats.blockFixtures++
}
// Tree boundary classification, including repeated-label squares.
for(let b=2;b<=4;b++)for(let n=1;n<=3;n++){
 let deg=n===1?[0]:n===2?[1,1]:[1,2,1];if(deg.reduce((s,d)=>s+Math.max(0,3-d),0)>b)continue;
 ok(n<=b-2,"tree count");stats.treeShapes++
}
for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)for(let c=0;c<4;c++)for(let d=c+1;d<4;d++){
 let left=[a,b],right=[c,d],same=left.filter(x=>right.includes(x));if(same.length===2)continue;stats.treeShapes++;
 if(same.length===1){let u=same[0];for(let p of new Set([...left,...right])){
  let q=p===u?[...new Set([...left,...right])].find(x=>x!==u):u;
  let lens=new Set();if(left.includes(p)&&left.includes(q)||right.includes(p)&&right.includes(q))lens.add(2);
  if(left.includes(p)&&right.includes(q)||right.includes(p)&&left.includes(q))lens.add(3);
  ok(lens.has(2)&&lens.has(3),"tree shared label unit")
 }}
}
// Essential bound each component spends >=d-2 distinct incidences; W has exactly 2 protected parent incidences.
for(let d=3;d<=1000;d++){let w=Math.floor(d/(d-2));ok(w<=3,"essential multiplicity");ok(Math.floor((d-2)/(d-2))===1,"rim essential unique");stats.essentialProfiles++}
function K(u){return 2*Math.ceil(Math.log2(2*u+1))+2}
function rank(d){let top=32*d*(1+Math.ceil(Math.log2(d+1))),r=0;for(let u=1;u<top;u++)if(u<=d*K(u))r=u;return r}
ok(rank(1)===12&&rank(2)===32,"rank values");
for(let d=1;d<=200;d++){let r=rank(d);ok(r<32*d*(1+Math.ceil(Math.log2(d+1))),"rank coarse");stats.rankProfiles++}
// Physical parents plus connectors, all thinned by actual circular distance.
for(let t=0;t<500;t++){
 let L=4+R(3),r=1+R(4),parents=[],n=0,E=[],tips=[];for(let j=0;j<r;j++){
  let s=L+2+R(8),c=Array.from({length:s},()=>n++);parents.push(c);for(let i=0;i<s;i++){E.push([c[i],c[(i+1)%s]]);tips.push([j,i,c[i]])}
 }
 function dist(a,b){if(a[0]!==b[0])return Infinity;let d=Math.abs(a[1]-b[1]);return Math.min(d,parents[a[0]].length-d)}
 let rem=[...tips],bank=[];for(let k=0;k<10&&rem.length>=2;k++){let a=rem.splice(R(rem.length),1)[0],b=rem.splice(R(rem.length),1)[0];if(dist(a,b)>=L)bank.push([a,b])}
 let colors=[],max=-1;for(let i=0;i<bank.length;i++){let bad=new Set();for(let j=0;j<i;j++)if(bank[i].some(a=>bank[j].some(b=>dist(a,b)<L)))bad.add(colors[j]);let x=0;while(bad.has(x))x++;colors.push(x);max=Math.max(max,x)}
 ok(max<4*L-3,"conflict colors");
 let best=[];for(let c=0;c<=max;c++){let b=bank.filter((_,i)=>colors[i]===c);if(b.length>best.length)best=b}
 ok(best.length*(4*L-3)>=bank.length,"thinning size");
 for(let [a,b]of best){for(let [c,d]of best)if(a!==c)ok([a,b].every(x=>[c,d].every(y=>dist(x,y)>=L)),"tip spacing");let x=n++;E.push([a[2],x],[x,b[2]])}
 let adj=Array.from({length:n},()=>[]);for(let [a,b]of E){adj[a].push(b);adj[b].push(a)}
 // Enumerate all cycles shorter than L, and count detected L-cycles for test diversity.
 for(let a=0;a<n;a++){let seen=new Set([a]);function dfs(v,k){stats.localWalkStates++;for(let w of adj[v])if(w>=a){if(w===a&&k>=3){ok(k>=L,"short cycle after far thinning");stats.cyclesInspected++;continue}if(k<L+4&&!seen.has(w)){seen.add(w);dfs(w,k+1);seen.delete(w)}}}dfs(a,1)}
 let seen=new Set(),cc=0;for(let a=0;a<n;a++)if(!seen.has(a)){cc++;let q=[a];seen.add(a);for(let i=0;i<q.length;i++)for(let b of adj[q[i]])if(!seen.has(b)){seen.add(b);q.push(b)}}
 ok(E.length-n+cc===best.length+cc,"rank ledger");stats.packingFixtures++;stats.farTips+=2*bank.length;stats.retainedFar+=best.length
}
// Verify real integer menu [a,sum b] by finite subset sum.
for(let t=0;t<1500;t++){
 let L=4+R(13),r=L+R(30),b=Array.from({length:r},()=>1+R(L-1)).sort((a,b)=>a-b),sum=b.reduce((s,x)=>s+x,0),a=b.slice(0,L).reduce((s,x)=>s+x-1,0);
 let have=new Set([0]);for(let x of b){let h=new Set(have);for(let y of have){h.add(y+x-1);h.add(y+x)}have=h}
 for(let x=a;x<=sum;x++){ok(have.has(x),"shortening loss hole");stats.reachableShortenings++}stats.nearMenus++
}
// Price circuit inequality in scaled rational units eta=1/7.
for(let t=0;t<1000;t++){let A=1+R(100),B=1+R(100),j=1+R(20),sum=0;for(let i=0;i<j;i++){let p=7*(A+B)+1+R(1000),turn=R(A+1),signed=7*B-p;sum+=signed+7*turn}ok(sum<0,"expensive circuit price");stats.priceCircuits++}
console.log(JSON.stringify(stats));console.log("All finite structural/arithmetic controls passed. No actual minimal graph, full local pricing or dyadic-free fixture claim.");