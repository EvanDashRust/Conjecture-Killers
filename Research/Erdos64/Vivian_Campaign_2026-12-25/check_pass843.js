// Pass843 deterministic arithmetic / physical controls, not minimum graphs.
const ck=(x,s)=>{if(!x)throw Error(s)},pow=x=>x>=4&&(x&(x-1))===0;
let intervalTests=0,spanTests=0,compatible=0;
for(let l=1;l<=24;l++)for(let u=l;u<=l+20;u++)for(let D of [4,8,16,32,64,128]){
 let A=Math.max(1,D-2*u),B=D-2*l;if(A>B)continue;
 for(let d=1;d<=B+3;d++){let attainable=false;for(let a=l;a<=u;a++)if(l<=D-d-a&&D-d-a<=u)attainable=true;ck(attainable===(A<=d&&d<=B),"interval compatibility");intervalTests++}
 let L=B+1;for(let m=1;m<=L;m++){let d=m-1;if(m>A){ck(A<=d&&d<=B,"block extremes");compatible++}spanTests++}
}
let seed=843;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
let pairs=0,periods=0,fanShifts=0;
for(let t=1;t<=80;t++){
 let M=Array.from({length:t},()=>[1+Math.floor(rand()*20),21+Math.floor(rand()*20),41+Math.floor(rand()*20)]);
 let k=3*t;ck(!pow(k),"nonpower closing rim");for(let u=0;u<k;u++)for(let v=u+1;v<k;v++){
  let i=v%t,j=i+k-(v-u);ck(i<j&&j<4*t&&j%t===u%t,"cyclic placement");
  for(let p of M[u%t])for(let q of M[v%t])ck(p+q+k-(v-u)===q+p+j-i,"same actual length");
  pairs++;
 }periods++;
}
// Analyze a real synthetic fan with multiple proper path prices per rung.
// Interior sites may be bivalent and dyadic cycles may exist in these fixtures.
function graph(n){return Array.from({length:n},()=>new Set())}
function edge(G,x,y){G[x].add(y);G[y].add(x)}
function cycleLengths(G){let ret=new Set();for(let s=0;s<G.length;s++){let P=[s],vis=new Set([s]);function dfs(v){for(let w of G[v]){if(w===s&&P.length>=3){ret.add(P.length)}else if(w>s&&!vis.has(w)){P.push(w);vis.add(w);dfs(w);P.pop();vis.delete(w)}}}dfs(s)}return ret}
let actual=0;for(let z=0;z<24;z++){let t=1+z%3,n=3*t,G=graph(n+1),Y=n;for(let i=0;i<n-1;i++)edge(G,i,i+1);let menus=Array.from({length:t},(_,i)=>[2+Math.floor(rand()*3),5+Math.floor(rand()*3)]);
 for(let i=0;i<n;i++)for(let p of menus[i%t]){let v=i;for(let k=1;k<p;k++){let w=G.length;G.push(new Set());edge(G,v,w);v=w}edge(G,v,Y)}
 let old=cycleLengths(G);edge(G,0,n-1);let now=cycleLengths(G),allowed=new Set(old);allowed.add(n);for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)for(let p of menus[u%t])for(let q of menus[v%t])allowed.add(n-(v-u)+p+q);
 ck([...now].every(x=>allowed.has(x))&&[...allowed].every(x=>now.has(x)),"closed fan full cycle length set");actual++;
}
console.log(JSON.stringify({intervalTests,spanTests,compatible,pairs,periods,actual}));
