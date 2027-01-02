// Pass 1018: weighted owner tree and independent ladder absorption controls.
"use strict";
function assert(b,s){if(!b)throw Error(s);}
function* perms(A){if(!A.length){yield [];return;}for(let i=0;i<A.length;i++)for(const a of perms(A.filter((_,j)=>j!==i)))yield [A[i],...a];}
function run(){
 let trees=0,pairs=0,triples=0,ladders=0,absorb=0;
 // Tree cores: star and two branched shapes. All contact leaves have their own edge.
 const configs=[
 {core:[],attach:[0,0,0,0,0]},
 {core:[[0,1,2]],attach:[0,0,1,1,1]},
 {core:[[0,1,2],[1,2,1]],attach:[0,0,1,2,2]}
 ];
 for(const {core,attach} of configs)for(let mask=0;mask<32;mask++){
   const n0=1+Math.max(...attach),N=n0+attach.length,leaves=attach.map((_,i)=>n0+i);
   const E=core.concat(attach.map((u,i)=>[u,n0+i,1+(mask>>i&1)])),total=E.reduce((s,e)=>s+e[2],0);
   const d=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?0:Infinity));for(const [x,y,w] of E)d[x][y]=d[y][x]=w;
   for(let k=0;k<N;k++)for(let i=0;i<N;i++)for(let j=0;j<N;j++)d[i][j]=Math.min(d[i][j],d[i][k]+d[k][j]);
   for(const P of perms(leaves)){
     const c=[0];for(let i=1;i<P.length;i++)c.push(c.at(-1)+d[P[i-1]][P[i]]+(i%2));
     const a=P.map(x=>1+(mask>>(x-n0)&1)),k=P.length-1,span=c[k],spine=d[P[0]][P[k]];
     assert(2*total-spine<=span&&total<=span,"Steiner traversal bill");trees++;
     const sav=(i,j)=>c[j]-c[i]-d[P[i]][P[j]];
     for(let i=0;i<k;i++)for(let j=i+1;j<=k;j++){
       assert(sav(i,j)>=0,"return dominance");pairs++;
       if(j<k){assert(sav(i,k)>=sav(i,j)+sav(j,k)+2*a[j],"superadditive saving");triples++;}
     }
     const S=[0,...Array.from({length:k},(_,i)=>sav(0,i+1))],D=span-spine,g=Math.max(...c.slice(1).map((x,i)=>x-c[i]));
     assert(S.at(-1)===D&&D>=2*a.slice(1,k).reduce((s,x)=>s+x,0),"leaf saving");
     for(let j=1;j<k;j++)assert(S[j+1]-S[j]>=2*a[j]&&S[j+1]-S[j]<=2*(c[j+1]-c[j])-2*a[j+1],"gap guard");
     const menus=[...new Set(S.map(x=>span-x))].sort((a,b)=>a-b);
     assert(menus.length>=k&&menus[0]===span-D&&menus.at(-1)===span,"root ladder");
     const w=2*g-1,seed=Array.from({length:w+1},(_,i)=>i),sumset=new Set(seed.flatMap(x=>menus.map(y=>x+y)));
     assert(sumset.size===D+w+1&&Math.max(...sumset)-Math.min(...sumset)===D+w,"interval absorption");absorb++;ladders++;
   }
 }
 return {trees,pairs,triples,ladders,absorb};
}
if(typeof console!=="undefined")console.log(JSON.stringify(run(),null,2));
