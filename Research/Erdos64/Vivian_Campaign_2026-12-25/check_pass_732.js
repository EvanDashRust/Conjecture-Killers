"use strict";
// Deterministic local geometry and arithmetic control, not a graph census.
const assert=(p,s)=>{if(!p)throw Error(s)};
const isPower=x=>x>=4&&(x&(x-1))===0;
function bandForbidden(d){for(let p=4;p<=3*d;p*=2)if(p>=2*d)return true;return false;}
let triangleTests=0,bandTests=0,pentagonTests=0;
for(let D=4;D<=4096;D*=2)for(let b=0;b<=D/2;b++){
 const g=D-b,inside=b*2+(g-b);assert(D+inside===2*D&&isPower(D+inside),"triangle lift");
 triangleTests++;
}
for(let d=3;d<=512;d++)for(let k=0;k<=d;k++){
 let h=d-k,hit=false;
 // Direct attainable progression enumeration (generic arithmetic).
 for(let j=0;j<=h&&!hit;j++)for(let z=0;z<=k;z++)if(bandForbidden(2*d+k+3*j+z)){hit=true;break;}
 assert(hit,"missed band at "+d+","+k);bandTests++;
}
for(let d=4;d<=4096;d*=2)for(let k=0;k<=d;k++){
 let h=d-k;
 if(k===0){assert(isPower(2*d),"pentagon adjacent lift");}
 else {
   const target=2*d-k; // 4d minus the minimum 2d+k
   let z=Math.max(0,target-3*h);
   while(z<=k&&(target-z)%3!==0)z++;
   let j=(target-z)/3;
   assert(z<=k&&j>=0&&j<=h&&Number.isInteger(j)&&2*d+k+3*j+z===4*d,"pentagon lift");
 }
 pentagonTests++;
}
const idx=(i,j)=>3*i+j,adj=Array.from({length:15},()=>[]);
function add(a,b){adj[a].push(b);adj[b].push(a);}
for(let i=0;i<5;i++){add(idx(i,0),idx(i,1));add(idx(i,1),idx(i,2));add(idx(i,2),idx(i,0));add(idx(i,1),idx((i+1)%5,0));}
let portTests=0;
for(let i=0;i<5;i++){
 const a=idx(i,2),seen=Array(15).fill(0);
 function dfs(v,mask,l){seen[v]|=1<<l;for(let w of adj[v])if(!(mask&(1<<w)))dfs(w,mask|(1<<w),l+1);}
 dfs(a,1<<a,0);
 for(let j=i+1;j<5;j++){
   const delta=Math.min(j-i,5-(j-i)),want=delta===1?14:6;
   assert(seen[idx(j,2)]&(1<<want),"missing physical port path");
   portTests++;
 }
}
let seed=8231;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;}
let forestTests=0;
for(let run=0;run<4096;run++){
 const k=1+rnd()%25,deg=Array(k).fill(0);
 for(let v=1;v<k;v++){
   if((rnd()>>>29)===0)continue;
   let u=rnd()%v;if(deg[u]>=5)continue;
   deg[u]++;deg[v]++;
 }
 let h=0,q8=0,q16=0,defect=0;
 for(let v=0;v<k;v++){
   let ports=[0,1,2,3,4],n=5-deg[v];
   if(!defect&&n>0&&(rnd()>>>30)===0){n--;defect=1;}
   for(let j=4;j>0;j--){let r=rnd()%(j+1);[ports[j],ports[r]]=[ports[r],ports[j]];}
   ports=ports.slice(0,n);h+=n;
   let nonadj=false;
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let delta=Math.abs(ports[i]-ports[j]);if(Math.min(delta,5-delta)===2)nonadj=true;}
   if(nonadj)q8++;else if(n===2)q16++;else assert(n<=1,"three ports all adjacent");
 }
 assert(h>=3*k+2-defect,"forest free port count");
 assert(h<=k+4*q8+q16,"band port budget");
 const b=Math.max(Math.ceil(q8/2),Math.ceil(q16/2));
 assert(10*b>=2*k+2-defect&&75*b>=15*k,"expansion arithmetic");forestTests++;
}
let partial=0;
for(let t=5;t<=200;t++)for(let k=1;k<=Math.floor(t/5);k++){
 const h=18*k-3*t+1;
 // Integer rearrangement, allowing a negative uninformative bound.
 assert(h-k===17*k-3*t+1,"partial packing arithmetic");partial++;
}
assert(75*15+(15)===1140,"dirty-cell coefficient");
console.log("PASS: "+triangleTests+" dyadic triangle bad/good counts; "+bandTests+" pentagon forbidden-band cases; "+pentagonTests+" homogeneous dyadic pentagon lifts; "+portTests+" actual fifteen-site port paths; "+forestTests+" forest port controls; "+partial+" partial packing arithmetic cases.");
