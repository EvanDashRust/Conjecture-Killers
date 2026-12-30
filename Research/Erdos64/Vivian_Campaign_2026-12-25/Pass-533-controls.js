// Pass 533: synthetic degree, approach and interval-accounting controls.
let seed=533;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
const assert=(x,s)=>{if(!x)throw Error(s)};
let degree={fixtures:0,coincidentUnusedPort:0,directPowerCoincidence:0,comparisons:0};
for(let z=0;z<10000;z++){
 let n=2+Math.floor(rnd()*7),g=Array.from({length:n},()=>new Set());
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<0.60){g[i].add(j);g[j].add(i)}
 let A=Math.floor(rnd()*n),B=Math.floor(rnd()*n),Y=Math.floor(rnd()*n),ports=[A,B,Y];
 if(g.some((e,i)=>e.size+ports.filter(p=>p===i).length<3))continue;
 degree.fixtures++;
 if(A===Y){degree.directPowerCoincidence++;continue}
 if(B===A||B===Y)degree.coincidentUnusedPort++;
 let degrees=g.map((e,i)=>e.size+Number(i===A)+Number(i===Y));degrees.push(2);
 assert(degrees.every(d=>d>=2)&&degrees.filter(d=>d===2).length<=2,"two-defect comparison");
 degree.comparisons++;
}
assert(degree.coincidentUnusedPort>0&&degree.directPowerCoincidence>0,"coincident coverage");
console.log(JSON.stringify(degree));
let approaches=0,maxEar=0;
for(let k=0;k<5000;k++){
 let n=3+Math.floor(rnd()*24),g=Array.from({length:n},()=>new Set());
 for(let i=1;i<n;i++){let j=Math.floor(rnd()*i);g[i].add(j);g[j].add(i)}
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<0.11){g[i].add(j);g[j].add(i)}
 let path=[Math.floor(rnd()*n)],vis=new Set(path);
 for(;;){let z=[...g[path.at(-1)]].filter(v=>!vis.has(v));if(!z.length)break;let v=z[Math.floor(rnd()*z.length)];path.push(v);vis.add(v);if(rnd()<0.09)break}
 let p=path.length+1; // two exterior foot edges
 let Y=Math.floor(rnd()*n),seen=new Map([[Y,null]]),q=[Y],hit=null;
 for(let j=0;j<q.length;j++){let v=q[j];if(vis.has(v)){hit=v;break}
  for(let w of g[v])if(!seen.has(w)){seen.set(w,v);q.push(w)}
 }
 assert(hit!==null,"Y reaches ear");
 let prefix=[];for(let v=hit;v!==null;v=seen.get(v))prefix.push(v);prefix.reverse();
 let ix=path.indexOf(hit),left=path.slice(0,ix+1).reverse(),right=path.slice(ix);
 let half=left.length>=right.length?left:right,actual=prefix.concat(half.slice(1));
 assert(new Set(actual).size===actual.length,"private half-route simple");
 for(let j=1;j<actual.length;j++)assert(g[actual[j-1]].has(actual[j]),"actual graph edge");
 assert(actual.length+1>=p/2,"half ear price");
 approaches++;maxEar=Math.max(maxEar,p);
}
console.log(JSON.stringify({approaches,maxEar}));
let cases=0,nodes=0,properCases=0,groups=0,maxDepth=0;
for(let it=0;it<4000;it++){
 let e=1+Math.floor(rnd()*80),pts=Array.from({length:2*e},(_,i)=>3*i+Math.floor(rnd()*3));
 for(let j=pts.length-1;j>0;j--){let z=Math.floor(rnd()*(j+1));[pts[j],pts[z]]=[pts[z],pts[j]]}
 let ears=[];for(let j=0;j<pts.length;j+=2)ears.push([Math.min(pts[j],pts[j+1]),Math.max(pts[j],pts[j+1])]);
 let assigned=0,depth=0;
 function split(list,d){if(!list.length)return;nodes++;depth=Math.max(depth,d);
  let ends=list.flat().sort((a,b)=>a-b),cut=(ends[ends.length/2-1]+ends[ends.length/2])/2;
  let L=[],R=[],C=[];for(let [a,b]of list){if(b<cut)L.push([a,b]);else if(a>cut)R.push([a,b]);else C.push([a,b])}
  assigned+=C.length;assert(C.every(([a,b])=>a<cut&&b>cut),"cross assigned cut");
  assert(L.length<=Math.floor(list.length/2)&&R.length<=Math.floor(list.length/2),"endpoint bisection shrink");
  split(L,d+1);split(R,d+1)
 }
 split(ears,1);assert(assigned===e&&depth<=1+Math.ceil(Math.log2(2*e)),"bisection all once");
 maxDepth=Math.max(maxDepth,depth);cases++;
 // Extract an increasing-right-end subfamily, and test alternating clique windows.
 ears.sort((a,b)=>a[0]-b[0]);let proper=[],last=-1;
 for(let ear of ears)if(ear[1]>last){proper.push(ear);last=ear[1]}
 let seq=[];
 for(let j=0;j<proper.length;){let first=j,y=proper[j][1];while(j<proper.length&&proper[j][0]<y)j++;
  let grp=proper.slice(first,j);assert(grp.every(([a,b])=>a<y&&b>=y),"common cut");
  seq.push([grp[0][0],grp.at(-1)[1],grp.length]);groups++;
 }
 for(let j=0;j+2<seq.length;j++)assert(seq[j][1]<seq[j+2][0],"alternate windows disjoint");
 let m0=seq.filter((_,i)=>i%2===0).reduce((s,x)=>s+x[2],0),m1=seq.filter((_,i)=>i%2===1).reduce((s,x)=>s+x[2],0);
 assert(Math.max(m0,m1)>=proper.length/2,"one parity half");
 properCases++;
}
console.log(JSON.stringify({cases,nodes,maxDepth,properCases,groups}));
let fractions=0;
for(let d=41;d<=400;d++)for(let n=1;n<=200;n++)for(let t of [0,Math.floor(6*n/(d+5)),Math.floor(2*n/(d+1)),n]){
 assert(((d-1)*t<=6*(n-t))===((d+5)*t<=6*n),"fraction 6/(N2+5)");
 assert(((d-1)*t<=2*(n-t))===((d+1)*t<=2*n),"fraction 2/(N2+1)");
 fractions++;
}
console.log(JSON.stringify({fractions,upperAt41:"6/46 and 2/42"}));