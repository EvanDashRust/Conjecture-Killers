// Pass 911 controls: actual low hull, disjoint two-fans, nested missing-star ledger.
// Fixtures may have many bivalent sites; do not satisfy or verify signed detour inputs.
const ok=(v,m)=>{if(!v)throw Error(m)};
function graph(){return {a:[],v(){this.a.push([]);return this.a.length-1},e(x,y){ok(x!==y&&!this.a[x].includes(y),'simple');this.a[x].push(y);this.a[y].push(x)},path(x,y,n){let z=x;const mids=[];for(let i=1;i<n;i++){const q=this.v();this.e(z,q);z=q;mids.push(q)}this.e(z,y);return mids}}}
function paths(G,x,y,allowed=null){const out=[],vis=new Set([x]);function dfs(v,p){if(v===y){out.push(p);return}for(const q of G.a[v])if(!vis.has(q)&&(!allowed||allowed.has(q))){vis.add(q);dfs(q,[...p,q]);vis.delete(q)}}dfs(x,[x]);return out}
function hull(ps,t){const F=new Set;for(const p of ps)if(p.length-1<=t)for(const v of p)F.add(v);return F}
function comps(G,F,within=null){const seen=new Set(F),out=[];for(let v=0;v<G.a.length;v++)if(!seen.has(v)&&(!within||within.has(v))){const todo=[v],U=new Set([v]);seen.add(v);for(let i=0;i<todo.length;i++)for(const q of G.a[todo[i]])if(!seen.has(q)&&(!within||within.has(q))){seen.add(q);U.add(q);todo.push(q)}out.push(U)}return out}
function dist(G,s,t,F){const q=[s],d=new Map([[s,0]]);for(let i=0;i<q.length;i++){const x=q[i];if(x===t)return d.get(x);for(const v of G.a[x])if(F.has(v)&&!d.has(v)){q.push(v);d.set(v,d.get(x)+1)}}return Infinity}
function neighbors(G,U,F){return [...new Set([...U].flatMap(v=>G.a[v].filter(q=>F.has(q))))]}
let fixtures=0,fans=0,distances=0,transfers=0,nests=0,upperLoss=0,checks=0;
for(let l=2;l<=4;l++)for(let r=2;r<=4;r++)for(let extra=0;extra<=1;extra++)for(let jump=0;jump<=2;jump++)for(let tri=0;tri<=1;tri++){
 const G=graph(),x=G.v(),y=G.v(),p=G.path(x,y,l),q=G.path(x,y,r);
 if(extra)G.path(x,y,3);
 if(jump===1)G.e(p[0],q[0]);
 const F0=new Set(G.a.map((_,i)=>i));
 const a=Math.max(...paths(G,x,y).map(p=>p.length-1)),len=8*a+5;
 const p0=p[0],q0=q[q.length-1],mid=G.path(p0,q0,len);
 if(tri)G.path(mid[Math.floor(mid.length/2)],x,Math.ceil(len/2)+1);const A=len+2*a+3,upperEnd=jump===2?mid[Math.floor(mid.length/2)]:p[p.length-1];G.path(upperEnd,x,9*A+5);
 const P=paths(G,x,y),F=hull(P,a),B=hull(P,A);
 ok(F.size===F0.size&&[...F0].every(v=>F.has(v)),'initial hull');
 ok(paths(G,x,y,F).every(p=>p.length-1<=a),'low closed');
 ok(paths(G,x,y,B).every(p=>p.length-1<=A),'upper closed');
 const b=Math.min(...P.filter(p=>p.length-1>a).map(p=>p.length-1));
 ok(b>6*a+4,'first gap');
 for(const c of F)for(const d of F){ok(dist(G,c,d,F)<=a,'diameter');distances++}
 for(const U of comps(G,F,B)){
  const L=neighbors(G,U,F);ok(L.length>=2,'contact count');
  for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){
   const u=L[i],v=L[j];let found=false;
   for(const [s,t] of [[x,y],[y,x]])for(const f of paths(G,u,s,F))for(const g of paths(G,v,t,F)){if(!f.some(q=>g.includes(q))&&f.length+g.length-2<=2*a)found=true}
   ok(found,'disjoint fans');fans++;
   const allowed=new Set([...U,u,v]);for(const P of paths(G,u,v,allowed)){const z=P.length-1;if(z===1)continue;ok(z>=b-2*a&&z<=A,'bounded proper band');transfers++}
  }
  const z=[...U].filter(v=>G.a[v].some(q=>!B.has(q))).length;upperLoss+=z;
  const used=new Set();for(const v of U){const w=G.a[v].find(q=>!B.has(q));if(w!==undefined){ok(!used.has(w),'future injection');used.add(w);checks++}}
  nests++;
 }
 fixtures++;
}
console.log('fixtures',fixtures,'diameter checks',distances,'disjoint fans',fans);
console.log('proper-band path transfers',transfers,'nested components',nests,'actual upper loss sites',upperLoss,'future injections',checks);
console.log('PASS: physical hull and loss tracking controls; guarded label-detour inequality not numerically certified.');
