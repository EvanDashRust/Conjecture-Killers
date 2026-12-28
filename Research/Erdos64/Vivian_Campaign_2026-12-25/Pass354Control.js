console.log(JSON.stringify(// Pass354: enumerate reduced terminal trees of 2..5 leaves and heavy/bare patterns.
(function(){
let trees=0,patterns=0,valid=0,pairs=0,triple=0,four=0,doubleBad=0,fiveSplit=0,slopeTests=0,seed=354;
const rng=(m)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%m;};
const assert=(c,m)=>{if(!c)throw Error(m);};
const cases=[
 [[0,1]], // 2 contacts
 [[0,3],[1,3],[2,3]],
 [[0,4],[1,4],[2,4],[3,4]],
 [[0,4],[1,4],[4,5],[2,5],[3,5]],
 [[0,5],[1,5],[2,5],[3,5],[4,5]],
 [[0,5],[1,5],[5,6],[2,6],[3,6],[4,6]],
 [[0,5],[1,5],[5,6],[2,6],[6,7],[3,7],[4,7]]
];
for(let E of cases){
 trees++;let n=1+Math.max(...E.flat()),A=Array.from({length:n},()=>[]);
 for(let i=0;i<E.length;i++){let [u,v]=E[i];A[u].push([v,i]);A[v].push([u,i]);}
 let T=A.map((x,i)=>x.length===1?i:-1).filter(i=>i>=0);
 let path=(s,t)=>{function go(v,p){if(v===t)return [];for(let [u,i] of A[v])if(u!==p){let r=go(u,v);if(r)return [i,...r];}return null;}return go(s,-1);};
 for(let mask=0;mask<2**E.length;mask++){
  patterns++;let P=[];for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){
   let route=path(T[i],T[j]),heavy=route.filter(e=>mask>>e&1).length,bare=route.length-heavy;
   P.push({i:T[i],j:T[j],route,heavy,bare,def:bare-heavy});
  }
  // G>4 requires at least one nonbare link on each terminal path in these shapes.
  if(P.some(q=>q.heavy===0))continue;valid++;pairs+=P.length;
  if(T.length<=3){triple++;assert(P.every(q=>q.def<=0),"two/three terminal exact");}
  if(T.length===4){four++;assert(P.every(q=>q.def<=1),"four terminal near");
   let bad=P.filter(q=>q.def===1);assert(bad.length<=2,"too many bad double-star pairs");
   if(bad.length===2){doubleBad++;assert([bad[0].i,bad[0].j].some(v=>v===bad[1].i||v===bad[1].j),"two bad pairs do not share contact");}
  }
  if(T.length===5){
   if(P.every(q=>q.route.length<=3)){assert(P.every(q=>q.def<=1),"five shallow near");}
   else{let groups=[[0,1,2],[3,4]];let resources=groups.map(G=>P.filter(q=>G.includes(q.i)&&G.includes(q.j)));
    let I=new Set(resources[0].flatMap(q=>q.route)),J=new Set(resources[1].flatMap(q=>q.route));
    assert([...I].every(e=>!J.has(e)),"split overlaps edges");
    let verts=(I)=>new Set([...I].flatMap(e=>E[e]));assert([...verts(I)].every(v=>!verts(J).has(v)),"split overlaps vertices");
    assert(resources[0].every(q=>q.def<=1)&&resources[1].every(q=>q.def<=0),"five contact split deficit");fiveSplit++;}
  }
 }
}
for(let trial=0;trial<5000;trial++){
 let k=1+rng(12),b=rng(k+2),l=Array.from({length:k},()=>1+rng(100)),a=l.map(x=>Math.max(3,Math.ceil(x/4))),L=l.reduce((x,y)=>x+y,0)+b,A=a.reduce((x,y)=>x+y,0)-b;
 assert(A>=2*k-1&&36*A>=L,"chain slope");slopeTests++;
}
return {trees,patterns,valid,pairs,triple,four,doubleBad,fiveSplit,slopeTests,status:"passed"};
})(),null,2));
