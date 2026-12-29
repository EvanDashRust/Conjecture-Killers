// Pass 415 finite controls, independently authored; no external dependencies.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let seed=4152026;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8}
 let forestCases=0,totalPairs=0;
 for(let it=0;it<18000;it++){
  const n=1+rand()%60,adj=Array.from({length:n},()=>[]);
  // Generate a subcubic forest. A new vertex can join one earlier non-full vertex.
  for(let v=1;v<n;v++){let candidates=Array.from({length:v},(_,u)=>u).filter(u=>adj[u].length<3);
    if(candidates.length&&rand()%5){let u=candidates[rand()%candidates.length];adj[u].push(v);adj[v].push(u)}}
  const t=adj.map(a=>rand()%(4-a.length));
  const d=adj.map((a,i)=>3-a.length-t[i]);
  const blocked=Array(n).fill(false);let p0=0,p2=0;
  // A maximal bank of two-slot and four-slot paths through the forest.
  for(let v=0;v<n;v++)if(t[v]>=2){blocked[v]=true;p0++}
  for(let v=0;v<n;v++)if(!blocked[v]){
    const ends=adj[v].filter(u=>!blocked[u]&&t[u]>0);
    if(ends.length>=2){blocked[v]=blocked[ends[0]]=blocked[ends[1]]=true;p2++}}
  for(let v=0;v<n;v++)if(!blocked[v]){assert(t[v]<=1,"unpaired double token");assert(adj[v].filter(u=>!blocked[u]&&t[u]>0).length<=1,"missed path")}
  const sum=a=>a.reduce((x,y)=>x+y,0),tau=sum(t),def=sum(d),p=p0+p2;
  const residual=t.map((x,i)=>blocked[i]?0:x);let rdef=0,redges=0,rv=0,cut=0;
  for(let i=0;i<n;i++)if(!blocked[i]){rv++;rdef+=d[i]+adj[i].filter(j=>blocked[j]).length;redges+=adj[i].filter(j=>!blocked[j]).length;cut+=adj[i].filter(j=>blocked[j]).length}
  let rc=rv-redges/2;
  assert(sum(residual)<=2*rdef-2*rc,"residual count");
  assert(tau<=2*def+4*p0+8*p2,"charge");
  totalPairs+=p;forestCases++;
 }
 // Step-W interval plus short path turn: narrow turns are cheap at multiplier Lambda;
 // wide turns bridge W exactly; check true finite price sets for small inputs.
 let menuCases=0,wide=0;
 for(let it=0;it<5000;it++){
  const W=2+rand()%17,r=1+rand()%6,slots=[];
  for(let j=0;j<r;j++){const l=1+rand()%10;slots.push(rand()%2?[1,1]:[l,2*l+1])}
  const a=slots.reduce((s,z)=>s+z[0],0),b=slots.reduce((s,z)=>s+z[1],0),w=b-a;
  assert(w>=a-r,"weak path price");
  if(w<W-1)assert(a<=r+W-2,"narrow price");
  else {let S=new Set();for(let j=0;j<5;j++)for(let v=a;v<=b;v++)S.add(W*j+v);assert(S.size===b-a+4*W+1,"interval bridge");wide++}
  menuCases++;
 }
 let exponentCases=0;
 for(let D of [1000,10000,100000,1000000,10000000]){
  let T=Math.ceil(D**.9),pi=D**(-.25),tt=pi*T;
  assert(Ratio(D,T,pi)>0,"scale constant");
  assert(D/(tt*tt)<1,"duplicate scale");exponentCases++;
 }
 function Ratio(D,T,pi){return T/(pi*D*Math.log(D))}
 return {forestCases,totalPairs,menuCases,wide,exponentCases,scope:"Finite forest-token counts, arithmetic menu bridges and elementary scaling only; not an independent certification of the asymptotic chain theorem."}
}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
