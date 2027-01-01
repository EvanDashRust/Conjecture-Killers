// Pass 783 exact index and mandatory-tree ledger controls; no graph-order search.
const assert=(v,m)=>{if(!v)throw Error(m)};
let seed=0x643783,Rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32};
const d=h=>{let D=1;while(D<=2*h)D*=2;return D-2*h};
const W=h=>{let z=0;for(let j=2;j<=h;j++)z+=d(j);return z};
let jump=0,runs=0,weights=0,classes=0,blocks=0;
for(let k=0;k<3000;k++){
 let n=6+Math.floor(Rand()*10),adj=Array.from({length:n},()=>new Set());
 const add=(a,b)=>{adj[a].add(b);adj[b].add(a)};
 for(let v=1;v<n;v++)add(v,Math.floor(Rand()*v));
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(Rand()<.11)add(a,b);
 let order=[0],depth=Array(n).fill(-1);depth[0]=0;
 for(let i=0;i<order.length;i++)for(let y of adj[order[i]])if(depth[y]<0){depth[y]=depth[order[i]]+1;order.push(y)}
 let dom=Array(n),idom=Array(n);dom[0]=new Set([0]);
 for(let v of order.slice(1)){
   const pp=[...adj[v]].filter(u=>depth[u]===depth[v]-1);
   const c=new Set(dom[pp[0]]);
   for(let u of pp)for(let w of c)if(!dom[u].has(w))c.delete(w);
   idom[v]=[...c].sort((a,b)=>depth[b]-depth[a])[0];
   c.add(v);dom[v]=c;
   assert((depth[v]-depth[idom[v]]>=2)===(pp.length>=2),"idom jump iff multiple parents");jump++;
 }
 for(let r=2;r<=Math.max(...depth);r++){
   let S=order.filter(v=>depth[v]===r);
   let lca=(u,v)=>[...dom[v]].filter(a=>dom[u].has(a)).sort((a,b)=>depth[b]-depth[a])[0];
   let threshold=v=>[...dom[v]].filter(a=>depth[a]>=r-2).sort((a,b)=>depth[a]-depth[b])[0];
   for(let u of S)for(let v of S){assert((r-depth[lca(u,v)]<=2)===(threshold(u)===threshold(v)),"shallow-LCA equivalence");classes++}
   // Synthetic index words with distinct consecutive records; filter the merger shift test.
   let T=5+Math.floor(Rand()*25),seq=[];
   for(let i=0;i<T;i++){let v=Rand()<.2?-1:S[Math.floor(Rand()*S.length)];seq.push(i&&v===seq[i-1]?-1:v)}
   const ancestors=v=>v<0?[]:[...dom[v]].filter(a=>depth[a]<=r-2);
   let eligible=Array(T).fill(false);
   for(let i=0;i<T;i++)if(seq[i]>=0&&r-depth[idom[seq[i]]] >=2){
     let a=idom[seq[i]],dd=d(r-depth[a]);
     const bad=j=>j>=0&&j<T&&seq[j]>=0&&dom[seq[j]].has(a);
     if(!bad(i-dd)&&!bad(i+dd))eligible[i]=true;
   }
   let runBill=0;
   for(let a of order.filter(a=>depth[a]<=r-2)){
     let j=0,dd=d(r-depth[a]);
     while(j<T){if(seq[j]<0||!dom[seq[j]].has(a)){j++;continue}
       let start=j;while(j<T&&seq[j]>=0&&dom[seq[j]].has(a))j++;
       let len=j-start,f=0;for(let i=start;i<j;i++)if(eligible[i]&&idom[seq[i]]===a)f++;
       assert(f<=Math.max(0,Math.min(len,2*dd-len)),"run bill");runBill+=dd;runs++;
     }
   }
   let transitionBill=0;
   for(let i=0;i<T;i++)if(seq[i]>=0)for(let a of ancestors(seq[i])){
     if(i===0||seq[i-1]<0||!dom[seq[i-1]].has(a))transitionBill+=d(r-depth[a]);
   }
   assert(transitionBill===runBill,"exact weighted run-start identity");
   let q=seq.filter(x=>x<0).length,bound=W(r)*(q+1),deep=0;
   for(let i=1;i<T;i++)if(seq[i]>=0&&seq[i-1]>=0){
     let h=r-depth[lca(seq[i-1],seq[i])];bound+=W(h-1);if(h>2)deep++;
   }
   let f=eligible.filter(Boolean).length;
   assert(f<=transitionBill&&transitionBill<=bound,"global ledger");
   assert(f<=4*(q+deep+1),"four-per-shallow-block");
   weights++;blocks++;
 }
}
console.log("Actual idom jump/multiple-parent equivalence:",jump);
console.log("Shallow-LCA equivalence:",classes);
console.log("Individual synthetic run charges:",runs);
console.log("Exact summed weighted ledger checks:",weights);
console.log("Absolute four-per-shallow-block charges:",blocks);
