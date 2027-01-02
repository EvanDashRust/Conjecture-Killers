// Independent exact check of the Pass921 quota criterion for small shared-label banks.
const assert=(b,m)=>{if(!b)throw Error(m)};
let fixtures=0,subfamilies=0,quotaTests=0,feasible=0;
let seed=139;function next(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;}
function run(m,k,feet,owner){
 const maxMatch=I=>{
  function f(j,used){if(j===feet.length)return 0;let b=f(j+1,used);
   if(I&(1<<owner[j]))for(const x of feet[j])if(!(used&(1<<x)))b=Math.max(b,1+f(j+1,used|(1<<x)));return b;}
  return f(0,0);
 };
 const ranks=Array.from({length:1<<m},(_,I)=>maxMatch(I));subfamilies+=ranks.length;fixtures++;
 const q=Array(m).fill(0);
 function exact(){
  const cnt=Array(m).fill(0);
  function f(j,used){if(j===feet.length)return cnt.every((a,i)=>a>=q[i]);
   if(f(j+1,used))return true;
   for(const x of feet[j])if(!(used&(1<<x))){cnt[owner[j]]++;const b=f(j+1,used|(1<<x));cnt[owner[j]]--;if(b)return true;}return false;}
  return f(0,0);
 }
 function quotas(i){if(i<m){for(let v=0;v<=2;v++){q[i]=v;quotas(i+1);}return;}
  const criterion=ranks.every((r,I)=>q.reduce((a,v,j)=>a+((I&(1<<j))?v:0),0)<=r);
  assert(criterion===exact(),"quota inequality");quotaTests++;if(criterion)feasible++;
 }
 quotas(0);
}
// exhaustive two owners, two feet each, all incidences to three possible shared labels.
for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let c=0;c<8;c++)for(let d=0;d<8;d++){
 const arr=[a,b,c,d].map(mask=>[0,1,2].filter(i=>mask&(1<<i)));run(2,3,arr,[0,0,1,1]);
}
// additional three-owner overlapping cases.
for(let t=0;t<400;t++){
 let f=Array.from({length:6},()=>{let mask=(next()>>>8)%32;return [0,1,2,3,4].filter(i=>mask&(1<<i));});run(3,5,f,[0,0,1,1,2,2]);
}
console.log(JSON.stringify({fixtures,subfamilies,quotaTests,feasible}));