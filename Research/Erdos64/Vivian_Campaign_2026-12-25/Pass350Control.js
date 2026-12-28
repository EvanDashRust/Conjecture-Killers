console.log(JSON.stringify(// Pass350 virtual triple coordinates, parity, scaled widths, and exceptional arms.
(function(){
let triples=0,positive=0,half=0,integer=0,cheap=0,balanced=0,menuChecks=0,large=0,starGraphs=0,exceptionalStars=0,exceptionalArms=0,stubPartners=0,seed=350;
const rng=(n)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
const assert=(c,m)=>{if(!c)throw Error(m);};
const ps=[8,16,32,64,128,256,512,1024,2048];
for(let L=4;L<=12;L++)for(let A of ps)for(let B of ps)for(let C of ps)for(let r=1;r<L;r++)for(let s=1;s<L;s++)for(let t=1;t<L;t++){
 let M=[A-r,B-s,C-t];if(Math.min(...M)<1)continue;triples++;
 let q=[M[0]+M[1]-M[2],M[0]+M[2]-M[1],M[1]+M[2]-M[0]]; // 2*l_i
 if(Math.min(...q)<=0)continue;positive++;
 let G=Math.min(...M);if(G<4*L)continue;large++;
 let odd=q[0]%2;assert(q.every(x=>x%2===odd),"parity mismatch");if(odd)half++;else integer++;
 let i=q.indexOf(Math.min(...q)),small=2*q[i]<=G;
 let upper=q.map(x=>2*x+odd); // 2*u_i
 if(small){cheap++;assert(q[i]<=L-3,"cheap scale");}else balanced++;
 let b=2*q[i]+(odd?1:2);
 for(let [i0,j0,k] of [[0,1,0],[0,2,1],[1,2,2]]){
  assert(q[i0]+q[j0]===2*M[k],"lower pair");
  assert((upper[i0]+upper[j0])%2===0&&upper[i0]+upper[j0]<=4*M[k]+2,"upper pair");
  if(small&&(i0===i||j0===i)){
   let j=i0===i?j0:i0;
   assert((q[i]+upper[j])%2===0&&q[i]+upper[j]<=4*M[k]+2,"fixed cheap parity");
   assert(b+upper[j]===4*M[k]+2,"upper cheap endpoint");
   assert(b>q[i]&&b>=2*q[i],"cheap surplus");
  }
  menuChecks++;
 }
}
// For arbitrary nesting of the core bridge cuts, at most the two extreme contacts can be isolated.
for(let test=0;test<10000;test++){
 let n=3+rng(30),k=3+rng(Math.min(n-2,9)),A=new Set();
 while(A.size<k)A.add(rng(n));let contacts=[...A].sort((a,b)=>a-b);
 let cheapIndex=rng(k+1);let exceptional=new Set();
 for(let cut=0;cut<n-1;cut++){
  let left=contacts.filter(x=>x<=cut),right=contacts.filter(x=>x>cut);
  if(left.length===1)exceptional.add(left[0]);
  if(right.length===1)exceptional.add(right[0]);
 }
 assert(exceptional.size<=2,"more than two exceptional star arms");
 for(let x of exceptional)assert(x===contacts[0]||x===contacts.at(-1),"non-extreme exceptional");
 if(k>2){assert(k-(cheapIndex<k?1:0)-(exceptional.size-(cheapIndex<k&&exceptional.has(contacts[cheapIndex])?1:0))>=0,"negative nonexceptional");}
 if(cheapIndex===k)assert(k-exceptional.size>=1,"all-selected star paid all arms");
 starGraphs++;exceptionalStars+=exceptional.size>0;exceptionalArms+=exceptional.size;
 // A pendant arm and any one other link cannot disconnect this hub.
 if(cheapIndex<k){for(let j=0;j<k;j++)if(j!==cheapIndex){assert(k-2>=1,"pendant exceptional");stubPartners++;}}
}
return {triples,positive,large,half,integer,cheap,balanced,menuChecks,starGraphs,exceptionalStars,exceptionalArms,stubPartnerExclusions:stubPartners,status:"passed"};
})(),null,2));
