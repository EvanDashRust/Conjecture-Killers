console.log(JSON.stringify(// Pass 349: synthetic arithmetic tests for star scale dichotomy and two-bare cut transfer.
(function(){
let triples=0,large=0,small=0,balanced=0,cheapChoices=0,graphs=0,cuts=0,unmarkedCuts=0,quotientPairs=0,coreBridges=0,seed=349;
const assert=(x,m)=>{if(!x)throw Error(m);};
const rng=(m)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%m;};
const P=[8,16,32,64,128,256,512,1024];
for(let L=4;L<=12;L++)for(let U of P)for(let V of P)for(let W of P)
 for(let x=1;x<L;x++)for(let y=1;y<L;y++)for(let z=1;z<L;z++){
  let a=(U+V-W-x-y+z)/2,b=U-x-a,c=V-y-a;
  if(Math.min(a,b,c)<1||![a,b,c].every(Number.isInteger))continue;
  triples++;let G=Math.min(a+b,a+c,b+c);if(G<4*L)continue;large++;
  let d=Math.min(a,b,c);if(4*d<=G){
   small++;assert(2*d<=L-3,"cheap dichotomy");
   // Test all weak excesses at the cheap arm consistent with pair signed cost.
   for(let e=1;e<=L-4;e++){assert(2*d+e<=2*L-7&&d+e<1.5*L,"cheap price bound");cheapChoices++;}
  }else{balanced++;assert([a,b,c].every(q=>4*q>G),"balanced classification");}
 }
function paths(A,s,t,allowed){
 let out=[];function dfs(p){let u=p.at(-1);if(u===t){out.push(p.slice());return;}for(let v of A[u])if(allowed.has(v)&&!p.includes(v))dfs([...p,v]);}
 if(allowed.has(s)&&allowed.has(t))dfs([s]);return out;
}
function reach(A,s,V){let q=[s],R=new Set(q);for(let i=0;i<q.length;i++)for(let v of A[q[i]])if(V.has(v)&&!R.has(v)){R.add(v);q.push(v);}return R;}
function run(S,term,stars,chords){
 let n=S.length, E=[];for(let u=0;u<n;u++)for(let v of S[u])if(u<v)E.push([u,v,"bare"]);
 for(let i=0;i<stars.length;i++){let T=stars[i];for(let j=0;j<T.length;j++)E.push([T[j],n+i,j===0&&i%2===0?"stub":"link"]);}
 for(let [u,v] of chords)E.push([u,v,"link"]);
 let N=n+stars.length,A=Array.from({length:N},()=>[]);for(let [u,v] of E){A[u].push(v);A[v].push(u);}
 let all=new Set(A.map((_,i)=>i));
 if([...all].some(x=>{let V=new Set(all);V.delete(x);return reach(A,[...V][0],V).size!==V.size;}))return;
 graphs++;
 let links=E.filter(x=>x[2]==="link");
 // Quotient has one core component, plus hubs with no retained stub.
 const q=(v)=>v<n||((v-n)%2===0)?0:v-n+1;
 for(let [u,v] of links){let a=q(u),b=q(v);assert(a===0||b===0,"quotient non-star edge");quotientPairs++;}
 // Every bridge of S must separate s,t.
 let SV=new Set(S.map((_,i)=>i));let low=paths(S,0,term,SV);
 assert(low.length,"no core path");
 for(let [u,v,type] of E.filter(e=>e[2]==="bare")){
  let R=S.map((adj,i)=>adj.filter(j=>!(i===u&&j===v||i===v&&j===u)));
  if(reach(R,0,SV).size<n){assert(!reach(R,0,SV).has(term),"core bridge not separating");coreBridges++;}
 }
 for(let m=1;m<2**N-1;m++){
  if(!(m&1))continue;
  let side=v=>!!(m>>v&1),cross=E.filter(([u,v])=>side(u)!==side(v));
  if(cross.length>2)continue;
  if(!links.some(([u,v])=>side(u)||side(v))||!links.some(([u,v])=>!side(u)||!side(v)))continue;
  cuts++;let k=cross.filter(x=>x[2]==="bare").length;
  assert(k!==0,"cut without a core edge");if(k===1)assert(!side(term),"one bare bridge not separating marks");
  if(!side(term))continue;
  unmarkedCuts++;assert(k===2&&cross.length===2,"unmarked cut not two bare edges");
  let shore=new Set([...all].filter(v=>!side(v))),cutEnds=cross.map(([u,v])=>side(u)?v:u),farEnds=cross.map(([u,v])=>side(u)?u:v);
  assert(new Set(cutEnds).size===2&&new Set(farEnds).size===2,"repeated cut contact");
  assert(reach(A,cutEnds[0],shore).size===shore.size,"shore disconnected");
  let e=links.find(([u,v])=>shore.has(u)&&shore.has(v));assert(e,"missing shore link");
  assert(low.some(p=>p.includes(e[0])||p.includes(e[1])),"no low witness entering shore");
  let ep=paths(A,cutEnds[0],cutEnds[1],shore);
  assert(ep.some(p=>p.slice(1).some((v,i)=>v===e[0]&&p[i]===e[1]||v===e[1]&&p[i]===e[0])),"no shore path through link");
 }
}
for(let test=0;test<3500;test++){
 let n=3+rng(4),S=Array.from({length:n},()=>[]);
 for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(rng(7)<3){S[u].push(v);S[v].push(u);}
 // Use union of all terminal paths as the synthetic core.
 let p=paths(S,0,n-1,new Set(S.map((_,i)=>i)));if(!p.length)continue;
 let U=new Set(p.flat()),C=S.map(()=>new Set());for(let a of p)for(let i=1;i<a.length;i++){C[a[i-1]].add(a[i]);C[a[i]].add(a[i-1]);}
 if(U.size!==n)continue;C=C.map(a=>[...a]);
 let k=rng(3),stars=[];for(let i=0;i<k;i++){let T=[];for(let u=0;u<n;u++)if(rng(2))T.push(u);if(T.length>=3)stars.push(T);}
 let chords=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(!C[u].includes(v)&&rng(9)===0)chords.push([u,v]);
 run(C,n-1,stars,chords);
}
// Explicit two-edge cut hiding one star with its three core sites and one high link.
let S=[[1,5],[0,2],[1,3],[2,4],[3,6],[0,6],[5,4]];
// Terminals 0 and 4; attach star in the opposite unmarked detour.
run(S,4,[[1,2,3]],[[1,3],[0,4]]);
return {triples,large,small,balanced,cheapChoices,graphs,cuts,unmarkedCuts,quotientPairs,coreBridges,status:"passed"};
})(),null,2));
