// Pass924 exact controls: collision cap, mixed surgery cycle lifts, real spare-route exclusions.
const assert=(b,m)=>{if(!b)throw Error(m)};
let partial=0,cap=0,mixes=0,cycles=0,lifts=0,singletons=0,closures=0;
for(let n=1;n<=6;n++){
 const a=Array(n).fill(-1);
 function dfs(i,used){if(i===n){const E=a.flatMap((x,i)=>x<0?[]:[[i,x]]);partial++;
  if(E.every((x,i)=>E.slice(i+1).every(y=>x.some(z=>y.includes(z))))){assert(E.length<=3,"collision cap");cap=Math.max(cap,E.length);}return;}
  dfs(i+1,used);for(let j=0;j<n;j++)if(!(used&(1<<j))){a[i]=j;dfs(i+1,used|(1<<j));}a[i]=-1;
 }dfs(0,0);
}
const n=5,s=0,y=1,v=i=>2+4*i,b=i=>3+4*i,p=i=>4+4*i,c=i=>5+4*i,N=2+4*n;
const old=Array.from({length:N},()=>new Set());
function edge(g,a,b){assert(a!==b,"loop");g[a].add(b);g[b].add(a);}
for(let i=0;i<n;i++){edge(old,s,v(i));edge(old,v(i),b(i));edge(old,b(i),y);edge(old,v(i),p(i));edge(old,b(i),c(i));}
for(let i=0;i<n;i++){edge(old,p(i),p((i+1)%n));edge(old,c(i),c((i+1)%n));}
function simple(q,g){return new Set(q).size===q.length&&q.every((x,j)=>g[x].has(q[(j+1)%q.length]));}
function allCycles(g,keep,fn){
 for(const a of keep){function dfs(q){const x=q.at(-1);for(const w of g[x]){
  if(w===a&&q.length>=3&&q[1]<q.at(-1))fn(q);
  else if(w>a&&!q.includes(w))dfs(q.concat(w));
 }}dfs([a]);}
}
function path(i,a,z){
 const q=[[p(i),v(i),b(i),c(i)],[p(i),v(i),s],[c(i),b(i),v(i),s],[c(i),b(i),y],[p(i),v(i),b(i),y]];
 for(const r of q){if(r[0]===a&&r.at(-1)===z)return r;if(r[0]===z&&r.at(-1)===a)return r.slice().reverse();}throw Error("leg not in table");
}
const state=Array(n).fill(0);
function run(){
 const I=state.flatMap((t,i)=>t?[i]:[]);if(!I.length||I.length>2)return;
 mixes++;const gone=new Set(I.flatMap(i=>[v(i),b(i)])),g=Array.from({length:N+n},()=>new Set()),keep=[];
 for(let a=0;a<N;a++)if(!gone.has(a)){keep.push(a);for(const z of old[a])if(!gone.has(z))edge(g,a,z);}
 for(const i of I){if(state[i]===1)edge(g,p(i),c(i));else{const w=N+i;keep.push(w);edge(g,w,p(i));edge(g,w,c(i));edge(g,w,state[i]===2?s:y);}}
 assert(keep.every(x=>g[x].size>=3),"degree loss");assert(keep.length<N,"not smaller");
 allCycles(g,keep,Q=>{
  cycles++;let L=[],save=0;
  // rotate to a real vertex: fresh vertices do not have mutual edges
  while(Q[0]>=N)Q=Q.slice(1).concat(Q[0]);
  for(let j=0;j<Q.length;j++){
   let a=Q[j],z=Q[(j+1)%Q.length];assert(a<N,"rotation");
   L.push(a);
   if(z>=N){const i=z-N,w=Q[(j+2)%Q.length],r=path(i,a,w);L.push(...r.slice(1,-1));save+=r.length-3;j++;}
   else if(!old[a].has(z)){
    const i=I.find(i=>state[i]===1&&((p(i)===a&&c(i)===z)||(p(i)===z&&c(i)===a)));
    assert(i!==undefined,"unknown edge");const r=path(i,a,z);L.push(...r.slice(1,-1));save+=r.length-2;
   }
  }
  assert(simple(L,old),"old cycle not simple");assert(L.length-Q.length===save,"saving");assert(save>=0&&save<=2*I.length,"budget");lifts++;
  if(I.length===1&&save>0)singletons++;
 });
}
function enumerate(i){if(i===n){run();return;}for(let a=0;a<4;a++){state[i]=a;enumerate(i+1);}}enumerate(0);
// Path-polynomial checks on real independent legs (no invented hub sharing).
for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j){
 const k=[0,1,2,3,4].find(k=>k!==i&&k!==j);
 const lists=[[p(i),v(i),s,v(j),p(j)], [p(i),v(i),b(i),y,b(j),v(j),p(j)],
 [c(i),b(i),y,b(j),c(j)], [c(i),b(i),v(i),s,v(j),b(j),c(j)],
 [p(i),v(i),s,v(j),b(j),c(j)],[p(i),v(i),s,v(k),b(k),y,b(j),c(j)],
 [p(i),v(i),b(i),c(i)],[p(i),v(i),s,v(k),b(k),y,b(i),c(i)]];
 const lens=[4,6,4,6,5,7,3,7];lists.forEach((q,j)=>{assert(q.length-1===lens[j]&&new Set(q).size===q.length&&q.slice(1).every((x,i)=>old[x].has(q[i])),"closure list");closures++;});
}
console.log(JSON.stringify({partial,cap,mixes,cycles,lifts,singletons,closures}));