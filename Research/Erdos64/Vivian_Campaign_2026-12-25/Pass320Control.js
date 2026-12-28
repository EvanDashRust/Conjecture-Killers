// Pass 320: local spectrum families, true edge anchoring, unrestricted size transfer.
function chk(x,m){if(!x)throw Error(m)}
function power(n){return n>0&&(n&(n-1))===0}
function odd(n){while(n%2===0)n/=2;return n}
let seed=320013;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
const R={priceGroups:0,monotoneChecks:0,oneEarCycles:0,twoEarCycles:0,replacementCycles:0,rectangleEntries:0,coverChecks:0,contactChecks:0,cutProfiles:0,dfsProfiles:0,ceilings:[],binaryTests:0};
function arc(n,a,b){let edges=[],verts=[a];while(a!==b){edges.push(a);a=(a+1)%n;verts.push(a)}return {edges,verts}}
function short(n,a,b){let A=arc(n,a,b),B=arc(n,b,a);return A.edges.length<=B.edges.length?A:B}
function fresh(n){return Array.from({length:n},()=>new Set)}
function note(T,es,L){for(let e of es)T[e].add(odd(L))}
function local(n,ears){let S1=fresh(n),S2=fresh(n),S3=fresh(n),all=Array.from({length:n},(_,i)=>i);note(S3,all,n);
for(let a of ears){for(let Q of [arc(n,a.i,a.j),arc(n,a.j,a.i)]){note(S1,Q.edges,Q.edges.length+a.p);R.oneEarCycles++}}
for(let i=0;i<ears.length;i++)for(let j=i+1;j<ears.length;j++){let A=ears[i],B=ears[j];if(A.p!==B.p)continue;let q=[A.i,A.j,B.i,B.j].sort((x,y)=>x-y);let match=(x,y)=>([A.i,A.j].includes(x)!==[A.i,A.j].includes(y));for(let P of [[[q[0],q[1]],[q[2],q[3]]],[[q[1],q[2]],[q[3],q[0]]]])if(P.every(([x,y])=>match(x,y))){let es=P.flatMap(([x,y])=>arc(n,x,y).edges);chk(new Set(es).size===es.length,"two arcs overlap");note(S2,es,es.length+A.p+B.p);R.twoEarCycles++}}
let active=ears.filter(a=>a.p<short(n,a.i,a.j).edges.length);let Q=active.map(a=>({a,...short(n,a.i,a.j)}));
// All independent subsets for small fixtures.
function ex(i,used,removed,l){if(i===Q.length){let es=all.filter(v=>!removed.has(v));note(S3,es,l);R.replacementCycles++;return}ex(i+1,used,removed,l);let A=Q[i];if(A.verts.some(v=>used.has(v)))return;ex(i+1,new Set([...used,...A.verts]),new Set([...removed,...A.edges]),l-A.edges.length+A.a.p)}
ex(0,new Set,new Set,n);
let s1=Math.max(1,...S1.map(x=>x.size)),s2=Math.max(1,...S2.map(x=>x.size)),s3=Math.max(1,...S3.map(x=>x.size)),B=(2*s3+1)*(1+(2*s2*s2+2*s2-1)**2);
let groups=new Map;for(let a of active){if(!groups.has(a.p))groups.set(a.p,[]);groups.get(a.p).push(a)}for(let g of groups.values()){R.priceGroups++;chk(g.length<=B,"local-price bound");
for(let p=0;p<n;p++){let x=[];for(let a of g){let A=short(n,a.i,a.j);if(!A.verts.includes(p)||A.verts[0]===p||A.verts.at(-1)===p)continue;let i=A.verts.indexOf(p),xx=A.edges.length-i,yy=i;x.push([xx,yy,a.p])}x.sort((a,b)=>a[0]-b[0]);for(let rev of [false,true]){let z=[];for(let v of x)if(!z.length||(rev?v[1]<z.at(-1)[1]:v[1]>z.at(-1)[1]))z.push(v);let u=z.length>>1;if(!u)continue;let edge=(p+z[u-1][0])%n,colors=new Set;for(let i=0;i<u;i++)for(let j=z.length-u;j<z.length;j++){let l=z[j][0]-z[i][0]+Math.abs(z[j][1]-z[i][1])+2*z[i][2];let col=odd(l);chk(S2[edge].has(col),"pair cycle does not anchor prescribed rail edge");colors.add(col);R.rectangleEntries++}chk(u<colors.size*(colors.size+1),"local rectangle inequality");R.monotoneChecks++}}}
for(let p=0;p<n;p++){let co=ears.filter(a=>a.i===p||a.j===p).map(a=>a.i===p?a.j:a.i),images=new Set;for(let q of co){let a=ears.find(a=>(a.i===p&&a.j===q)||(a.i===q&&a.j===p));let d=(q-p+n)%n,L1=a.p+d,L2=a.p+n-d;chk(S1[p].has(odd(L1))&&S1[(p+n-1)%n].has(odd(L2)),"local contact pair");images.add(L1+":"+L2);R.contactChecks++}chk(images.size===co.length,"distinct tips not encoded")}let tips=Array.from({length:n},(_,i)=>i),chosen=[],used=new Set;for(let a of active)if(!used.has(a.i)&&!used.has(a.j)){chosen.push(a);used.add(a.i);used.add(a.j)}for(let a of active)chk(used.has(a.i)||used.has(a.j),"maximal bank");R.coverChecks++;return [s1,s2,s3]}
for(let n=6;n<=24;n+=2)for(let tr=0;tr<100;tr++){let a=Array.from({length:n},(_,i)=>i);for(let i=n-1;i>0;i--){let j=rnd()%(i+1);[a[i],a[j]]=[a[j],a[i]]}let ears=[];for(let i=0;i<n;i+=2){let u=a[i],v=a[i+1],d=Math.min(Math.abs(u-v),n-Math.abs(u-v));if(d<=1)continue;let p=1<<(rnd()%Math.max(1,Math.floor(Math.log2(d-1))+1));ears.push({i:u,j:v,p})}local(n,ears)}
// The wedge budget: if no smaller one-defect wedge is possible at any cut side,
// every side has exactly two incidences, there are two equal orders, and m is odd.
for(let m=3;m<=50;m++)for(let a=1;a<m-1;a++)for(let b=1;b<=m-1-a;b++){let u=[a,b],rem=m-1-a-b;if(rem>0)u.push(rem);for(let mask=0;mask<(1<<u.length);mask++){let d=u.map((x,i)=>1+((mask>>i)&1));if(u.some((x,i)=>2*x+(d[i]===1?-1:1)<m))continue;chk(u.length===2&&u[0]===u[1]&&d.every(x=>x===2)&&m%2===1,"cutvertex equality");R.cutProfiles++}}
for(let m=4;m<=100;m++)for(let a=0;a<m-2;a++)for(let b=0;b<=m-2-a;b++){let q=[a,b,m-2-a-b].filter(x=>x>0);chk(q.filter(x=>2*x+1>=m).length<=1,"DFS large-child count");R.dfsProfiles++}
for(let A of [1n,2n,10n])for(let b of [0,1,2,3]){let p=BigInt(7*b+3);let j=1n;while(2n**j<=1n+306n*A**7n*(j+1n)**p|| (j+2n)**p>2n*(j+1n)**p)j++;for(let k=j;k<j+100n;k++)chk(2n**k>1n+306n*A**7n*(k+1n)**p,"log inversion");R.ceilings.push({A:A.toString(),b,J:j.toString(),C:(2n**j).toString()})}
// Binary savings diagnostic: exact order of a two-term polynomial 1+z^w is 2^v2(w).
for(let w=1;w<1000;w++){let d=w&(-w);for(let m=0;m<=d;m++){let coeff=(m&w)===m?1:0;if(m===0)coeff^=1;chk(coeff===Number(m===d),"leading binary order");R.binaryTests++}}
// Two cubic K3,3-minus-edge halves joined at their exposed ports; no power ear into one half.
{let n=6,a=0,b=3,es=[];for(let i=0;i<3;i++)for(let j=3;j<6;j++)if(i!==a||j!==b)es.push([i,j]);let ad=Array.from({length:n},()=>[]);for(let [u,v] of es){ad[u].push(v);ad[v].push(u)}let lens=new Set();function go(u,seen,k){if(u===b){lens.add(k);return}for(let v of ad[u])if(!(seen&(1<<v)))go(v,seen|(1<<v),k+1)}go(a,1<<a,0);chk([...lens].every(x=>!power(x+2))&&lens.size===2,"non-power ear control");let full=es.concat(es.map(([u,v])=>[u+6,v+6]),[[0,6],[3,9]]),deg=Array(12).fill(0);for(let [u,v] of full){deg[u]++;deg[v]++}chk(deg.every(x=>x===3),"cubic control");R.nonGenericEarControl={vertices:12,portPathLengths:[...lens].sort((a,b)=>a-b),earPrices:[...lens].map(x=>x+2).sort((a,b)=>a-b)}}
console.log(JSON.stringify(R,null,2));
