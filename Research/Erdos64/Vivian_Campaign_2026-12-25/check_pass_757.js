// Pass 757: finite controls only; the theorem is proved in prose.
// Exhaustive labelled connected graphs <=7 vertices, no C4 and no 6-site path.
let tested=0,types={tree:0,pentagon:0,triangleLeaves:0,bouquet:0},large=0;
function pc(x){let k=0;while(x){x&=x-1;k++}return k}
function bit(i){return 1<<i}
function connected(g){
 let seen=1,front=1;
 while(front){let b=front&-front;front^=b;let i=31-Math.clz32(b),z=g[i]&~seen;seen|=z;front|=z}
 return seen===(1<<g.length)-1;
}
function c4(g){for(let i=0;i<g.length;i++)for(let j=0;j<i;j++)if(pc(g[i]&g[j])>=2)return true;return false}
function p6(g){function dfs(i,used,d){if(d===6)return true;let cand=g[i]&~used;while(cand){let b=cand&-cand;cand^=b;if(dfs(31-Math.clz32(b),used|b,d+1))return true}return false}
 if(g.length<6)return false;return g.some((_,i)=>dfs(i,bit(i),1))}
function isBouquet(g,h){
 // Every vertex outside h either belongs to a petal pair, is an adjacent
 // unpaired branch center, or is a degree-one leaf of an adjacent branch.
 let nh=g[h];
 for(let x=0;x<g.length;x++)if(x!==h){
   if(!(nh&bit(x))){if(pc(g[x])!==1 || !(g[x]&nh))return false;continue}
   let petal=g[x]&nh;
   if(petal){if(pc(petal)!==1 || pc(g[x])!==2)return false}
   else {let z=g[x]&~bit(h);while(z){let b=z&-z;z^=b;if(g[31-Math.clz32(b)]!==bit(x))return false}}
 }
 return true;
}
function triangleLeaves(g){
 for(let a=0;a<g.length;a++)for(let b=a+1;b<g.length;b++)for(let c=b+1;c<g.length;c++){
   if(!(g[a]&bit(b))||!(g[a]&bit(c))||!(g[b]&bit(c)))continue;
   let core=bit(a)|bit(b)|bit(c),ok=true;
   for(let x=0;x<g.length;x++)if(!(core&bit(x))&&!(pc(g[x])===1 && (g[x]&core)))ok=false;
   if(ok)return true
 }return false;
}
function classify(g){
 let n=g.length,ed=g.reduce((s,x)=>s+pc(x),0)/2;
 let hub=g.findIndex((adj,h)=>g.every((z,x)=>x===h||pc(z)<=1||!!(adj&bit(x))));
 let pent=n===5&&g.every(z=>pc(z)===2);
 if(!pent&&hub===-1)throw Error("domination fails: "+g);
 if(ed===n-1){if(!g.some((_,h)=>isBouquet(g,h)))throw Error("tree shape");return "tree"}
 if(pent)return "pentagon";
 if(triangleLeaves(g))return "triangleLeaves";
 if(g.some((_,h)=>isBouquet(g,h)))return "bouquet";
 throw Error("classification fails: "+g)
}
for(let n=1;n<=7;n++){
 let g=Array(n).fill(0),all=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)all.push([i,j]);
 let count=0;
 function walk(k){if(k===all.length){if(!connected(g))return;const t=classify(g);types[t]++;count++;tested++;return}
   walk(k+1);let [i,j]=all[k];g[i]|=bit(j);g[j]|=bit(i);
   if(!c4(g)&&!p6(g))walk(k+1);
   g[i]^=bit(j);g[j]^=bit(i);
 }
 walk(0);console.log("n="+n+" connected "+count);
}
console.log("connected total",tested,JSON.stringify(types));
// Re-enumerate all admissible connected shapes <=6 sites with every possible
// served/nonserved mask compatible with internal degrees. Check that either
// a price-four seed exists or the exceptional unserved-core net does.
let masks=0,nets=0,dominated=0;
for(let n=1;n<=6;n++){
 let g=Array(n).fill(0),edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);
 function walk(k){
   if(k===edges.length){
     if(!connected(g))return;
     let required=0;for(let x=0;x<n;x++)if(pc(g[x])<3)required|=bit(x);
     for(let served=0;served<(1<<n);served++){
       if((served&required)!==required)continue;
       masks++;
       let twoStep=false;for(let x=0;x<n;x++)if(pc(g[x]&served)>=2)twoStep=true;
       if(n>=3&&!twoStep){
         let leaves=g.map((z,i)=>pc(z)===1?i:-1).filter(i=>i>=0),core=g.map((z,i)=>pc(z)===3?i:-1).filter(i=>i>=0);
         if(n!==6||leaves.length!==3||core.length!==3||pc(served)!==3||!leaves.every(i=>served&bit(i)))throw Error("missing price4 "+g+" "+served);
         nets++;
       }
       if(n<=2||n===5&&g.every(z=>pc(z)===2)||n>=3&&!twoStep)continue;
       let hub=g.findIndex((adj,h)=>pc(adj)>=2&&g.every((z,x)=>x===h||pc(z)<=1||!!(adj&bit(x))));
       if(hub<0)throw Error("missing hub");
       // Each unserved nonhub has a distinct private leaf neighbor.
       let used=0;
       for(let x=0;x<n;x++)if(x!==hub&&!(served&bit(x))){
         let candidates=g[x]&~used;let found=false;
         for(let i=0;i<n;i++)if((candidates&bit(i))&&pc(g[i])===1){used|=bit(i);found=true;break}
         if(!found)throw Error("unserved leaf charge "+g+" "+served+" "+hub);
       }
       dominated++;
     }
     return;
   }
   walk(k+1);let [i,j]=edges[k];g[i]|=bit(j);g[j]|=bit(i);
   if(!c4(g)&&!p6(g))walk(k+1);
   g[i]^=bit(j);g[j]^=bit(i);
 }
 walk(0);
}
console.log("served-mask controls",masks,"exceptional nets",nets,"hub-and-leaf ledgers",dominated);
// Arbitrarily long bouquets satisfy the structural hypotheses. Intentionally
// leave the labels private; such graphs are NOT full-degree counterexamples.
// Confirm the structural hub and cost ledger on generated larger examples.
for(let a=0;a<=8;a++)for(let b=0;b<=8;b++)for(let c=0;c<=8;c++){
 let adj=[[]];function v(){adj.push([]);return adj.length-1} function e(x,y){adj[x].push(y);adj[y].push(x)}
 for(let i=0;i<a;i++)e(0,v());
 for(let i=0;i<b;i++){let w=v();e(0,w);for(let j=0;j<3;j++)e(w,v())}
 for(let i=0;i<c;i++){let x=v(),y=v();e(0,x);e(0,y);e(x,y)}
 let P=adj.filter(z=>z.length<2).length,S=adj.reduce((sum,z)=>sum+Math.max(1,3-z.length),0);
 let proj=adj.length-1;
 if(adj.some((z,i)=>i!==0&&z.length>=2&&!z.includes(0)))throw Error("hub");
 if(proj>2*(S+1)||P>2*S||adj.length>8*S)throw Error("ledger");
 large++;
}
console.log("constructed bouquet controls",large);
console.log("PASS");