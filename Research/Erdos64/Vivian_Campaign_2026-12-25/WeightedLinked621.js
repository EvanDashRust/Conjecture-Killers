// Pass 621: literal rooted simple-path and cut controls.
let seed=0x621bcad;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function pop(x){let c=0;while(x){x&=x-1;c++}return c}
function graph(n,edges,bits){let g=Array(n).fill(0);edges.forEach(([u,v],i)=>{if(bits>>i&1){g[u]|=1<<v;g[v]|=1<<u}});return g}
function reachable(g,start,cut){let seen=start&~cut,old=-1;while(old!==seen){old=seen;for(let i=0;i<g.length;i++)if(seen>>i&1)seen|=g[i]&~cut}return seen}
function cutle(g,A,B,k){if(k<0)return false;for(let mask=0;mask<1<<g.length;mask++){if(pop(mask)>k)continue;if(!(reachable(g,A,mask)&B&~mask))return true}return false}
function linked(g,X){for(let cut=0;cut<1<<g.length;cut++){let remaining=((1<<g.length)-1)&~cut,parts=[];while(remaining){let b=remaining&-remaining,c=reachable(g,b,cut);remaining&=~c;parts.push(pop(c&X))}let total=pop(X&~cut),k=pop(cut);let hit=1;for(let s of parts)hit|=hit<<s;
 // With terminals on closed sides, the separator terminals can be
 // placed on both closed sides; disjoint demand sets require enough
 // distinct terminal names. Direct enumerate disjoint A,B below
 // instead of relying on this quick partition screen.
 if(k===0&&parts.filter(x=>x).length>1)return false;
 }let arr=[];for(let s=X;s;s=(s-1)&X)if(pop(s)<=pop(X)/2)arr.push(s);for(let a of arr)for(let b of arr)if(!(a&b)&&pop(a)===pop(b)&&cutle(g,a,b,pop(a)-1))return false;return true}
function rootMasks(g,pairs,r){let masks=Array(1<<pairs.length).fill(0);let at=Array(g.length).fill(null);for(let i=0;i<pairs.length;i++){let [a,b]=pairs[i];at[a]=[b,i];at[b]=[a,i]}
 function dfs(v,seen,used){masks[used]|=1<<v;let go=g[v]&~seen;while(go){let b=go&-go,idx=31-Math.clz32(b);go^=b;dfs(idx,seen|b,used)}if(at[v]){let [w,j]=at[v],b=1<<w;if(!(seen&b))dfs(w,seen|b,used|1<<j)}}
 dfs(r,1<<r,0);return masks}
function tips(pairs,S,side){let b=0;for(let i=0;i<pairs.length;i++)if(S>>i&1){if(side!==1)b|=1<<pairs[i][0];if(side!==0)b|=1<<pairs[i][1]}return b}
let singleGraphs=0,twoGraphs=0,states=0,cuts=0,weighted=0,reserve=0;
function verify(g,pairs,r,two){let m=pairs.length,N=1<<m,X=tips(pairs,N-1),rm=rootMasks(g,pairs,r),well=two?linked(g,tips(pairs,N-1,0))&&linked(g,tips(pairs,N-1,1)):linked(g,X);
 for(let s=1;s<N;s++)if(rm[s]){states++;let bad=0;for(let j=0;j<m;j++)if(!(s>>j&1)&&!rm[s|1<<j])bad|=1<<j;if(bad){cuts++;let k=pop(s);
   if(two){let side=(r>=g.length/2?1:0)^(k&1);if(!cutle(g,tips(pairs,s,side),tips(pairs,bad,side),k-1))throw Error("two-side cut")}
   else if(!cutle(g,tips(pairs,s),tips(pairs,bad),2*k-1))throw Error("root cut");
   if(well&&pop(bad)>=k)throw Error("blocking");
 }}
 if(well&&reachable(g,1<<r,0)&X){let w=Array.from({length:m},()=>rand(101)),total=w.reduce((a,b)=>a+b,0),s=0;for(let k=0;k<=Math.floor(m/2);k++){
  let best=-1;for(let j=0;j<m;j++)if(!(s>>j&1)&&rm[s|1<<j]&&(best<0||w[j]>w[best]))best=j;if(best<0)throw Error("greedy failure");s|=1<<best;
 }if(2*w.reduce((a,v,j)=>a+((s>>j&1)?v:0),0)<total)throw Error("weight loss");weighted++}
}
for(let n of [4,5]){let pairs=[[0,1],[2,3]],ed=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)ed.push([i,j]);for(let bits=0;bits<1<<ed.length;bits++){let g=graph(n,ed,bits);for(let r=0;r<n;r++)verify(g,pairs,r,false);singleGraphs++}}
for(let it=0;it<350;it++){let n=6+rand(3),ed=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(7)<3)ed.push([i,j]);let g=graph(n,ed,(1<<ed.length)-1);verify(g,[[0,1],[2,3],[4,5]],rand(n),false);singleGraphs++}
for(let side of [3,4]){let n=side*2,ed=[];for(let k=0;k<2;k++)for(let i=0;i<side;i++)for(let j=i+1;j<side;j++)ed.push([k*side+i,k*side+j]);let pairs=Array.from({length:3},(_,i)=>[i,i+side]);let lim=(side===3?1<<ed.length:800);for(let k=0;k<lim;k++){let g=graph(n,ed,side===3?k:rand(1<<ed.length));verify(g,pairs,rand(n),true);twoGraphs++}}
console.log({singleGraphs,twoGraphs,states,cuts,weighted});
// Reserve endpoint tests. Use literal root masks and full tip+reserve
// linkage on the correct end side.
for(let it=0;it<350;it++){let n=8,side=4,ed=[];for(let k=0;k<2;k++)for(let i=0;i<side;i++)for(let j=i+1;j<side;j++)ed.push([k*side+i,k*side+j]);
 let g=graph(n,ed,rand(1<<ed.length)),pairs=[[0,4],[1,5]],r=2,rm=rootMasks(g,pairs,r),X=tips(pairs,3,1)|1<<6|1<<7;
 if(linked(g,X)){for(let s=1;s<4;s++)if((pop(s)&1)&&rm[s]){if(!(rm[s]&((1<<6)|(1<<7))))throw Error("reserve endpoint");reserve++}}
}
console.log({reserve});
// Weighted simultaneous thinning against the strongest adversarially
// allowed unavailable names: reject the highest remaining weights.
let thins=0;for(let it=0;it<10000;it++){let h=1+rand(15),N=40*h+rand(300),t=Math.floor(N/(20*h)),w=Array.from({length:N},()=>rand(1000)).sort((a,b)=>b-a);let chosen=new Set;
 for(let s=0;s<t;s++){let unavailable=new Set(chosen);let b=2*h*s;for(let j=0;j<N&&b>0;j++)if(!unavailable.has(j)){unavailable.add(j);b--}let k=0;while(unavailable.has(k))k++;chosen.add(k)}
 let W=w.reduce((a,b)=>a+b,0),V=w.reduce((a,b,j)=>a+(chosen.has(j)?b:0),0);if(40*h*V<W)throw Error("thinning weight");thins++}
console.log({thins});