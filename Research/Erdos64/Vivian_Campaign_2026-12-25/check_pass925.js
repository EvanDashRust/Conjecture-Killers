// Pass925 all mixed degree-neutral switch controls on small actual graphs.
const assert=(b,m)=>{if(!b)throw Error(m)};
let comparisons=0,cycles=0,noConflict=0,oneMerge=0,oneSplit=0,two=0,reserves=0,oldCycles=0;
const n=4,s=0,y=1,v=i=>2+4*i,b=i=>3+4*i,p=i=>4+4*i,c=i=>5+4*i,N=2+5*n,r=i=>2+4*n+i;
function edge(g,a,b){assert(a!==b,"loop");g[a].add(b);g[b].add(a);}
const key=(a,b)=>a<b?a+":"+b:b+":"+a;
function build(mode){
 const g=Array.from({length:N},()=>new Set());
 for(let i=0;i<n;i++){for(const [a,z] of [[s,v(i)],[v(i),b(i)],[b(i),y],[v(i),p(i)],[b(i),c(i)],[p(i),p((i+1)%n)],[c(i),c((i+1)%n)]])edge(g,a,z);
  if(mode){edge(g,p(i),r(i));edge(g,r(i),c(mode===1?i:(i+1)%n));}}
 return g;
}
function path(i,a,z,t){let L=t===1?[[p(i),v(i),s],[c(i),b(i),y]]:[[p(i),v(i),b(i),y],[c(i),b(i),v(i),s]];
 for(const q of L){if(q[0]===a&&q.at(-1)===z)return q;if(q[0]===z&&q.at(-1)===a)return q.slice().reverse();}throw Error("path");}
function splitCycles(edges){const g=new Map();for(const [a,b] of edges){if(!g.has(a))g.set(a,[]);if(!g.has(b))g.set(b,[]);g.get(a).push(b);g.get(b).push(a);}
 assert([...g.values()].every(a=>a.length===2),"not 2regular");let U=new Set(g.keys()),out=[];
 while(U.size){let a=U.values().next().value,q=[a],prev=-1,x=a;for(;;){let z=g.get(x).find(z=>z!==prev);if(z===a)break;assert(!q.includes(z),"bad component");q.push(z);prev=x;x=z;}q.forEach(x=>U.delete(x));out.push(q);}return out;}
function allCycles(g,keep,fn){for(const a of keep){function dfs(q){for(const z of g[q.at(-1)]){if(z===a&&q.length>=3&&q[1]<q.at(-1))fn(q);else if(z>a&&!q.includes(z))dfs(q.concat(z));}}dfs([a]);}}
function verify(mode){
 const old=build(mode),state=Array(n).fill(0);
 function run(){
  const I=state.flatMap((t,i)=>t?[i]:[]);if(!I.length)return;
  comparisons++;const gone=new Set(I.flatMap(i=>[v(i),b(i)])),g=Array.from({length:N},()=>new Set()),keep=[];
  for(let a=0;a<N;a++)if(!gone.has(a)){keep.push(a);for(const z of old[a])if(!gone.has(z))edge(g,a,z);}
  const newMap=new Map();
  for(const i of I){const t=state[i];for(const [a,z] of [[p(i),t===1?s:y],[c(i),t===1?y:s]]){edge(g,a,z);newMap.set(key(a,z),[i,t]);}}
  assert(keep.every(x=>g[x].size===old[x].size),"degree changed");assert(keep.length===N-2*I.length,"size");
  allCycles(g,keep,Q=>{
   cycles++;const E=Q.map((x,j)=>[x,Q[(j+1)%Q.length]]),used=E.map(([a,z])=>newMap.get(key(a,z))).filter(Boolean);
   const C=I.filter(i=>state[i]===2&&used.filter(([j])=>i===j).length===2);
   assert(C.length<=2,"too many conflicts");const a=used.filter(([i,t])=>t===1).length,B=used.filter(([i,t])=>t===2&&!C.includes(i)).length;
   const E2=E.filter(([x,z])=>{let q=newMap.get(key(x,z));return !q||!C.includes(q[0]);});
   const new2=new Map(newMap);
   for(const i of C){E2.push([p(i),s],[c(i),y]);new2.set(key(p(i),s),[i,1]);new2.set(key(c(i),y),[i,1]);}
   const F=splitCycles(E2);
   if(C.length===0){assert(F.length===1,"no conflict split");noConflict++;}
   if(C.length===2){assert(F.length===1,"double conflict split");two++;}
   if(C.length===1){assert(F.length<=2,"single conflict >2");if(F.length===1)oneMerge++;else oneSplit++;}
   let L=F.map(R=>R.flatMap((x,j)=>{const z=R[(j+1)%R.length],q=new2.get(key(x,z));return q?[x,...path(q[0],x,z,q[1]).slice(1,-1)]:[x];}));
   const all=L.flat();assert(new Set(all).size===all.length,"shared old site");for(const q of L)assert(q.every((x,j)=>old[x].has(q[(j+1)%q.length])),"not old cycle");
   assert(all.length===Q.length+a+2*B+2*C.length,"exact total");oldCycles+=L.length;
   if(C.length===1&&F.length===2){
    const i=C[0],k=Array.from({length:n},(_,j)=>j).find(j=>state[j]===0&&!all.includes(v(j))&&!all.includes(b(j)));
    if(k!==undefined){
     const remove=new Set([key(p(i),v(i)),key(v(i),s),key(c(i),b(i)),key(b(i),y)]);
     const EE=L.flatMap(q=>q.map((x,j)=>[x,q[(j+1)%q.length]])).filter(([x,z])=>!remove.has(key(x,z)));
     EE.push([p(i),v(i)],[v(i),b(i)],[b(i),c(i)],[s,v(k)],[v(k),b(k)],[b(k),y]);
     const RR=splitCycles(EE);assert(RR.length===1&&RR[0].length===all.length+2,"reserve assembly");assert(RR[0].every((x,j)=>old[x].has(RR[0][(j+1)%RR[0].length])),"reserve not old");reserves++;
    }
   }
  });
 }
 function en(i){if(i===n){run();return;}for(let a=0;a<3;a++){state[i]=a;en(i+1);}}en(0);
}
for(let m=0;m<3;m++)verify(m);
console.log(JSON.stringify({comparisons,cycles,noConflict,oneMerge,oneSplit,two,reserves,oldCycles}));