// Reverse parity charging and cap reflection; finite integer controls only.
let seed=5904129;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}function ck(x,m){if(!x)throw Error(m);}
function sum(A,B){return [...new Set(A.flatMap(a=>B.map(b=>a+b)))];}
function menu(){let b=rnd(7),s=rnd(3),m=1+rnd(6);return [...new Set(Array.from({length:m},()=>b+(s===0?2*rnd(9):s===1?2*rnd(9)+1:rnd(17))))];}
function both(A){return A.some(x=>x%2===0)&&A.some(x=>x%2===1);}
let charges=0,noMixed=0,baseMixed=0,onePivot=0,twoPivot=0;
for(let t=0;t<5000;t++){
 let base=menu(),U=Array.from({length:1+rnd(8)},menu),all=U.reduce(sum,base),pivots=U.map((x,i)=>both(x)?i:-1).filter(i=>i>=0);
 for(let r=0;r<2;r++){
  let k=all.filter(x=>x%2===r).length;if(!k)continue;
  let costs=U.map(x=>x.length-1),total=costs.reduce((x,y)=>x+y,0);
  if(both(base)){ck(total<=2*k-1,"base pivot");baseMixed++;}
  else if(pivots.length===0){ck(total<=k-1,"monochrome");noMixed++;}
  else if(pivots.length===1){ck(total-costs[pivots[0]]<=2*k-1,"one pivot");onePivot++;}
  else {for(let j of pivots)ck(total-costs[j]<=2*k-1,"two pivot");ck(total<=4*k-2,"two charge");twoPivot++;}
  charges++;
 }
}
let tests=0,plainSites=0,reflections=0,maxRatio=0;
function dyadic(x){return x>=4&&Number.isInteger(Math.log2(x));}
for(let trial=0;trial<3000;trial++){
 const items=[];let x=0,D=0;
 for(let i=0;i<25+rnd(35);i++){
  let avail=[1,4,8,16,32,64,128,256].filter(q=>items.every(z=>!dyadic(q+z.q+x-z.x)));
  if(rnd(3)===0||!avail.length){let a=3+rnd(20);x+=a;D+=a;continue;}
  let q=avail[rnd(avail.length)];items.push({x,q});x+=2;
 }
 const n=items.length,T=x,cap=items.length?Math.max(...items.map(z=>z.q)):0;
 for(let r=0;r<2;r++){
  const ks=new Set(items.map(z=>T-z.x+z.q).filter(v=>v%2===r));
  // k is a real upper proxy: in the actual proof a cap of size Q
  // contributes cQ prices in either parity; chosen power alone may not.
  let k=Math.max(ks.size,Math.ceil(cap/8));
  let I=items.filter(z=>z.q!==1&&(T-z.x)%2!==r);
  ck(n-I.length<=3*k+D+1,"bad phase count");
  if(I.length){
   let S=1;while(S<=2*Math.max(...I.map(z=>z.q)))S*=2;
   let im=I.flatMap(z=>[T-z.x+z.q,T-z.x-z.q+S]);
   ck(new Set(im).size===im.length,"reflection collision");
   ck(im.every(v=>v>=1&&v<=T+S&&v%2!==r),"image range/parity");
   ck(n<=6*k+2.5*D+S/2+3,"reflection inequality");
   reflections+=im.length;maxRatio=Math.max(maxRatio,n/(k+D+1));
  }
  tests++;plainSites+=n;
 }
}
console.log(JSON.stringify({charges,noMixed,baseMixed,onePivot,twoPivot,tests,plainSites,reflections,maxRatio}));
