// Pass 516 synthetic physical crossing-repair and multi-contact arc controls.
// No fixture is asserted to be dyadic-free or an actual minimum comparison.
let seed=0x516a4201;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
function ok(x,s){if(!x)throw Error(s)}
function concat(...P){let out=[];for(let p of P){if(!p.length)continue;if(out.length){ok(out.at(-1)===p[0],"chain endpoints");out.push(...p.slice(1))}else out.push(...p)}return out}
function edgeKey(a,b){return a<b?a+","+b:b+","+a}
let fixtures=0,returnCount=0,crossed=0,direct=0,lastSingles=0,weightedMass=0;
for(let t=0;t<900;t++){
 let n=0,edges=new Set(),Q=[],W=new Set,own=new Map(),used=new Set;
 function fresh(){return n++}
 function edge(a,b){ok(a!==b,"no loop");edges.add(edgeKey(a,b))}
 function cyclic(C){for(let j=0;j<C.length;j++)edge(C[j],C[(j+1)%C.length])}
 let k=5+rnd(6),targets=[];
 for(let i=0;i<k;i++){let s=8+rnd(18),C=Array.from({length:s},fresh);Q.push(C);C.forEach(v=>own.set(v,i));cyclic(C);W.add(C[0]);used.add(C[0]);used.add(C[1]);let w=fresh();W.add(w);targets.push(w)}
 // synthetic target rim with all source sole contacts and unique fresh targets
 let rim=[];for(let i=0;i<k;i++){rim.push(Q[i][0],targets[i],fresh());W.add(rim.at(-1))}cyclic(rim);
 let P=[];
 function take(j){let V=Q[j].slice(2).filter(v=>!used.has(v));if(!V.length)return null;let v=V[rnd(V.length)];used.add(v);return v}
 for(let i=0;i<k;i++){
   if(rnd(8)===0){P.push(null);continue}
   let p=[Q[i][1]],v;
   if(rnd(2)===0&&(v=take(i))!==null)p.push(v);
   let hops=rnd(4);
   for(let h=0;h<hops;h++){let j=rnd(k),w=take(j);if(w!==null)p.push(w);if(rnd(2)===0&&(w=take(j))!==null)p.push(w)}
   p.push(targets[i]);for(let j=0;j+1<p.length;j++)edge(p[j],p[j+1]);
   ok(new Set(p).size===p.length&&p.slice(0,-1).every(v=>!W.has(v)),"private synthetic flow");
   P.push(p);
 }
 let occupied=new Set;for(let p of P)if(p)for(let v of p){ok(!occupied.has(v),"flow disjoint");occupied.add(v)}
 let links=[],mass=0;
 for(let i=0;i<k;i++)if(P[i]){
   mass+=Q[i].length;let p=P[i],end=p.length-1,j=-1;
   for(let h=1;h<p.length;h++)if(own.has(p[h])&&own.get(p[h])!==i){end=h;j=own.get(p[h]);break}
   let start=0;for(let h=0;h<end;h++)if(own.get(p[h])===i)start=h;
   let l=p.slice(start,end+1);
   ok(l.slice(1,-1).every(v=>!own.has(v)&&!W.has(v)),"first different and last own");
   links.push({i,j,l});
 }
 let score=-1,best=0;
 // deterministic exhaustive color choice on this small synthetic fixture
 for(let mask=0;mask<(1<<k);mask++){let value=0;for(let {i,j} of links)if((mask>>i&1)&&(j<0||!(mask>>j&1)))value+=Q[i].length;if(value>score){score=value;best=mask}}
 ok(4*score>=mass,"weighted color expectation");
 let chosen=links.filter(({i,j})=>(best>>i&1)&&(j<0||!(best>>j&1)));
 let receivers=new Map,ears=[],charge=0;
 function donor(l){let C=Q[l.i],idx=C.indexOf(l.l[0]);ok(idx>0,"not reserved contact");let a=C.slice(0,idx+1),b=[C[0],...C.slice(idx).reverse()];let arc=a.length>=b.length?a:b;ok(2*(arc.length-1)>=C.length,"longer donor arc");charge+=arc.length-1;return concat(arc,l.l)}
 for(let l of chosen){let p=donor(l);if(l.j<0){ears.push(p);direct++}else{if(!receivers.has(l.j))receivers.set(l.j,[]);receivers.get(l.j).push(p);crossed++}}
 for(let [j,ps] of receivers){let C=Q[j];ps.sort((a,b)=>C.indexOf(a.at(-1))-C.indexOf(b.at(-1)));
 for(let s=0;s+1<ps.length;s+=2){let a=ps[s],b=ps[s+1],i=C.indexOf(a.at(-1)),r=C.indexOf(b.at(-1));ok(i>0&&r>i,"receiver tip order");ears.push(concat(a,C.slice(i,r+1),b.slice().reverse()))}
 if(ps.length%2){let p=ps.at(-1),i=C.indexOf(p.at(-1));ears.push(concat(p,[...C.slice(i),C[0]]));lastSingles++}
 }
 let V=new Set,total=0;for(let e of ears){
 ok(W.has(e[0])&&W.has(e.at(-1))&&e[0]!==e.at(-1),"two distinct real rim tips");
 for(let i=0;i<e.length;i++){let v=e[i];ok(!V.has(v),"all physical return vertices private");V.add(v);if(i>0&&i+1<e.length)ok(!W.has(v),"no other rim site");if(i+1<e.length)ok(edges.has(edgeKey(v,e[i+1])),"actual physical edge")}
 total+=e.length-1
 }
 ok(2*ears.length>=chosen.length,"ear count");ok(8*charge>=mass&&total>=charge,"donor charge");returnCount+=ears.length;weightedMass+=charge;fixtures++;
}
// Multi-contact cycles: one of the rotated disjoint arc matchings
// retains at least one third of the eligible physical mass.
let arcs=0,cycles=0,arcMass=0;
for(let t=0;t<2500;t++){
 let s=9+rnd(120),r=2+rnd(s-1),W=new Set;while(W.size<r)W.add(rnd(s));let tips=[...W].sort((a,b)=>a-b),A=[];
 for(let i=0;i<r;i++){let a=tips[i],b=tips[(i+1)%r],p=[a];while(p.at(-1)!==b)p.push((p.at(-1)+1)%s);A.push(p)}
 let D=2+rnd(12),weights=A.map(p=>p.length-1>=D?p.length-1:0),win=-1,best=[];
 for(let i=0;i<r;i++){let I=Array.from({length:Math.floor(r/2)},(_,j)=>(i+2*j)%r);let w=I.reduce((s,j)=>s+weights[j],0);if(w>win){win=w;best=I.filter(j=>weights[j]>0)}}
 let V=new Set;for(let i of best){let p=A[i];for(let j=0;j<p.length;j++){ok(!V.has(p[j]),"cyclic arc matching private");V.add(p[j]);if(j>0&&j+1<p.length)ok(!W.has(p[j]),"no hidden contacts")}}
 ok(3*win>=weights.reduce((a,b)=>a+b,0)&&3*win>=s-D*r,"rotation mass");
 arcs+=best.length;arcMass+=win;cycles++;
}
// Weighted quota cut inequality and finite profile replay of Mabel's bipartite gap.
let quota=0;
for(let t=0;t<4000;t++){let A=1+rnd(9),K=10+rnd(1000),k=1+rnd(30),k0=rnd(k+1),flow=k0+rnd(k-k0+1),x=rnd(1000000),
 amounts=Array.from({length:k-k0},()=>2*A*K+rnd(5*A*K)),s=amounts.reduce((a,b)=>a+b,0);
 if(s<=K*(x+A*(flow-k0))){ok(s<=2*K*x,"weighted uncut mass");quota++}}
const w=(h,b,y)=>2*Math.min(h,b)-Math.max(0,y-Math.max(0,b-h));
let min=Array(8).fill(1e9),tuples=Array.from({length:8},()=>[]);
for(let a=5;a<=128;a++)for(let b=a;a+b<=128;b++)for(let x=0;x<=Math.min(a,7);x++)for(let y=0;y<=Math.min(b,7-x);y++){
 if(w(60,b,y)>2*a-4||w(60,a,x)>2*b-4||w(62,b,y)>2*a-2||w(62,a,x)>2*b-2||(b-y>=a&&a<64)||(a-x>=b&&b<64))continue;
 let d=x+y;if(a+b<min[d]){min[d]=a+b;tuples[d]=[]}if(a+b===min[d])tuples[d].push([a,b,x,y]);
}
ok(min.join(",")==="128,128,126,125,123,123,122,120","bipartite numerical minima");
console.log("Singleton crossing repair "+fixtures+" fixtures; "+returnCount+" actual private returns ("+crossed+" crossed donor links, "+direct+" direct, "+lastSingles+" odd receivers); donor length "+weightedMass+".");
console.log("Multi-contact arc matchings "+cycles+" cycles, "+arcs+" eligible arcs, retained length "+arcMass+".");
console.log("Weighted quota arithmetic "+quota+" licensed cases. Bipartite profile minima "+min.join(",")+".");

let width=0;
for(let t=0;t<5000;t++){
 let s=9+rnd(500),b=2+rnd(s-2),starts=new Set();
 while(starts.size<b)starts.add(1+rnd(s-1));
 let d0=b>=8?Math.floor(b/8):1,d1=b>=8?Math.floor(b/4):1;
 ok([...starts].some(d=>Math.min(d,s-d)>=d0&&Math.abs(s-2*d)>=d1),"wide actual donor choice");
 width++;
}
console.log("Distinct actual donor-start selection "+width+" fixtures with both arc costs and nonzero difference.");
