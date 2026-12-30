// Pass 532: exact power-image arithmetic and geometric accounting.
let seed=532;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
const assert=(x,s)=>{if(!x)throw Error(s)};
const pow=x=>x>=1&&(x&(x-1))===0;
const im=(i,a,P)=>[i+a,i-a+P];
let collisions=0,mixed=0,first=0,last=0;
for(let P of [16,32,64,128,256])for(let a=1;a<P/4;a*=2)for(let b=1;b<P/4;b*=2){
 // Solve the image collision equation for j-i exactly.
 for(let u=0;u<2;u++)for(let v=0;v<2;v++){
  let diff=im(0,a,P)[u]-im(0,b,P)[v];if(!diff)continue;
  let i=2*P,j=i+diff;
  assert(im(i,a,P)[u]===im(j,b,P)[v],"collision formula");
  let q=a+b+Math.abs(diff);assert(pow(q)&&q>=4&&q<=P&&Math.abs(diff)<=P,"physical power price");
  collisions++;if(u!==v){assert(q===P,"mixed");mixed++}else if(u===0){assert(q===2*Math.max(a,b),"first");first++}else{assert(q===2*Math.max(a,b),"last");last++}
 }
}
console.log(JSON.stringify({collisions,mixed,first,last}));
function imageRank(stations,P){
 let ad=new Map(),edges=new Set();
 for(let {rail,i,a} of stations){
  let [v,w]=im(i,a,P).map(z=>rail+":"+z);
  assert(v!==w,"nonloop");
  let e=v+"|"+w;assert(!edges.has(e),"duplicate station edge");edges.add(e);
  for(let [x,y]of [[v,w],[w,v]]){if(!ad.has(x))ad.set(x,new Set());ad.get(x).add(y)}
 }
 let visited=new Set(),components=0;
 for(let v of ad.keys())if(!visited.has(v)){components++;let q=[v];visited.add(v);for(let j=0;j<q.length;j++)for(let w of ad.get(q[j]))if(!visited.has(w)){q.push(w);visited.add(w)}}
 return {v:ad.size,e:edges.size,c:components,rank:edges.size+components-ad.size};
}
let fixtures={upto3:0,bounded5:0,rankPositive4:0,rectangles:0};
for(let n=0;n<12000;n++){
 let P=32,T=4,k=1+Math.floor(rnd()*3),s=[],seen=new Set();
 while(s.length<k){let rail=Math.floor(rnd()*2),i=1+Math.floor(rnd()*150),a=1<<Math.floor(rnd()*3),key=rail+":"+i;if(seen.has(key))continue;seen.add(key);s.push({rail,i,a})}
 assert(imageRank(s,P).rank===0,"triangle-free <=3");fixtures.upto3++;
}
for(let n=0;n<12000;n++){
 let P=32,T=4,k=1+Math.floor(rnd()*5),s=[],seen=new Set();
 while(s.length<k){let rail=Math.floor(rnd()*2),i=100+Math.floor(rnd()*20),a=1<<Math.floor(rnd()*3),key=rail+":"+i;if(seen.has(key))continue;seen.add(key);s.push({rail,i,a})}
 assert(P>19+2*T&&imageRank(s,P).rank===0,"span-capped <=5");fixtures.bounded5++;
}
let rectangle=[[0,12],[12,26],[14,26],[0,14]].map(([x,y])=>({rail:0,i:(x+y-16)/2+10,a:(16-(y-x))/2}));
assert(imageRank(rectangle,16).rank===1,"actual rank-positive uncapped integer control");fixtures.rankPositive4++;
for(let a=1;a<=128;a*=2)for(let b=1;b<=128;b*=2)for(let c=1;c<=128;c*=2)for(let d=1;d<=128;d*=2)if(a+d===b+c){assert(a===b||a===c,"power-sum rectangle uniqueness");fixtures.rectangles++}
console.log(JSON.stringify(fixtures));
let ledgers={cases:0,witnesses:0,deleted:0,highPairs:0};
for(let it=0;it<2500;it++){
 let P=32,T=4,r=1+Math.floor(rnd()*4),lens=Array.from({length:r},()=>12+Math.floor(rnd()*70)),t=lens.reduce((a,b)=>a+b,0),k=1+Math.floor(rnd()*5),stations=[];
 for(let rail=0;rail<r;rail++)for(let i=1;i<=lens[rail];i++)if(rnd()<0.85)stations.push({rail,i,a:1<<Math.floor(rnd()*5),key:rail+":"+i});
 // Random conflict partition, no group exceeds k.
 for(let j=stations.length-1;j>0;j--){let z=Math.floor(rnd()*(j+1));[stations[j],stations[z]]=[stations[z],stations[j]]}
 stations.forEach((q,i)=>q.group=Math.floor(i/k));
 let low=stations.filter(q=>q.a<=T),s0=low.length,g0=new Set(low.map(q=>q.group)).size;
 let rank=0;
 for(let g of new Set(low.map(q=>q.group)))rank+=imageRank(low.filter(q=>q.group===g),P).rank;
 let keep=low.slice(),chosen=[],groupsUsed=new Set(),del=0;
 while(true){let images=new Map(),pair=null;
  for(let q of keep){for(let z of im(q.i,q.a,P)){let key=q.rail+":"+z,old=images.get(key);
   if(old&&old.group!==q.group){pair=[old,q];break}
   if(!old)images.set(key,q)
  }if(pair)break}
  if(!pair)break;
  let [a,b]=pair,L=Math.min(a.i,b.i),R=Math.max(a.i,b.i);
  assert(a.rail===b.rail&&a.group!==b.group&&!groupsUsed.has(a.group)&&!groupsUsed.has(b.group),"private groups");
  let price=a.a+b.a+R-L;assert(pow(price)&&price>=4&&price<=P,"actual collision price");
  for(let c of chosen)if(c.rail===a.rail)assert(c.R<L||R<c.L,"private bare segments");
  groupsUsed.add(a.group);groupsUsed.add(b.group);chosen.push({rail:a.rail,L,R});
  let groups=new Set(keep.filter(q=>q.rail===a.rail&&q.i>=L-P&&q.i<=R+P).map(q=>q.group));
  let before=keep.length;keep=keep.filter(q=>!groups.has(q.group));let lost=before-keep.length;
  assert(lost<=k*(3*P+2),"per-witness deletion");del+=lost;
 }
 let allImages=new Map(),actual=0;
 for(let q of keep)for(let z of im(q.i,q.a,P)){let key=q.rail+":"+z,old=allImages.get(key);if(old!==undefined)assert(old===q.group,"different-group collision remains");allImages.set(key,q.group)}
 actual=allImages.size;
 assert(actual<=t+P*r&&s0+g0-2*del-rank<=actual,"image ledger");
 let high=stations.filter(q=>q.a>T),one=new Map();for(let q of high)if(!one.has(q.group))one.set(q.group,q);
 let bp=0,usedHigh=new Set();
 for(let rail=0;rail<r;rail++){let row=[...one.values()].filter(q=>q.rail===rail).sort((a,b)=>a.i-b.i);for(let i=0;i+1<row.length;i+=2){let a=row[i],b=row[i+1];assert(!usedHigh.has(a.group)&&!usedHigh.has(b.group)&&a.a+b.a+(b.i-a.i)>2*T,"high route private and long");usedHigh.add(a.group);usedHigh.add(b.group);bp++}}
 assert(2*bp+r>=high.length/k,"high packing coverage");
 ledgers.cases++;ledgers.witnesses+=chosen.length;ledgers.deleted+=del;ledgers.highPairs+=bp;
}
console.log(JSON.stringify(ledgers));
let extraction={singletonComparisons:0,pairComparisons:0,duplicatePowerTwos:0,weakTripleComparisons:0};
for(let it=0;it<5000;it++){
 let W=3+Math.floor(rnd()*6),two=rnd()<0.67,strong=two&&rnd()<0.75,a=W,b=W+1,z=W+2,n=W+3,
 g=Array.from({length:n},()=>new Set());
 function add(u,v){g[u].add(v);g[v].add(u)}
 for(let i=0;i<W;i++)for(let j=i+1;j<W;j++)if(rnd()<0.55)add(i,j);
 let ar=Math.floor(rnd()*W);add(a,ar);
 if(two)add(b,Math.floor(rnd()*W));else for(let i=0;i<W;i++)if(i!==ar&&rnd()<0.2)add(a,i);
 let zr=Math.floor(rnd()*W);add(z,zr);
 if(strong){let z2=(zr+1+Math.floor(rnd()*(W-1)))%W;add(z,z2)}
 if(!two||strong)for(let i=0;i<W;i++)if(!g[z].has(i)&&rnd()<0.1)add(z,i);
 if(Array.from({length:W},(_,i)=>g[i].size).some(d=>d<3))continue;
 function compare(merged,removed){
  let bad=false,neighbors=new Set();
  for(let x of merged)for(let y of g[x])if(y!==removed&&!merged.includes(y)){if(neighbors.has(y))bad=true;neighbors.add(y)}
  if(bad){extraction.duplicatePowerTwos++;return false}
  let degree=neighbors.size,defects=(degree===2)?1:0;
  assert(degree>=2,"merged degree");
  for(let i=0;i<W;i++){
   let d=g[i].size-((removed!==null&&g[i].has(removed))?1:0);
   assert(d>=2,"interior remains at least two");
   if(d===2)defects++;
  }
  assert(defects<=1,"one-defect degree ledger");return true
 }
 if(!two){if(compare([a,z],null))extraction.singletonComparisons++}
 else if(strong){if(compare([a,z],b))extraction.pairComparisons++;if(compare([b,z],a))extraction.pairComparisons++}
 else if(compare([a,b,z],null))extraction.weakTripleComparisons++;
}
assert(extraction.singletonComparisons>0&&extraction.pairComparisons>0&&extraction.weakTripleComparisons>0,"comparison control coverage");
console.log(JSON.stringify(extraction));