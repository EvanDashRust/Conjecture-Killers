// Independent integer interval covering controls; no original repo code executed.
let seed=578931;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function check(a,m){if(!a)throw Error(m);}
let trials=5000,intervals=0,unionPoints=0,selectedPoints=0,maxRatio=0;
for(let t=0;t<trials;t++){
 let arr=[],U=new Set(),par=[new Set(),new Set()],refs=new Set();
 for(let i=0,n=1+rnd(60);i<n;i++){
  const l=rnd(300),L=2+rnd(120),h=l+L-1;
  const ref=l+rnd(L),vals=[[],[]];
  for(let q=0;q<2;q++){
   const pool=Array.from({length:L},(_,i)=>l+i).filter(x=>x%2===q);
   for(let j=pool.length-1;j>0;j--){let k=rnd(j+1);[pool[k],pool[j]]=[pool[j],pool[k]];}
   vals[q]=pool.slice(0,Math.ceil(L/5));for(let x of vals[q])par[q].add(x);
  }
  refs.add(ref);for(let x=l;x<=h;x++)U.add(x);
  arr.push({l,h,L,vals});intervals++;
 }
 arr.sort((a,b)=>b.L-a.L);
 let kept=[];for(let a of arr)if(kept.every(b=>a.h<b.l||b.h<a.l))kept.push(a);
 let size=kept.reduce((s,a)=>s+a.L,0);
 check(U.size<=3*size,"greedy bound");
 for(let q=0;q<2;q++)check(15*par[q].size>=U.size,"parity bound");
 check(refs.size<=U.size,"reference coverage");
 unionPoints+=U.size;selectedPoints+=size;maxRatio=Math.max(maxRatio,U.size/size);
}
let fans=0,distinct=0;
// Arithmetic control for the private power-fan visibility length groups.
// Enforce the no-dyadic condition pairwise; this is a control of distinctness,
// not a search for any physical graph.
for(let trial=0;trial<2500;trial++){
 let a=[];
 for(let i=0;i<60;i++){
  const x=rnd(200),p=2**rnd(7);
  if(a.some(z=>{const v=Math.abs(z.x-x)+z.p+p;return v>=4&&(v&(v-1))===0||z.x===x&&z.p===1&&p===1;}))continue;
  a.push({x,p});
 }
 a.sort((x,y)=>x.x-y.x);
 if(!a.length)continue;
 const l=a[rnd(a.length)].x,r=l+rnd(200-l);
 const A=a.filter(z=>z.x<=l),B=a.filter(z=>z.x>l&&z.x<r),C=a.filter(z=>z.x>=r);
 const left=A.map(z=>l-z.x+z.p),middle=B.map(z=>r-z.x+z.p),right=C.map(z=>z.x-r+z.p);
 for(let list of [left,middle,right])check(new Set(list).size===list.length,"direction equal power");
 fans++;distinct+=a.length;
}
console.log(JSON.stringify({trials,intervals,unionPoints,selectedPoints,maxRatio,fans,distinct}));