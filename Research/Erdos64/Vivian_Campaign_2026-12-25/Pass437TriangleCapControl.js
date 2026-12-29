// Pass437TriangleCapControl.js. Independent exact local cap replay.
const g=(n,E)=>{let a=Array.from({length:n},()=>[]);for(let [u,v] of E){a[u].push(v);a[v].push(u)}return a};
const assert=(b,m)=>{if(!b)throw Error(m)};
function paths(a,s,t){let L=new Set();function dfs(u,z,d){if(u===t){L.add(d);return}for(let v of a[u])if(!(z&(1<<v)))dfs(v,z|(1<<v),d+1)}dfs(s,1<<s,0);return L}
function cycles(a){let L=new Set();for(let s=0;s<a.length;s++){function dfs(u,z,d){for(let v of a[u])if(v===s&&d>=2)L.add(d+1);else if(v>s&&!(z&(1<<v)))dfs(v,z|(1<<v),d+1)}dfs(s,1<<s,0)}return L}
let graphs=0,rooted=0,cycleLengths=0,fanTests=0,shiftWitness=0;
for(let n=2;n<=6;n++){
 let E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);
 for(let b=0;b<(1<<E.length);b++){
 let e=E.filter((_,i)=>b&(1<<i)),a=g(n,e),A=paths(a,0,1),old=cycles(a);
 let actual=cycles(g(n+3,e.concat([[0,n],[1,n+1],[n,n+1],[n,n+2],[n+1,n+2]])));
 let expected=new Set([...old,3]);for(let d of A){expected.add(d+3);expected.add(d+4)}
 assert(expected.size===actual.size&&[...expected].every(d=>actual.has(d)),"triangle cap incorrect");
 if(a[0].length===2&&a[1].length===2)rooted++;
 graphs++;cycleLengths+=actual.size;
 }
}
for(let j=2;j<=24;j++){let D=2**j;for(let delta of [1,2]){
 assert((D-delta)+2*delta+(D-delta)===2*D,"offset fan collision");fanTests++;
 if(D-2-delta>0){assert((D-2-delta)+(2+delta)===D,"raw cap shift");assert((D-2-delta)+2===D-delta,"outer leads");shiftWitness++}
}}
const result={status:"passed",graphs,rooted,cycleLengths,fanTests,shiftWitness,scope:"Exact local triangle cap cycle menu equality for all labeled graphs on 2–6 vertices with fixed roots; arithmetic only for the offset fans."};if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));result;