
const assert=(v,m="assertion")=>{if(!v)throw Error(m)};
let seed=529;const rand=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
const powers=new Set([2,4,8,16]),badDist=new Set([2,3,4,10,11,12]);
function allowed(e,j){return ![j+2,j+3,e-j+2,e-j+3].some(x=>powers.has(x))}
function cap(e){
 let ds=new Map([[0,0]]);
 for(let j=1;j<e;j++){
  let nxt=new Map;
  for(let [mask,c]of ds){
   const m=(mask<<1)&4095;
   nxt.set(m,Math.max(nxt.get(m)??-Infinity,c));
   if(allowed(e,j)&&![...badDist].some(d=>mask>>(d-1)&1)){
    nxt.set(m|1,Math.max(nxt.get(m|1)??-Infinity,c+1))
   }
  }ds=nxt;
 }return Math.max(...ds.values());
}
let vals=[];for(let e=2;e<=64;e++)vals.push([e,cap(e)]);
console.log("Exact one-contact-per-d3 capacity by receiving sector length 2..64: "+JSON.stringify(vals));
for(let e=2;e<=20;e++){
 let p=Array.from({length:e-1},(_,j)=>j+1).filter(j=>allowed(e,j)),best=0;
 for(let m=0;m<1<<p.length;m++){let q=p.filter((_,i)=>(m>>i&1));if(q.every((x,i)=>q.slice(i+1).every(y=>!badDist.has(y-x))))best=Math.max(best,q.length)}
 assert(best===cap(e),"DP mismatch");
}
function graph(n,edges){let g=Array.from({length:n},()=>new Set);for(let [a,b]of edges){assert(a!==b&&!g[a].has(b));g[a].add(b);g[b].add(a)}return g}
function markedPath(g,marks,dist){
 for(let a of marks){
  function walk(v,S,d){if(d===dist)return v!==a&&marks.has(v);
   for(let w of g[v])if(!S.has(w)){S.add(w);if(walk(w,S,d+1))return true;S.delete(w)}return false}
  if(walk(a,new Set([a]),0))return true;
 }return false;
}
function square(g){for(let a=0;a<g.length;a++)for(let b=a+1;b<g.length;b++){let hits=0;for(let c of g[a])if(g[b].has(c)&&++hits>=2)return true;}return false}
let fixtures=0,immediate=0,path6=0,squares=0,forced=0;
for(let z=0;z<4000;z++){
 let count=2+rand(14),n=0,edges=[],marks=new Set,cells=[];
 for(let c=0;c<count;c++){let l=rand(3)===0?2:4,vs=Array.from({length:l},()=>n++);cells.push(vs);marks.add(vs[0]);marks.add(vs.at(-1));for(let j=1;j<l;j++)edges.push([vs[j-1],vs[j]])}
 let g0=graph(n,edges),ok=false,M=[];
 for(let trial=0;trial<30&&!ok;trial++){
  let p=Array.from({length:n},(_,i)=>i);for(let j=p.length-1;j>0;j--){let k=rand(j+1);[p[k],p[j]]=[p[j],p[k]]}
  M=[];ok=true;for(let j=0;j<n;j+=2){if(g0[p[j]].has(p[j+1])){ok=false;break}M.push([p[j],p[j+1]])}
 }
 if(!ok)continue;
 let g=graph(n,edges.concat(M));fixtures++;assert(g.every(a=>a.size>=2)); 
 if(markedPath(g,marks,2)){immediate++;continue}
 if(square(g)){squares++;continue}
 if(markedPath(g,marks,6)){path6++;continue}
 assert(false,"unexpected surviving full sector fixture");
}
// Exact two-d5-cell forced pattern: d5 internal a,u,v,b and c,w,z,d.
const base=[[0,1],[1,2],[2,3],[4,5],[5,6],[6,7]],marks=new Set([0,3,4,7]);
let g=graph(8,base.concat([[1,5],[2,6],[0,7],[3,4]]));assert(square(g));forced++;
g=graph(8,base.concat([[1,5],[2,6],[0,4],[3,7]]));assert(markedPath(g,marks,6));forced++;
console.log("Full cubic synthetic 3/5-sector fixtures "+fixtures+": mark distance2 "+immediate+", squares "+squares+", mark distance6 "+path6+". Forced pattern controls "+forced+".");
console.log("Checked bounded capacity DP against exact enumeration to length 20. Synthetic fixtures are not dyadic-free examples.");
