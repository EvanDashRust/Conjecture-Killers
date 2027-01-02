// Pass927 finite weighted cycle inventory, fixed-scale graph constraints, exact orientation countercontrol.
const assert=(b,m)=>{if(!b)throw Error(m)};
let inventories=0,skeletonCycles=0,assignments=0,typePaths=0,typeCycles=0,clauseTests=0;
const expected=["0,6","1,4","1,5","1,6","1,7","1,8","1,9","2,3","2,7"];
for(let m=3;m<=7;m++)for(let qtype=0;qtype<2;qtype++){
 const s=0,y=1,v=i=>2+4*i,b=i=>3+4*i,p=i=>4+4*i,c=i=>5+4*i,g=Array.from({length:2+4*m},()=>[]);
 const edge=(a,z,w)=>{g[a].push([z,w]);g[z].push([a,w]);};
 for(let i=0;i<m;i++)for(const [a,z] of [[s,v(i)],[v(i),b(i)],[b(i),y],[v(i),p(i)],[b(i),c(i)]])edge(a,z,0);
 const q=qtype?p(1):c(1);edge(p(0),q,1);edge(q,c(0),1);
 const prices=new Set();
 for(let a=0;a<g.length;a++){
  function f(x,Q,k,l){for(const [z,w] of g[x]){
    if(z===a&&Q.length>=3&&Q[1]<Q.at(-1)){prices.add([k+w,l+1-w].join(","));skeletonCycles++;}
    else if(z>a&&!Q.includes(z))f(z,Q.concat(z),k+w,l+1-w);
  }}f(a,[a],0,0);
 }
 assert(JSON.stringify([...prices].sort())===JSON.stringify(expected),"skeleton inventory");inventories++;
 for(let mask=0;mask<1<<m;mask++){
  const P=i=>!!(mask&(1<<i)),C=i=>!P(i),Q=qtype?P(1):C(1);
  assert(Q===P(0)||Q===C(0),"assignment escaped");assignments++;
 }
}
for(let n=2;n<=14;n++)for(let mask=0;mask<1<<n;mask++){
 const color=i=>!!(mask&(1<<i));
 const two=Array.from({length:n-2},(_,i)=>i).every(i=>color(i)!==color(i+2));
 if(two){typePaths++;if(n>=5)assert(color(0)===color(4),"four-step recurrence");}
 if(n>=3&&Array.from({length:n},(_,i)=>i).every(i=>color(i)!==color((i+2)%n))){assert(n%4===0,"cycle period");typeCycles++;}
}
// Verify exact clause representation for three arms and two bare connecting paths,
// using the weighted complement and unit switched edges.
for(const T of [4,8,16,32]){
 const m=3,s=0,y=1,p=i=>2+2*i,c=i=>3+2*i,N=2+2*m;
 const A=Array.from({length:N},()=>[]),cl=new Set();
 function e(a,z,w,i=-1,t=-1){A[a].push({z,w,i,t});A[z].push({z:a,w,i,t});}
 e(p(0),p(1),T-2);e(p(1),c(0),T-2);
 for(let i=0;i<m;i++){e(p(i),s,1,i,0);e(c(i),y,1,i,0);e(p(i),y,1,i,1);e(c(i),s,1,i,1);}
 function scan(mask,collect){
  let found=false;
  for(let a=0;a<N;a++){function dfs(q,len,req){for(const {z,w,i,t} of A[q.at(-1)]){
   if(mask!==null&&i>=0&&((mask>>i)&1)!==t)continue;
   if(i>=0&&req.has(i)&&req.get(i)!==t)continue;
   const r=new Map(req);if(i>=0)r.set(i,t);
   if(z===a&&q.length>=3&&q[1]<q.at(-1)){
    let L=len+w;if(L>=4&&(L&(L-1))===0){found=true;assert(r.size>0&&r.size<=4,"clause width");if(collect)cl.add(JSON.stringify([...r.entries()].sort((a,b)=>a[0]-b[0])));}
   }else if(z>a&&!q.includes(z))dfs(q.concat(z),len+w,r);
  }}dfs([a],0,new Map());}return found;
 }
 scan(null,true);
 for(let mask=0;mask<1<<m;mask++){const truth=[...cl].some(str=>JSON.parse(str).every(([i,t])=>((mask>>i)&1)===t));assert(truth===scan(mask,false)&&truth,"clause mismatch");clauseTests++;}
}
console.log(JSON.stringify({inventories,skeletonCycles,assignments,typePaths,typeCycles,clauseTests}));