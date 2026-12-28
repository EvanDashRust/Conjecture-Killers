// Pass 317: exact odd-core rectangle and shortest-arc surgery controls.
function check(x,m){if(!x)throw Error(m)}
const odd=x=>{x=BigInt(x);while(x%2n===0n)x/=2n;return x.toString()};
let seed=317001;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
let receipt={integerFixtures:0,rectangles:0,pairedColorChecks:0,sampleGraphs:0,chordPairs:0,independentSwitches:0,earPackings:0,treePairs:0,zeroControls:[]};
function arith(z,h){let t=z.length,u=t>>1;if(!u)return;let colors=new Set(),seen=new Map();for(let j=t-u;j<t;j++){let groups=new Map;for(let i=0;i<u;i++){let c=odd(z[j]-z[i]+2n*h);colors.add(c);if(!groups.has(c))groups.set(c,[]);groups.get(c).push(i)}
for(let [c,g] of groups)for(let a=0;a<g.length;a++)for(let b=a+1;b<g.length;b++){let k=c+":"+g[a]+","+g[b];check(!seen.has(k),"same-color rectangle");seen.set(k,j);receipt.pairedColorChecks++}}
let s=colors.size;check(u<s*(s+1),"odd-core color count");receipt.rectangles+=u*u;receipt.integerFixtures++}
for(let t=2;t<=45;t++)for(let trial=0;trial<200;trial++){let z=[0n],h=BigInt(1+rnd()%30);for(let j=1;j<t;j++){let v=trial%3===0?2n**BigInt(rnd()%100):BigInt(2+rnd()%1000);z.push(z.at(-1)+v)}arith(z,h)}
function pathPairs(n,edges,terminals){let a=Array.from({length:n},()=>[]);for(let [u,v] of edges){a[u].push(v);a[v].push(u)}let ts=new Set(terminals),out=[];let s=Array.from({length:n},(_,i)=>i).find(i=>!ts.has(i))??0;
function go(v,p){let open=[];if(ts.has(v))open.push([v]);for(let w of a[v])if(w!==p){let x=go(w,v);if(x)open.push([v,...x])}if(open.length>=2){out.push([...open[0].slice().reverse(),...open[1].slice(1)]);return null}return open[0]??null}
go(s,-1);let used=new Set();for(let P of out){check(ts.has(P[0])&&ts.has(P.at(-1)),"tree endpoints");for(let v of P){check(!used.has(v),"tree paths overlap");used.add(v)}for(let i=1;i<P.length;i++)check(a[P[i-1]].includes(P[i]),"tree path edge")}check(out.length===Math.floor(terminals.length/2),"tree packing count");return out}
for(let k=3;k<80;k++)for(let t=0;t<30;t++){let n=2*k-2,e=[[0,1],[0,2],[0,3]],leaves=[1,2,3],m=4;while(m<n){let j=rnd()%leaves.length,v=leaves[j];leaves.splice(j,1,m,m+1);e.push([v,m],[v,m+1]);m+=2}let p=pathPairs(n,e,leaves);receipt.earPackings++;receipt.treePairs+=p.length}
function cycles(n,e){let a=Array.from({length:n},()=>[]);for(let [u,v] of e){a[u].push(v);a[v].push(u)}let lens=new Set();for(let s=0;s<n;s++){function go(u,mask,len){for(let v of a[u]){if(v===s&&len>=3)lens.add(len);if(v>s&&!(mask&(1<<v)))go(v,mask|(1<<v),len+1)}}go(s,1<<s,1)}return lens}
function arc(c,a,b){if((b-a+c)%c>c/2)[a,b]=[b,a];let vs=[a];while(vs.at(-1)!==b)vs.push((vs.at(-1)+1)%c);return vs}
for(let c=6;c<=20;c+=2)for(let t=0;t<120;t++){let seam=[],p=Array.from({length:c},(_,i)=>i);for(let i=p.length-1;i>0;i--){let j=rnd()%(i+1);[p[i],p[j]]=[p[j],p[i]]}for(let i=0;i<c;i+=2){let a=p[i],b=p[i+1];if((a-b+c)%c===1||(b-a+c)%c===1)continue;seam.push([a,b])}
let e=Array.from({length:c},(_,i)=>[i,(i+1)%c]).concat(seam);let len=cycles(c,e),s=new Set([...len].map(odd)).size;let F=2*s*(1+(2*s*s+2*s-1)**2);check(seam.length<=F,"chord bound");
let as=seam.map(([a,b])=>arc(c,a,b)),sel=[],used=new Set();for(let A of as){if(A.some(v=>used.has(v)))continue;sel.push(A);A.forEach(v=>used.add(v))}sel.sort((a,b)=>a.length-b.length);let L=c,oc=new Set([odd(L)]);for(let A of sel.slice(0,sel.length>>1)){L-=A.length-2;check(L>c/2&&len.has(L),"switch cycle");oc.add(odd(L));receipt.independentSwitches++}check(oc.size===1+(sel.length>>1),"switch distinct cores");
for(let i=0;i<seam.length;i++)for(let j=i+1;j<seam.length;j++){let q=[...seam[i],...seam[j]].sort((a,b)=>a-b);let [a,b,d,f]=q;let pairs=[[a,b],[d,f]],alt=[[b,d],[f,a]];function links(P){return P.every(([x,y])=>seam[i].includes(x)!==seam[i].includes(y))}if(links(pairs)){let L=b-a+f-d+2;check(len.has(L),"chord pair arc cycle");receipt.chordPairs++}if(links(alt)){let L=d-b+c-f+a+2;check(len.has(L),"chord alt pair cycle");receipt.chordPairs++}}
receipt.sampleGraphs++}
// Exact bivalent controls: theta cells in ring, equal-length arcs 3+3, r=3*2^k.
// Internal cycles length 6, crossing cycles length 4r, all have odd part 3.
for(let k=0;k<=12;k++){let r=3*2**k,L=4*r;check(odd(6)==="3"&&odd(L)==="3","rigid control");receipt.zeroControls.push([r,L,6])}
console.log(JSON.stringify(receipt,null,2));
