// Pass 751: synthetic two-track ancestor controls and actual cycle reconstruction.
"use strict";const ok=(x,m)=>{if(!x)throw Error(m)};
let seed=751;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
const dyadic=n=>n>=4&&(n&(n-1))===0;
let half=0,quarter=0,desc=0,cycles=0,forward=0,reverse=0,comparisons=0,nodes=0,binary=0;
function verify(s,delta,hA,hB,L,kind,mode){
 const H=hA+hB;let D=4;while(D<2*H+2*delta+s)D*=2;
 const k=(D-2*H-2*delta)/s;ok(Number.isInteger(k)&&k>=1,"arithmetic");
 const m=kind==="half"?k+1:k;
 const T=kind==="half"?4*L+2*m:5*L+2*k+1;
 let A=Array.from({length:T},()=>rnd(3)),B=Array.from({length:T},()=>rnd(3));
 if(mode===1){A.fill(0);B.fill(1)}
 if(mode===2){for(let i=0;i<T;i++)A[i]=B[i]=i%2;binary++}
 if(mode===3){for(let i=0;i<L;i++)A[i]=B[i]=i%2;
   for(let i=L;i<2*L;i++){B[i]=i%2;A[i+(kind==="half"?m:k)]=1-B[i]}
   for(let i=2*L+(kind==="half"?m:k);i<T;i++)A[i]=B[i]=i%2;binary++;
 }
 if(mode===4){for(let i=0;i<T;i++)A[i]=B[i]=Math.floor(i/(L-1))%2;binary++}
 const pos=(t,c)=>s*t+(c?delta:0);
 function rec(i,j){return {i,j,a:pos(i,0),b:pos(j,1),x:A[i],y:B[j]}}
 const F=[],G=[],R=[],Q=[];
 for(let i=0;i<T;i++){
   F.push(rec(i,i));
   if(kind==="half"){if(i+m-1<T)G.push(rec(i,i+m-1));if(i+m<T)G.push(rec(i+m,i))}
   else{if(i+k<T)G.push(rec(i,i+k));if(i+1<T)R.push(rec(i+1,i));if(i+k<T)Q.push(rec(i+k,i))}
 }
 function find(X,Y,rev){
   for(const f of X)for(const g of Y){
     comparisons++;
     if(Math.max(f.a,f.b)<Math.min(g.a,g.b)||Math.max(g.a,g.b)<Math.min(f.a,f.b)){
       if(f.x!==g.x&&f.y!==g.y){if(rev)reverse++;else forward++;return[f,g]}
     }
   }
 }
 const conflict=find(F,G,false)||(kind==="quarter"?find(R,Q,true):null);
 if(!conflict){
   const constant=C=>C.some((x,i)=>i+L<=C.length&&C.slice(i,i+L).every(y=>y===x));
   ok(constant(A)||constant(B),"descent exists");desc++;return;
 }
 // Reconstruct the actual rooted tree plus a physical spine with filler leaves.
 const r=Math.max(hA,hB)+1,n=s*T;
 let count=1;const E=new Set,parent=new Map,depth=new Map([[0,0]]),leaf=[];
 const edge=(x,y)=>{ok(x!==y,"no loop");E.add([x,y].sort((a,b)=>a-b).join(","))};
 const child=x=>{const v=count++;parent.set(v,x);depth.set(v,depth.get(x)+1);edge(x,v);return v};
 function trunk(d){let x=0;for(let i=0;i<d;i++)x=child(x);return x}
 const topA=trunk(r-hA),topB=trunk(r-hB),colors=[new Map,new Map];
 for(let i=0;i<n;i++){
   let x=0;
   if(i%s===0||i%s===delta){
     const role=i%s===0?0:1,t=Math.floor(i/s),h=role?hB:hA,v=role?B[t]:A[t],root=role?topB:topA;
     const C=colors[role];
     if(!C.has(v))C.set(v,child(root));x=C.get(v);
     for(let j=1;j<h;j++)x=child(x);
   }else x=trunk(r);
   ok(depth.get(x)===r,"equal tree depth");leaf.push(x);
   if(i)edge(leaf[i-1],x);
 }
 function treepath(a,b){
   let X=[a],Y=[b];while(parent.has(X.at(-1)))X.push(parent.get(X.at(-1)));
   while(parent.has(Y.at(-1)))Y.push(parent.get(Y.at(-1)));
   while(X.at(-1)===Y.at(-1)){if(X.length===1||Y.length===1)break;X.pop();Y.pop()}
   // Both tracks' distinct lower labels give nontrivial two-sided LCA.
   const lca=parent.get(X.at(-1));ok(lca===parent.get(Y.at(-1)),"tree LCA");
   return [...X,lca,...Y.reverse()];
 }
 const[f,g]=conflict;
 function spine(a,b){let out=[];for(let i=a;;i+=a<=b?1:-1){out.push(leaf[i]);if(i===b)break}return out}
 const cycle=[...spine(f.a,f.b),...treepath(leaf[f.b],leaf[g.b]).slice(1),
      ...spine(g.b,g.a).slice(1),...treepath(leaf[g.a],leaf[f.a]).slice(1,-1)];
 ok(cycle.length===D&&dyadic(cycle.length),"exact physical power");
 ok(cycle.length===new Set(cycle).size,"physical simplicity");
 for(let i=0;i<cycle.length;i++)ok(E.has([cycle[i],cycle[(i+1)%cycle.length]].sort((a,b)=>a-b).join(",")),"actual edge");
 nodes+=count;cycles++;
}
for(let z=0;z<12000;z++){
 const hA=2+rnd(9),hB=2+rnd(9),L=2+rnd(6),mode=rnd(5);
 if(z%3===0){verify(2,1,hA,hB,L,"half",mode);half++}
 else if(z%3===1){verify(4,2,hA,(hA+hB)%2?hB+1:hB,L,"half",mode);half++}
 else{verify(4,1,hA,(hA+hB)%2?hB:hB+1,L,"quarter",mode);quarter++}
}
console.log(JSON.stringify({half,quarter,desc,cycles,forward,reverse,comparisons,nodes,binary,scope:"synthetic periodic-track controls, actual cycle reconstructions, no graph-order census"}));