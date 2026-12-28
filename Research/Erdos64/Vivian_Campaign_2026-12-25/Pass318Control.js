// Pass 318: variable-price ear arithmetic, actual physical pair cycles and carrier geometry.
function chk(x,m){if(!x)throw Error(m)}
function odd(x){x=BigInt(x);chk(x>0n,"nonpositive odd core");while(x%2n===0n)x/=2n;return x.toString()}
let seed=318003;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
const M=s=>3n*s*s+2n,T=s=>2n*M(s)*(s*s+s-1n)+1n,F=s=>2n*s*(1n+T(s)*T(s));
const r={differencePairs:0,differenceKeys:0,monotoneFixtures:0,physicalMatrices:0,repeatGroups:0,rectangleChecks:0,graphFixtures:0,earLifts:0,activeComponents:0,inactiveComponents:0,contactImages:0,comparisonBodies:0,separatorExamples:0,logChecks:0,branchChecks:0,coreCaps:[]};
// The nonzero fixed-difference bound, including negative values and b1=b2.
for(let b1=1n;b1<=31n;b1+=2n)for(let b2=1n;b2<=31n;b2+=2n){let counts=new Map();for(let a=0;a<=30;a++)for(let b=0;b<=30;b++){let x=b1*(1n<<BigInt(a)),y=b2*(1n<<BigInt(b)),d=x-y;if(!d)continue;let k=d.toString(),t=(counts.get(k)||0)+1;counts.set(k,t);chk(t<=3,"four representations of fixed difference");r.differencePairs++}r.differenceKeys+=counts.size}
function checkMatrix(x,y,h,c){const n=x.length,nested=y[0]<y.at(-1),z=x.map((v,i)=>v+(nested?y[i]:-y[i])),u=h.map((v,i)=>v-z[i]),v=h.map((w,i)=>w+z[i]);let cs=new Set();for(let i=0;i<n;i++){chk(h[i]<x[i]+y[i]&&2n*(x[i]+y[i])<=c,"not active shortest arc");cs.add(odd(h[i]+x[i]+y[i]));cs.add(odd(c+h[i]-x[i]-y[i]));for(let j=i+1;j<n;j++){let A=h[i]+h[j]+x[j]-x[i]+(nested?y[j]-y[i]:y[i]-y[j]);chk(A===u[i]+v[j],"matrix A");cs.add(odd(A));if(!nested){let B=c+h[i]+h[j]-(x[j]-x[i]+y[i]-y[j]);chk(B===c+v[i]+u[j],"matrix B");cs.add(odd(B))}r.physicalMatrices++}}
let s=BigInt(cs.size);for(let e of [u,v]){let g=new Map();for(let i=0;i<n;i++){let k=e[i].toString();if(!g.has(k))g.set(k,[]);g.get(k).push(i)}for(let a of g.values()){chk(BigInt(a.length)<=M(s),"repeated row/column multiplicity");if(a.length>1)r.repeatGroups++}}
let half=n>>1,left=[],right=[],s1=new Set(),s2=new Set();for(let i=0;i<half;i++)if(!s1.has(u[i].toString())){left.push(i);s1.add(u[i].toString())}for(let j=n-half;j<n;j++)if(!s2.has(v[j].toString())){right.push(j);s2.add(v[j].toString())}
let size=Math.min(left.length,right.length);left=left.slice(0,size);right=right.slice(0,size);if(size){chk(BigInt(size)<s*(s+1n),"rectangle bound");let seen=new Set();for(let j of right){let g=new Map();for(let i of left){let c=odd(u[i]+v[j]);if(!g.has(c))g.set(c,[]);g.get(c).push(i)}for(let [c,ls] of g)for(let a=0;a<ls.length;a++)for(let b=a+1;b<ls.length;b++){let k=c+":"+ls[a]+","+ls[b];chk(!seen.has(k),"same-color rectangle");seen.add(k);r.rectangleChecks++}}}chk(BigInt(n)<=T(s),"monotone bound");r.monotoneFixtures++}
for(let n=2;n<=32;n++)for(let t=0;t<120;t++){let x=[],y=[],a=100n,b=100n;for(let j=0;j<n;j++){a+=BigInt(1+rnd()%20);b+=BigInt(1+rnd()%20);x.push(a);y.push(b)}if(t%2)y.reverse();let c=2n*x.map((v,i)=>v+y[i]).reduce((a,b)=>a>b?a:b)+10n;let h=x.map((v,i)=>1n+BigInt(rnd()%Number(v+y[i]-1n)));checkMatrix(x,y,h,c)}
// Force repeated u and v in nested/crossing arrangements.
for(let n=2;n<=40;n++){let x=Array.from({length:n},(_,i)=>100n+3n*BigInt(i)),y=x.map((_,i)=>150n+2n*BigInt(i));for(let rev of [false,true]){if(rev)y.reverse();let z=x.map((v,i)=>v+(rev?-y[i]:y[i]));let c=2n*x.map((v,i)=>v+y[i]).reduce((a,b)=>a>b?a:b)+10n;let hu=z.map(v=>v-(rev?-150n:1n)),hv=z.map(v=>(rev?200n:500n)-v);for(let h of [hu,hv])if(h.every((v,i)=>v>0n&&v<x[i]+y[i]))checkMatrix(x,y,h,c)}}
function adj(n,e){let a=Array.from({length:n},()=>[]);for(let [u,v] of e){a[u].push(v);a[v].push(u)}return a}
function comps(n,e,ban=[]){let a=adj(n,e),seen=new Set(ban),out=[];for(let i=0;i<n;i++)if(!seen.has(i)){let q=[i];seen.add(i);for(let u of q)for(let v of a[u])if(!seen.has(v)){seen.add(v);q.push(v)}out.push(q)}return out}
function pathList(n,e,s,t,ban=[]){let a=adj(n,e),out=[],seen=new Set([...ban,s]);function go(u,p){if(u===t){out.push(p);return}for(let v of a[u])if(!seen.has(v)){seen.add(v);go(v,[...p,v]);seen.delete(v)}}go(s,[s]);return out}
function cycleLengths(n,e){let a=adj(n,e),lens=new Set();for(let s=0;s<n;s++){function go(u,mask,len){for(let v of a[u]){if(v===s&&len>=3)lens.add(len);if(v>s&&!(mask&(1<<v)))go(v,mask|(1<<v),len+1)}}go(s,1<<s,1)}return lens}
// Chord/outer-component contact images on literal graphs. Longest-cycle filter is intentional;
// fixtures are not counterexamples and may contain squares.
for(let c=6;c<=12;c++)for(let t=0;t<180;t++){let n=c+(rnd()%5),e=Array.from({length:c},(_,i)=>[i,(i+1)%c]);let seen=new Set(e.map(([a,b])=>Math.min(a,b)+","+Math.max(a,b)));for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!seen.has(a+","+b)&&rnd()%12===0){e.push([a,b]);seen.add(a+","+b)}if(comps(n,e).length!==1)continue;let ls=cycleLengths(n,e);if(Math.max(...ls)!==c)continue;r.graphFixtures++;let carrier=[],co=Array.from({length:c},()=>new Set),C=Array.from({length:c},(_,i)=>i);let A=adj(n,e);
for(let [a,b] of e)if(a<c&&b<c&&Math.abs(a-b)!==1&&Math.abs(a-b)!==c-1)carrier.push({tips:[a,b],U:[],active:true});
for(let U of comps(n,e,C)){let tips=[...new Set(U.flatMap(u=>A[u].filter(v=>v<c)))].sort((a,b)=>a-b);let active=false;for(let a of tips)for(let b of tips)if(a<b){let paths=pathList(n,e,a,b,C.filter(x=>x!==a&&x!==b)).filter(P=>P.length>=3&&P.slice(1,-1).every(v=>U.includes(v)));if(!paths.length)continue;let d=Math.min(b-a,c-(b-a));for(let P of paths){let h=P.length-1,clock=b-a;chk(h<=d&&ls.has(h+clock)&&ls.has(h+c-clock),"lift and longest-cycle constraint");r.earLifts++;if(h<d)active=true}}carrier.push({tips,U,active});if(active)r.activeComponents++;else r.inactiveComponents++}
for(let J of carrier)for(let a of J.tips)for(let b of J.tips)if(a!==b){co[a].add(b);r.contactImages++}for(let p=0;p<c;p++)chk(co[p].size<=ls.size**2,"contact image");
let chosen=[],all=new Set(),activeTips=new Set();for(let J of carrier.filter(J=>J.active)){J.tips.forEach(v=>activeTips.add(v));if(!J.tips.some(v=>all.has(v))){chosen.push(J);J.tips.forEach(v=>all.add(v))}}
let cover=new Set(all);for(let a of all)for(let b of co[a])cover.add(b);chk([...activeTips].every(v=>cover.has(v)),"carrier cover");chk(activeTips.size<=chosen.length*(1+ls.size**2)**2,"contact covering count");}
// Explicit two-terminal bodies (K4 minus edge) with zero/one/two leaf leads, then trim.
// Opposite parity terminal routes are checked after restoring leads.
let core=[[0,2],[0,3],[1,2],[1,3],[2,3]];
for(let mask=0;mask<4;mask++){let e=core.map(x=>x.slice()),n=4,a=0,b=1;if(mask&1){e.push([n,0]);a=n++}if(mask&2){e.push([n,1]);b=n++}let lens=new Set(pathList(n,e,a,b).map(P=>P.length-1));chk([...lens].some(x=>x%2===0)&&[...lens].some(x=>x%2===1),"opposite parity terminal paths");r.comparisonBodies++}
// A 2-separator inside a three-contact augmented network.
// Boundary 0,1,2; separator 3,4; interior 5,6 is the chosen S.
// Variable x-y paths through S plus leaves to two distinct boundary tips.
{let K=[[0,3],[1,4],[2,3],[2,4],[3,5],[3,6],[4,5],[4,6],[5,6]],tri=[...K,[0,1],[1,2],[2,0]];chk(comps(7,tri,[3,4]).some(U=>U.join(",")==="5,6"),"separator");for(let v=0;v<7;v++)chk(comps(7,tri,[v]).length===1,"completion not 2conn");let p=pathList(7,K,0,1,[2]).filter(P=>P.includes(5)||P.includes(6));chk(new Set(p.map(P=>P.length)).size>=2,"separator transfer");r.separatorExamples++}
for(let j=0;j<=3000;j++){chk(BigInt(j+1)**8n<=6n**8n*(1n<<BigInt(j)),"log bound");r.logChecks++}
for(let t=1;t<=300;t++){let num=new Map;for(let j=1;j<=40;j++){let b=odd(BigInt(t)+(1n<<BigInt(j))),k=(num.get(b)||0)+1;num.set(b,k);chk(k<=3,"DFS one-color power count");r.branchChecks++}}
for(let i=1;i<=10;i++){let s=BigInt(i),K=F(s),C=(1n+1369n*s**4n*(K+1n))**2n;r.coreCaps.push([i,K.toString(),C.toString()])}
console.log(JSON.stringify(r,null,2));
