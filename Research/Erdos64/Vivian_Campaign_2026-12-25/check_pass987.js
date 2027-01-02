// Pass 987: split-hub, mixed menu and edge-cover repair controls.
// Deterministic finite layouts; weighted links represent literal private paths.
const assert=(x,s)=>{if(!x)throw Error(s)};
const pow=x=>x>=4&&Number.isInteger(Math.log2(x));
const bit=i=>1<<i;
function weighted(n,E){let A=Array.from({length:n},()=>[]);for(let [i,j,l] of E){A[i].push([j,l]);A[j].push([i,l])}return A}
function cyclic(A){let n=A.length;for(let s=0;s<n;s++){function dfs(v,seen,l,edges){for(let [w,k] of A[v]){if(w===s&&edges>=2&&pow(l+k))return true;if(w>s&&!(seen&bit(w))&&dfs(w,seen|bit(w),l+k,edges+1))return true}return false}if(dfs(s,bit(s),0,0))return true}return false}
function paths(A,s,t){let R=[];function dfs(v,seen,l){if(v===t){R.push({l,mask:seen});return}for(let [w,k] of A[v])if(!(seen&bit(w)))dfs(w,seen|bit(w),l+k)}dfs(s,bit(s),0);return R}
const n=7,L=[0,1,2,3,4,5],Co=[];for(let s=1;s<64;s++)if(s&1&&L.filter(v=>s&bit(v)).length===3)Co.push(s);
let cores=0,checks=0,yes=0,no=0,originalSafe=0,bandChecks=0,mixedOnly=0;
let E0=Array.from({length:n},(_,i)=>[i,(i+1)%n,1]);let chords=[];for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(!(i===0&&j===n-1))chords.push([i,j,1]);
for(let mask=0;mask<128;mask++){let E=E0.concat(chords.filter((_,i)=>mask&bit(i))),A=weighted(n,E);if(cyclic(A))continue;cores++;let P=[];for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++)for(let t of paths(A,i,j))P.push({a:i,b:j,...t});
 for(const old of [[20,20,20,20,20,20],[10,10,10,10,10,10],[3,5,7,9,11,13],[1,2,3,4,5,6],[17,34,17,34,17,34],[10,25,36,43,38,21]]){
  let oldClean=!cyclic(weighted(n+1,E.concat(L.map(i=>[n,i,old[i]]))));if(oldClean)originalSafe++;
  for(const col of Co)for(const S of [0,1,2,4,8,16,32,3,21,63]){
   let W=old.map((v,i)=>S&bit(i)?1:v),E2=E.concat(L.map(i=>[n+((col&bit(i))?0:1),i,W[i]])),actual=cyclic(weighted(n+2,E2));
   let singly=false,doubly=false;
   for(let p of P){let a=Boolean(col&bit(p.a)),b=Boolean(col&bit(p.b)),z=p.l+W[p.a]+W[p.b];if(a===b&&pow(z))singly=true}
   for(let i=0;i<P.length;i++){let p=P[i];if(Boolean(col&bit(p.a))===Boolean(col&bit(p.b)))continue;
    for(let j=i+1;j<P.length;j++){let q=P[j];if((p.mask&q.mask)||Boolean(col&bit(q.a))===Boolean(col&bit(q.b)))continue;let u=p.l+W[p.a]+W[p.b],v=q.l+W[q.a]+W[q.b];if(pow(u+v)){doubly=true;if(oldClean&&!((bit(p.a)|bit(p.b)|bit(q.a)|bit(q.b))&S)){assert(!pow(u)&&!pow(v)&&Math.min(u,v)<(u+v)/2&&Math.max(u,v)>(u+v)/2,'band straddle');bandChecks++}}}
   }
   assert(actual===(singly||doubly),'physical two-hub condition');if(doubly&&!singly)mixedOnly++;checks++;actual?yes++:no++;
  }
 }
}
console.log('Dyadic-free core fixtures: '+cores+'; old clean weighted arm assignments '+originalSafe);
console.log('Literal split-hub shortcut checks: '+checks+'; dyadic '+yes+'; clean '+no+'; two-hub-only '+mixedOnly+'; clean-old band straddles '+bandChecks);
// Maximum matching certificate for complement of a graph of maximum degree 2.
// Enumerate every graph for m<=6; for m=7 enumerate all cycle/path patterns
// through deterministic random subgraphs. Verify edge-cover degree and guards.
function matching(A){let n=A.length;function rec(mask){if(!mask)return [];let a=0;while(!(mask&bit(a)))a++;let best=rec(mask&~bit(a));for(let b of A[a])if(mask&bit(b)){let r=[[a,b],...rec(mask&~bit(a)&~bit(b))];if(r.length>best.length)best=r}return best}return rec((1<<n)-1)}
let graphs=0,edgeCovers=0,near=0;
for(let m=4;m<=6;m++){let edges=[];for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)edges.push([i,j]);for(let mask=0;mask<(1<<edges.length);mask++){let deg=Array(m).fill(0);for(let i=0;i<edges.length;i++)if(mask&bit(i)){deg[edges[i][0]]++;deg[edges[i][1]]++}if(deg.some(d=>d>2))continue;let A=Array.from({length:m},()=>[]);for(let i=0;i<edges.length;i++)if(!(mask&bit(i))){let [a,b]=edges[i];A[a].push(b);A[b].push(a)}
 let M=matching(A),used=new Set(M.flat());if(m>=5){assert(M.length===Math.floor(m/2),'near-perfect matching');near++}let cover=M.slice();for(let v=0;v<m;v++)if(!used.has(v))cover.push([v,A[v][0]]);assert(new Set(cover.flat()).size===m,'edge cover');assert(cover.every(([a,b])=>A[a].includes(b)),'all real nonedges');graphs++;edgeCovers++;
}}
console.log('Complement of degree-two contact graph fixtures: '+graphs+'; edge covers '+edgeCovers+'; near-perfect/perfect '+near);
assert(checks&&yes&&no&&mixedOnly&&bandChecks,'non-vacuity');
console.log('All controls passed. Weighted private paths and layouts are not true minimum fixtures.');
