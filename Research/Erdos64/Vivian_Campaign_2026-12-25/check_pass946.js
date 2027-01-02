// Pass946 exact two-end shift controls and real/formal packing replay.
const assert=(b,m)=>{if(!b)throw Error(m)};
let seed=401;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
let cases=0,linear=0,negative=0,pack=0,trim=0;
function power(a,b){for(let p=4;p<=b;p*=2)if(p>=a)return true;return false;}
for(let k=0;k<20000;k++){
 const t=1+rnd()%70,l=1+rnd()%120,E=rnd()%t,u=2*l+E,W=u-l,sigma=rnd()%8;
 if(power(t+l,t+u))continue;let T=4;while(T<t+l)T*=2;const g=T-t-u;
 const h=W+1-2*sigma;if(h<=0)continue;
 const d1=rnd()%h,d2=rnd()%h,G=rnd()%Math.max(1,h),e=[0,...Array.from({length:3},()=>rnd()%(2*sigma+1)-sigma)];
 const betas=[0,d1+e[1],d2+e[2],d1+d2+e[3]],low=betas.map(x=>t+l+x),up=low.map(x=>x+W+G);
 for(const [a,b] of [[0,1],[0,2],[1,3],[2,3]])assert(Math.abs(low[a]-low[b])<=W+1,"adjacent end choice");
 if(up.some((v,i)=>power(low[i],v)))continue;
 let max=Math.max(...up);assert(max<T&&G+d1+d2+e[3]<g,"endpoint union");
 if(e[3]<0)negative++;cases++;
 const a=rnd()%(t+1),c=a+G+d1+d2;assert(c<2*t-E+sigma,"parity cap");linear++;
}
function simplePaths(g,s,z,proper,A,B){let paths=[];function f(q){const x=q.at(-1);if(z.has(x)){paths.push(q);return;}
 for(const y of g[x])if(!q.includes(y)&&(!proper||q.length===0||!A.has(y)))f(q.concat(y));}f([s]);return paths;}
for(let t=0;t<220;t++){
 const A=new Set([0,1]),B=new Set([2,3]),n=8,alpha=n,omega=n+1,g=Array.from({length:n+2},()=>[]);
 function e(a,b){g[a].push(b);g[b].push(a);}
 for(let i=0;i<4;i++)e(i,4+rnd()%4);
 for(let i=4;i<7;i++)e(i,i+1);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if((i>=4||j>=4)&&!g[i].includes(j)&&rnd()%8===0)e(i,j);
 for(const a of A)e(alpha,a);for(const b of B)e(b,omega);
 const formal=simplePaths(g,alpha,new Set([omega]),false,A,B),physical=[];
 // actual path length weight: physical vertex-list length-1, formal length-3.
 for(const a of A){
  const gg=g.slice(0,n).map(q=>q.filter(x=>x<n));
  physical.push(...simplePaths(gg,a,B,true,A,B));
 }
 const disj=(a,b)=>!a.some(x=>b.includes(x));let fm=Infinity,pm=Infinity;
 for(let i=0;i<formal.length;i++)for(let j=i+1;j<formal.length;j++){
  const x=formal[i].slice(1,-1),y=formal[j].slice(1,-1);if(!disj(x,y))continue;
  fm=Math.min(fm,formal[i].length+formal[j].length-6);
  for(const Q of [x,y]){let end=Q.findIndex(x=>B.has(x)),st=0;for(let k=0;k<end;k++)if(A.has(Q[k]))st=k;assert(end>st,"trim");trim++;}
 }
 for(let i=0;i<physical.length;i++)for(let j=i+1;j<physical.length;j++)if(disj(physical[i],physical[j]))pm=Math.min(pm,physical[i].length+physical[j].length-2);
 assert(fm===pm,"formal packing equivalence");pack++;
}
console.log(JSON.stringify({cases,linear,negative,pack,trim}));