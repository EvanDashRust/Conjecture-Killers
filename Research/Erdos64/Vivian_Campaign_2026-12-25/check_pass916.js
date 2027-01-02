// Pass 916: controlled-damage descent and actual bank-access closure checks.
const ok=(x,m)=>{if(!x)throw Error(m)};
let arithmetic=0,translations=0,damage=0,common=0;
for(const q of [2,5,10,50,100])for(const s of [3,10,100])for(const D0 of [10,100,1000]){
 // eta=1/q, delta=1/s, choose theta=1/(4(q+1)), epsilon reciprocal larger.
 let D=D0,F=0,z=Math.floor(D0/s),T=0;
 for(let j=0;j<5;j++){
  const a=2*D+j,r=Math.floor(a/(4*(q+1))),m=Math.floor(a/(4*s)),Dn=a+1-r;
  F+=r;z+=m;T+=r;ok(q*F<=Dn,'debt');ok(s*z<=Dn,'damage');ok(2*Dn>=3*D,'growth');ok(T<=3*Dn/(3*q+3)+1e-8,'translation geometric');D=Dn;arithmetic++;damage+=m;translations++;
 }
 const W=4*T+D0,l=W-Math.floor(W/4),u=l+W;const E=u-2*l-2*T;
 if(E>0){for(let p=2;p<=E;p++){ok(p+u>=2*(p+l+T),'common excess');common++}}
}
function G(){return {a:[],v(){this.a.push([]);return this.a.length-1},e(u,v){if(!this.a[u].includes(v)){this.a[u].push(v);this.a[v].push(u)}},path(u,v,n){const p=[u];for(let i=1;i<n;i++){const x=this.v();this.e(p.at(-1),x);p.push(x)}this.e(p.at(-1),v);p.push(v);return p}}}
let fixtures=0,closures=0,blocked=0;
for(let n=2;n<=8;n++)for(let len=1;len<=6;len++){
 const g=G(),x=g.v(),y=g.v(),L=Array.from({length:n},()=>g.v()),b0=g.v(),b1=g.v();
 const A=g.path(x,b0,2+len);const B=g.path(b1,y,len+1);
 // Replace a fixed access internal vertex with an actual marked label.
 const bad=L[0],v=A[1]; // use alternate real access path through bad
 g.e(x,bad);g.e(bad,A[2]);const access=[x,bad,...A.slice(2)];
 const bank=[g.path(b0,b1,4),g.path(b0,b1,5),g.path(b0,b1,6)];
 for(const z of L){const p=g.path(x,z,3),q=g.path(z,y,4),route=[...p,...q.slice(1)];
  for(const b of bank){
   const out=[...access,...b.slice(1),...B.slice(1)];
   const inter=new Set(out.slice(1,-1)),hit=route.slice(1,-1).some(v=>inter.has(v));
   ok(hit===(z===bad),'access collision');
   if(hit){blocked++;continue}
   const cycle=[...route,...out.slice(1,-1).reverse()];
   ok(new Set(cycle).size===cycle.length,'cycle simple');
   ok(cycle.length===route.length-1+out.length-1,'cycle price');closures++;
  }
 }
 fixtures++;
}
console.log('debt/damage/translation checks',arithmetic,damage,translations,'common interval checks',common);
console.log('actual access fixtures',fixtures,'unblocked cycles',closures,'blocked by internal label',blocked);
console.log('PASS: finite integer and actual route controls; no true-minimum graph sampled.');
