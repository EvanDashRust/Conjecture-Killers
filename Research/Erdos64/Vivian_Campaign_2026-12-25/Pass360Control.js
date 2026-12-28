/* Run: node Pass360Control.js */
function control360(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let seed=360778;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
 function fullCover(ivs){let s=[...ivs];function union(a){let xs=[...a].sort((a,b)=>a.i-b.i||a.j-b.j),u=[];for(let e of xs){let t=u.at(-1);if(t&&e.i<=t[1])t[1]=Math.max(t[1],e.j);else u.push([e.i,e.j])}return u}
   const goal=JSON.stringify(union(s));
   for(let k=s.length-1;k>=0;k--){let t=s.filter((_,i)=>i!==k);if(JSON.stringify(union(t))===goal)s=t}
   s.sort((a,b)=>a.i-b.i);return {minimal:s,union:union(s)}
 }
 const receipt={cover:{families:0,intervals:0,integerSites:0,chosen:0},optional:{banks:0,throughPrices:0,weakBanks:0,nonweakBanks:0},piercing:{families:0,intervals:0,selected:0}};
 for(let t=0;t<4000;t++){
   let d=10+rnd(111),n=1+rnd(24),ivs=[];
   for(let i=0;i<n;i++){let g=4+rnd(d-3),a=rnd(d-g+1),l=g+rnd(3000);ivs.push({i:a,j:a+g,g,l,w:l+1+rnd(4)})}
   const {minimal,union}=fullCover(ivs),U=union.reduce((s,e)=>s+e[1]-e[0],0),C=U+union.length;
   assert(5*U>=4*C,"union integer count");
   const colors=[[],[]];minimal.forEach((v,i)=>colors[i%2].push(v));
   for(let group of colors)for(let i=1;i<group.length;i++)assert(group[i-1].j<group[i].i,"cover color overlap");
   const sum=(g,key)=>g.reduce((s,x)=>s+x[key],0);
   let chosen=sum(colors[0],"g")>=sum(colors[1],"g")?colors[0]:colors[1],g=sum(chosen,"g"),l=sum(chosen,"l"),w=sum(chosen,"w"),b=d-g+l;
   assert(2*g>=U&&5*g>=2*C&&w*d>=g*b,"relative interval");
   receipt.cover.families++;receipt.cover.intervals+=n;receipt.cover.integerSites+=C;receipt.cover.chosen+=chosen.length;
 }
 for(let t=0;t<15000;t++){
    let n=1+rnd(7),bank=[],totalG=0;for(let i=0;i<n;i++){let g=4+rnd(11),p=rnd(70),a=1+rnd(4);totalG+=g;bank.push({g,p,a,q:2*p+g+a})}
    let d=totalG+rnd(71),S=new Set([0]);for(let e of bank){let T=new Set(S);for(let v of S)for(let w=e.p;w<=e.q;w++)T.add(v+w);S=T}
    let pmax=Math.max(...bank.map(e=>e.p)),Q=bank.reduce((s,e)=>s+e.q,0);
    for(let v=pmax;v<=Q;v++)assert(S.has(v),"optional tail hole");
    let excess=Q-2*pmax-d;assert(excess===(d+Q)-2*(d+pmax),"excess");
    receipt.optional.banks++;receipt.optional.throughPrices+=S.size;
    if(excess>=1)receipt.optional.weakBanks++;else receipt.optional.nonweakBanks++;
 }
 for(let t=0;t<5000;t++){
   let d=10+rnd(151),T=rnd(d+1),n=1+rnd(50),ivs=[];
   for(let i=0;i<n;i++){let g=4+rnd(d-3),a=rnd(d-g+1),p=rnd(2*d+1);if(p>=T)ivs.push({i:a,j:a+g,g,p})}
   let ordered=[...ivs].sort((a,b)=>a.j-b.j||a.i-b.i),points=[],bank=[];
   for(let v of ordered){if(points.length===0||points.at(-1)<v.i){points.push(v.j);bank.push(v)}}
   assert(ivs.every(v=>points.some(p=>v.i<=p&&p<=v.j)),"piercing");
   for(let j=1;j<bank.length;j++)assert(bank[j-1].j<bank[j].i,"packing");
   if(bank.length>1+Math.floor((d-5)/(2*T+5))){
      const pmax=Math.max(...bank.map(e=>e.p)),Q=bank.reduce((s,e)=>s+2*e.p+e.g+1,0);
      assert(Q-2*pmax-d>=1,"expensive bank threshold");
   }
   receipt.piercing.families++;receipt.piercing.intervals+=ivs.length;receipt.piercing.selected+=bank.length;
 }
 return receipt;
}
console.log(JSON.stringify(control360(),null,2));
