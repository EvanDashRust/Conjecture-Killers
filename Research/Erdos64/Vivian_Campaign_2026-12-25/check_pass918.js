// Pass 918 degree-preserving 3-color repair. Artificial graphs exercise actual incidences,
// not the true minimum, edge-slack class, or absence of old dyadic cycles.
let seed=117934;function rnd(n){seed=(1664525*seed+1013904223)>>>0;return seed%n}
const ok=(x,m)=>{if(!x)throw Error(m)};
let fixtures=0,fullChecks=0,highConstraints=0,lowConstraints=0,folded=0,witnesses=0,lifts=0;
for(let t=0;t<160;t++){
 const a=[],v=()=>{a.push(new Set);return a.length-1},edge=(x,y)=>{ok(x!==y,'loop');a[x].add(y);a[y].add(x)};
 const M=[],hi=new Set,cl=new Map,load=new Map,centers=[];
 const m=2+rnd(4),nh=4+rnd(6),nl=14+rnd(16);
 for(let i=0;i<nh+nl;i++){const x=v();M.push(x);if(i<nh)hi.add(x);cl.set(x,rnd(m));load.set(x,0)}
 function center(labels){const x=v();centers.push(x);for(const l of labels){edge(x,l);load.set(l,load.get(l)+1)}return x}
 // a forest among high labels (one distinct cubic center per constraint)
 for(let i=1;i<nh;i++)center([M[i],M[rnd(i)]]);
 const low=M.slice(nh);
 // each low label guaranteed used, two ordinary-neighbor incidences at most
 for(let i=0;i<low.length;){if(i+3<low.length&&rnd(2)===0){center(low.slice(i,i+3));i+=3}else{center([low[i],M[rnd(nh)]]);i++}}
 for(let i=0;i<low.length-1;i++)if(load.get(low[i])<2&&load.get(low[i+1])<2&&rnd(2)===0)center([low[i],low[i+1]]);
 const core=centers.map(()=>v());for(let i=0;i<core.length;i++){edge(core[i],core[(i+1)%core.length]);edge(core[i],centers[i])}
 const promote=new Set(core.filter(()=>rnd(7)===0)),S=new Set([...M,...promote]),Z=a.map((_,i)=>i).filter(i=>!S.has(i)),zs=new Set(Z);
 const J=new Map(M.map(x=>[x,new Set]));
 for(const x of Z){const keep=[...a[x]].filter(y=>!M.includes(y)).length,F=[...a[x]].filter(y=>M.includes(y));ok(keep>=1,'nonfolded neighbor');
  if(keep>=2||new Set(F.map(y=>cl.get(y))).size>=2)continue;ok(F.length>=2,'need distinct');const [u,w]=F;J.get(u).add(w);J.get(w).add(u);if(hi.has(u)&&hi.has(w))highConstraints++;else lowConstraints++;
 }
 const color=new Map,rem=new Set(hi),order=[];
 while(rem.size){const u=[...rem].find(v=>[...J.get(v)].filter(w=>rem.has(w)).length<=2);ok(u!==undefined,'high 2-degeneracy');rem.delete(u);order.push(u)}
 function paint(x){const c=[0,1,2].find(c=>![...J.get(x)].some(y=>color.get(y)===c));ok(c!==undefined,'greedy');color.set(x,c)}
 for(const x of order.reverse())paint(x);for(const x of low){ok(J.get(x).size<=2,'low incidence constraints');paint(x)}
 const ids=new Map,groups=new Map,back=[],b=[],maps=new Map;
 function nv(key){if(!ids.has(key)){ids.set(key,b.length);b.push(new Set);back.push([])}return ids.get(key)}
 for(const x of Z){const i=nv('u'+x);maps.set(x,i);back[i].push(x)}
 for(const p of promote){if([...a[p]].some(x=>zs.has(x))){const i=nv('p'+p);maps.set(p,i);back[i].push(p)}}
 for(const l of M){if([...a[l]].some(x=>zs.has(x))){const key='g'+cl.get(l)+','+color.get(l),i=nv(key);maps.set(l,i);back[i].push(l);groups.set(key,i)}}
 function be(i,j){b[i].add(j);b[j].add(i)}
 for(const x of Z)for(const y of a[x])if(maps.has(y))be(maps.get(x),maps.get(y));
 for(const x of Z){ok(b[maps.get(x)].size>=3,'full ordinary preserved');fullChecks++}
 let labels=b.map((_,i)=>i).filter(i=>!zs.has(back[i][0]));const used=labels.length;ok(used<=3*m+promote.size,'group count');folded+=M.length-(used-promote.size);
 if(labels.length<5&&labels.length!==3)continue;
 const extra=new Set;for(let p=0;p<labels.length;){let n=labels.length-p;let s=(n===3||n===5||n===6||n===7)?(n===6?3:n):3;for(let j=0;j<s;j++){const i=labels[p+j],k=labels[p+(j+1)%s];be(i,k);extra.add(Math.min(i,k)+','+Math.max(i,k))}p+=s}
 ok(b.every(x=>x.size>=3),'closed degree');
 let found=0;
 for(let i=0;i<b.length&&found<15;i++){
  const seen=new Set([i]);function dfs(x,path){if(found>=15)return;for(const y of b[x]){if(y===i&&(path.length===4||path.length===8)){
    const labs=path.filter(j=>labels.includes(j));if(labs.length===0)continue;found++;witnesses++;
    // Every old original incidence on the cycle has a true lift,
    // with actual ordinary sites fixed and no shared ordinary lift.
    for(let j=0;j<path.length;j++){const u=path[j],v=path[(j+1)%path.length];if(extra.has(Math.min(u,v)+','+Math.max(u,v)))continue;
     ok(back[u].some(x=>back[v].some(y=>a[x].has(y))),'true incidence');lifts++}
   }else if(y>i&&!seen.has(y)&&path.length<8){seen.add(y);dfs(y,[...path,y]);seen.delete(y);if(found>=15)return}}
  }dfs(i,[i])
 }
 fixtures++;
}
console.log('fixtures',fixtures,'ordinary degree checks',fullChecks,'high constraints',highConstraints,'low constraints',lowConstraints);
console.log('labels saved (including skipped)',folded,'cycle fixtures',witnesses,'actual lifted incidences',lifts);
console.log('PASS: finite coloring and incidence controls only; fixtures may contain dyadic cycles.');
