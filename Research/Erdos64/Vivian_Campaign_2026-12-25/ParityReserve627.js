// Pass 627 finite controls: parity-reserve reversals, matching order,
// and three-tip local tree geometry. Node; not graph theorem proof.
const ok=(b,m)=>{if(!b)throw Error(m)};
let stats={permutations:0,reversals:0,tripods:0,matchingCovers:0};
let seed=717821;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function test(pi){let n=pi.length,x=Array.from({length:n},(_,i)=>2*i+1),y=Array.from({length:n},(_,i)=>2*n+5+2*i),l=pi.map((_,i)=>1+(i%4)),s=0,t=4*n+6,rx=2*n+1,ry=2*n+3;
 let inc=Array(n).fill(1),dec=Array(n).fill(1);for(let j=0;j<n;j++)for(let i=0;i<j;i++)if(pi[i]<pi[j])inc[j]=Math.max(inc[j],inc[i]+1);else dec[j]=Math.max(dec[j],dec[i]+1);
 ok(Math.max(...inc)*Math.max(...dec)>=n,"rank cover");stats.permutations++;
 let Q=[...Array.from({length:rx+1},(_,i)=>i),10000,ry,...Array.from({length:t-ry},(_,i)=>ry+1+i)],len=t-ry+rx+2;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(pi[i]<pi[j]){
 let segment=(a,b)=>{let A=[];for(let k=a;;k+=(a<=b?1:-1)){A.push(Q[k]);if(k==b)break}return A};
 let ix=Q.indexOf(x[i]),jx=Q.indexOf(x[j]),iy=Q.indexOf(y[pi[i]]),jy=Q.indexOf(y[pi[j]]);
 let out=[...segment(0,ix),...segment(iy,jx),...segment(jy,Q.length-1)];
 ok(new Set(out).size==out.length&&out.includes(10000),"preserved reserve with simple base visits");
 let distance=(ix)+(iy-jx)+(Q.length-1-jy)+l[i]+l[j];
 ok(distance==len+l[i]+l[j]-(x[j]-x[i])-(y[pi[j]]-y[pi[i]]),"length formula");stats.reversals++}
}
function perm(a,i){if(i==a.length){test(a);return}for(let j=i;j<a.length;j++){[a[i],a[j]]=[a[j],a[i]];perm(a,i+1);[a[i],a[j]]=[a[j],a[i]]}}
for(let n=2;n<=7;n++)perm(Array.from({length:n},(_,i)=>i),0);
for(let k=0;k<5000;k++){let a=1+Math.floor(rnd()*25),b=1+Math.floor(rnd()*25),c=1+Math.floor(rnd()*25);ok((a+b)+(b+c)-(a+c)==2*b&&b>0,"tripod inequality");stats.tripods++;
 let n=10+Math.floor(rnd()*100),E=[];for(let i=0;i<n;i++){let t=Math.floor(rnd()*n);if(i!=t)E.push([i,t])}let Y=new Set;for(let [s,t] of E)if(!Y.has(s)&&!Y.has(t)){Y.add(s);Y.add(t)}ok(E.every(([s,t])=>Y.has(s)||Y.has(t)),"maximal matching cover");ok(E.filter(([s,t])=>!Y.has(s)&&!Y.has(t)).length==0,"cover residual");stats.matchingCovers++}
console.log(JSON.stringify(stats));
