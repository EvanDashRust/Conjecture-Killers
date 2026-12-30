// Pass 573: authored synthetic graph controls for fusion with zero/unit leads,
// and arithmetic degree-guard extraction. Graphs may contain dyadics.
let seed=573;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
const uniq=a=>[...new Set(a)].sort((x,y)=>x-y),sum=(A,B,c=0)=>uniq(A.flatMap(a=>B.map(b=>a+b+c)));
function graph(n,E){let A=Array.from({length:n},()=>[]);for(let [a,b] of E){A[a].push(b);A[b].push(a);}return A;}
function paths(A,s,t){let ans=[];function f(v,V){if(v===t){ans.push(V);return;}for(let w of A[v])if(!V.includes(w))f(w,[...V,w]);}f(s,[s]);return ans;}
const lens=(A,s,t)=>uniq(paths(A,s,t).map(p=>p.length-1));
function cycles(A){let L=new Set();for(let s=0;s<A.length;s++){function f(v,V){for(let w of A[v])if(w===s){if(V.length>=3)L.add(V.length);}else if(w>s&&!V.includes(w))f(w,[...V,w]);}f(s,[s]);}return uniq([...L]);}
const raws=[{n:4,E:[[0,2],[0,3],[1,2],[1,3],[2,3]]},{n:6,E:[[0,1],[0,2],[1,3],...[2,3,4,5].flatMap(a=>[2,3,4,5].filter(b=>b>a).map(b=>[a,b]))]}].map(b=>({...b,L:lens(graph(b.n,b.E),0,1)}));
function assembly(n,HE){let par=Array.from({length:n},(_,i)=>i),E=[...HE];function root(i){while(par[i]!==i)i=par[i];return i;}function merge(a,b){let x=root(a),y=root(b);if(x!==y)par[y]=x;}
 function body(r){let s=par.length;for(let j=0;j<r.n;j++)par.push(s+j);for(let [a,b] of r.E)E.push([s+a,s+b]);return s;}
 function link(x,s,b){if(b)E.push([x,s]);else merge(x,s);}
 function quotient(){let roots=uniq(par.map((_,i)=>root(i))),ix=new Map(roots.map((r,i)=>[r,i])),seen=new Set(),ed=[],loop=false,dup=false;for(let [a,b] of E){a=ix.get(root(a));b=ix.get(root(b));if(a===b){loop=true;continue;}let key=[Math.min(a,b),Math.max(a,b)].join(",");if(seen.has(key)){dup=true;continue;}seen.add(key);ed.push([a,b]);}return {A:graph(roots.length,ed),loop,dup};}
 return {body,link,merge,quotient};}
function disjoint(a,b){return !a.some(x=>b.includes(x));}
let one={cases:0,clean:0,loops:0,duplicates:0,zeroInterfaces:0,novelLengths:0};
for(let rep=0;rep<400;rep++){let n=6,k=2+(rep%2),x=Array.from({length:k},(_,i)=>i),y=Array.from({length:k},(_,i)=>k+i),HE=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(3)===0)HE.push([i,j]);let H=graph(n,HE),g=assembly(n,HE),ids=[],A=[],B=[],R=[];
 // Keep the PRNG sampling order fixed across the two endpoint bits and raw selection.
 for(let i=0;i<k;i++){let r=raws[rnd(2)],s=g.body(r);let a=rnd(2),b=rnd(2);A.push(a);B.push(b);R.push(r.L);ids.push(s);one.zeroInterfaces+=2-a-b;g.link(x[i],s,a);g.link(y[i],s+1,b);}
 let old=g.quotient();if(old.loop||old.dup)continue;one.cases++;let oldC=cycles(old.A);for(let i=1;i<k;i++)g.merge(ids[0],ids[i]);let now=g.quotient();
 let W=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){W.push(...lens(H,x[i],x[j]).map(t=>t+A[i]+A[j]));W.push(...sum(lens(H,y[i],y[j]),sum(R[i],R[j]),B[i]+B[j]));}
 for(let i=0;i<k;i++)for(let j=0;j<k;j++)if(i!==j)W.push(...sum(lens(H,x[i],y[j]),R[j],A[i]+B[j]));
 if(now.loop){one.loops++;if(!W.includes(1))throw Error("no tiny loop witness");}else if(now.dup){one.duplicates++;if(!W.includes(2))throw Error("no tiny duplicate witness");}else {one.clean++;let novel=cycles(now.A).filter(x=>!oldC.includes(x));one.novelLengths+=novel.length;if(novel.some(x=>!W.includes(x)))throw Error("unclassified one-pole");}
}
let whole={cases:0,skippedOriginal:0,clean:0,loops:0,duplicates:0,commonReceiver:0,repeatedAnchors:0,duplicatePair:0,zeroInterfaces:0,novelLengths:0,commonNovel:0,disjointWitnessPairs:0};
for(let rep=0;rep<600;rep++){let n=6,k=2+Math.floor(rep/4)%2,alpha=(rep>>1)&1,beta=rep&1,HE=[];
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(3)===0)HE.push([i,j]);
 let x=Array.from({length:k},()=>rnd(3)),y=Array.from({length:k},()=>3+rnd(3));if(rep%5===0)y=Array(k).fill(3+rnd(3));
 let H=graph(n,HE),r=raws[rnd(2)],old=assembly(n,HE);for(let i=0;i<k;i++){let s=old.body(r);old.link(x[i],s,alpha);old.link(y[i],s+1,beta);}let O=old.quotient();if(O.loop||O.dup){whole.skippedOriginal++;continue;}
 let oldC=cycles(O.A),X=uniq(x),Y=uniq(y),g=assembly(n,HE),s=g.body(r);
 for(let a of X)g.link(a,s,alpha);for(let b of Y)g.link(b,s+1,beta);let now=g.quotient();
 whole.cases++;whole.zeroInterfaces+=k*(2-alpha-beta);if(Y.length===1)whole.commonReceiver++;if(X.length<k||Y.length<k)whole.repeatedAnchors++;if(new Set(x.map((a,i)=>a+","+y[i])).size<k)whole.duplicatePair++;
 let W=[],Sx=[],Sy=[];
 for(let i=0;i<X.length;i++)for(let j=i+1;j<X.length;j++)Sx.push(...lens(H,X[i],X[j]).map(t=>t+2*alpha));
 for(let i=0;i<Y.length;i++)for(let j=i+1;j<Y.length;j++)Sy.push(...lens(H,Y[i],Y[j]).map(t=>t+2*beta));
 W.push(...Sx,...Sy);
 for(let a of X)for(let b of Y)if(!x.some((v,i)=>v===a&&y[i]===b))W.push(...sum(lens(H,a,b),r.L,alpha+beta));
 for(let i=0;i<X.length;i++)for(let j=i+1;j<X.length;j++)for(let h=0;h<Y.length;h++)for(let l=0;l<Y.length;l++)if(h!==l)
  for(let p of paths(H,X[i],Y[h]))for(let q of paths(H,X[j],Y[l]))if(disjoint(p,q)){W.push(p.length+q.length-2+2*alpha+2*beta);whole.disjointWitnessPairs++;}
 if(now.loop){whole.loops++;if(!W.includes(1))throw Error("no whole loop witness");}
 else if(now.dup){whole.duplicates++;if(!W.includes(2))throw Error("no whole duplicate witness");}
 else {whole.clean++;if(now.A.length>=O.A.length)throw Error("not smaller");let novel=cycles(now.A).filter(x=>!oldC.includes(x));whole.novelLengths+=novel.length;if(novel.some(v=>!W.includes(v)))throw Error("unclassified whole");if(Y.length===1){if(novel.some(v=>!Sx.includes(v)))throw Error("receiver");whole.commonNovel+=novel.length;}}
}
// Arithmetic control of the bipartition, uniform-bit, low-degree-conflict extraction.
let extraction={banks:0,records:0,retained:0,pairs:0,positiveCollisions:0,zeroCollisions:0};
for(let rep=0;rep<500;rep++){let n=7+rnd(8),k=12+rnd(40),bank=[],d=Array(n).fill(0);
 for(let i=0;i<k;i++){let x=rnd(n),y=rnd(n-1);if(y>=x)y++;let a=rnd(2),b=rnd(2);bank.push({x,y,a,b});d[x]+=2-a;d[y]+=2-b;}
 for(let i=0;i<n;i++)d[i]=Math.max(d[i],i===0?2:3)+rnd(2);
 let best=[];for(let mask=0;mask<(1<<n);mask++){let cross=bank.filter(z=>((mask>>z.x)^(mask>>z.y))&1);if(cross.length>best.length){best=cross.map(z=>((mask>>z.x)&1)?z:{x:z.y,y:z.x,a:z.b,b:z.a});}}if(2*best.length<k)throw Error("cut");
 let classes=[[],[],[],[]];for(let z of best)classes[2*z.a+z.b].push(z);let f=classes.sort((a,b)=>b.length-a.length)[0],g=[];
 function conflict(p,q){return (p.x===q.x&&d[p.x]<=(p.a?3:4))||(p.y===q.y&&d[p.y]<=(p.b?3:4));}
 if(f.some((p,i)=>f.filter((q,j)=>i!==j&&conflict(p,q)).length>4))throw Error("conflict degree");
 for(let z of f)if(!g.some(w=>conflict(z,w)))g.push(z);if(g.length*40<k)throw Error("extraction bound");
 extraction.banks++;extraction.records+=k;extraction.retained+=g.length;
 for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++){extraction.pairs++;let p=g[i],q=g[j];for(let [u,v,b] of [[p.x,q.x,p.a],[p.y,q.y,p.b]]){
 if(b){if(u===v){extraction.positiveCollisions++;if(d[u]-1<3)throw Error("positive degree");}}
 else {if(u===v){extraction.zeroCollisions++;if(d[u]-2<3)throw Error("zero duplicate degree");}else if(d[u]+d[v]-2<3)throw Error("zero merged degree");}
 }}
}
console.log(JSON.stringify({one,whole,extraction}));