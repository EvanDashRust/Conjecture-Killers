{
// Pass 508: phase/triple obstruction and explicit size constants.
const assert=(x,m)=>{if(!x)throw Error(m)};
const pow=x=>x>=2&&Number.isInteger(Math.log2(x));
let state=0;
for(let p=0;p<2;p++)for(let q=0;q<2;q++)for(let r=0;r<2;r++)for(let role of ["X","Y"]){
 let min=(a,b)=>a===b?6:3;
 let first=min(p,r)+min(r,q);
 let other=role==="X"?min(r,p)+min(p,q):min(p,q)+min(q,r);
 assert(Math.max(first,other)>=9,"triple price obstruction");state++;
}
console.log("Phase/role triples: "+state+"; one two-component cross passage always costs >=9.");
let stars=0,lifts=0,powerPairs=0;
for(let a=1;a<=8;a++)for(let b=1;b<=8;b++)for(let c=1;c<=8;c++){
 let w=[a,b,c];
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(pow(w[i]+w[j])){
  // two distinct interior sites u,v give the original four-edge cycle.
  assert(pow(2*(w[i]+w[j])),"shared power cycle");powerPairs++;
 }
 if(pow(a+b)||pow(a+c)||pow(b+c))continue;
 stars++;
 for(let role of ["X","Y"]){
  // labels 0,1,2 and two genuinely separate clone interiors 3,4;
  // three distinct real access feet 5,6,7, with positive prices 1,2,1.
  let edge=new Map();function add(u,v,z){edge.set(u+","+v,z);edge.set(v+","+u,z)}
  for(let i=0;i<3;i++){add(i,3,w[i]);add(i,4,w[i]);add(i,5+i,i===1?2:1)}
  const candidates=[[5,0,3,2,4,1,6],role==="X"?[7,2,3,0,4,1,6]:[5,0,3,1,4,2,7]];
  const price=P=>{assert(new Set(P).size===P.length,"path repeats");let z=0;for(let i=1;i<P.length;i++){let x=edge.get(P[i-1]+","+P[i]);assert(x>0,"nonedge");z+=x;}return z};
  assert(Math.max(...candidates.map(price))>=9,"actual path obstruction");lifts++;
 }
}
console.log("Shared-price cycle fixtures "+powerPairs+"; power-free stars "+stars+"; private two-component route checks "+lifts+".");
function constants(C){
 const c=2*(C+2),L=5*(C+2),b=L+5,W=L,k=Math.floor(Math.log2(W)),D=k*(b*(b-1)/2)+(b+1)*(b*(b-1)*(b-2)/6);
 let B=4n+BigInt(D)**BigInt(L+2);
 return {C,c,L,b,W,k,D,decimalDigits:B.toString().length,leading:B.toString().slice(0,12)}
}
for(let C of [5,6,7,8,9])console.log("Finite band cap "+JSON.stringify(constants(C)));

// Odd homogeneous cross-foot phases, cap nine: choose the third foot on majority phase side.
let cases9=0,residual9=0;
for(let p=0;p<2;p++)for(let q=0;q<2;q++)for(let r=0;r<2;r++){
 let m=(p+q+r>=2?1:0),A=p,B=1-q,F=r===m?0:1;
 let min=(a,b)=>a===b?6:3;
 let v1=A+B+min(p,r)+min(r,q);
 let v2=m===0?F+B+min(r,p)+min(p,q):A+F+min(p,q)+min(q,r);
 cases9++;
 if(Math.max(v1,v2)<=9){residual9++;assert(p===0&&q===1&&r===m&&v1===9&&v2===9,"cap9 incorrect residual")}
}
let bridgeChecks=0;for(let a of [1,2])for(let b of [1,2])for(let t=1;t<=8;t++){let x=a+t+(3-b),y=b+t+(3-a);assert(Math.max(x,y)>3,"two disjoint exact-three routes with a connector");bridgeChecks++}
console.log("Odd cap-nine triple cases "+cases9+"; exact-3/3/6 residual phase patterns "+residual9+"; connected-piece bridge checks "+bridgeChecks+".");

}
{
// Symbolic audit of the six Pass 507 root templates and exact binary-SP edge recurrence.
function root(h,A,B,kind,s){
 const d=A+B,g=2*h;
 if(kind==="q3"){let t=2*h-d-s;if(s<1||t<1)return null;return [8,[[0,1,A],[0,2,A],[1,2,g],[1,3,s],[2,4,s+h],[3,4,h],[3,5,t],[4,6,t+h],[5,6,g],[5,7,B],[6,7,B]],0,7]}
 if(kind==="q2thin"){let u=2*h-d,v=4*h-d;if(u<1)return null;return[6,[[0,1,A],[0,2,A],[1,2,g],[1,3,u],[2,4,v],[3,4,g],[3,5,B],[4,5,B]],0,5]}
 if(kind==="q2evenTriangle"){let u=2*h-d;if(u<1)return null;return[7,[[0,1,A],[0,2,A],[1,2,g],[1,3,u],[2,4,u],[3,4,g],[3,5,g],[4,5,g],[3,6,B],[5,6,B]],0,6]}
 if(kind.startsWith("q2mixed")){let u=2*h-d,v=h-d;if(v<1)return null;
  if(kind==="q2mixedTriangle"){return[7,[[0,1,A],[0,2,A],[1,2,g],[1,3,u],[2,4,v],[3,4,h],[3,5,g],[4,5,3*h],[3,6,B],[5,6,B]],0,6]}
  let E=[[0,1,A],[0,2,A],[1,2,g],[1,3,u],[2,4,v],[3,5,g],[3,6,g],[4,5,h],[4,6,h],[5,7,B],[6,7,B]];
   if(kind==="q2mixedK33plus")E.push([3,4,3*h]);return[8,E,0,7]
 }
 throw Error(kind)
}

const kinds=["q2thin","q2evenTriangle","q2mixedTriangle","q2mixedK33","q2mixedK33plus","q3"];
function forms(kind){
 const x=[32,1,1,3],R=root(...x.slice(0,3),kind,x[3]),[n,E,a,b]=R;
 let weights=E.map((e,i)=>{let v=x.map((_,j)=>{let y=x.slice();y[j]++;return root(...y.slice(0,3),kind,y[3])[1][i][2]-e[2]});if(v.reduce((s,t,j)=>s+t*x[j],0)!==e[2])throw Error("affine check");return v});
 let G=Array.from({length:n},()=>[]);E.forEach(([u,v],i)=>{G[u].push([v,i]);G[v].push([u,i])});
 let C=new Set(),P=new Set(),hits=[new Set(),new Set()];function plus(x,y){return x.map((a,i)=>a+y[i])}
 for(let s=0;s<n;s++){let S=new Set([s]);function cy(u,v,d){for(let [w,i]of G[u])if(w===s){if(d>=3)C.add(plus(v,weights[i]).join(","))}else if(w>s&&!S.has(w)){S.add(w);cy(w,plus(v,weights[i]),d+1);S.delete(w)}}cy(s,[0,0,0,0],1)}
 let S=new Set([a]),J=[a];function path(u,v){if(u===b){P.add(v.join(","));if([2,4,8].includes(v[0])&&v.slice(1).every(x=>x===0)){hits[0].add(J[1]);hits[1].add(J.at(-2))}return}for(let [w,i]of G[u])if(!S.has(w)){S.add(w);J.push(w);path(w,plus(v,weights[i]));J.pop();S.delete(w)}}path(a,[0,0,0,0]);
 if(P.size!==4||![2,4,6,8].every(k=>P.has([k,0,0,0].join(",")))||!hits.every(s=>s.size===2))throw Error("symbolic terminal prices or coverage");return [...C].sort()
}
let union=new Set();for(let kind of kinds){let F=forms(kind);F.forEach(f=>union.add(f));console.log("Symbolic cycles "+kind+" "+JSON.stringify(F))}
console.log("Symbolic cycle union "+JSON.stringify([...union].sort()));
let edge=[0,1];for(let L=2;L<=64;L++){let v=0;for(let i=1;i<L;i++)v=Math.max(v,edge[i]+edge[L-i]);if(L>=3&&!Number.isInteger(Math.log2(L)))v=Math.max(v,2*(2+edge[L-2]));edge.push(v)}
console.log("Exact SP edge bound L=1..16 "+edge.slice(1,17).join(","));
for(let h of [4,8]){
 let ans=kinds.map(kind=>{let best=0;for(let A of [1,2])for(let B of [1,2])if(A+B<h){
 for(let s=kind==="q3"?1:0;s<=(kind==="q3"?2*h-A-B-1:0);s++){if(kind==="q3"&&A+s===h)continue;let [n,E]=root(h,A,B,kind,s);let v=n+E.reduce((z,e)=>z+edge[e[2]]-1,0);best=Math.max(best,v)}}return best});console.log("Exact core bound g="+(2*h)+" "+ans.join(","));
}

}
