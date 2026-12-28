// Pass 383 independent integer controls. No external modules.
// Run node Pass383Control.js.
function check(){
 const assert=(v,msg)=>{if(!v)throw Error(msg)};
 const add=(...xs)=>[xs.reduce((s,x)=>s+x[0],0),xs.reduce((s,x)=>s+x[1],0)];
 const hit=([l,u])=>{for(let d=4;d<=u;d*=2)if(d>=l)return true;return false};
 let fullPrice=0,sameAllowed=0,oppAllowed=0,sameArm=0;
 for(const P of [64,128,256,1024])for(let a=1;a<=6;a++)for(let b=1;b<=6;b++){
   const S=a+b,T=[P+1,2*P-1],A0=[a,a],A1=[P+1-a,2*P-1-a];
   for(const opposite of [false,true]){
     const B0=opposite?[P+1-b,2*P-1-b]:[b,b],B1=opposite?[b,b]:[P+1-b,2*P-1-b];
     for(let q=1;q<=6*P;q++){
       const Q=[q,q],ok=![add(A0,B0,Q),add(A1,B1,Q),add(A0,B1,T,Q),add(A1,B0,T,Q)].some(hit);
       fullPrice++;
       if(!ok)continue;
       if(opposite){
         oppAllowed++;assert((q>=P+S-2&&q<=2*P-S)||q>=5*P-2+S,"opposite full window");
         if(q===P)assert(a===1&&b===1,"exact P feet");
       }else{
         sameAllowed++;assert(q===1&&a===1&&b===1||q>=2*P+S-1,"same end lower");
       }
     }
   }
   for(let q=1;q<=3*P;q++){
     const ok=![add([q+S,q+S],T),add([q,q],[P+1-S,2*P-1-S])].some(hit);
     if(ok){assert(q>=P+S,"same arm opposite ends");sameArm++;}
   }
 }
 // Recombination on two intersecting paths: every order of 1..8 shared
 // vertices. Orient both paths from their first endpoint and use an
 // intersection minimal in the product order, then a maximal successor.
 let permutations=0,recombination=0;
 function perm(arr,i,fn){if(i===arr.length){fn(arr);return}for(let j=i;j<arr.length;j++){[arr[i],arr[j]]=[arr[j],arr[i]];perm(arr,i+1,fn);[arr[i],arr[j]]=[arr[j],arr[i]]}}
 for(let size=1;size<=8;size++)perm(Array.from({length:size},(_,i)=>i),0,B=>{
   permutations++;
   const pos=Array(size);B.forEach((x,i)=>pos[x]=i);
   let z=0; // first along path A, automatically no earlier common vertex
   let w=z;
   for(let j=z;j<size;j++)if(pos[j]>=pos[z]&&j>=w)w=j;
   assert(z<=w&&pos[z]<=pos[w],"comparable");
   assert(!Array.from({length:size},(_,i)=>i).some(i=>i<z&&pos[i]<pos[z]),"prefix overlap");
   assert(!Array.from({length:size},(_,i)=>i).some(i=>i>w&&pos[i]>pos[w]),"suffix overlap");
   // vary positive prefix and suffix weights along both orders.
   const PA=[0],PB=[0];for(let i=0;i<=size;i++){PA.push(PA[i]+1+(i*7+size)%11);PB.push(PB[i]+1+(i*5+size)%13)}
   const combined=PA[z+1]+PB[pos[z]+1]+(PA[size+1]-PA[w+1])+(PB[size+1]-PB[pos[w]+1]);
   assert(combined<=PA[size+1]+PB[size+1],"price ledger");recombination++;
 });
 // Enumerate all pairs of disjoint-edge matchings on 7 and 8 labels.
 // A component with >=3 P edges contains a simple P,T,P,T,P path
 // on six distinct arms; remaining labels provide a spare reference.
 function matchings(n){
   const result=[];
   function gen(left,a){if(!left.length){result.push(a.slice());return}const [x,...xs]=left;gen(xs,a);for(const y of xs){a.push([x,y]);gen(xs.filter(z=>z!==y),a);a.pop()}}
   gen(Array.from({length:n},(_,i)=>i),[]);return result;
 }
 let matchingPairs=0,large=0,remaining=0;
 for(const n of [7,8]){
   const M=matchings(n);
   for(const m1 of M)for(const m2 of M){
     if(m1.some(([a,b])=>m2.some(([c,d])=>a===c&&b===d)))continue;
     matchingPairs++;
     const p=Array(n).fill(-1),tr=Array(n).fill(-1);
     for(const [a,b] of m1)p[a]=b,p[b]=a;
     for(const [a,b] of m2)tr[a]=b,tr[b]=a;
     let witness=false;for(let a=0;a<n;a++){
       let v=a,used=new Set([a]);
       for(let j=0;j<5;j++){v=(j%2===0?p:tr)[v];if(v<0||used.has(v))break;used.add(v);if(j===4)witness=true;}
     }
     const seen=new Set();let big=false,maxComp=0;
     for(let a=0;a<n;a++)if(!seen.has(a)){
       const q=[a];seen.add(a);let pe=0;
       for(let i=0;i<q.length;i++){const x=q[i];if(p[x]>=0)pe++;for(const y of [p[x],tr[x]])if(y>=0&&!seen.has(y)){seen.add(y);q.push(y)}}
       assert(pe%2===0,"P edges count");if(pe>=6)big=true;
       maxComp=Math.max(maxComp,q.length)
     }
     assert(witness===big,"alternating chain");
     if(big)large++;else{remaining++;assert(maxComp<=6,"component order")}
   }
 }
 // Exact cycles used by the disjoint-ear and chain arguments.
 let cycles=0;
 for(const P of [16,32,64,128,1024]){
   // distinct same-foot partners; distinct opposite-foot partners;
   // opposite orientations of the identical pair; same-oriented pair.
   for(const a of [add([P,P],[P,P],[P,P],[P,P]),add([P,P],[P,P],[P-1,2*P-3],[P,P],[1,1]),add([P,P],[P,P],[P-1,2*P-3],[P-1,2*P-3]),add([P,P],[P,P])]){
     assert(hit(a),"exact cycle");cycles++;
   }
   // P-1-P-1-P chain, opposite end first neighbors; long mixed circuit.
   assert(hit(add([3*P+2,3*P+2],[3*P+1,6*P-5])),"long alternating ear");cycles++;
 }
 return {fullPrice,sameAllowed,oppAllowed,sameArm,permutations,recombination,matchingPairs,large,remaining,cycles};
}
console.log(JSON.stringify(check(),null,2));
