console.log(JSON.stringify(// Pass353: near-doubling pair-band and adaptive paid offset controls.
(function(){
let graphs=0,lists=0,passing=0,cycles=0,one=0,two=0,longIndividual=0,tight=0,adaptive=0,lpChecks=0,seed=353;
const rng=(m)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%m;};
const assert=(c,m)=>{if(!c)throw Error(m);};
function D(lo,hi){let d=2;while(2*d<lo)d*=2;return d<lo&&hi<2*d?d:0;}
function paths(A,s,t){let out=[];function dfs(p){let v=p.at(-1);if(v===t){out.push(p);return;}for(let u of A[v])if(!p.includes(u))dfs([...p,u]);}dfs([s]);return out;}
function circuitMasks(n,E){
 let A=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++){let [u,v]=E[i];A[u].push([v,i]);A[v].push([u,i]);}
 let C=new Set();
 function dfs(start,p,used){let u=p.at(-1);for(let [v,e] of A[u]){
 if(v===start&&p.length>=3){C.add([...used,e].sort((a,b)=>a-b).join(","));continue;}
 if(v>start&&!p.includes(v))dfs(start,[...p,v],[...used,e]);
 }}
 for(let i=0;i<n;i++)dfs(i,[i],[]);
 return [...C].map(x=>x.split(",").map(Number));
}
for(let g=0;g<200;g++){
 let n=4+rng(5),E=[],A=Array.from({length:n},()=>[]);
 function add(u,v){if(!A[u].includes(v)){A[u].push(v);A[v].push(u);E.push([u,v,1,1,null]);}}
 for(let i=1;i<n;i++)add(i-1,i);
 for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(rng(12)===0)add(i,j);
 // Core circumference <=2L, since n<=2L; shortest distances also <=L.
 let L=n-1,pairs=[];
 for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(!A[u].includes(v)){
  let ls=paths(A,u,v).map(x=>x.length-1),d=Math.min(...ls),b=Math.max(...ls);
  for(let a of [-1,0])for(let r=1;r<d;r++)if(b+a+1<=2*r){
   let power=2**(5+rng(4)),ell=power-r;if(ell<2*L)continue;
   assert(ls.every(y=>D(ell+y,2*ell+a+y)===power),"single pair band");
   pairs.push([u,v,ell,2*ell+a, {r,power,a}]);
  }
 }
 if(!pairs.length)continue;graphs++;
 for(let j=0;j<25;j++){
  let F=[],used=new Set(),k=1+rng(5);
  for(let i=0;i<k;i++){let e=pairs[rng(pairs.length)],key=e[0]*n+e[1];if(!used.has(key)){used.add(key);F.push(e);}}
  let edges=[...E,...F],masks=circuitMasks(n,edges),all=true,records=[],tightEdges=[];
  for(let mask of masks){
   let I=mask.filter(i=>i>=E.length).map(i=>i-E.length);if(!I.length)continue;cycles++;
   let y=mask.length-I.length,lo=y,hi=y,rs=0,powers=0;
   for(let i of I){lo+=F[i][2];hi+=F[i][3];rs+=F[i][4].r;powers+=F[i][4].power;}
   let b=D(lo,hi);if(!b){all=false;continue;}
   if(I.length<=3){let min=Math.min(...I.map(i=>F[i][4].power));assert(Math.abs(b-powers)<min,"three-power error");}
   if(I.length===1)one++;if(I.length===2)two++;if(I.length>=3)longIndividual++;
   records.push({I,y,rs,b,powers});
   if(I.length===2&&y===rs+1){tight++;tightEdges.push(I);}
  }
  lists++;
  if(all){
   passing++;
   for(let z of records){assert(z.I.length<=2&&z.b===z.powers&&z.y>=z.rs+1,"passing list with >=3 pairs or unpaid band");}
   for(let i=0;i<10;i++){
    let sig=F.map(()=>rng(3)/2);
    if(tightEdges.some(([u,v])=>sig[u]+sig[v]>1))continue;
    for(let {I,y,rs} of records)assert(y>=rs+I.reduce((q,i)=>q+sig[i],0),"adaptive charge");
    adaptive++;
   }
  }
 }
}
// Convex combinations of half-Hamilton cycles satisfy all unit-degree/cut constraints.
for(let t=3;t<=8;t++)for(let j=0;j<150;j++){
 let X=Array.from({length:t},()=>Array(t).fill(0)),N=1+rng(8);
 for(let k=0;k<N;k++){
  let v=Array.from({length:t},(_,i)=>i);for(let i=t-1;i>0;i--){let h=rng(i+1);[v[i],v[h]]=[v[h],v[i]];}
  for(let i=0;i<t;i++){let a=v[i],b=v[(i+1)%t];X[a][b]+=.5/N;X[b][a]+=.5/N;}
 }
 for(let i=0;i<t;i++){assert(Math.abs(X[i].reduce((a,b)=>a+b,0)-1)<1e-7,"degree");for(let j=i+1;j<t;j++)assert(X[i][j]<=.5000001,"pair cap");}
 for(let mask=1;mask<2**t-1;mask++){let z=0;for(let i=0;i<t;i++)for(let j=i+1;j<t;j++)if((mask>>i&1)!==(mask>>j&1))z+=X[i][j];assert(z>=.9999999,"cut");}
 lpChecks++;
}
return {graphs,lists,passing,cycles,one,two,longIndividual,tight,adaptive,lpChecks,status:"passed"};
})(),null,2));
