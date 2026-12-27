// Pass 287: replay the tree-fragmentation and slot seam budgets.
const A=(x,m)=>{if(!x)throw Error(m)};
let seed=271828;const random=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let trees=0,seams=0;
for(let trial=0;trial<1500;trial++){
 const n=5+random(150),M=2+random(20),pa=[-1],w=[1],children=Array.from({length:n},()=>[]);
 for(let v=1;v<n;v++){let p=random(v);pa.push(p);children[p].push(v);w.push(random(3)===0?0:1)}
 const total=w.reduce((a,b)=>a+b,0);
 let alive=Array(n).fill(true),cut=new Set();
 while(true){let s=Array(n).fill(0),best=-1,depth=Array(n).fill(0);for(let i=1;i<n;i++)depth[i]=depth[pa[i]]+1;
 for(let i=n-1;i>=0;i--)if(alive[i]){s[i]+=w[i];if(pa[i]>=0&&alive[pa[i]])s[pa[i]]+=s[i];
 if(s[i]>=M&&(best<0||depth[i]>depth[best]))best=i}
 if(best<0)break;cut.add(best);
 function remove(v){if(!alive[v])return;alive[v]=false;for(const u of children[v])remove(u)}remove(best);
 }
 let vis=new Set(cut);
 for(let v=0;v<n;v++)if(!vis.has(v)){let q=[v],mass=0;vis.add(v);for(let i=0;i<q.length;i++){let x=q[i];mass+=w[x];for(const u of [...children[x],pa[x]])if(u>=0&&!vis.has(u)){vis.add(u);q.push(u)}}A(mass<M,"component weight")}
 A(cut.size*M<=total,"disjoint paid descendant weight");trees++;
}
for(let l=1;l<=200;l++)for(let p=1;p<=50;p++){let cuts=Math.floor((l-1)/p);A(cuts<=l/p&&l-cuts*p<=p,"seam budget");seams++}
console.log(JSON.stringify({weightedTreeTests:trees,slotSeamTests:seams},null,2));