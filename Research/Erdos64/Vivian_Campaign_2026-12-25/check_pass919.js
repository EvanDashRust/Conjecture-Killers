// Pass 919: pure fold class balancing in finite constraint fixtures.
const ok=(b,s)=>{if(!b)throw Error(s)};
let seed=915918;function rnd(n){seed=(1664525*seed+1013904223)>>>0;return seed%n}
let tests=0,robust=0,weak=0,moves=0;
for(let it=0;it<1300;it++){
 const n=it>=1200?26:15+rnd(26),adj=Array.from({length:n},()=>new Set),c=Array.from({length:n},()=>rnd(3)),N=Array.from({length:n},()=>new Set),sites=15+rnd(40);
 // constraints use distinct actual ordinary witness sites, each edge selected once
 if(it>=1200){c.fill(1);c[0]=0;c[1]=2;for(let i=0;i<n;i++)N[i].add(i);adj[0].add(2);adj[2].add(0);N[2].add(0);adj[1].add(3);adj[3].add(1);N[3].add(1)}else for(let k=0;k<sites;k++){if(rnd(3)===0){let i=rnd(n),j=rnd(n);if(i!==j&&c[i]!==c[j]){adj[i].add(j);adj[j].add(i);N[i].add(k);N[j].add(k)}}else for(let h=0;h<=rnd(3);h++)N[rnd(n)].add(k)}
 // every used group label has actual neighbors
 for(let x=0;x<n;x++)if(!N[x].size)N[x].add(sites+x);
 const rich=N.filter(x=>x.size>=3).length,wn=new Set(N.filter(x=>x.size<3).flatMap(x=>[...x])).size;
 if(rich<5&&wn<20)continue;
 // Actual selected constraints may share an ordinary site reused from non-constraint N,
 // but each imposed edge has its own fixed witness site; at most two constraints
 // incident to a deficient group.
 const near=j=>new Set(N.flatMap((s,i)=>c[i]===j?[...s]:[]));
 for(let attempt=0;attempt<4;attempt++){
  let g=[0,1,2].find(j=>near(j).size>0&&near(j).size<3);if(g===undefined)break;
  const forbidden=new Set();for(let i=0;i<n;i++)if(c[i]===g)for(const j of adj[i])if(c[j]!==g)forbidden.add(j);
  ok(forbidden.size<=2,'deficient group constraints');
  if(rich>=5){const i=c.findIndex((v,i)=>v!==g&&N[i].size>=3&&!forbidden.has(i)&&c.some((w,j)=>j!==i&&w===v&&N[j].size>=3));ok(i>=0,'robust donor');c[i]=g;robust++;}
  else{const j=[0,1,2].filter(j=>j!==g).find(j=>new Set(N.flatMap((s,i)=>c[i]===j&&s.size<3?[...s]:[])).size>=9);ok(j!==undefined,'weak donor bucket');let got=new Set,selected=[];for(let i=0;i<n&&got.size<3;i++)if(c[i]===j&&N[i].size<3&&!forbidden.has(i)&&[...N[i]].some(x=>!got.has(x))){selected.push(i);for(const x of N[i])got.add(x)}ok(got.size>=3&&selected.length<=3,'weak donation');for(const i of selected)c[i]=g;ok(near(j).size>=3,'donor stays full');weak++;}
  for(let i=0;i<n;i++)for(const j of adj[i])ok(c[i]!==c[j],'color constraint preserved');moves++;
 }
 ok([0,1,2].every(j=>near(j).size===0||near(j).size>=3),'rich groups repaired');tests++;
}
console.log('rich class fixtures',tests,'robust donations',robust,'weak donations',weak,'moves',moves);
console.log('PASS: finite conflict-color balancing, not minimum graph certification.');
