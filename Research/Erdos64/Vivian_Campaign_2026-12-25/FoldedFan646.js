// Pass 646 broad-pair and interval-packing controls.
const ck=(x,m)=>{if(!x)throw Error(m)};
let seed=646;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
function stats(A){A.sort((a,b)=>a-b);let h=0,w=0,r=0;
 for(let i=1;i<A.length;i++){h=Math.max(h,A[i]-A[i-1]);r=A[i]===A[i-1]+1?r+1:0;w=Math.max(w,r);}
 return [A[0],A[A.length-1],h,w];
}
let broad=0,dyad=0,packs=0,ratio=0;
for(let z=0;z<50000;z++){
 let A=[],B=[];for(let i=1;i<=30;i++){if(rnd(4)!==0)A.push(i+rnd(3));if(rnd(4)!==0)B.push(i+rnd(3));}
 A=[...new Set(A)];B=[...new Set(B)];if(A.length<2||B.length<2)continue;
 let [a,p,h,w]=stats(A),[b,q,k,v]=stats(B),s=rnd(24);
 if(w<k||v<h)continue;
 const hit=A.some(x=>B.some(y=>{let u=x+y+s;return u>=4&&Number.isInteger(Math.log2(u))}));
 if(!hit){ck(w+v<=a+b+s,"no dyadic broad inequality");}
 if(w+v>a+b+s){ck(hit,"broad conflict forces dyadic");dyad++;}
 broad++;
}
for(let z=0;z<30000;z++){
 const M=50+rnd(100),r=1+rnd(30),T=new Set(Array.from({length:rnd(10)},()=>rnd(M)));
 let bases=[];for(let i=0;i<M;i++)if(!T.has(i)&&rnd(3)===0)bases.push(i);
 const cuts=[-1,...Array.from(T).sort((a,b)=>a-b),M],pairs=[],left=[];
 for(let k=1;k<cuts.length;k++){
  let L=bases.filter(x=>x>cuts[k-1]&&x<cuts[k]),sing=[];
  for(let j=0;j<L.length;){if(j+1<L.length&&L[j+1]-L[j]<=r){pairs.push([L[j],L[j+1]]);j+=2;}else{sing.push(L[j]);j++;}}
  for(let j=1;j<sing.length;j++)ck(sing[j]-sing[j-1]>r,"singletons separated");
  ck(sing.length<=1+(cuts[k]-cuts[k-1])/r,"window count");
  left.push(...sing);
 }
 ck(2*pairs.length+left.length===bases.length,"full accounting");
 for(let i=0;i<pairs.length;i++){
  let[a,b]=pairs[i];ck(![...T].some(t=>a<=t&&t<=b),"T-free span");
  if(i)ck(pairs[i-1][1]<a,"disjoint spans");
 }
 ck(left.length<=cuts.length-1+(M+1)/r+1e-8,"total singleton bound");packs++;
}
for(let it=0;it<25000;it++){
 const r=1+rnd(40);let t=[],m=[];for(let i=0;i<r;i++){let v=1+rnd(100);t.push(v);m.push(rnd(v+1));}
 const ss=m.reduce((a,b)=>a+b,0),mass=t.reduce((s,x,i)=>s+x*m[i],0);
 ck(r*mass>=ss*ss,"regeneration volume");
 ratio++;
}
let balls=0;
for(let z=0;z<8000;z++){
 const n=3+rnd(80),r=1+rnd(15),adj=Array.from({length:n},()=>[]);
 for(let v=1;v<n;v++){let u=rnd(v);adj[v].push(u);adj[u].push(v);}
 const BFS=v=>{let d=Array(n).fill(-1),q=[v];d[v]=0;for(let j=0;j<q.length;j++)for(let w of adj[q[j]])if(d[w]<0){d[w]=d[q[j]]+1;q.push(w);}return d;};
 let picked=[],used=new Set;
 for(let v=0;v<n;v++){let d=BFS(v);if(picked.some(u=>d[u]<=2*r))continue;picked.push(v);let size=0;
 for(let u=0;u<n;u++)if(d[u]<=r){ck(!used.has(u),"disjoint metric balls");used.add(u);size++;}
 ck(size>=Math.min(n,r+1),"connected ball size");}
 ck(picked.length*Math.min(n,r+1)<=n,"metric packing");balls++;
}
console.log(JSON.stringify({broad,dyad,packs,ratio,balls}));
