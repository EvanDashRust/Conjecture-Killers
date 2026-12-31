// Pass648 arithmetic controls for volume and band counting.
const ck=(z,m)=>{if(!z)throw Error(m)};
let seed=648;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let towers=0,pays=0,ratios=0,packs=0;
for(let i=0;i<15000;i++){
 const m=10+rnd(200),r=2+rnd(100),n=1+rnd(m);
 let paths=[];for(let t=0;t<n;t++){let q=r+rnd(100);paths.push(q-1-rnd(2));}
 ck(paths.reduce((a,b)=>a+b,0)>=n*(r-2),"child volume");
 const V=paths.reduce((a,b)=>a+b,0)+m,mark=1+rnd(m),B=1+rnd(20);
 const q=Math.max(0,Math.ceil((V/B-1-mark)/2));
 ck(V<=B*(1+mark+2*q)||q===0&&V<=B*(1+mark),"slot mark payment");
 towers++;pays++;
}
for(let z=0;z<20000;z++){
 let sizes=[],scales=[],V=0;for(let i=0;i<1+rnd(50);i++){let D=1+rnd(50),p=D+rnd(100);scales.push(D);sizes.push(p);V+=p;}
 let S=scales.reduce((a,b)=>a+b,0),best=Math.min(...sizes.map((v,i)=>v/scales[i]));
 ck(best<=V/S+1e-9,"relative order");ratios++;
}
for(let z=0;z<25000;z++){
 const R=2+rnd(15),B=1+rnd(1000),gap=1+rnd(50),length=rnd(10000),lo=100000,hi=R*B;
 let pts=[];for(let p=0;p<length;p+=1+rnd(gap*3))if(!pts.length||p-pts[pts.length-1]>=gap)pts.push(p);
 ck(pts.length<=1+length/gap,"wide band separation");
 let d=1+rnd(100000),t=1+rnd(d);
 let k=0,x=t;while(x<=d){k++;x*=R;}
 ck(k<=1+Math.log(d/t)/Math.log(R)+1e-9,"geometric band count");packs++;
}
console.log(JSON.stringify({towers,pays,ratios,packs}));
