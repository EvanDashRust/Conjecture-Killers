// Pass 683: arbitrary-column response and endpoint-color lemma on real double-occurrence words.
let seed=683;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>9)%n}
function A(ok,msg){if(!ok)throw Error(msg)}
function pos(w){let p=new Map();for(let i=0;i<w.length;i++){if(!p.has(w[i]))p.set(w[i],[]);p.get(w[i]).push(i)}return p}
function alt(p,a,b){let [l,r]=p.get(a),[x,y]=p.get(b);return Number((l<x&&x<r)!==(l<y&&y<r))}
function pairMatrix(w,d,S){let p=pos(w);return S.map((v,i)=>S.reduce((a,u,j)=>a|(BigInt(v===u?d.get(v):alt(p,v,u))<<BigInt(j)),0n))}
function resp(w,d,B,S,t){let X=pairMatrix(w,d,S),Y=S.map(v=>B.get(v)),n=S.length;
 for(let i=0;i<n;i++){let j=i;while(j<n&&!(X[j]>>BigInt(i)&1n))j++;A(j<n,"singular real block");[X[i],X[j]]=[X[j],X[i]];[Y[i],Y[j]]=[Y[j],Y[i]];for(let k=0;k<n;k++)if(k!==i&&(X[k]>>BigInt(i)&1n)){X[k]^=X[i];Y[k]^=Y[i]}}
 return Array.from({length:t},(_,j)=>S.reduce((z,v,i)=>z^((B.get(v)>>BigInt(j)&1n)?Y[i]:0n),0n).toString(16)).join(",")}
function pairing(w,d,cuts,S){let sel=new Set(S),par=Array.from({length:2*w.length},(_,i)=>i),names=[],cut=new Set(cuts);function root(x){while(par[x]!==x){par[x]=par[par[x]];x=par[x]}return x}function join(x,y){x=root(x);y=root(y);if(x!==y)par[x]=y}
 for(let i=0;i<w.length;i++){let j=(i+1)%w.length;if(cut.has(j))names.push(2*i+1,2*j);else join(2*i+1,2*j)}
 for(const [v,[a,b]] of pos(w)){if(!sel.has(v)){join(2*a,2*a+1);join(2*b,2*b+1)}else if(d.get(v)){join(2*a,2*b);join(2*a+1,2*b+1)}else{join(2*a,2*b+1);join(2*b,2*a+1)}}
 let bins=new Map();for(const x of names){let r=root(x);if(!bins.has(r))bins.set(r,[]);bins.get(r).push(x)}A(bins.size===cuts.length&&[...bins.values()].every(x=>x.length===2),"not path pairing");A(new Set(par.map((_,i)=>root(i))).size===cuts.length,"extra closed circuit");return JSON.stringify([...bins.values()].map(x=>x.sort((a,b)=>a-b)).sort((a,b)=>a[0]-b[0]))
}
function probes(w,cuts){let h=cuts.length,t=2*(h-1),ts=Array.from({length:t},(_,i)=>10000+i),ext=[];
 for(let i=0;i<w.length;i++){let j=cuts.indexOf(i);if(j===0){for(let k=0;k<h-1;k++)ext.push(ts[2*k]);for(let k=0;k<h-1;k++)ext.push(ts[2*k+1])}else if(j>0)ext.push(ts[2*(j-1)],ts[2*(j-1)+1]);ext.push(w[i])}
 let p=pos(ext),B=new Map();for(const v of new Set(w)){B.set(v,ts.reduce((z,u,j)=>z|(BigInt(alt(p,v,u))<<BigInt(j)),0n))}return {B,t}}
let cases=0,states=0,optionalMajor=0,sentinelMajor=0,cliqueCases=0,independentCases=0,outliers=0,maxColors=0,maxGroups=0,largestH=0;
function trial(k,h,mode,reverse,thin){
 let ga=1,gb=h-2,slots=Array.from({length:h},()=>Array.from({length:k+1},()=>[])),d=new Map(),H=Array.from({length:k},(_,i)=>i),E=[];
 function loc(l){let gs=[ga,gb];if(l===0)for(let i=0;i<h;i++)if(i<ga||i>gb)gs.push(i);if(l===k)for(let i=ga+1;i<gb;i++)gs.push(i);return gs[R(gs.length)]}
 for(let i=0;i<k;i++){d.set(i,0);d.set(i+k,R(2));let e=mode===0?i:mode===1?k-1:mode===2?i+R(Math.min(5,k-i)):i+R(k-i);E.push(e);
  let a=reverse?k-1-e:i,b=reverse?k-i:e+1;
  slots[loc(a)][a].push(i+k);slots[loc(b)][b].push(i+k);
 }
 let w=[],cuts=[];
 for(let g=0;g<h;g++){cuts.push(w.length);let dummy=2*k+g;d.set(dummy,1);w.push(dummy,dummy);
  if(g===ga){for(let l=0;l<=k;l++){w.push(...slots[g][l]);if(l<k)w.push(l)}}
  else if(g===gb){for(let l=k;l>=0;l--){w.push(...slots[g][l]);if(l>0)w.push(l-1)}}
  else for(let l=0;l<=k;l++)w.push(...slots[g][l]);
 }
 let p=pos(w),{B,t}=probes(w,cuts),b=B.get(0);A(b!==0n,"nonzero test family");A(H.every(v=>B.get(v)===b),"homogeneous H");
 let Ps=H.map((_,i)=>[reverse?k-1-i:i,k+i]).filter((_,i)=>!thin||i%3!==1);let end=[];
 for(let i=0;i<Ps.length;i++){let on=Ps.map(([u])=>alt(p,u,Ps[i][1]));A(on[i]===1&&!on.slice(0,i).some(Boolean),"physical triangular witness");let e=on.lastIndexOf(1);A(on.slice(i,e+1).every(Boolean),"interval");end.push(e);
  let c=B.get(Ps[i][1]);if(c!==0n&&c!==b){A(i===0||e===Ps.length-1,"endpoint-color lemma");outliers++}
 }
 let F=[],V=[],reach=-1;for(let i=0;i<end.length;i++){if(i>reach){F.push(i);reach=end[i]}else V.push(i)}
 function grouped(I){let pools=[[],[]],G=[],exc=0;for(const i of I){let c=B.get(Ps[i][1]);if(c!==0n&&c!==b){exc++;continue}pools[d.get(Ps[i][1])].push(i)}
  A(exc<=2,"disjoint sentinel intervals have at most two exceptional colors");
  for(const i of pools[0])G.push(Ps[i]);for(let j=1;j<pools[1].length;j+=2)G.push([...Ps[pools[1][j-1]],...Ps[pools[1][j]]]);A(G.length+1e-9>=(I.length-3)/2,"constant-loss groups");return G}
 function verify(fixed,groups){A(groups.every(x=>x.length<=4),"group size");A(new Set([...fixed,...groups.flat()]).size===fixed.length+groups.flat().length,"private");
  let target=resp(w,d,B,fixed,t),port=pairing(w,d,cuts,fixed),trials=groups.length<=5?1<<groups.length:24;
  for(let a=0;a<trials;a++){let S=fixed.slice();for(let j=0;j<groups.length;j++)if(groups.length<=5?(a>>j&1):R(2))S.push(...groups[j]);A(resp(w,d,B,S,t)===target,"constant full response");A(pairing(w,d,cuts,S)===port,"constant actual named pairing");states++}
  maxGroups=Math.max(maxGroups,groups.length)}
 if(V.length>=F.length){optionalMajor++;verify(F.flatMap(i=>Ps[i]),V.map(i=>Ps[i]))}
 else{sentinelMajor++;verify([],grouped(F))}
 // Independent and clique variant; greedily color the interval graph.
 let colors=[],ends=[],clique=[];for(let i=0;i<end.length;i++){let c=ends.findIndex(x=>x<i);if(c<0){c=ends.length;ends.push(-1);colors.push([])}colors[c].push(i);ends[c]=end[i];let q=[];for(let j=0;j<=i;j++)if(end[j]>=i)q.push(j);if(q.length>clique.length)clique=q}
 let ind=colors.sort((a,b)=>b.length-a.length)[0];if(clique.length>=ind.length){cliqueCases++;verify(Ps[clique[0]],clique.slice(1).map(i=>Ps[i]))}
 else{independentCases++;verify([],grouped(ind))}
 maxColors=Math.max(maxColors,new Set(Ps.map(([u,v])=>B.get(v).toString()+":"+d.get(v))).size);largestH=Math.max(largestH,h);cases++;
}
for(let j=0;j<240;j++)trial(6+R(48),4+R(14),j%4,Boolean(j&1),Boolean(j&2));
console.log(JSON.stringify({cases,states,optionalMajor,sentinelMajor,cliqueCases,independentCases,outliers,maxColors,maxGroups,largestH},null,2));
