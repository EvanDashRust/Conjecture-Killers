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
let cases=0,outliers=0,counts={};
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
 let covered=[],unc=[];
 function eq(S,U,kind){A(resp(w,d,B,S,t)===resp(w,d,B,U,t),"response "+kind);A(pairing(w,d,cuts,S)===pairing(w,d,cuts,U),"physical pairing "+kind);counts[kind]=(counts[kind]||0)+1}
 for(let j=0;j<Ps.length;j++){let i=Array.from({length:j},(_,i)=>i).find(i=>end[i]>=j);if(i===undefined)unc.push(j);else{covered.push(j);eq([...Ps[i],...Ps[j]],Ps[i],"anyEarlierCover")}}
 let ones=[],exceptions=0;
 for(const i of unc){let [a,x]=Ps[i],c=B.get(x);if(c!==0n&&c!==b){exceptions++;continue}if(d.get(x))ones.push(i);else eq(Ps[i],[],"uncoveredZero")}
 A(exceptions<=2,"uncovered disjoint and extreme colors");for(let j=1;j<ones.length;j++){eq(Ps[ones[0]],Ps[ones[j]],"uncoveredOneSame");eq([...Ps[ones[0]],...Ps[ones[j]]],[],"uncoveredOneDouble")}
 for(let j=0;j<k;j++){let v=k+j,c=B.get(v),hits=H.filter(i=>alt(p,i,v));A(hits.length>0,"matched incident column");
  for(const a of hits.slice(1))eq([hits[0],v],[a,v],"sameColumnPhase");
  if(d.get(v)&&c===0n)eq([v],[],"oneColDirect");
  if(d.get(v)&&c===b)for(const a of hits)eq([a,v],[v],"oneColNeighbor");
 }
 // Column triples at a shared H row, independently verify the mixed diagonal single change.
 for(const a of H){let adj=Array.from({length:k},(_,j)=>k+j).filter(v=>alt(p,a,v)&&(B.get(v)===0n||B.get(v)===b)),
 zero=adj.find(v=>d.get(v)===0),one=adj.find(v=>d.get(v)===1);
 if(zero!==undefined&&one!==undefined){let common=resp(w,d,B,[a,zero,one],t),P=resp(w,d,B,[a,zero],t),Q=resp(w,d,B,[a,one],t);A((common===P)!==(common===Q),"mixed triple unique comparison");eq([a,zero,one],common===P?[a,zero]:[a,one],"mixedTriple")}
 }
 cases++;
}
for(let j=0;j<120;j++)trial(5+R(30),4+R(10),j%4,Boolean(j&1),Boolean(j&2));
// Exact parity countercontrol in a genuine nested double-occurrence word.
let k0=12,word=[],diag=new Map();for(let i=0;i<k0;i++){word.push(k0+i,i,k0+i);diag.set(i,0);diag.set(k0+i,0)}let cc=[0,word.length];for(let i=k0-1;i>=0;i--)word.push(i);
let {B:bb,t:tt}=probes(word,cc),target=pairing(word,diag,cc,[]),rr=resp(word,diag,bb,[],tt),parityStates=0;
for(let m=0;m<1<<k0;m++){let S=[];for(let j=0;j<k0;j++)if(m>>j&1)S.push(j,k0+j);A(S.length%2===0,"even model");A(resp(word,diag,bb,S,tt)===rr,"parity control response");A(pairing(word,diag,cc,S)===target,"parity control port pairing");parityStates++}
console.log(JSON.stringify({cases,outliers,...counts,parityStates},null,2));
