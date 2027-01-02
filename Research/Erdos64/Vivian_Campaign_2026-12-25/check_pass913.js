// Pass 913: exact colored-fan/low-hull, scale-cut and debt controls.
// Artificial fixtures test geometry, not minimum order or universal graph assumptions.
const ok=(x,m)=>{if(!x)throw Error(m)};
function graph(){return {a:[],v(){this.a.push([]);return this.a.length-1},e(u,v){this.a[u].push(v);this.a[v].push(u)},path(u,v,n){const p=[u];for(let i=1;i<n;i++){const q=this.v();this.e(p.at(-1),q);p.push(q)}this.e(p.at(-1),v);p.push(v);return p}}}
function proper(g,x,y,L,F=null){const out=[],vis=new Set([x]);function dfs(v,p){if(v===y){out.push(p);return}for(const w of g.a[v])if(!vis.has(w)&&(!F||F.has(w))&&(!L.has(w)||w===y)){vis.add(w);dfs(w,[...p,w]);vis.delete(w)}}dfs(x,[x]);return out}
function reach(g,s,labels,F){if(labels.has(s))return [[s]];const out=[];for(const t of labels)out.push(...proper(g,s,t,labels,F));return out}
const B=Array.from({length:4},()=>null);let fixtures=0,fans=0,transfers=0,metric=0,oldSame=0,escape=0;
for(let k=4;k<=6;k++)for(let typ=0;typ<3;typ++)for(let size=0;size<5;size++){
 const g=graph(),L=Array.from({length:k},()=>g.v()),ls=new Set(L),col=new Map(L.map((x,i)=>[x,i%2]));
 const low=g.v();const lowSites=[low];for(let i=0;i<k;i++){const p=g.path(L[i],low,2+(i+typ)%3);lowSites.push(...p.slice(1,-1))}
 if(typ>0)g.e(lowSites[1],lowSites[3]);
 const F0=new Set([...L,...lowSites]);let lowMax=0,all=[];
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)if(col.get(L[i])!==col.get(L[j]))lowMax=Math.max(lowMax,...proper(g,L[i],L[j],ls,F0).map(p=>p.length-1));
 const a=lowMax,h=g.v(),U=new Set([h]);const M=[lowSites[1],lowSites[2],L[0],L[2]];if(size%2)M.push(L[1]);if(size>2)M.push(lowSites.at(-1));
 const ms=new Set(M);for(const x of ms){const p=g.path(x,h,8*a+size+10);p.slice(1).forEach(v=>U.add(v))}
 let P=0,D=Infinity,b=Infinity,lowPaths=[],dist=Array.from({length:k},()=>Array(k).fill(Infinity)),pmax=dist.map(a=>a.map(()=>0));
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){const ps=proper(g,L[i],L[j],ls);for(const p of ps){const z=p.length-1;P=Math.max(P,z);D=Math.min(D,z);dist[i][j]=dist[j][i]=Math.min(dist[i][j],z);pmax[i][j]=pmax[j][i]=Math.max(pmax[i][j],z);if(col.get(L[i])!==col.get(L[j])){if(z<=a)lowPaths.push(p);else b=Math.min(b,z)}}}
 const F=new Set(L);for(const p of lowPaths)for(const v of p)F.add(v);ok(b>6*a+4,'large transverse gap');ok(![...U].some(v=>F.has(v)),'strict ordinary rank');
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)if(col.get(L[i])!==col.get(L[j]))ok(proper(g,L[i],L[j],ls,F).every(p=>p.length-1<=a),'low closure');
 // all cut maxima >= half global proper maximum
 let Dstar=0;for(let mask=1;mask<(1<<k)-1;mask++){let hi=0,lo=Infinity;for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)if((mask>>i&1)!==(mask>>j&1)){hi=Math.max(hi,pmax[i][j]);lo=Math.min(lo,dist[i][j])}ok(2*hi>=P,'cut half max');Dstar=Math.max(Dstar,lo);metric++}
 const labels=[...ms],color=new Map(labels.map((v,i)=>[v,ls.has(v)?col.get(v):((i+typ)&1)]));
 for(let i=0;i<labels.length;i++)for(let j=i+1;j<labels.length;j++){
 const x=labels[i],y=labels[j],cross=color.get(x)!==color.get(y);let chosen=null;
 for(const p of reach(g,x,ls,F))for(const q of reach(g,y,ls,F)){if(p.some(v=>q.includes(v)))continue;const s=p.at(-1),t=q.at(-1);if(s===t||cross&&col.get(s)===col.get(t))continue;if(p.length+q.length-2>2*a)continue;chosen=[p,q];break}
 ok(chosen!==null,'colored two-fan');fans++;if(ls.has(x)&&ls.has(y)&&col.get(x)===col.get(y))oldSame++;
 const allowed=new Set([...U,x,y]);for(const p of proper(g,x,y,ms,allowed)){if(cross&&p.length>=3){const [f,h]=chosen;const z=p.length-1+f.length+h.length-2;ok(z>=b,'transverse high lift');ok(!(f.slice(0,-1).some(w=>p.slice(1).includes(w)))&&!h.slice(0,-1).some(w=>p.slice(0,-1).includes(w)),'private');transfers++}}
 }
 fixtures++;
}
let debt=0;
for(let q of [2,3,5,10,100,1000]){let lam=2*q+3;for(let v of [5,10,999,1000000])for(let A of [2,Math.floor(v/2),v])for(let d of [1,Math.floor(v/2),v]){const b=lam*v+1;ok(A<=v&&d<=v&&d+2*q*A<=b-2*A,'debt scale');debt++}}
console.log('colored fixtures',fixtures,'ordered pair fans',fans,'same-color old pairs',oldSame);
console.log('actual transverse high lifts',transfers,'cut half-max checks',metric,'signed-debt cases',debt);
console.log('PASS: geometric and integer controls; no graph existence or signed-input certification.');
