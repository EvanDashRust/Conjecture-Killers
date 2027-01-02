// Exact finite controls for Pass 836, no external libraries.
const pow=x=>x>=4&&(x&(x-1))===0;
const pairs=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]];
function paths(g,s,t){let ret=[];function dfs(v,seen,p){if(v===t){ret.push(p);return}for(let w of g[v])if(!seen.has(w)){seen.add(w);dfs(w,seen,[...p,w]);seen.delete(w)}}dfs(s,new Set([s]),[s]);return ret}
function cycles(g){let ret=[];for(let s=0;s<g.length;s++){function dfs(v,p,seen){for(let w of g[v]){if(w===s&&p.length>=3&&p[1]<p[p.length-1])ret.push(p);if(w>s&&!seen.has(w)){seen.add(w);dfs(w,[...p,w],seen);seen.delete(w)}}}dfs(s,[s],new Set([s]))}return ret}
function graph(n){return Array.from({length:n},()=>new Set())}
function add(g,a,b){if(a===b||g[a].has(b))throw Error("non-simple");g[a].add(b);g[b].add(a)}
function clone(g){return g.map(x=>new Set(x))}
function union(A,B){return new Set([...A,...B])}
function eq(a,b){return a.size===b.size&&[...a].every(x=>b.has(x))}
function sums(A,B){return new Set([...A].flatMap(a=>[...B].map(b=>a+b)))}
function components(g){let seen=new Set(),sets=[];for(let v=0;v<g.length;v++)if(!seen.has(v)){let q=[v];seen.add(v);for(let i=0;i<q.length;i++)for(let w of g[q[i]])if(!seen.has(w)){seen.add(w);q.push(w)}sets.push(q)}return sets}
let seed=836;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
let hosts=0, variants=0, one=0,two=0, internal=0, spectra=0, unique=0, disconnected=0, coverage=0;
for(let trial=0;trial<55;trial++){
 let n=6+trial%3,g=graph(n);
 // Include disconnected socket cores as intentional controls.
 if(trial%5===0){add(g,0,4);add(g,4,1);add(g,2,5);add(g,5,3);for(let i=6;i<n;i++)add(g,i,i%2?5:4)}
 else {for(let i=1;i<n;i++)add(g,i-1,i);for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(rnd()<.19)add(g,i,j)}
 let L=pairs.map(pi=>{const A=paths(g,...pi[0]),B=paths(g,...pi[1]);let C=new Set();for(let a of A)for(let b of B)if(a.every(v=>!b.includes(v)))C.add(a.length+b.length-2);return C});
 const intern=new Set(cycles(g).map(x=>x.length));
 if(components(g).length>1)disconnected++;
 hosts++;
 // Four actual ordinary-piece fixtures, mixed triangle and 3-edge path.
 let types=Array.from({length:4},(_,j)=>(trial+j)%3===0?0:1); // 0 path 2 edges; 1 triangle
 const menus=types.map(t=>new Set(t?[2,3]:[3])); // charged price
 for(let mask=1;mask<15;mask++){
  let parts=[[],[]];for(let i=0;i<4;i++)parts[(mask>>i)&1].push(i);
  for(let c0=0;c0<parts[0].length;c0++)for(let c1=0;c1<parts[1].length;c1++){
   let C=[c0,c1],X=parts.map((p,k)=>{let S=new Set([1-C[k]]);for(let i of p)S=sums(S,menus[i]);return S});
   const total=sums(X[0],X[1]);
   const eligible=L.map(S=>[...sums(S,total)].some(pow));
   if(eligible.filter(Boolean).length===1)unique++;
   let bad=[];
   for(let m=0;m<3;m++){
    const h=clone(g),armEdges=[new Set(),new Set()];
    let E=(k,a,b)=>{add(h,a,b);armEdges[k].add([Math.min(a,b),Math.max(a,b)].join(","))};
    for(let k=0;k<2;k++){
     let [s,t]=pairs[m][k],prev=s;
     for(let j=0;j<parts[k].length;j++){
      let typ=types[parts[k][j]];
      let start;
      if(j>0&&j<=C[k])start=prev;
      else {start=h.length;h.push(new Set());E(k,prev,start)}
      let end=h.length;h.push(new Set());
      let mid=h.length;h.push(new Set());
      E(k,start,mid);E(k,mid,end);if(typ)E(k,start,end);prev=end;
     }
     E(k,prev,t);
    }
    let category=[new Set(),new Set(),new Set(),new Set()];
    for(let cyc of cycles(h)){
      let used=[false,false];for(let j=0;j<cyc.length;j++){let a=cyc[j],b=cyc[(j+1)%cyc.length],key=[Math.min(a,b),Math.max(a,b)].join(",");for(let k=0;k<2;k++)if(armEdges[k].has(key)&&((a<n)!=(b<n)))used[k]=true}
      let k=(used[0]?1:0)+(used[1]?2:0);category[k].add(cyc.length);if(k===0)internal++;else if(k===3)two++;else one++;
    }
    const pred0=new Set(intern);if(types.some(t=>t))pred0.add(3);
    const singles=pairs[m].map((p,k)=>sums(new Set(paths(g,...p).map(x=>x.length-1)),X[k]));
    const doubles=sums(union(L[(m+1)%3],L[(m+2)%3]),total);
    if(!eq(pred0,category[0])||!eq(singles[0],category[1])||!eq(singles[1],category[2])||!eq(doubles,category[3]))throw Error("spectra");
    spectra+=4;variants++;
    if(![...singles[0],...singles[1]].some(pow))bad.push(m);
    if(bad.includes(m)&&![...doubles].some(pow))coverage++;
   }
   // If every matching has a noninternal dyadic, three bad matchings require >=2 viable pairings.
   if(bad.length===3&&eligible.filter(Boolean).length<2&&bad.every(m=>eligible.some((v,j)=>v&&j!==m)))throw Error("matching");
  }
 }
}
console.log(JSON.stringify({hosts,disconnected,variants,spectra,internal,one,two,unique,coverage}));

let triples=0,minOverlap=Infinity,minSurplus=Infinity;
const cd=(a,b)=>Math.floor((a+b-1)/b);
for(let B1 of [1000,1231,2048,10000,1000000]){
 for(let i=0;i<=50;i++)for(let j=i;j<=50;j++){
  let B=[B1,B1+Math.floor(i*B1/100),B1+Math.floor(j*B1/100)];
  let A=B.map(b=>Math.floor(b/1000)),W=B.map((b,k)=>cd(8*b-16*A[k]-52,15));
  let F=Math.floor(B1/100),U=F;
  let low2=F+A[0]+B[1]+B[2],high2=U+A[0]+B[1]+W[1]+B[2]+W[2];
  let low3=F+B.reduce((a,b)=>a+b,0),high3=U+B.reduce((a,b,k)=>a+b+W[k],0);
  if(high2+1<low3||high3<2*low2)throw Error("triple window");
  minOverlap=Math.min(minOverlap,high2+1-low3);minSurplus=Math.min(minSurplus,high3-2*low2);triples++;
 }
}
console.log(JSON.stringify({triples,minOverlap,minSurplus}));
