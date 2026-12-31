// Pass 640 numerical controls: near-full recursion, parity-min span surrogate,
// and high-receiver phase/dispersion bound.
let seed=640;const rand=n=>{seed=(seed*1664525+1013904223)>>>0;return seed%n};
const assert=(x,m)=>{if(!x)throw Error(m)};
let rec=0,phases=0,span=0;
for(let z=0;z<20000;z++){
  const H=100000+rand(1000000),d=10+rand(Math.floor(H/1000)),t=10+rand(Math.floor(H/1000));
  const fraction=(1+rand(20))/100,Hprime=Math.floor((1-fraction)*H);
  const branches=Array.from({length:1+rand(12)},()=>[...Array.from({length:1+rand(8)},()=>1+rand(Hprime))]);
  let W=d/8+t,goal=Math.max(1,Math.floor(W/20)),total=0,groups=[];
  for(const a of branches){let use=[];for(const y of a){if(total>=goal)break;use.push(y);total+=y;}if(use.length)groups.push(use);if(total>=goal)break;}
  if(total<goal)continue;
  assert(total<=goal+Hprime,"one total overshoot");
  const initial=total;
  groups=groups.map(g=>g.length%2?g:g.filter((_,i)=>i!==g.indexOf(Math.min(...g))));
  if(groups.length%2===0){const sums=groups.map(g=>g.reduce((a,b)=>a+b,0)),i=sums.indexOf(Math.min(...sums));groups.splice(i,1);}
  const V=groups.flat().reduce((a,b)=>a+b,0);
  assert(V>=initial/4&&groups.length%2===1&&groups.every(g=>g.length%2===1),"odd local and global retention");
  // The cutoff inequality needs the explicitly stated o(H) slack.
  if(d+W+goal<=fraction*H)assert(d+W+V<=H+1e-6,"near-full inherited cutoff");
  rec++;
}
for(let j=0;j<30000;j++){
  const n=1+rand(120),xs=Array.from({length:n},(_,i)=>2*i),m=xs.map(()=>rand(300));
  // Keep a family satisfying the phase span premise, by rejecting failures.
  let kept=[];for(let i=0;i<n;i++){if(kept.every(k=>(xs[k]+m[k]-xs[i]-m[i])%2!==0||m[k]+m[i]>=Math.abs(xs[k]-xs[i])))kept.push(i);}
  for(let T of [0,1,2,5,10,20,100])assert(kept.filter(i=>m[i]<=T).length<=4*T+2,"low-min starts per two phases");
  let sum=kept.reduce((a,i)=>a+m[i],0),l=kept.length;
  assert(sum>=l*l/16-l,"quadratic receiver minima");phases++;
}
for(let j=0;j<20000;j++){
  const q=1+rand(1000),s=1+rand(1200),pair=[q-1,q];
  if(q>=s)continue;
  assert(pair.some(v=>(v-s)%2===0&&v<s),"unit pair below geometric span shortens in prescribed parity");span++;
}
const result={rec,phases,span};if(typeof text==="function")text(result);else console.log(JSON.stringify(result));