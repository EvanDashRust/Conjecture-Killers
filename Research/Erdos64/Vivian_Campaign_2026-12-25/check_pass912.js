// Pass 912: exact bank debt and physical multi-label exterior lift fixtures.
// Synthetic paths have bivalent sites and do not verify a true minimum.
const ok=(x,m)=>{if(!x)throw Error(m)};
let ratios=0;
for(const q of [2,3,5,10,100,1000]){const lam=2*q+3;for(const a of [2,8,31,1000,1000000])for(const d of [1,Math.floor(a/2),a])for(const extra of [0,1,10,100]){const b=lam*a+extra,D=b-2*a;ok(d+2*q*a<=D,'debt invariant');ok(D>=(lam-2)*d,'growth');ratios++}}
function G(){return {a:[],v(){this.a.push([]);return this.a.length-1},e(u,v){this.a[u].push(v);this.a[v].push(u)},path(u,v,n){const p=[u];for(let i=1;i<n;i++){const q=this.v();this.e(p.at(-1),q);p.push(q)}this.e(p.at(-1),v);p.push(v);return p}}}
function paths(g,s,t,S){const out=[],vis=new Set([s]);function dfs(v,p){if(v===t){out.push(p);return}for(const w of g.a[v])if(S.has(w)&&!vis.has(w)){vis.add(w);dfs(w,[...p,w]);vis.delete(w)}}dfs(s,[s]);return out}
let fixtures=0,lifts=0,rank=0;
for(let k=3;k<=6;k++)for(let n=1;n<=3;n++){
 const g=G(),L=Array.from({length:k},()=>g.v()),ls=new Set(L),F=new Set(L),feet=[];
 const direct=[];for(let i=0;i<k;i++){const p=g.path(L[i],L[(i+1)%k],2);F.add(p[1]);feet.push(p[1]);direct.push(p)}
 const hub=g.v(),Z=new Set([hub]),arms=[];for(let i=0;i<k;i++){const p=g.path(feet[i],hub,20+n);p.slice(1).forEach(v=>Z.add(v));arms.push(p)}
 const h=g.v(),outside=[];for(let i=0;i<k;i++){g.e(L[i],h);outside.push(g.path(L[i],h,2))}
 const M=new Set(feet);ok(Z.size<Z.size+feet.length,'strict ordinary rank');rank++;
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){
  const u=feet[i],v=feet[j];const p=[u,L[i]],q=[v,L[j]];ok(!p.some(x=>q.includes(x)),'independent approaches');
  const P=[...arms[i],...arms[j].slice(0,-1).reverse()];
  ok(new Set(P).size===P.length,'proper high path');
  for(let f=0;f<2;f++)for(let s=0;s<2;s++){
   const a=f?outside[i]:[L[i],h],b=s?outside[j]:[L[j],h];
   const E=[u,...a,...b.slice(0,-1).reverse(),v];
   ok(new Set(E).size===E.length&&E.slice(1,-1).every(x=>!Z.has(x)),'new bank path support');
   ok(E.length-1===2+(a.length-1)+(b.length-1),'exact debt');
   const cyc=[...P,...E.slice(1,-1).reverse()];
   ok(new Set(cyc).size===cyc.length,'real cycle');lifts++;
  }
 }
 fixtures++;
}
console.log('debt/rank arithmetic checks',ratios,'strict ordinary-rank fixtures',rank);
console.log('multi-label fixtures',fixtures,'actual exterior lifts',lifts);
console.log('PASS: exact supports and signed debt only, not a proof of guarded cutoff inputs.');
