// Pass647 authored arithmetic selection controls.
const ck=(x,m)=>{if(!x)throw Error(m)};let seed=647;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let cover=0,window=0,width=0,fold=0;
for(let z=0;z<20000;z++){
 const n=10+rnd(91),F=Array.from({length:1+rnd(40)},()=>rnd(n+50)-25),bad=[];
 for(let x=0;x<n;x++){const r=1+rnd(25);if(4*F.filter(v=>Math.abs(v-x)<=r).length>=r)bad.push({x,r});}
 bad.sort((a,b)=>b.r-a.r);let kept=[];
 for(const v of bad)if(kept.every(w=>Math.abs(v.x-w.x)>v.r+w.r))kept.push(v);
 ck(kept.reduce((s,v)=>s+v.r,0)<=4*F.length,"forbidden budget");
 for(const v of bad)ck(kept.some(w=>Math.abs(v.x-w.x)<=w.r*3),"cover");
 ck(bad.length<=kept.reduce((s,v)=>s+6*v.r+1,0),"position count");cover++;
}
for(let z=0;z<20000;z++){
 const x=rnd(301)-150,r=1+rnd(100),dq=1+rnd(8),den=8;
 let v=[];for(let b=-400;b<=400;b++)if(rnd(10)===0)v.push(b);
 const near=v.filter(y=>den*Math.abs(y-x)<=(den+dq)*r);
 ck(near.length<=2*Math.floor((den+dq)*r/den)+1,"distinct window");
 let far=v.filter(y=>y>x&&den*(y-x)>(den+dq)*r);
 for(let y of far){let p=1+rnd(r),span=y-x;ck(p<span&&(den+dq)*(span-p)>=dq*span,"relative width");width++;}
 window++;
}
for(let z=0;z<12000;z++){
 const n=30+rnd(120),L=1+rnd(40),w=[];
 for(let j=0;j<40;j++){let a=rnd(n),b=Math.min(n-1,a+rnd(L+1));w.push({a,b});}
 let keep=[];
 for(const v of w)if(keep.every(k=>v.b<k.a||v.a>k.b))keep.push(v);
 for(let v of w)ck(keep.some(k=>v.a>=k.a-L&&v.b<=k.b+L),"all roots of overlapping interval removed");
 ck(keep.reduce((s,k)=>s+(k.b-k.a+1+2*L),0)<=keep.length*(3*L+1),"per-scale deletion length");fold++;
}
console.log(JSON.stringify({cover,window,width,fold}));
