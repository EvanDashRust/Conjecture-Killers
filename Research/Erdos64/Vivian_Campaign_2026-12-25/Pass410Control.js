/* Pass 410 independent arithmetic, small packing, and tree spacing controls. */
"use strict";
let s=0x410cabc;function r(n){s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;}
function ok(x,m){if(!x)throw Error(m);}
function K(mu){return 2*Math.ceil(Math.log2(2*mu+1))+2;}
function T(q){return q===0?0:32*q*(1+Math.ceil(Math.log2(q+1)));}
let out={rankThresholds:0,rankDyadicChecks:0,subcubicGraphs:0,subcubicCycles:0,packingRankChecks:0,porterRankIdentities:0,earHighRows:0,eligibleEarRows:0,closedHighRows:0,weightedTreeFixtures:0,weightedContacts:0,weightedBalls:0,orderedPairTests:0,contactCoverTests:0};
for(let q=1;q<=1800;q++){
 let U=T(q);
 for(let t=0;t<20;t++){let lo=U*2**t,hi=2*lo-1;ok(lo>q*K(hi),"rank upper shell");out.rankDyadicChecks++;}
 out.rankThresholds++;
}
function graph(n){return Array.from({length:n},()=>new Set());}
function add(G,a,b){if(a!==b){G[a].add(b);G[b].add(a);}}
function rank(G){let n=G.length,e=G.reduce((sum,x)=>sum+x.size,0)/2,c=0,seen=new Set();for(let u=0;u<n;u++)if(!seen.has(u)){c++;let q=[u];seen.add(u);for(let i=0;i<q.length;i++)for(let v of G[q[i]])if(!seen.has(v)){seen.add(v);q.push(v);}}return e-n+c;}
for(let run=0;run<900;run++){
 let n=6+r(8),G=graph(n);for(let j=0;j<10*n;j++){let u=r(n),v=r(n);if(G[u].size<3&&G[v].size<3)add(G,u,v);}
 let cs=[];
 for(let a=0;a<n;a++){function dfs(u,mask,path){for(let v of G[u])if(v===a&&path.length>=3&&path[1]<path[path.length-1])cs.push(mask);else if(v>a&&!(mask&(1<<v)))dfs(v,mask|(1<<v),[...path,v]);}dfs(a,1<<a,[a]);}
 let best=new Map([[0,0]]);for(let z of [...new Set(cs)])for(let [m,k] of [...best])if(!(m&z)){let u=m|z;best.set(u,Math.max(best.get(u)||0,k+1));}
 let q=Math.max(...best.values()),mu=rank(G);ok(mu<=q*K(mu),"subcubic packing rank");if(q)ok(mu<T(q),"explicit rank");else ok(mu===0,"forest");out.subcubicGraphs++;out.subcubicCycles+=cs.length;out.packingRankChecks++;
}
for(let i=0;i<1500;i++){
 let g=1+r(12),G=graph(5*g);
 for(let j=0;j<g;j++)for(let k=0;k<5;k++)add(G,5*j+k,5*j+(k+1)%5);
 let used=new Set(),m=0;
 for(let j=0;j<7*g;j++){let a=r(5*g),b=r(5*g);if(a===b||used.has(a)||used.has(b)||G[a].has(b))continue;
  used.add(a);used.add(b);let v=G.length;G.push(new Set());add(G,a,v);add(G,v,b);m++;
 }
 let mu=rank(G),e=G.reduce((s,x)=>s+x.size,0)/2,c=mu-e+G.length;
 ok(mu===m+c,"cycle port rank identity");out.porterRankIdentities++;
}
for(let z=0;z<24000;z++){
 let n=3+r(70),h=Array(n).fill(0);for(let i=0;i<n;i++)if(r(3)===0&&!h[(i+n-1)%n]&&!(i===n-1&&h[0]))h[i]=1;
 let R=h.reduce((a,b)=>a+b,0),a=r(n),b=(a+1+r(n-1))%n,eps=h[a]+h[b],len=1+r(70),E=Array(len+1).fill(0);E[0]=h[a];E[len]=h[b];if(len===1&&E[0]&&E[1])continue;
 for(let i=1;i<len;i++)if(r(3)===0&&!E[i-1]&&(i!==len-1||!E[len]))E[i]=1;
 let t=E.reduce((a,b)=>a+b,0)-eps,arc=0;
 for(let i=a;;i=(i+1)%n){arc+=h[i];if(i===b)break;}
 let alt=R+eps-arc;
 ok(2*t+eps<=len,"high incidence bounded by path edges");out.earHighRows++;
 if(Math.min(arc,alt)+t>=R){ok(R<=2*t+eps&&R<=len,"minimum-high path length");out.eligibleEarRows++;}
 let L=3+r(70),M=Math.floor(L/2),R2=1+r(M);ok(2*R2<=L,"closed high count");out.closedHighRows++;
}
function wd(G,H,start){let D=new Map([[start,0]]),q=[start];for(let i=0;i<q.length;i++)for(let v of G[q[i]])if(!D.has(v)){D.set(v,D.get(q[i])+(H.has(q[i])?1:0)+(H.has(v)?1:0));q.push(v);}return D;}
for(let z=0;z<2500;z++){
 let n=3+r(100),G=graph(n);for(let i=1;i<n;i++)add(G,i,r(i));
 let H=new Set();for(let a=0;a<n;a++)if(r(3)===0&&[...G[a]].every(b=>!H.has(b)))H.add(a);
 let m=3+r(6),rho=m-2,a=[];
 let Ds=Array.from({length:n},(_,i)=>wd(G,H,i));
 for(let j=0;j<2*n;j++){let v=r(n);if(!a.includes(v)&&a.every(w=>Ds[v].get(w)>=2*m-2))a.push(v);}
 if(a.length>=2){let used=new Set(),s=0;for(let v of a){let B=[...Ds[v]].filter(([x,d])=>d<=rho).map(([x])=>x);let count=B.filter(x=>H.has(x)).length;ok(count>=Math.ceil(rho/2),"weighted ball highs");for(let x of B){ok(!used.has(x),"weighted balls disjoint");used.add(x);}s+=count;out.weightedBalls++;}ok(s<=H.size,"high packing count");}
 out.weightedTreeFixtures++;out.weightedContacts+=a.length;
}
for(let z=0;z<12000;z++){
 let n=10+r(20),a=Array.from({length:n},(_,i)=>i);
 for(let i=n-1;i>0;i--){let j=r(i+1);[a[i],a[j]]=[a[j],a[i]];}
 let inc=Array(n).fill(1),dec=Array(n).fill(1);for(let i=0;i<n;i++)for(let j=0;j<i;j++){if(a[j]<a[i])inc[i]=Math.max(inc[i],inc[j]+1);else dec[i]=Math.max(dec[i],dec[j]+1);}
 ok(Math.max(...inc,...dec)>=4,"four monotone connectors");out.orderedPairTests++;
}
for(let z=0;z<4000;z++){
 let n=4+r(50),E=[];for(let j=0;j<3*n;j++){let a=r(n),b=r(n);if(a!==b)E.push([a,b]);}
 let used=new Set(),m=0;for(let [a,b] of E)if(!used.has(a)&&!used.has(b)){used.add(a);used.add(b);m++;}
 ok(E.every(([a,b])=>used.has(a)||used.has(b))&&used.size===2*m,"maximal matching cover");out.contactCoverTests++;
}
console.log(JSON.stringify(out,null,2));
