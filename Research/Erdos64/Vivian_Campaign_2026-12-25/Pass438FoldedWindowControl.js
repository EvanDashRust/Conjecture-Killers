// Pass438FoldedWindowControl.js. Local cycle lengths; not a candidate census.
function assert(b,s){if(!b)throw Error(s)}
let counts={graphs:0,cycles:0,wrapped:0,incidenceTests:0,repeatPriceTests:0};
const types=[[1],[2],[3],[1,2],[2,3]];
function build(A,ring){let d=A.length,z=d,n=d+1,E=[];for(let i=0;i<d-1;i++)E.push([i,i+1]);if(ring)E.push([0,d-1]);for(let i=0;i<d;i++)for(let l of A[i]){let u=i;for(let j=1;j<l;j++){E.push([u,n]);u=n++}E.push([u,z])}
let L=Array.from({length:n},()=>[]);for(let [u,v] of E){L[u].push(v);L[v].push(u)}return {L,z}}
function cyclesAt(L,z){let S=new Set();function dfs(u,V,d){for(let v of L[u])if(v===z&&d>=2)S.add(d+1);else if(!V.has(v)){V.add(v);dfs(v,V,d+1);V.delete(v)}}dfs(z,new Set([z]),0);return S}
function expected(A,ring){let d=A.length,S=new Set;for(let i=0;i<d;i++){for(let k=0;k<A[i].length;k++)for(let l=k+1;l<A[i].length;l++)S.add(A[i][k]+A[i][l]);for(let j=i+1;j<d;j++)for(let u of A[i])for(let v of A[j]){S.add(u+v+j-i);if(ring)S.add(u+v+d-j+i)}}return S}
for(let d=3;d<=5;d++){
 function run(A){if(A.length<d){for(let x of types)run(A.concat([x]));return}
  for(let ring of [false,true]){
   let {L,z}=build(A,ring),real=cyclesAt(L,z),exp=expected(A,ring);assert(real.size===exp.size&&[...real].every(s=>exp.has(s)),"fold cycle menu mismatch");counts.graphs++;counts.cycles+=real.size;
   assert(L[z].length===A.reduce((a,x)=>a+x.length,0),"z incidence");
   for(let i=0;i<d;i++)assert(L[i].length===A[i].length+(ring?2:(i===0||i===d-1?1:2)),"base incidence");counts.incidenceTests+=d+1;
  }
  let L=A.concat(A);
  for(let i=0;i<d-1;i++)for(let j=i+1;j<d;j++)for(let u of A[i])for(let v of A[j]){
   let s=u+v+d-(j-i);assert(L[i+d].includes(u)&&s===v+u+(i+d-j),"wrap reproduction");counts.repeatPriceTests++;
  }counts.wrapped++;
 }run([])
}
let result={status:"passed",scope:"Physical rail/arm toy folds, all 3–5 site words over five arm menus; no actual minimum-degree premise or global census.",...counts};if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));result;