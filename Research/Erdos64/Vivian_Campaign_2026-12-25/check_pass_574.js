// Pass 574 authored synthetic port-transport and 2-SAT controls.
// Graphs may contain dyadics, and degrees here are not a minimum-witness claim.
let seed=574;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
const uniq=a=>[...new Set(a)].sort((x,y)=>x-y),sum=(A,B,c=0)=>uniq(A.flatMap(a=>B.map(b=>a+b+c)));
function graph(n,E){let A=Array.from({length:n},()=>[]);for(let [a,b] of E){A[a].push(b);A[b].push(a);}return A;}
function paths(A,s,t){let ans=new Set();function f(v,V){if(v===t){ans.add(V.length-1);return;}for(let w of A[v])if(!V.includes(w))f(w,[...V,w]);}f(s,[s]);return uniq([...ans]);}
function cycles(A){let L=new Set();for(let s=0;s<A.length;s++){function f(v,V){for(let w of A[v])if(w===s){if(V.length>=3)L.add(V.length);}else if(w>s&&!V.includes(w))f(w,[...V,w]);}f(s,[s]);}return uniq([...L]);}
function assembly(n,HE){let par=Array.from({length:n},(_,i)=>i),E=[...HE];function root(i){while(par[i]!==i)i=par[i];return i;}function merge(a,b){let x=root(a),y=root(b);if(x!==y)par[y]=x;}
 function body(r){let s=par.length;for(let j=0;j<r.n;j++)par.push(s+j);for(let [a,b] of r.E)E.push([s+a,s+b]);return s;}
 function link(x,s,h){if(!h){merge(x,s);return;}let a=x;for(let i=1;i<h;i++){let b=par.length;par.push(b);E.push([a,b]);a=b;}E.push([a,s]);}
 function quotient(){let roots=uniq(par.map((_,i)=>root(i))),ix=new Map(roots.map((r,i)=>[r,i])),seen=new Set(),ed=[],loop=false,dup=false;for(let [a,b] of E){a=ix.get(root(a));b=ix.get(root(b));if(a===b){loop=true;continue;}let key=[Math.min(a,b),Math.max(a,b)].join(",");if(seen.has(key)){dup=true;continue;}seen.add(key);ed.push([a,b]);}return {A:graph(roots.length,ed),loop,dup};}
 return {body,link,quotient};}
const raws=[{n:4,E:[[0,2],[0,3],[1,2],[1,3],[2,3]]},{n:6,E:[[0,1],[0,2],[1,3],...[2,3,4,5].flatMap(a=>[2,3,4,5].filter(b=>b>a).map(b=>[a,b]))]}].map(b=>({...b,L:paths(graph(b.n,b.E),0,1),C:cycles(graph(b.n,b.E))}));
function witness(H,k,bits){let W=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)W.push(...paths(H,i,j).map(t=>t+bits[i]+bits[j]));return uniq(W);}
function comparison(n,HE,k,r,bits,h){let g=assembly(n,HE),a=g.body(r);for(let i=0;i<k;i++)g.link(i,a,bits[i]);g.link(n-1,a+1,h);return g.quotient();}
let mixed={exteriors:0,cases:0,clean:0,loops:0,duplicates:0,novelLengths:0,skipDirect:0};
let swap={exteriors:0,cases:0,clean:0,loops:0,duplicates:0,novelLengths:0,twoLeadCases:0};
for(let rep=0;rep<240;rep++){let n=6+rnd(2),k=2+rep%3,HE=[];for(let x=0;x<n;x++)for(let y=x+1;y<n;y++)if(rnd(4)===0)HE.push([x,y]);let H=graph(n,HE),r=raws[rnd(2)],y=n-1;
 // General transport: a hypothetical old arm menu containing both exact shifted cores.
 let h=rep%2,A=uniq([...r.L.map(t=>t+h),...r.L.map(t=>t+h+1)]);
 if(A.includes(1)&&Array.from({length:k},(_,i)=>H[i].includes(y)).some(Boolean)){mixed.skipDirect++;}else{
 mixed.exteriors++;let oldMatched=uniq([...cycles(H),...r.C,...Array.from({length:k},(_,i)=>sum(paths(H,i,y),A)).flat()]);
 for(let mask=0;mask<(1<<k);mask++){let bits=Array.from({length:k},(_,i)=>mask>>i&1),f=comparison(n,HE,k,r,bits,h),W=witness(H,k,bits);mixed.cases++;
 if(f.loop){mixed.loops++;if(!W.includes(1))throw Error("mixed loop");}else if(f.dup){mixed.duplicates++;if(!W.includes(2))throw Error("mixed duplicate");}
 else {mixed.clean++;let novel=cycles(f.A).filter(t=>!oldMatched.includes(t));mixed.novelLengths+=novel.length;if(novel.some(t=>!W.includes(t)))throw Error("mixed not classified");}
 }}
 // Actual original arms with uniform base lead 1, y bit beta. Transpose both leads.
 let beta=rep%2,original=assembly(n,HE);for(let i=0;i<k;i++){let a=original.body(r);original.link(i,a,1);original.link(y,a+1,beta);}
 let O=original.quotient();if(O.loop||O.dup)throw Error("original nonsimple");let oldC=cycles(O.A);swap.exteriors++;
 for(let [bit,hs] of [[1,beta],[0,1+beta]]){let bits=Array(k).fill(bit),f=comparison(n,HE,k,r,bits,hs),W=witness(H,k,bits);swap.cases++;if(beta===1)swap.twoLeadCases++;
 if(f.loop){swap.loops++;if(!W.includes(1))throw Error("swap loop");}else if(f.dup){swap.duplicates++;if(!W.includes(2))throw Error("swap duplicate");}
 else {swap.clean++;if(f.A.length>=O.A.length)throw Error("swap not smaller");let novel=cycles(f.A).filter(t=>!oldC.includes(t));swap.novelLengths+=novel.length;if(novel.some(t=>!W.includes(t)))throw Error("swap not classified");}
 }
}
// Clause graph encoding. A value bit b is true at vertex 2*i+b.
function reach(adj,s){let seen=new Set([s]),q=[s];for(let v of q)for(let w of adj[v])if(!seen.has(w)){seen.add(w);q.push(w);}return seen;}
function sat(k,rel){let adj=Array.from({length:2*k},()=>[]);function conflict(i,a,j,b){adj[2*i+a].push(2*j+1-b);adj[2*j+b].push(2*i+1-a);}
 for(let [i,j,S] of rel){for(let s of S){if(s===0)conflict(i,0,j,0);if(s===1){conflict(i,0,j,1);conflict(i,1,j,0);}if(s===2)conflict(i,1,j,1);}}
 for(let i=0;i<k;i++)if(reach(adj,2*i).has(2*i+1)&&reach(adj,2*i+1).has(2*i))return false;return true;}
const pow=t=>t>0&&(t&(t-1))===0;
let clause={cases:0,assignments:0,unsat:0,forest:0};
for(let rep=0;rep<800;rep++){let k=3+rep%5,rel=[];
 if(rep<400){let n=k+2,E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rnd(4)===0)E.push([a,b]);let H=graph(n,E);
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){let T=paths(H,i,j),S=[0,1,2].filter(s=>T.some(t=>pow(t+s)));if(S.length)rel.push([i,j,S]);}}
 else {for(let i=1;i<k;i++)rel.push([i,rnd(i),[rnd(3)]]);clause.forest++;}
 let brute=false;for(let mask=0;mask<(1<<k);mask++){let bits=Array.from({length:k},(_,i)=>mask>>i&1);clause.assignments++;if(rel.every(([i,j,S])=>!S.includes(bits[i]+bits[j])))brute=true;}
 let v=sat(k,rel);if(v!==brute)throw Error("clause mismatch");if(rep>=400&&!v)throw Error("single-offset forest unsat");if(!v)clause.unsat++;clause.cases++;
}
console.log(JSON.stringify({mixed,swap,clause}));