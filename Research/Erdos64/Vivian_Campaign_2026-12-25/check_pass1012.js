// Pass 1012: conservative weighted controls for the reference-ear barrier.
// Uses genuine graph paths in finite fixtures. No minimum-degree claim.
"use strict";
function check(){
 const N=24, attach=x=>x%4===0, run=x=>Math.floor(x/4), opposite=(x,y)=>!attach(x)&&!attach(y)&&((run(x)+3)%6===run(y));
 const results=[]; let pairs=0,tests=0,controls=0;
 function assert(b,s){if(!b)throw Error(s);}
 for(const weights of [Array(N).fill(3),Array.from({length:N},(_,i)=>2+i%3),Array.from({length:N},(_,i)=>1+(i*7)%5)]){
  const D=weights.reduce((a,b)=>a+b,0),r=2,s=14,e=1;
  const arc=(x,y)=>{let w=0;while(x!==y){w+=weights[x];x=(x+1)%N;}return w;};
  const cd=(x,y)=>Math.min(arc(x,y),arc(y,x));
  const side=x=>r<x&&x<s?1:(x===r||x===s?0:2);
  for(let t=3;t<Math.min(arc(r,s),arc(s,r))/2;t++){
   const S=new Set(Array.from({length:N},(_,i)=>i).filter(x=>attach(x)||cd(x,r)<=t||cd(x,s)<=t));
   const base=Array.from({length:N},(_,i)=>[i,(i+1)%N,weights[i]]);
   const admissible=[];let forbiddenCross=null;
   for(let x=0;x<N;x++)for(let y=x+1;y<N;y++){
    if(S.has(x)||S.has(y))continue;
    for(const w of [1,2,3]){
     if(w>=t-e)continue;
     // An ear that is not strictly shorter than both arcs is always allowed here.
     if(w>=cd(x,y)){admissible.push([x,y,w]);continue;}
     if(!opposite(x,y))continue; // exact single-ear certificate
     if(side(x)!==side(y)){
      // Crossing r,s and the two remaining tips, each separated by >t.
      // Both alternating sums exceed t, so the two-ear switch excludes it.
      const u=side(x)===1?x:y,v=side(x)===1?y:x;
      const U=arc(r,u)+arc(s,v),V=arc(u,s)+arc(v,r);
      assert(U>t&&V>t&&w+e<Math.min(U,V),"strict split");
      if(!forbiddenCross)forbiddenCross=[x,y,w];
      continue;
     }
     admissible.push([x,y,w]);
    }
   }
   function distances(E){
    const dist=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?0:Infinity));
    for(const [x,y,w] of E)dist[x][y]=dist[y][x]=Math.min(dist[x][y],w);
    for(let k=0;k<N;k++)for(let i=0;i<N;i++)for(let j=0;j<N;j++)dist[i][j]=Math.min(dist[i][j],dist[i][k]+dist[k][j]);
    return dist;
   }
   // Take all permitted cheap chords simultaneously. This is a conservative
   // supergraph; no claim that all these chords satisfy global minimality.
   const dist=distances(base.concat(admissible));
   let local=0;
   for(let x=0;x<N;x++)for(let y=x+1;y<N;y++){
    if(S.has(x)||S.has(y)||side(x)===side(y))continue;
    assert(dist[x][y]>=t-e,"barrier");pairs++;local++;
   }
   if(forbiddenCross){
    const [x,y,w]=forbiddenCross;
    const bad=distances(base.concat(admissible,[forbiddenCross]));
    assert(bad[x][y]<t-e,"negative control");controls++;
   }
   tests++;results.push({D,t,pruned:S.size,admissible:admissible.length,crossPairs:local,negative:!!forbiddenCross});
  }
 }
 return JSON.stringify({tests,crossPairDistances:pairs,negativeControls:controls,results},null,2);
}
if(typeof console!=="undefined")console.log(check());
