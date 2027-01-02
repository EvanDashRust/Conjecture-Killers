// Pass 1020: rich-edge internal seed, run count, and top-confinement controls.
"use strict";
function assert(b,s){if(!b)throw Error(s);}
function* perms(A){if(!A.length){yield [];return;}for(let i=0;i<A.length;i++)for(const z of perms(A.filter((_,j)=>j!==i)))yield [A[i],...z];}
function run(){
 let cuts=0,intervals=0,groups=0,tail=0,unionTests=0;
 const cfg=[{core:[[0,1,3]],attach:[0,0,0,1,1,1]},{core:[[0,1,3],[1,2,2]],attach:[0,0,1,1,2,2]},{core:[[0,1,24]],attach:[0,0,0,1,1,1]}];
 for(const {core,attach} of cfg){
  const size=1+Math.max(...attach),n=size+attach.length,leaves=attach.map((_,i)=>size+i);
  const E=core.concat(attach.map((u,i)=>[u,size+i,2+(i%2)]));
  const dist=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?0:Infinity));
  for(const [a,b,w] of E)dist[a][b]=dist[b][a]=w;
  for(let k=0;k<n;k++)for(let i=0;i<n;i++)for(let j=0;j<n;j++)dist[i][j]=Math.min(dist[i][j],dist[i][k]+dist[k][j]);
  for(const P of perms(leaves)){
   const c=[0];for(let i=1;i<P.length;i++)c.push(c.at(-1)+dist[P[i-1]][P[i]]+(i%3));
   const p=c.at(-1),k=P.length-1;
   for(const [aa,bb,pe] of E){
    // e has a real integer full subinterval [1,pe] in the weighted fixture.
    const l=1,u=pe,W=u-l;
    const side=P.map(x=>dist[x][aa]<dist[x][bb]?0:1);
    assert(side.includes(0)&&side.includes(1),"minimal tree cut sides");
    let best=null,bestN=0,far=0,minlower=Infinity; const sav=(i,j)=>Math.abs(c[j]-c[i])-dist[P[i]][P[j]];
    for(let i=0;i<=k;i++){
      const f=[],b=[];for(let j=0;j<=k;j++)if(side[j]!==side[i]){
        (j>i?f:b).push(j);far=Math.max(far,Math.abs(j-i));
        minlower=Math.min(minlower,p-sav(i,j)-pe+l);tail++;
      }
      for(const zs of [f,b.reverse()])if(zs.length>bestN){bestN=zs.length;best={i,zs};}
    }
    assert(bestN>=P.length/4,"quarter one-sided contacts");
    assert(far>=Math.ceil(k/2),"far split contacts");
    const L=p-minlower+1;assert(P.length<L-W+3,"top tail");
    const {i,zs}=best,ss=zs.map(j=>sav(i,j));
    assert(ss.every((s,j)=>!j||s>=ss[j-1]+2),"monotone cross-side shifts");
    const B=new Set();let sizeUnion=W+1,runs=1,maxw=W,runStart=0;
    for(let j=0;j<ss.length;j++){
      const shift=p-ss[j]-pe;
      for(let x=l;x<=u;x++)B.add(shift+x);
      if(j){
        sizeUnion+=Math.min(W+1,ss[j]-ss[j-1]);
        if(ss[j]-ss[j-1]>W+1){runs++;runStart=j;}
        maxw=Math.max(maxw,W+ss[j]-ss[runStart]);
      }
      intervals++;
    }
    assert(B.size===sizeUnion,"union cardinal");
    const gap=zs.slice(1).map((j,h)=>Math.abs(c[j]-c[zs[h]]));
    assert(runs<=1+Math.floor(2*p/(W+1)),"coarse run count");
    assert(bestN<=runs*(1+Math.floor((maxw-W)/2)),"contact count by width");
    unionTests++;groups+=runs;cuts++;
   }
  }
 }
 return {cuts,intervals,groups,tail,unionTests};
}
if(typeof console!=="undefined")console.log(JSON.stringify(run(),null,2));
