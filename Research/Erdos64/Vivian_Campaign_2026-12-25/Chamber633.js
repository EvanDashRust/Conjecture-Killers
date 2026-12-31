// Pass 633 synthetic geometry checks; no test of asymptotic minimum-ratio theorem.
let seed=633243;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ck(ok,msg){if(!ok)throw Error(msg)}
let graphs=0,cycles=0,compressed=0,weightedTests=0,pairTransfers=0;
for(let trial=0;trial<2000;trial++){
 let z=5,e=[0,1],n=12,adj=Array.from({length:n},()=>[]),wt=Array.from({length:n},()=>Array(n).fill(0));
 let Ws=[[6,7,8],[9,10,11]],feet=[];
 function add(i,j){if(i===j||wt[i][j])return;let p=1+rnd(7);wt[i][j]=wt[j][i]=p;adj[i].push(j);adj[j].push(i)}
 // Outer graph connected and dense, edges purely synthetic, not dyadic-free.
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)add(i,j);
 add(z,2);add(z,3);add(z,4);
 for(let W of Ws){
  let a=rnd(5),b=rnd(4);if(b>=a)b++;
  feet.push([a,b]);add(W[0],W[1]);add(W[1],W[2]);add(W[0],W[2]);
  add(z,W[0]);add(a,W[1]);add(b,W[2]);if(rnd(2))add(a,W[2]);if(rnd(2))add(b,W[1]);
 }
 // Check actual 3-connectivity for the fixture.
 let ok=true;for(let a=-1;a<n;a++)for(let b=a+1;b<n;b++){
   let ban=new Set([a,b]),start=Array.from({length:n},(_,i)=>i).find(i=>!ban.has(i)),reach=new Set([start]),q=[start];
   for(let i=0;i<q.length;i++)for(let v of adj[q[i]])if(!ban.has(v)&&!reach.has(v)){reach.add(v);q.push(v)}
   if(reach.size!==n-(a>=0?2:1))ok=false
 }if(!ok)continue;graphs++;
 let u=Ws[0][0],v=Ws[1][0];
 function pathViaE(cur,path,seen,used){
   if(cur===v)return used?path.slice():null;
   for(let a of adj[cur])if(a!==z&&!seen.has(a)){
      seen.add(a);path.push(a);let hit=pathViaE(a,path,seen,used||(cur===0&&a===1)||(cur===1&&a===0));if(hit)return hit;path.pop();seen.delete(a)
   }return null
 }
 let p=pathViaE(u,[u],new Set([u]),false);ck(!!p,'cycle via actual marker');let cyc=[z,...p,z];cycles++;
 for(let w=0;w<2;w++){
  let W=new Set(Ws[w]),read=w===0?cyc:cyc.slice().reverse();let j=1;ck(W.has(read[j]),'actual z incidence');
  while(j<read.length&&W.has(read[j]))j++;
  ck(feet[w].includes(read[j]),'first rail exit');
  if(W.has(read[j+1])){
    j++;while(j<read.length&&W.has(read[j]))j++;
    ck(feet[w].includes(read[j]),'compressed second exit');compressed++;
  }
  ck(!read.slice(j+1,-1).some(x=>W.has(x)),'no third excursion');
  let [a,b]=feet[w];function best(s,t){
   let mx=0;
   function go(cur,seen,cost){
     if(cur===t){mx=Math.max(mx,cost);return}
     for(let v of adj[cur])if(!seen.has(v)&&(W.has(v)||v===t)){seen.add(v);go(v,seen,cost+wt[cur][v]);seen.delete(v)}
   }go(s,new Set([s]),0);return mx
  }
  let A=best(a,z),B=best(b,z),C=best(a,b);ck(Math.abs(A-B)<=C,'first-hit transfer');weightedTests++;
  // If a turn is expensive, the other rail exit loses at most rail-return maximum C.
  ck(Math.min(A,B)>=Math.max(A,B)-C,'two high exits');pairTransfers++;
 }
}
// Explicit consecutive-excursion fixture: z=0, x=1, y=2,
// W={3,4,5}, z--3--x--4--y with connected interior 3--5--4.
// Compress z--3--x--4--y to z--3--5--4--y; no other W vertex
// or x occurs on the rest of the cycle. Count real edges only.
let replace=[0,3,5,4,2],old=[0,3,1,4,2],external=[2,6,7,0];
ck(new Set(replace.concat(external.slice(1,-1))).size===replace.length+external.length-2,'actual compressed cycle');
ck(!replace.includes(1)&&replace.slice(1,-1).every(x=>[3,4,5].includes(x)),'real proper replacement');
compressed++;
let peelCases=0,peelSteps=0,emptyWitnesses=0;
for(let trial=0;trial<5000;trial++){
 let count=10+rnd(30),labels=count+20;
 let rows=Array.from({length:count},(_,i)=>({id:i,protected:i,C:new Set([i,...Array.from({length:1+rnd(9)},()=>rnd(labels))])}));
 for(let pass=0;rows.length&&pass<11;pass++){
   let paths=rows.map(w=>({w,V:[...w.C].filter(()=>rnd(3)!==0)}));
   let selected=[],used=new Set;
   for(let r of paths)if(!r.V.some(v=>used.has(v))){selected.push(r);for(let v of r.V)used.add(v);if(!r.V.length)emptyWitnesses++}
   let chosen=new Set(selected.map(r=>r.w.id));
   let next=[];for(let r of paths)if(!chosen.has(r.w.id)&&!used.has(r.w.protected)){
     ck(r.V.some(v=>used.has(v)),'maximal path packing hits every failure');
     let C=new Set([...r.w.C].filter(v=>!used.has(v)));ck(C.size<r.w.C.size&&C.has(r.w.protected),'strict contact loss');
     next.push({...r.w,C})
   }
   peelSteps++;rows=next;
 }
 ck(!rows.length,'bounded rounds');peelCases++;
}
console.log(JSON.stringify({graphs,cycles,compressed,weightedTests,pairTransfers,peelCases,peelSteps,emptyWitnesses},null,2))