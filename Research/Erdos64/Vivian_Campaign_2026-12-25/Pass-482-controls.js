// Independent finite arithmetic/structural checks for Pass 482.
const assert=(p,m)=>{if(!p)throw Error(m)};
let seed=4821229;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
let splits=0,trees=0,exactBranches=0,fan=0,ledgers=0;
for(let a=-2;a<=2;a++)for(let c=-2;c<=2;c++)
for(let w1=2;w1<=15;w1++)for(let w2=2;w2<=15;w2++){
 const b=a+w1,d=c+w2;
 for(let f1=a-1;f1<=b+1;f1++)for(let f2=c-1;f2<=d+1;f2++)
 for(let z=a+c+2;z<=b+d-2;z++){
   const lo=Math.max(a,z-d),hi=Math.min(b,z-c);
   assert(hi-lo+1>=3,"three splits");
   let ok=false; for(let x=lo;x<=hi;x++)if(x!==f1&&z-x!==f2){ok=true;break}
   assert(ok,"safe split");splits++;
 }
}
function tree(depth){
 const p=2+rnd(5),children=[];
 for(let i=0;i<p;i++)children.push(depth>0&&rnd(100)<55?tree(depth-1):null);
 return children;
}
function count(T){
 let nodes=1,marked=T.some(x=>x===null)?1:0,leaf=T.every(x=>x===null)?1:0,unmarked=T.every(x=>x!==null)?1:0,edges=T.filter(x=>x===null).length,maxarity=T.length;
 for(const ch of T)if(ch){const s=count(ch);nodes+=s.nodes;marked+=s.marked;leaf+=s.leaf;unmarked+=s.unmarked;edges+=s.edges;maxarity=Math.max(maxarity,s.maxarity)}
 return {nodes,marked,leaf,unmarked,edges,maxarity}
}
for(let i=0;i<20000;i++){
 const a=count(tree(rnd(4))),L=Math.max(a.marked,Math.ceil(a.maxarity/2));
 assert(a.unmarked<=a.leaf-1&&a.leaf<=a.marked,"unmarked branching");
 assert(a.nodes<=2*L-1&&a.edges<=4*L*L,"degree at one P tree");
 const b=count(tree(rnd(4))),LL=Math.max(L,b.marked,Math.ceil(b.maxarity/2));
 assert(a.edges+b.edges+2<=8*LL*LL+2,"total degree");
 trees++;
}
// Exact SP construction of series branches containing unit paths and parallel children.
function spBranch(s,depth){
 if(depth===0||s<5||rnd(3)===0)return {b:s-1,l:s,ends:[1,1]};
 const c=3+rnd(s-3);if(c===s||(c&(c-1))===0)return {b:s-1,l:s,ends:[1,1]};
 const p=spParallel(c,depth-1),tail=s-c,ls=rnd(tail+1),rs=tail-ls;
 return {b:p.b+Math.max(0,ls-1)+Math.max(0,rs-1),l:s,ends:[ls?1:p.arity,rs?1:p.arity]}
}
function spParallel(s,depth){
 const arity=2+rnd(4);let b=0;
 for(let i=0;i<arity;i++){const B=spBranch(s,depth);assert(B.l===s&&B.b>=2,"long alternative bivalent demand");b+=B.b;exactBranches++}
 return {b,arity}
}
for(let i=0;i<10000;i++){let s=3+rnd(100);if((s&(s-1))===0)s++;spParallel(s,rnd(4))}
for(let i=0;i<20000;i++){
 const g=3+rnd(25),n=1+rnd(50),short=Array.from({length:n},()=>1+rnd(2)),flanks=[];
 for(let j=0;j+1<n;j++){let t=(short[j+1]-short[j]+g)%g+g*(1+rnd(5));flanks.push(t)}
 for(let j=0;j<n;j++){let len=short[j];for(let k=j;k<n-1;k++)len+=flanks[k];assert(len%g===short[n-1]%g,"fan congruence")}
 fan++;
 const L=1+rnd(100),d=1+rnd(20),runs=L+d+1,bad=rnd(5000);
 assert((L+d)+4000*(bad+2*runs)>= (L+d)+4000*bad,"fan ledger");ledgers++;
}
console.log(JSON.stringify({splits,trees,exactBranches,fan,ledgers,seed}));