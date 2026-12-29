// Pass 427 independent finite control; no imported repository code.
// Node >=18: node check_pass427.mjs
let seed=0x427a5eed;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function shuffle(a){for(let i=a.length-1;i;i--){let j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
function check(x,m){if(!x)throw Error(m)}
function pairs(a){if(!a.length)return [[]];return a.slice(1).flatMap(b=>pairs(a.filter(x=>x!==a[0]&&x!==b)).map(q=>[10*a[0]+b,...q]))}
let tables=0;for(let m of [-1,0,1]){let opts=[[15,36,24],[12,34,56],m<0?[14,25,36]:[12,45,36],m>0?[23,15,46]:[34,15,26]];
for(let ext of pairs([1,2,3,4,5,6])){check(opts.some(o=>o.every(x=>!ext.includes(x))),"six-port table");tables++}}
function fixture(r,ext,perm){
 const g=2*r+3;let A=[],rungs=[],source=[],segments=[];
 for(let i=0;i<=2*r;i++){
   if(i===0)A.push("al");
   let seg=[];for(let j=0;j<g;j++){let id=rungs.length;rungs.push(id);A.push("a"+id);seg.push(id)}
   if(i%2===0)segments.push(seg);
   if(i<2*r){source.push("e"+i);A.push("e"+i)}
   else A.push("ar");
 }
 const B=["bl",...perm.map(i=>"b"+i),"br"],ord=new Map(B.map((x,i)=>[x,i]));
 const E=new Map(),k=(a,b)=>a<b?a+"|"+b:b+"|"+a;
 function add(a,b){check(!E.has(k(a,b)),"duplicate");E.set(k(a,b),[a,b])}
 function del(a,b){check(E.delete(k(a,b)),"absent")}
 let active=true;for(let j=0;j<A.length-1;j++){if(A[j].startsWith("e"))active=!active;if(active)add(A[j],A[j+1])}
 // Edges from source to next were included exactly on retained intervals.
 for(let j=0;j<B.length-1;j++)add(B[j],B[j+1]);
 for(let i=0;i<ext.length;i+=2){add(ext[i],"x"+i);add("x"+i,ext[i+1])}
 function comps(){let adj=new Map();for(const [a,b]of E.values()){if(!adj.has(a))adj.set(a,[]);if(!adj.has(b))adj.set(b,[]);adj.get(a).push(b);adj.get(b).push(a)}
 for(const [v,ns]of adj)check(ns.length===2,"degree "+v+" "+ns.length);
 let c=new Map(),n=0;for(const v of adj.keys())if(!c.has(v)){let q=[v];c.set(v,n);for(let j=0;j<q.length;j++)for(let w of adj.get(q[j]))if(!c.has(w)){c.set(w,n);q.push(w)}n++}return {c,n}}
 let merges=0,initial=comps().n;
 while(true){let {c,n}=comps();if(n===1)break;
 const main=c.get("bl");let best=null;
 for(const seg of segments){if(c.get("a"+seg[0])===main)continue;
 // All segments in an unmerged cycle must be intact.
 for(let id of seg)check(c.get("a"+id)===c.get("a"+seg[0]),"lost unmerged A");
 for(let i=0;i<seg.length;i++)for(let j=i+1;j<seg.length;j++){let u=seg[i],v=seg[j];let p=ord.get("b"+u),q=ord.get("b"+v);
 if(p>q)[p,q]=[q,p];let ok=true;for(let a=p;a<q;a++)if(!E.has(k(B[a],B[a+1]))){ok=false;break}
 if(ok&&(!best||q-p<best.q-best.p))best={u,v,p,q};}}
 check(best,"no merge candidate");
 let {u,v,p,q}=best;
 for(const seg of segments){if(c.get("a"+seg[0])===main||seg.includes(u))continue;
 check(seg.filter(id=>{let x=ord.get("b"+id);return p<x&&x<q}).length<=1,"minimal interval destroys two tips")}
 let lo=A.indexOf("a"+u),hi=A.indexOf("a"+v);if(lo>hi)[lo,hi]=[hi,lo];
 for(let a=lo;a<hi;a++)del(A[a],A[a+1]);for(let a=p;a<q;a++)del(B[a],B[a+1]);
 add("a"+u,"b"+u);add("a"+v,"b"+v);
 check(comps().n===n-1,"merge did not reduce by one");merges++;
 }
 for(const v of ["al","ar","bl","br",...source])check(comps().c.has(v),"lost port");
 check(merges===initial-1,"merge count");return {merges,initial};
}
let trials=0,totalMerges=0,maxMerges=0;
for(let r=0;r<=8;r++){
 let ports=["al","ar","bl","br",...Array.from({length:2*r},(_,i)=>"e"+i)];
 let n=(2*r+1)*(2*r+3);
 for(let j=0;j<250;j++){
   let ext=shuffle([...ports]),perm=shuffle(Array.from({length:n},(_,i)=>i));
   let z=fixture(r,ext,perm);trials++;totalMerges+=z.merges;maxMerges=Math.max(maxMerges,z.merges);
 }
}
const receipt={six_port_exterior_cases:tables,arbitrary_permutation_multisource_trials:trials,totalMerges,maxMerges,seed:"0x427a5eed",note:"finite synthetic topology controls, not a formal proof or dyadic search"};
console.log(JSON.stringify(receipt,null,2));
