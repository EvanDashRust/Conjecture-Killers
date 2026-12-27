/* Pass 249 finite diagnostic: super-source residual boundary lemma and small-cut uncrossing.
   Run with Node.js. No packages. Tests are not proofs of the asymptotic theorem. */
let z=249064; function rand(n){z=(Math.imul(1664525,z)+1013904223)>>>0;return z%n;}
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rand(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
function graph(n){for(;;){let g=Array.from({length:n},()=>new Set());const edge=(u,v)=>{g[u].add(v);g[v].add(u);};for(let i=0;i<n;i++)edge(i,(i+1)%n);let p=shuffle([...g.keys()]),ok=true;for(let i=0;i<n;i+=2){let u=p[i],v=p[i+1];if(g[u].has(v)){ok=false;break;}edge(u,v);}if(ok)return g.map(s=>[...s]);}}
function cutg(g,S){let n=0;for(let v of S)for(let w of g[v])if(!S.has(w))n++;return n;}
function boundary(g,A,R){let B=new Set();for(let v of A)for(let w of g[v])if(R.has(w)&&!A.has(w))B.add(w);return B;}
function assert(q,m){if(!q)throw Error(m);}
let report={graphs:0,flows:0,reachableSets:0,boundaryVertices:0,overlapExits:0,nontrivialStalls:0,cutAugmentChecks:0,uncrossings:0,threeThree:0,fourFour:0,overlapWithThree:0};
for(let trial=0;trial<600;trial++){
 let n=24+2*rand(25),g=graph(n),b=rand(n),abc;
 for(let a of g[b])for(let c of g[b])if(a!==c&&!g[a].includes(c))abc=[a,b,c];
 if(!abc)continue;
 let P=new Set(abc), exits=[];for(let u of abc)for(let v of g[u])if(!P.has(v))exits.push([u,v]);assert(exits.length===5,'five exits');
 if(new Set(exits.map(x=>x[1])).size<5)report.overlapExits++;
 let blocked=new Set([...P,...exits.map(x=>x[1])]),T=shuffle([...g.keys()].filter(v=>!blocked.has(v))).slice(0,5);
 let O=new Set([...g.keys()].filter(v=>!P.has(v)&&!T.includes(v))), G=2*n,S=G+10,Z=S+1,V=Z+1;
 let arcs=[],add=(u,v,cap)=>arcs.push({u,v,cap,f:0});
 for(let v of O){add(2*v,2*v+1,1);for(let w of g[v])if(O.has(w))add(2*v+1,2*w,6);}
 for(let i=0;i<5;i++){add(S,G+i,1);add(G+i,2*exits[i][1],6);add(G+5+i,Z,1);for(let v of g[T[i]])if(O.has(v))add(2*v+1,G+5+i,6);}
 function shortest(forwardOnly){let adj=Array.from({length:V},()=>[]);for(let k=0;k<arcs.length;k++){let a=arcs[k];if(a.f<a.cap)adj[a.u].push([a.v,k,1]);if(a.f)adj[a.v].push([a.u,k,-1]);}let d=Array(V).fill(Infinity),p=Array(V).fill(null),used=new Uint8Array(V);d[S]=0;for(let i=0;i<V;i++){let u=-1;for(let k=0;k<V;k++)if(!used[k]&&(u<0||d[k]<d[u]))u=k;if(u<0||!isFinite(d[u]))break;used[u]=1;for(let [v,k,s] of adj[u]){if(forwardOnly&&(v===Z||v>=G+5&&v<G+10))continue;let x=d[u]+(s>0?1:0);if(x<d[v]){d[v]=x;p[v]=[u,k,s];}}}return {d,p};}
 function cleanFlow(j){let active=arcs.map(a=>a.f),seen=new Set();for(let i=0;i<j;i++){let u=S,local=new Set();while(u!==Z){let k=arcs.findIndex((a,k)=>a.u===u&&active[k]>0);assert(k>=0,'path decomposition');active[k]--;u=arcs[k].v;assert(!local.has(u),'cycle on path');local.add(u);if(u<2*n){assert(!seen.has(u),'vertex capacity');seen.add(u);}}}for(let i=0;i<arcs.length;i++){arcs[i].f-=active[i];assert(arcs[i].f===0||arcs[i].f===1,'unit path flow');}}
 for(let j=0;j<5;j++){
  report.flows++;let F=shortest(true).d;
  for(let test=0;test<18;test++){
   let R=new Set([...P,...[...O].filter(v=>rand(5)!==0)]),c=1+rand(15);
   let A=new Set([...P,...[...R].filter(v=>O.has(v)&&F[2*v+1]<=c&&rand(3)!==0)]);
   let B=boundary(g,A,R),miss=[...B].filter(v=>F[2*v+1]>c+2);assert(miss.length<=j,'super-source exception bound');
   report.reachableSets++;report.boundaryVertices+=B.size;
   let A1=new Set(P),Rall=new Set([...P,...O]);for(let r=0;r<2*n;r++){let B1=boundary(g,A1,Rall),next=[...B1].filter(v=>F[2*v+1]<=2*r+3);if(!next.length){assert(B1.size<=j,'stall');if(B1.size&&A1.size>3)report.nontrivialStalls++;break;}next.forEach(v=>A1.add(v));}
  }
  let all=shortest(false);if(!isFinite(all.d[Z]))break;let u=Z;while(u!==S){let [v,k,s]=all.p[u];arcs[k].f+=s;u=v;}cleanFlow(j+1);
 }
 for(let i=0;i<30;i++){
  let A=new Set([rand(n)]);for(let t=0;t<rand(15);t++){let B=[...boundary(g,A,new Set(g.keys()))];if(B.length)A.add(B[rand(B.length)]);}
  let B=boundary(g,A,new Set(g.keys())),A1=new Set(A);for(let v of B)if(g[v].filter(w=>A.has(w)).length>=2)A1.add(v);
  assert(cutg(g,A1)<=B.size,'charge vertex boundary');report.cutAugmentChecks++;
 }
 report.graphs++;
}
// Every four-part edge-count configuration relevant to two crossing shores.
for(let xy=0;xy<=5;xy++)for(let xz=0;xz<=5;xz++)for(let xt=0;xt<=5;xt++)for(let yz=0;yz<=5;yz++)for(let yt=0;yt<=5;yt++)for(let zt=0;zt<=5;zt++){
 let dx=xy+xz+xt,dy=xy+yz+yt,dz=xz+yz+zt,dt=xt+yt+zt,dA=xz+xt+yz+yt,dB=xy+xt+yz+zt;
 if(Math.min(dx,dy,dz,dt)<3||dA<3||dB<3||dA>4||dB>4||xy<1||xz<1)continue;
 report.uncrossings++;
 if(dA===3&&dB===3){report.threeThree++;assert(false,'crossing odd minimum cuts');}
 if(dA===4&&dB===4){report.fourFour++;if(dt>4){assert(dt===5&&dx===3&&yz===0&&Math.min(dy,dz)===3,'crossing four-cuts');report.overlapWithThree++;}}
}
function f(s){return s/(100*Math.log2(2*s));}report.bounds={three:f(3876)<3&&f(3877)>3,four:f(5354)<4&&f(5355)>4,pruneFactor:f(16384)/(f(16384)-8)};
console.log(JSON.stringify(report,null,2));
