// Pass 1011: exact common-matching and four-tip switch certificates, ES2020.
"use strict";
function* matchings(A) {
  if (!A.length) { yield []; return; }
  const a = A[0];
  for (let i=1;i<A.length;i++) for (const M of matchings(A.filter((_,j)=>j!==0&&j!==i)))
    yield [[a,A[i]],...M];
}
function connectedCycle(E) {
  const d=new Map();
  for(const [a,b] of E) {
    if(!d.has(a)) d.set(a,[]); if(!d.has(b)) d.set(b,[]);
    d.get(a).push(b); d.get(b).push(a);
  }
  if(!E.length || [...d.values()].some(x=>x.length!==2)) return false;
  const seen=new Set(), stack=[E[0][0]];
  while(stack.length) {const a=stack.pop();if(seen.has(a))continue;seen.add(a);stack.push(...d.get(a));}
  return seen.size===d.size;
}
function circle(N){return Array.from({length:N},(_,i)=>[i,(i+1)%N]);}
function arc(N,x,y){const z=[];for(let i=x;i!==y;i=(i+1)%N)z.push(i);return z;}
function toggle(C,R,I,M,E) {
  const t=new Set(R);for(const e of I) t.has(e)?t.delete(e):t.add(e);
  return connectedCycle([...t].map(i=>C[i]).concat(M,E));
}
function assert(b,s){if(!b)throw Error(s);}
function run(){
  const C=circle(12), R=C.map((_,i)=>Math.floor(i/2)%2===0?i:-1).filter(i=>i>=0),
   B=C.map((_,i)=>Math.floor(i/2)%2===1?i:-1).filter(i=>i>=0),
   rows=[], counts={matchings:0,valid:0,singleTypes:0,singleToggles:0,nonAntipodalCrosses:0,antipodalCrosses:0,antipodalSamePairCrosses:0};
  const expected = {
   "02 14 35": {ii:[],ia:[[0,4],[1,4],[3,1],[4,1]],cross:[[0,4],[1,3]]},
   "03 14 25": {ii:[[0,3],[1,4],[2,5]],ia:[[0,3],[0,4],[1,4],[1,5],[2,0],[2,5],[3,0],[3,1],[4,1],[4,2],[5,2],[5,3]],cross:[]},
   "03 15 24": {ii:[],ia:[[0,3],[2,0],[3,0],[5,3]],cross:[[0,2],[3,5]]},
   "04 13 25": {ii:[],ia:[[1,5],[2,5],[4,2],[5,2]],cross:[[1,5],[2,4]]}
  };
  const order=x=>JSON.stringify(x.map(a=>a.slice()).sort((a,b)=>a[0]-b[0]||a[1]-b[1]));
  function twoSwitch(C,R,B,M,e,f) {
    const N=C.length, [x,y,z,w]=[...e,...f].sort((a,b)=>a-b);
    assert(new Set([...e,...f]).size===4,"distinct tips");
    if(!(e.includes(x)&&e.includes(z)||f.includes(x)&&f.includes(z)))return false;
    const J=[arc(N,x,y).concat(arc(N,z,w)),arc(N,y,z).concat(arc(N,w,x))];
    return [R,B].some(A=>J.some(I=>toggle(C,A,I,M,[e,f])));
  }
  for(const M of matchings([0,2,4,6,8,10])){
    counts.matchings++;
    if(!connectedCycle(R.map(i=>C[i]).concat(M))||!connectedCycle(B.map(i=>C[i]).concat(M)))continue;
    counts.valid++;
    const key=M.map(e=>e.map(i=>i/2).join("")).join(" "),badII=[],badIA=[],badEdges=[];
    for(let x=0;x<C.length;x++)for(let y=x+1;y<C.length;y++){
      if(!(x%2||y%2))continue; // attachment/attachment pairs deliberately unclaimed
      counts.singleTypes++;
      let good=false;
      for(const A of [R,B])for(const I of [arc(C.length,x,y),arc(C.length,y,x)]){
        counts.singleToggles++;
        if(toggle(C,A,I,M,[[x,y]])) good=true;
      }
      if(!good) {
        if(x%2&&y%2)badII.push([(x-1)/2,(y-1)/2]);
        else {const [p,q]=x%2?[x,y]:[y,x];badIA.push([(p-1)/2,q/2]);badEdges.push([p,q]);}
      }
    }
    assert(expected[key]&&order(badII)===order(expected[key].ii)&&order(badIA)===order(expected[key].ia),"single table "+key);
    const cross=[];
    if(badII.length===0) {
      for(let i=0;i<badEdges.length;i++)for(let j=i+1;j<badEdges.length;j++){
        const e=badEdges[i],f=badEdges[j];
        if(new Set([...e,...f]).size!==4)continue;
        const [x,y,z,w]=[...e,...f].sort((a,b)=>a-b);
        if(!(e.includes(x)&&e.includes(z)||f.includes(x)&&f.includes(z)))continue;
        assert(twoSwitch(C,R,B,M,e,f),"nonantipodal two switch");
        cross.push([(e[0]-1)/2,(f[0]-1)/2].sort((a,b)=>a-b));
        counts.nonAntipodalCrosses++;
      }
      assert(order(cross)===order(expected[key].cross),"cross table "+key);
    } else {
      for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
        const e=[2*i+1,2*(i+3)+1],f=[2*j+1,2*(j+3)+1];
        assert(twoSwitch(C,R,B,M,e,f),"distinct antipodal groups");
        counts.antipodalCrosses++;
      }
      // Two ears with four tips in the same opposing pair of runs.
      // Three edges per run preserve the distinct order of both internal tips.
      const C2=circle(18), R2=C2.map((_,i)=>Math.floor(i/3)%2===0?i:-1).filter(i=>i>=0),
        B2=C2.map((_,i)=>Math.floor(i/3)%2===1?i:-1).filter(i=>i>=0),
        M2=[[0,9],[3,12],[6,15]];
      for(let i=0;i<3;i++){
        const e=[3*i+1,3*(i+3)+1],f=[3*i+2,3*(i+3)+2];
        assert(twoSwitch(C2,R2,B2,M2,e,f),"same-pair crossing");
        counts.antipodalSamePairCrosses++;
      }
    }
    rows.push({M:key,badInteriorInterior:badII,badInteriorAttachment:badIA,opposedHubCrossPairs:cross});
  }
  assert(counts.matchings===15&&counts.valid===4&&counts.singleTypes===204&&counts.singleToggles===816&&counts.nonAntipodalCrosses===6&&counts.antipodalCrosses===3&&counts.antipodalSamePairCrosses===3,"counts");
  return JSON.stringify({rows,counts},null,2);
}
if(typeof console!=="undefined") console.log(run());
