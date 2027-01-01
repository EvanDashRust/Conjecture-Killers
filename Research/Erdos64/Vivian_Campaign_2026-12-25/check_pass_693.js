// Pass 693: finite controls of analytic inequalities, not a counterexample search.
let state=69312345; function rand(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n;}
function graph(n){return Array.from({length:n},()=>new Set());}
function add(g,u,v){g[u].add(v);g[v].add(u);}
function del(g,u,v){g[u].delete(v);g[v].delete(u);}
function assert(x,msg){if(!x)throw Error(msg);}
function dist(g,v,max=Infinity,ban=new Set()){let d=Array(g.length).fill(Infinity);if(ban.has(v))return d;d[v]=0;let q=[v];for(let i=0;i<q.length;i++){let u=q[i];if(d[u]>=max)continue;for(let w of g[u])if(!ban.has(w)&&d[w]===Infinity){d[w]=d[u]+1;q.push(w);}}return d;}
function geom(b,m){let z=0;for(let j=0;j<=m;j++)z+=b**j;return z;}
function ballBound(D,k){let b=2*(D-1);return 1+D*geom(b,Math.floor((k-1)/2))+3*(D-1)*geom(b,Math.floor((k-2)/2));}
function stripBound(D,k,s,d){let b=2*(D-1),z=1+d*(2**Math.min(k,s)-1);for(let t=1;t<=k-s;t++)z+=d*2**(s-1)*b**Math.floor(t/2)*(D-1)**(t%2);return z;}
let walks=0,strip=0,centers=0;
for(let rep=0;rep<800;rep++){
 let n=5+rand(26),g=graph(n);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(7)===0)add(g,i,j);
 for(let i=0;i<n;i++)for(let j of [...g[i]])if(g[i].size>3&&g[j].size>3)del(g,i,j);
 let D=Math.max(3,...g.map(x=>x.size)),b=2*(D-1),e=g.reduce((s,x)=>s+x.size,0)/2;
 let all=Array(9).fill(0);
 for(let v=0;v<n;v++){let ds=dist(g,v),h=ds.reduce((m,d,i)=>g[i].size>3?Math.min(m,d):m,Infinity);
  for(let k=0;k<=8;k++){let vol=ds.filter(x=>x<=k).length;all[k]+=vol;assert(vol<=ballBound(D,k),"ball");walks++;
    if(g[v].size<=3&&h>=1){let s=Math.min(8,h);if(!Number.isFinite(s))s=8;assert(vol<=stripBound(D,k,s,g[v].size),"strip");strip++;}
  }
 }
 for(let k=1;k<=8;k++){let W=n;for(let j=1;j<=k;j++)W+=2*e*b**Math.floor((j-1)/2)*(D-1)**((j-1)%2);assert(all[k]<=W,"sum");centers++;}
}
// Generate small sparse dyadic-free controls by refusing an insertion with
// an existing simple path of length 3,7,15,... . This is only a fixture generator.
function pathOf(g,s,t,l){let seen=new Set([s]);function rec(u,d){if(d===l)return u===t;if(u===t)return false;for(let v of g[u])if(!seen.has(v)){seen.add(v);if(rec(v,d+1))return true;seen.delete(v);}return false;}return rec(s,0);}
function safeAdd(g,u,v){if(u===v||g[u].has(v))return;for(let l=3;l<g.length;l=2*l+1)if(pathOf(g,u,v,l))return;add(g,u,v);}
function project(paths){let key=new Set();for(let p of paths){let x=p[0],y=p[p.length-1];assert(x!==y,"loop");let k=Math.min(x,y)+":"+Math.max(x,y);assert(!key.has(k),"parallel");key.add(k);}}
let layers=0,packing=0,residual=0;
for(let rep=0;rep<1600;rep++){
 let n=6+rand(12),g=graph(n);for(let i=1;i<n;i++)safeAdd(g,i,rand(i));for(let i=0;i<n;i++)safeAdd(g,rand(n),rand(n));
 let W=new Set();for(let i=0;i<n;i++)if(rand(3)===0)W.add(i);let S=new Set([...Array(n).keys()].filter(v=>!W.has(v)&&[...g[v]].some(w=>W.has(w))));
 // Only use boundary equal to all outside neighbors of S.
 let boundary=new Set();for(let v of S)for(let w of g[v])if(!S.has(w))boundary.add(w);
 let U=new Set(),p2=[],p4=[];
 for(let v of S){let nb=[...g[v]].filter(w=>boundary.has(w));if(nb.length>=2){p2.push([nb[0],v,nb[1]]);U.add(v);}}
 for(let v of S)if(!U.has(v)){let nb=[...g[v]].filter(w=>S.has(w)&&!U.has(w));if(nb.length>=2){let x=nb[0],y=nb[1],a=[...g[x]].find(w=>boundary.has(w)),b=[...g[y]].find(w=>boundary.has(w));assert(a!==b,"C4");p4.push([a,x,v,y,b]);U.add(x);U.add(v);U.add(y);}}
 let R=[...S].filter(v=>!U.has(v)),pr=[];
 for(let v of R){let ex=[...g[v]].filter(w=>boundary.has(w));assert(ex.length===1,"maximal price 2");assert([...g[v]].filter(w=>S.has(w)&&!U.has(w)).length<=1,"maximal price 4");if(g[v].size>=3){let u=[...g[v]].find(w=>U.has(w));assert(u!==undefined,"residual full");pr.push([ex[0],v,u]);}}
 project(p2);project(p4);project(pr);assert(U.size===p2.length+3*p4.length,"packing count");packing+=p2.length+p4.length;residual+=pr.length;layers++;
}
// Test purely geometric packing/arm identities on random hub-and-spoke trees
// with added local edges inside each private chamber.
let star=0,metric=0;
for(let t=0;t<100;t++){
 let R=2+rand(7),m=2+rand(9),n=1+m*R,g=graph(n),tips=[];
 for(let j=0;j<m;j++){let u=0;for(let a=1;a<=R;a++){let v=1+j*R+a-1;add(g,u,v);u=v;}tips.push(u);}
 for(let i=0;i<m;i++)for(let j=i+1;j<m;j++){
  assert(dist(g,tips[i])[tips[j]]===2*R,"diametral");
  for(let a=1;a<=R;a++)for(let b=1;b<=R;b++){assert(dist(g,1+i*R+a-1)[1+j*R+b-1]===a+b,"arm metric");metric++;}
 }star++;
}
console.log({walks,strip,centers,layers,packing,residual,star,metric});
