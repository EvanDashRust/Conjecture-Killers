// Pass 495 arithmetic and metric controls; standalone Node.js or JS runtime.
const assert=(x,m)=>{if(!x)throw Error(m)};
const powerIn=(a,b)=>{for(let p=4;p<=b;p*=2)if(p>=a)return true;return false};
let pair=0,mixed=0,checked=0;
for(let l=1;l<=12;l++)for(let m=1;m<=12;m++)for(let u=l;u<=3*l+8;u++)for(let v=m;v<=3*m+8;v++)for(let t=1;t<=30;t++){
 if(u-2*l+v-2*m>=t-2){assert(powerIn(l+m+t,u+v+t),"pair interval");pair++}
}
for(let l=1;l<=16;l++)for(let u=l;u<=4*l+16;u++)for(let c=1;c<=20;c++)for(let t=1;t<=30;t++){
 if(u-2*l>=c+t-2){assert(powerIn(l+c+t,u+c+t),"mixed interval");mixed++}
}
let state=495, rnd=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n};
let balls=0,marked=0,largest=0;
for(let sample=0;sample<3500;sample++){
 const n=2+rnd(95), adj=Array.from({length:n},()=>[]);
 const edge=(a,b)=>{if(a!==b&&!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}};
 for(let i=1;i<n;i++)edge(i,rnd(i));
 for(let i=0;i<rnd(n);i++)edge(rnd(n),rnd(n));
 let dist=adj.map((_,i)=>{let d=Array(n).fill(-1), q=[i];d[i]=0;for(let k=0;k<q.length;k++)for(let x of adj[q[k]])if(d[x]<0){d[x]=d[q[k]]+1;q.push(x)}return d});
 let centers=[];
 for(let a=0;a<n;a++){let e=rnd(8);if(centers.every(([b,f])=>dist[a][b]>=e+f+3))centers.push([a,e]);}
 if(centers.length>=2){let occupied=new Set(),sum=0;for(let [a,e] of centers){
 const ball=dist[a].map((d,x)=>d<=e?x:-1).filter(x=>x>=0);
 assert(ball.length>=e+1,"geodesic volume");sum+=e+1;
 for(let x of ball){assert(!occupied.has(x),"overlap");occupied.add(x)}
 balls++;}assert(sum<=n,"sum bound");marked+=centers.length;largest=Math.max(largest,centers.length);}
 for(let r=1;r<=10;r++){let h=centers.filter(([,e])=>e>=r).length;assert(h<=1+n/(r+1),"high count")}
}
let abs=0;
for(let Q=1;Q<=12;Q++)for(let R=2*Q;R<=2*Q+4;R++)for(let b=0;b<=12;b++)for(let h=0;h<=35;h++)for(let n=1;n<=450;n++){
 if(n<=Q*(b+h+1)&&h<=1+n/(R+1)){assert(n<=2*Q*(b+2),"absorption");abs++}
}
console.log("Two genuine interval criterion: "+pair+" cases");
console.log("One interval and fixed physical route: "+mixed+" cases");
console.log("Separated ball fixtures: 3500; balls checked "+balls+"; marks "+marked+"; max simultaneous "+largest);
console.log("Absorption hypotheses satisfied: "+abs+" integer cases");
console.log("All controls passed. Arithmetic/metric fixtures only; no inherited graph theorem or Lean verification claimed.");
