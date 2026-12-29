// Pass 433: finite controls for arbitrary-menu reserve, logical DFS,
// and first-departure sentinel arithmetic. No graph census is claimed.
const assert=(b,m)=>{if(!b)throw Error(m)};let seed=4332026;
function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
function sum(A,B){return [...new Set(A.flatMap(a=>B.map(b=>a+b)))].sort((a,b)=>a-b)}
function excess(A){let l=A[0],u=l,b=-l;for(let i=1;i<A.length;i++){if(A[i]===u+1)u++;else l=u=A[i];b=Math.max(b,u-2*l)}return b}
function dy(A){return A.some(a=>a>=4&&(a&(a-1))===0)}
let pools=new Map();for(let J=4;J<=10;J++){let P=[];for(let mask=1;mask<(1<<J);mask++){let A=[];for(let i=0;i<J;i++)if(mask&(1<<i))A.push(i+1);let d=A[0],b=A.at(-1);if(b-2*d>=3&&A.some((a,i)=>A[i+1]===a+1))P.push(A)}pools.set(J,P)}
let reserve=0,circuits=0,ring=0,slotForce=0,circuitForce=0,ringForce=0;
for(let J=4;J<=10;J++){let P=pools.get(J);if(!P.length)continue;let q0=J*(J+1)+1,K=Math.ceil((J*(J+1)-1)/2);assert(K>=J,'K');
for(let t=0;t<180;t++){let maxq=q0+5,q=t<90?J+rnd(Math.min(maxq,30)):q0+rnd(5);let A=[0];for(let i=0;i<q;i++)A=sum(A,P[rnd(P.length)]);let c=rnd(q+2),slot=A.map(x=>x+c),E=excess(slot),p=slot.at(-1);assert(E>=2*q-J*(J+1)-1,'reserve bound');assert(p<=q*(J+2),'slot max');reserve++;
if(q>=q0){assert(E*(J+2)>=p,'regional slope');slotForce++}
let j=3+rnd(17),d=rnd(q+j+1),cyc=A.map(x=>x+d);assert(excess(cyc)>=2*q-J*(J+1)-j,'circuit bound');if(2*q>=J*(J+1)+j-2&&cyc[0]>=3){assert(dy(cyc),'forced circuit');circuitForce++}circuits++;
let f=rnd(2),r=A.map(x=>x+q+1-f);if(q>=K){assert(dy(r),'ring cutoff');ringForce++}ring++;
}}
function graph(n,E){let a=Array.from({length:n},()=>[]);for(let [x,y] of E){a[x].push(y);a[y].push(x)}return a}
function comps(G,off){let vis=new Set(off),cs=[];for(let i=0;i<G.length;i++)if(!vis.has(i)){let a=[i];vis.add(i);for(let k=0;k<a.length;k++)for(let j of G[a[k]])if(!vis.has(j)){vis.add(j);a.push(j)}cs.push(a)}return cs}
function deg2(G){let off=new Set();while(off.size<G.length){let i=G.findIndex((a,i)=>!off.has(i)&&a.filter(j=>!off.has(j)).length<=2);if(i<0)return false;off.add(i)}return true}
function dfs(G,ports){let level=Array(G.length).fill(-1);function visit(x,d){level[x]=d;for(let y of G[x])if(level[y]<0&&!ports.includes(y))visit(y,d+1)}for(let i=0;i<G.length;i++)if(level[i]<0&&!ports.includes(i))visit(i,0);return level}
let fixtures=0,componentCases=0,levels=0;
// Exhaust all labeled simple graphs on <=6 sites; filter the structural
// hypotheses rather than dyadic avoidance.
for(let n=4;n<=6;n++){let edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);for(let mask=0;mask<1<<edges.length;mask++){let G=graph(n,edges.filter((_,i)=>mask>>i&1));if(G.some(a=>a.length<2)||G.filter(a=>a.length===2).length!==2||!deg2(G)||comps(G,[]).length!==1)continue;let ports=G.map((a,i)=>a.length===2?i:-1).filter(i=>i>=0);if(G.some((_,i)=>comps(G,[i]).length!==1))continue;fixtures++;for(let S=0;S<1<<n;S++){if(!ports.every(i=>S>>i&1))continue;let a=Array.from({length:n},(_,i)=>i).filter(i=>S>>i&1);assert(comps(G,a).length<=2*a.length,'component charge');componentCases++}let l=dfs(G,ports);for(let d=0;d<=Math.max(...l);d++){let S=G.map((_,i)=>ports.includes(i)||l[i]<d?i:-1).filter(i=>i>=0);let C=comps(G,S);assert(C.every(c=>c.filter(i=>l[i]===d).length===1),'DFS next level');assert(C.length<=2*S.length,'DFS growth');levels++}
}}
let sentinel=0;let vals=[1,2,3,4,Infinity];for(let N of vals)for(let C of vals)for(let D of vals){if(D<N)continue;if(N<Infinity&&N<=C&&D!==N)continue;sentinel++;if(C<Infinity&&C<D)assert(C<N,'admission');if(C===Infinity&&D===Infinity)assert(N===Infinity,'empty round');if(D<Infinity&&D<=C)assert(N===D,'minimum witness')}
let result={reserve,slotForce,circuits,circuitForce,ring,ringForce,fixtures,componentCases,levels,sentinel,scope:"synthetic menu and logical-graph arithmetic/topology; no dyadic-free bounded-skeleton or regional census"};if(typeof text==="function")text(result);else console.log(JSON.stringify(result));