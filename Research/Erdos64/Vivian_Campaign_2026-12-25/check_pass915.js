// Pass 915: bounded-cost two-fans, low closure threshold, age-bound lifts,
// and exact debt arithmetic. Artificial fixtures are not true minima.
const ok=(x,m)=>{if(!x)throw Error(m)};
let seed=202701021015;function rnd(n){seed=(1664525*seed+1013904223)>>>0;return seed%n}
function graph(n,k){const a=Array.from({length:n+k},()=>new Set),e=(u,v)=>{a[u].add(v);a[v].add(u)};for(let i=1;i<n;i++)e(i,rnd(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(9)===0)e(i,j);for(let i=n;i<n+k;i++){e(i,rnd(n));if(rnd(3)===0)e(i,rnd(n));}return a}
function paths(g,n,x,y,S=null){const out=[],vis=new Set([x]);function walk(v,p){if(v===y){out.push(p);return}for(const w of g[v])if(!vis.has(w)&&(w<n||w===y)&&(!S||S.has(w))){vis.add(w);walk(w,[...p,w]);vis.delete(w)}}walk(x,[x]);return out}
function approaches(g,n,start,S){if(start>=n)return [[start]];let out=[];for(const y of S)if(y>=n)out.push(...paths(g,n,start,y,S));return out}
function comps(g,n,F){const vis=new Set(F),out=[];for(let x=0;x<n;x++)if(!vis.has(x)){const U=[x];vis.add(x);for(let i=0;i<U.length;i++)for(const q of g[U[i]])if(q<n&&!vis.has(q)){vis.add(q);U.push(q)}out.push(U)}return out}
let fixtures=0,hulls=0,fans=0,exclusive=0,closure=0,lifts=0,age=0;
for(let t=0;t<160;t++){
 const n=4+rnd(4),k=3+rnd(3),g=graph(n,k),color=x=>(x-n)%2,all=[];
 for(let i=n;i<n+k;i++)for(let j=i+1;j<n+k;j++)if(color(i)!==color(j))all.push(...paths(g,n,i,j));
 for(let a=2;a<=Math.min(n+1,6);a++){
  const lp=all.filter(p=>p.length-1<=a);if(!lp.length)continue;
  const F=new Set(Array.from({length:k},(_,i)=>n+i));const wit=new Map();for(const p of lp){for(const v of p){F.add(v);if(v<n&&(!wit.has(v)||wit.get(v).length>p.length))wit.set(v,p)}}
  const high=all.filter(p=>p.length-1>a&&p.every(v=>F.has(v)));if(high.length){ok(Math.min(...high.map(p=>p.length-1))<=3*a+2,'closure threshold');closure++}
  const ord=[...F].filter(v=>v<n);
  for(let i=0;i<ord.length;i++)for(let j=i+1;j<ord.length;j++){
   const c=ord[i],d=ord[j],P=wit.get(c),Q=wit.get(d),S=new Set([...P,...Q]);
   const gg=g.map(()=>new Set());for(const p of [P,Q])for(let h=1;h<p.length;h++){gg[p[h-1]].add(p[h]);gg[p[h]].add(p[h-1])}
   let best=Infinity;
   for(const x of approaches(gg,n,c,S))for(const y of approaches(gg,n,d,S))if(color(x.at(-1))!==color(y.at(-1))&&!x.some(v=>y.includes(v)))best=Math.min(best,x.length+y.length-2);
   ok(best<=Math.max(P.length,Q.length)-1,'max fan');fans++;
   if(!P.includes(d)&&!Q.includes(c)){ok(2*best<=P.length+Q.length-2,'exclusive fractional bound');exclusive++}
  }
  for(const U of comps(g,n,F)){
   const M=[...new Set(U.flatMap(v=>[...g[v]].filter(w=>F.has(w))))];
   for(let i=0;i<M.length;i++)for(let j=i+1;j<M.length;j++){const c=M[i],d=M[j];if(c>=n&&d>=n&&color(c)===color(d))continue;
    let best=Infinity;
    for(const x of approaches(g,n,c,F))for(const y of approaches(g,n,d,F))if(color(x.at(-1))!==color(y.at(-1))&&!x.some(v=>y.includes(v)))best=Math.min(best,x.length+y.length-2);
    const mu=v=>v>=n?0:wit.get(v).length-1;
    ok(best<=Math.max(mu(c),mu(d)),'age fan');
    const S=new Set([...U,c,d]);
    for(const p of paths(g,n+(k+1),c,d,S)){if(p.length<3)continue;ok(p.length-1+best>a,'age lift');lifts++}
   }
  }
  hulls++;
 }
 fixtures++;
}
for(const q of [2,5,10,50,100])for(const D of [2,5,100,10000])for(const a of [2*D,5*D,100*D]){
 const r=Math.floor(a/(4*(q+1)));ok(D+q*r<=a-r+1,'debt');ok(2*(a-r+1)>3*D,'growth');age++;
}
console.log('fixtures',fixtures,'low hulls',hulls,'color two-fans',fans,'exclusive average bounds',exclusive);
console.log('least-high closure checks',closure,'gap-free age lifts',lifts,'debt cases',age);
console.log('PASS: actual paths and integer controls; fixtures not true minima.');
