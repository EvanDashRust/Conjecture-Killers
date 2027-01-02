// Pass 922: physical all-class compression and independent incidence cycle-rank controls.
const assert=(x,m)=>{if(!x)throw Error(m)};
let hosts=0,covers=0,components=0,rankChecks=0,splitCases=0;
let seed=103;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;};
function comp(g,verts){const unseen=new Set(verts),out=[];while(unseen.size){const a=unseen.values().next().value;unseen.delete(a);const q=[a];for(let k=0;k<q.length;k++)for(const v of g[q[k]])if(unseen.delete(v))q.push(v);out.push(q);}return out;}
for(let t=0;t<180;t++){
 const n=9+(rand()%2),k=3+(rand()%3),g=Array.from({length:n+k},()=>[]);
 function edge(x,y){if(!g[x].includes(y)){g[x].push(y);g[y].push(x);}}
 for(let i=0;i<n-1;i++)edge(i,i+1);
 const col=x=>(x-n)%3;
 for(let l=0;l<k;l++){let c=l%3;let foot=c===0?0:c===1?4:n-1;edge(n+l,foot);}
 // additional same-class feet at distance one when the spacing stays safe
 if(t%2===0){for(let l=0;l<k;l++){const c=l%3;if(c===0&&rand()%2===0)edge(n+l,1);if(c===2&&rand()%2===0)edge(n+l,n-2);}}
 // add internal chords only confined to ends
 if(t%5===0){edge(0,2);edge(n-3,n-1);}
 const labs=Array.from({length:k},(_,i)=>n+i),ord=Array.from({length:n},(_,i)=>i);
 // verify no short old cross-class price (may reject generated controls)
 let valid=true;
 for(const a of labs){let seen=new Map([[a,0]]),q=[a];for(let i=0;i<q.length;i++){
   const x=q[i],d=seen.get(x);if(d>=3)continue;
   for(const y of g[x]){if(y>=n){if(col(y)!==col(a))valid=false;continue;}if(!seen.has(y)){seen.set(y,d+1);q.push(y);}}
 }}
 if(!valid)continue;hosts++;
 for(let mask=0;mask<(1<<(n+k));mask++){
  const inC=x=>!!(mask&(1<<x));if(labs.some(a=>!inC(a)&&g[a].some(v=>!inC(v))))continue;
  const V=ord.filter(inC);if(V.some(x=>!g[x].some(y=>y>=n)))continue;
  const U=labs.filter(inC),color=new Map(U.map(x=>[x,col(x)]));
  for(const x of V){const lab=g[x].filter(y=>y>=n);assert(lab.every(y=>col(y)===col(lab[0])),"mixed foot");color.set(x,col(lab[0]));}
  const active=ord.filter(x=>!inC(x)),newcc=comp(g,active);
  const R=Array.from({length:3+newcc.length},()=>[]);let used=0;
  for(const C of newcc){const s=new Set(C.flatMap(x=>g[x].filter(y=>color.has(y)).map(y=>color.get(y))));
   if(s.size<2)continue;const idx=3+used++;for(const c of s){R[c].push(idx);R[idx].push(c);}}
  const rc=comp(R,Array.from({length:3+used},(_,i)=>i));assert(rc.length===1,"R disconnected");covers++;components+=used;if(used>1)splitCases++;
 }
}
function rank(g){const v=g.length,e=g.reduce((a,b)=>a+b.length,0)/2;return e-v+comp(g,Array.from({length:v},(_,i)=>i)).length;}
for(let t=0;t<1400;t++){
 const m=3+(rand()%6),k=2+(rand()%5),sets=[];
 for(let i=0;i<k;i++){let a=Array.from({length:m},(_,j)=>j).filter(()=>rand()%3===0);if(a.length<2)a=[0,1];sets.push(a);}
 const J=Array.from({length:m+k},()=>[]),K=Array.from({length:m},()=>[]);
 function add(g,a,b){g[a].push(b);g[b].push(a);}
 let diff=0;
 for(let i=0;i<k;i++){const ss=sets[i];for(const x of ss)add(J,x,m+i);
  // connected graph of component nodes replacing class star: path alternating across actual classes,
  // plus optionally an additional multi-class component to introduce rank.
  let q=0,e=0;
  for(let j=1;j<ss.length;j++){const x=K.length;K.push([]);q++;add(K,ss[j-1],x);add(K,ss[j],x);e+=2;}
  if(rand()%2===0){const x=K.length;K.push([]);q++;for(const c of ss)add(K,c,x);e+=ss.length;}
  diff+=e-q-ss.length+1;
 }
 assert(rank(K)-rank(J)===diff&&diff>=0,"cycle rank");assert(K.slice(0,m).filter(x=>x.length===1).length<=J.slice(0,m).filter(x=>x.length===1).length,"private classes");rankChecks++;
}
console.log(JSON.stringify({hosts,covers,components,splitCases,rankChecks}));