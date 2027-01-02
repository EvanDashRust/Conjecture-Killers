// Pass 985: exact common-core menus and two-state dependency controls.
const assert=(x,s)=>{if(!x)throw Error(s)};
const power=x=>x>=4&&Number.isInteger(Math.log2(x));
function adj(n,E){let A=Array.from({length:n},()=>[]);for(let [a,b] of E){A[a].push(b);A[b].push(a)}return A}
function cyc(n,E){let A=adj(n,E);for(let s=0;s<n;s++){function dfs(v,seen,l){for(let w of A[v]){if(w===s&&power(l+1))return true;if(w>s&&!seen.has(w)){seen.add(w);let z=dfs(w,seen,l+1);seen.delete(w);if(z)return true}}return false}if(dfs(s,new Set([s]),0))return true}return false}
function menu(A,s,t){let R=new Set();function dfs(v,seen,l){if(v===t){R.add(l);return}for(let w of A[v])if(!seen.has(w)){seen.add(w);dfs(w,seen,l+1);seen.delete(w)}}dfs(s,new Set([s]),0);return R}
function make(n,E,labels,L,J,mask){let x=n,N=n+1,es=E.slice();for(let j of J)es.push([x,j]);for(let i=0;i<labels.length;i++){let p=mask>>i&1?1:L[i],a=x;for(let k=1;k<p;k++){let b=N++;es.push([a,b]);a=b}es.push([a,labels[i]])}return [N,es]}
let fixtures=0,cases=0,yes=0,no=0;
for(let n of [5,6,7]){let E0=Array.from({length:n},(_,i)=>[i,(i+1)%n]);let extra=[];for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(!(i===0&&j===n-1))extra.push([i,j]);for(let mask=0;mask<Math.min(1<<extra.length,128);mask++){
 const E=E0.concat(extra.filter((_,i)=>mask>>i&1)),A=adj(n,E);if(cyc(n,E))continue;const labels=[0,1,2];for(let J of [[],[3]])for(let a=2;a<=5;a++)for(let b=2;b<=5;b++)for(let c=2;c<=5;c++){
  let L=[a,b,c];if(cyc(...make(n,E,labels,L,J,0)))continue;fixtures++;
  const G=labels.concat(J),M=new Map();for(let i=0;i<G.length;i++)for(let j=i+1;j<G.length;j++)M.set(i+','+j,menu(A,G[i],G[j]));
  for(let S=0;S<8;S++){let p=L.map((v,i)=>S>>i&1?1:v).concat(J.map(()=>1));let predicted=false;for(let i=0;i<G.length;i++)for(let j=i+1;j<G.length;j++)for(let k of M.get(i+','+j))if(power(k+p[i]+p[j]))predicted=true;let actual=cyc(...make(n,E,labels,L,J,S));assert(actual===predicted,'literal core mismatch');cases++;actual?yes++:no++}
 }
}}
console.log('Original dyadic-free private-path fixtures: '+fixtures+'; actual shortcut checks '+cases+'; dyadic '+yes+'; clean '+no);
let abstract=0,unique=0;let arcs=[],edges=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){arcs.push([i,j]);if(i<j)edges.push([i,j])}
for(let x=0;x<64;x++)for(let y=0;y<8;y++)for(let z=0;z<8;z++){
 let a=arcs.filter((_,i)=>x>>i&1),b=edges.filter((_,i)=>y>>i&1);
 const bad=S=>Boolean(S&z)||b.some(([i,j])=>(S>>i&1)&&(S>>j&1));
 let exists=false;for(let S=1;S<8;S++){if(!bad(S)&&a.every(([i,j])=>!(S>>i&1)||(S>>j&1)))exists=true}
 let all=true;for(let i=0;i<3;i++){let R=1<<i,old=-1;while(old!==R){old=R;for(let [s,t] of a)if(R>>s&1)R|=1<<t}if(!bad(R))all=false}
 assert(all===!exists,'reachability uniqueness');abstract++;if(all)unique++;
}
console.log('All three-label arrow/conflict/unary systems: '+abstract+'; unique original '+unique);
assert(cases>0&&yes&&no,'nonvacuity');console.log('All finite controls passed; fixtures are not true minima.');
