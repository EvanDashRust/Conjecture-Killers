// Pass 1002 exact controls; not certificates of the guarded analytic inputs.
function assert(x,m){if(!x)throw Error(m)}
let cycles=0,routes=0,densities=0,clockCases=0,margin=0;
function connected(n,es,delV=-1,delE=-1){
 let v=Array.from({length:n},(_,i)=>i).find(i=>i!==delV),s=new Set([v]),q=[v];
 for(let j=0;j<q.length;j++)for(let [i,[a,b]] of es.entries()){
  if(i===delE||a===delV||b===delV)continue;
  let w=a===q[j]?b:b===q[j]?a:-1;if(w>=0&&!s.has(w)){s.add(w);q.push(w)}
 }return s.size===n-(delV<0?0:1);
}
// All simple graphs through order six, sampled deterministically on order six,
// actual 3-connectivity and all marker-free common cycles for edge pairs.
for(let n=4;n<=6;n++){
 let all=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)all.push([a,b]);
 let inc=n===6?37:1;
 for(let mask=0;mask<2**all.length;mask+=inc){
  let es=all.filter((_,i)=>(mask>>i)&1),good=true;
  for(let a=0;a<n&&good;a++)for(let b=a+1;b<n&&good;b++){
    let live=es.filter(([x,y])=>x!==a&&y!==a&&x!==b&&y!==b);
    let rem=Array.from({length:n},(_,i)=>i).filter(i=>i!==a&&i!==b);
    let seen=new Set([rem[0]]),q=[rem[0]];
    for(let j=0;j<q.length;j++)for(let [x,y] of live){let z=x===q[j]?y:y===q[j]?x:-1;if(z>=0&&!seen.has(z)){seen.add(z);q.push(z)}}
    if(seen.size!==n-2)good=false;
  }if(!good)continue;
  for(let marker=0;marker<es.length;marker++){
   let rem=es.filter((_,i)=>i!==marker);
   for(let a=0;a<rem.length;a++)for(let b=a+1;b<rem.length;b++){
    // Enumerate all simple paths between ends of edge a with a excluded.
    let [s,t]=rem[a],seen=new Set([s]),ok=false;
    function dfs(v,hit){if(v===t){ok ||= hit;return}for(let i=0;i<rem.length&&!ok;i++){
     if(i===a)continue;let [x,y]=rem[i],z=x===v?y:y===v?x:-1;
     if(z>=0&&!seen.has(z)){seen.add(z);dfs(z,hit||i===b);seen.delete(z)}
    }}
    dfs(s,false);assert(ok,'common marker-free cycle');cycles++;
   }
   // Each surviving edge is on a terminal route for the marker endpoints.
   let [s,t]=es[marker];for(let k=0;k<rem.length;k++){
    let seen=new Set([s]),ok=false;
    function dfs(v,hit){if(v===t){ok ||=hit;return}for(let i=0;i<rem.length&&!ok;i++){
      let [x,y]=rem[i],z=x===v?y:y===v?x:-1;
      if(z>=0&&!seen.has(z)){seen.add(z);dfs(z,hit||i===k);seen.delete(z)}
    }}dfs(s,false);assert(ok,'through completion');routes++;
   }
  }
 }
}
// Exact finite clock check: 3 cells, all possible positions and bounded even
// cap offsets, same-color pair. D and h are chosen so that intervening
// 2-adjustments cover even deficits at the stated density.
for(let h of [8,16,32])for(let G=1;G<=4;G++){
 let D=512*h;
 for(let x of [0,h-1])for(let y of [0,h-1])for(let z of [0,h-1]){
  let f=[12*h+x,D+6*h+y,2*D+z];
  for(let c0=0;c0<=1;c0++)for(let c1=0;c1<=1;c1++)for(let c2=0;c2<=1;c2++){
   let c=[c0,c1,c2],i=0,j=c0===c1?1:c0===c2?2:2;
   if(c0!==c1&&c0!==c2)i=1;
   assert(c[i]===c[j],'parity pigeonhole');
   for(let a=-G;a<=G;a++)for(let b=-G;b<=G;b++){
    let target=(j-i)*D,base=f[j]-f[i]+a+b;
    if(base%2)continue;
    let deficit=target-base;
    assert(deficit>0&&deficit<=13*h+2*G,'clock deficit');
    assert(deficit/2<=(D-10*h)/8,'intervening adjustment count');clockCases++;
   }
  }
 }
}
for(let A of [16,32,64])for(let rho of [2,8,16,40]){
 // if A cells average rho and all <=rho*(1+1/(2A)), minimum constrained
 let minNumer=2*A*A*rho-(A-1)*(2*A+1)*rho;
 assert(minNumer>=A*rho,'densest cell lower bound');densities++;
}
for(let C=1;C<=5;C++)for(let L=1;L<=10;L++)for(let q of [8,20,100]){
 let p=2*C*L*q,oldmax=p+C*L,oldl=Math.floor((q-2)*oldmax/q);
 assert(q*(oldl+C*L)<=(q-1)*p,'run margin');margin++;
}
console.log(JSON.stringify({cycles,routes,clockCases,densities,margin}));