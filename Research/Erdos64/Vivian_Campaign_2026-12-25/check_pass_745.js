// Pass 745: synthetic exposure overlaps, physical/logical component counting,
// and robust transfer. Bodies are sample private connected substitutions, not
// assertions about dyadic-free graphs or terminal comparison inputs.
"use strict";
const ok=(p,m)=>{if(!p)throw Error(m)};
let seed=745;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
function comps(n,E,D){
 const A=Array.from({length:n},()=>[]);for(const[a,b]of E){A[a].push(b);A[b].push(a)}
 const seen=new Set(D),out=[];
 for(let i=0;i<n;i++)if(!seen.has(i)){
   const C=[i];seen.add(i);for(let j=0;j<C.length;j++)for(const v of A[C[j]])if(!seen.has(v)){seen.add(v);C.push(v)}
   out.push(C)
 }
 return out
}
function nb(E,S){const B=new Set;for(const[a,b]of E){if(S.has(a)&&!S.has(b))B.add(b);if(S.has(b)&&!S.has(a))B.add(a)}return B}
let overlaps=0,components=0,forestBounds=0,smallNonrobust=0,openNonrobust=0,pathTransfers=0;
for(let z=0;z<3000;z++){
 const n=6+rnd(30),E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(8)===0)E.push([i,j]);
 const marks=new Set(Array.from({length:n},(_,i)=>i).filter(()=>rnd(11)===0)),deg=Array(n).fill(0);
 for(const[a,b]of E){deg[a]++;deg[b]++}
 const b=S=>[...S].filter(v=>marks.has(v)||deg[v]<3||E.some(([x,y])=>(x===v&&!S.has(y))||(y===v&&!S.has(x)))).length;
 const U=new Set(Array.from({length:n},(_,i)=>i).filter(()=>rnd(4)!==0));
 const S=new Set([...U].filter(()=>rnd(2)===0));if(!S.size||S.size===U.size)continue;
 const B=new Set([...nb(E,S)].filter(v=>U.has(v))),U1=new Set([...S,...B]),U2=new Set([...U].filter(v=>!S.has(v)));
 ok(b(U1)+b(U2)<=b(U)+2*B.size,"exposure overlap");overlaps++;
}
for(let z=0;z<240;z++){
 const q=20+rnd(30),E=[],edgeSet=new Set,F=[];
 const edge=(a,b)=>{if(a===b)return;const key=[a,b].sort((a,b)=>a-b).join(",");if(!edgeSet.has(key)){E.push([a,b]);edgeSet.add(key)}};
 for(let i=0;i<q;i++)edge(i,(i+1)%q);
 // Many possible degree concentrations; choose a spanning forest of substituted edges.
 for(let i=1;i<q;i++)if(rnd(4)!==0)edge(0,i);
 for(let i=0;i<q;i++)if(rnd(2)===0)edge(i,rnd(q));
 const parent=Array.from({length:q},(_,i)=>i);
 const find=i=>parent[i]===i?i:parent[i]=find(parent[i]);
 for(let i=0;i<E.length;i++){
   const[a,b]=E[i],x=find(a),y=find(b);
   if(x!==y&&rnd(4)!==0){parent[x]=y;F.push(i)}
 }
 const forest=new Set(F),physical=[],bodies=[];let n=q,K=7;
 for(let i=0;i<E.length;i++){
   const[a,b]=E[i];if(!forest.has(i)){physical.push([a,b]);continue}
   const open=[];let x=a;for(let k=0,L=1+rnd(K-2);k<L;k++){open.push(n);physical.push([x,n]);x=n++}
   physical.push([x,b]);bodies.push({a,b,open});
 }
 const D=new Set([0]);if(z%3===0)D.add(1+rnd(q-1));
 // Extra pruning removes arbitrary physical vertices, while D stays deleted.
 const ex=new Set(D);for(let k=0;k<4;k++)ex.add(rnd(n));
 for(const body of bodies){
   const v=body.open.find(x=>!ex.has(x));if(v===undefined)continue;
   const C=comps(n,physical,new Set([...ex,body.a,body.b])).find(x=>x.includes(v));
   ok(C.every(x=>body.open.includes(x)),"open vertex isolated");openNonrobust++;
 }
 for(let j=0;j<16;j++){
   const S=new Set;for(let k=0;k<j%3;k++){let v=rnd(q);if(!D.has(v))S.add(v)}
   const cut=new Set([...D,...S]),L=comps(q,E,cut),P=comps(n,physical,cut),P2=comps(n,physical,new Set([...ex,...S]));
   for(const C of L){
     const v=C[0],c=new Set(C),Z=new Set([...C,...cut]),lift=P.find(x=>x.includes(v));
     ok(lift.filter(x=>x<q).length===c.size&&lift.filter(x=>x<q).every(x=>c.has(x)),"exact logical projection");
     const f=bodies.filter(b=>Z.has(b.a)&&Z.has(b.b));ok(f.length<=Z.size-1,"forest induced edge cap");forestBounds++;
     ok(lift.length<=C.length+(K-2)*(C.length+cut.size),"lifted volume");components++;
     for(const T of P2)if(T.some(x=>c.has(x))){
       ok(T.every(x=>lift.includes(x)),"further arbitrary pruning");
       if(lift.length<(n-ex.size)/2){ok(T.length<(n-ex.size)/2,"physical nonrobust witness");smallNonrobust++}
     }
   }
   // Build a simple residual-endpoint path in the physical graph and
   // verify that replacing each maximal open-body visit gives an actual Q path.
   const all=P2.filter(C=>C.filter(x=>x<q).length>=2);
   if(all.length){
      const C=all[0],ends=C.filter(x=>x<q),a=ends[0],b=ends.at(-1),A=Array.from({length:n},()=>[]);
      for(const[x,y]of physical){if(!ex.has(x)&&!ex.has(y)&&!S.has(x)&&!S.has(y)){A[x].push(y);A[y].push(x)}}
      const prev=new Map([[a,-1]]),queue=[a];for(let k=0;k<queue.length&&!prev.has(b);k++)for(const v of A[queue[k]])if(!prev.has(v)){prev.set(v,queue[k]);queue.push(v)}
      let path=[];for(let v=b;v>=0;v=prev.get(v))path.push(v);path.reverse();
      const Qpath=path.filter(x=>x<q);ok(new Set(Qpath).size===Qpath.length,"simple projection");
      for(let k=1;k<Qpath.length;k++)ok(edgeSet.has([Qpath[k-1],Qpath[k]].sort((a,b)=>a-b).join(",")),"actual skeleton path");
      pathTransfers++;
   }
 }
}
// Trimming controls for the two-loss link lemma. A collision either supplies
// a length-two path or consumes the unique bivalent and leaves a one-defect graph.
let trim=0,collisionTwo=0,collisionWitness=0;
for(let z=0;z<7000;z++){
 const n=5+rnd(7),E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!(a===0&&b===1)&&(rnd(10)<(a<2?3:7)))E.push([a,b]);
 const deg=Array(n).fill(0);for(const[a,b]of E){deg[a]++;deg[b]++}
 if(!deg[0]||!deg[1]||comps(n,E,new Set).length!==1)continue;
 if(deg.slice(2).reduce((s,d)=>s+Math.max(0,3-d),0)>1)continue;
 if(comps(n,E,new Set([0,1])).length!==1)continue;
 let roots=[0,1],D=new Set,steps=0,collision=false;
 const get=v=>[...nb(E,new Set([v]))].filter(x=>!D.has(x));
 while(true){
   const k=roots.findIndex(v=>get(v).length===1);if(k<0)break;
   const a=roots[k],b=get(a)[0];D.add(a);steps++;
   if(b===roots[1-k]){
      collision=true;
      if(steps===2){collisionTwo++;break}
      ok(steps===3,"collision length");
      const left=Array.from({length:n},(_,i)=>i).filter(i=>!D.has(i));
      ok(left.every(v=>v===b||get(v).length>=3)&&get(b).length>=1,"one possible defect");
      if(get(b).length===1)D.add(b);
      const degs=Array.from({length:n},(_,i)=>i).filter(i=>!D.has(i)).map(v=>get(v).length);
      ok(degs.length>0&&Math.min(...degs)>=2&&degs.filter(d=>d===2).length<=1,"smaller one-defect witness");collisionWitness++;
      break;
   }
   roots[k]=b;ok(steps<=3,"at most one extra bivalent trim")
 }
 if(!collision){
   ok(roots[0]!==roots[1]&&roots.every(v=>get(v).length>=2),"trimmed roots");
   const degs=Array.from({length:n},(_,i)=>i).filter(i=>!D.has(i)&&!roots.includes(i)).map(v=>get(v).length);
   ok(degs.every(d=>d>=2)&&degs.filter(d=>d===2).length<=1,"trimmed internal defect");trim++;
 }
}
console.log(JSON.stringify({overlaps,components,forestBounds,smallNonrobust,openNonrobust,pathTransfers,trim,collisionTwo,collisionWitness,scope:"synthetic substitutions and exposure identities; no proof replay of deep sources"}));