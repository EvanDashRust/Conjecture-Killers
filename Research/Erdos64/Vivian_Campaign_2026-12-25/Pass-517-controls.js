// Pass 517: synthetic actual source free-arc labels, first/last prefix,
// colored crossing forest cycle lifts, private direct-return pairing and
// two-price alternatives. These graphs are not asserted dyadic-free.
let seed=0x517e2d43;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
function ok(x,s){if(!x)throw Error(s)}
function key(a,b){return a<b?a+","+b:b+","+a}
function concat(...P){let out=[];for(let p of P){if(!p.length)continue;if(out.length){ok(out.at(-1)===p[0],"genuine join");out.push(...p.slice(1))}else out.push(...p)}return out}
let fixtures=0,lifts=0,acyclic=0,returns=0,menus=0,physical=0,matchedSpan=0;
for(let tt=0;tt<1400;tt++){
 let n=0,E=new Set(),Q=[],labels=[],lab=new Map(),own=new Map(),W=new Set(),old=new Set(),used=new Set();
 const fresh=()=>n++, edge=(a,b)=>{ok(a!==b,"no loop");E.add(key(a,b))};
 let k=3+rnd(5),L=2+rnd(4),S=L+rnd(3);
 for(let i=0;i<k;i++){
   let s=16+rnd(44),C=Array.from({length:s},fresh),r=1+rnd(4),contact=new Set([0]);
   while(contact.size<r)contact.add(rnd(s));
   Q.push(C);for(let j=0;j<s;j++){edge(C[j],C[(j+1)%s]);own.set(C[j],i);if(contact.has(j)){W.add(C[j]);old.add(C[j]);used.add(C[j])}}
   let v=[...contact].sort((a,b)=>a-b);
   for(let j=0;j<v.length;j++){
     let a=v[j],b=v[(j+1)%v.length],P=[];for(let z=(a+1)%s;z!==b;z=(z+1)%s)P.push(C[z]);
     if(P.length){let z=labels.length;labels.push({i,P});P.forEach(w=>lab.set(w,z))}
   }
 }
 let targets=Array.from({length:90},fresh);targets.forEach(v=>W.add(v));
 let rim=[...old,...targets];for(let i=0;i<rim.length;i++)edge(rim[i],rim[(i+1)%rim.length]);
 // A bank of actual disjoint flow paths from each source cycle.
 let starts=[];for(let i=0;i<k;i++){let avail=Q[i].filter(v=>!old.has(v)),b=1+rnd(Math.min(12,avail.length));
 for(let j=0;j<b;j++){let at=rnd(avail.length),v=avail.splice(at,1)[0];starts.push(v);used.add(v)}}
 let paths=[];
 for(let v of starts){
   let P=[v],h=rnd(4);
   for(let j=0;j<h;j++){let z=rnd(labels.length),A=labels[z].P.filter(x=>!used.has(x));if(A.length){let w=A[rnd(A.length)];used.add(w);P.push(w)}}
   P.push(targets[paths.length]);for(let j=0;j+1<P.length;j++)edge(P[j],P[j+1]);paths.push(P)
 }
 let tips=[];
 for(let P of paths){
   let a=lab.get(P[0]),c=-1,end=P.length-1;
   for(let i=1;i<P.length;i++)if(lab.has(P[i])&&lab.get(P[i])!==a){c=lab.get(P[i]);end=i;break}
   let start=0;for(let i=1;i<end;i++)if(lab.get(P[i])===a)start=i;
   let R=P.slice(start,end+1);ok(R.slice(1,-1).every(x=>!lab.has(x)&&!W.has(x)),"trimmed real open path");
   tips.push({a,c,R,at:labels[a].P.indexOf(R[0])});
 }
 // Select spaced outgoing starts, independently in each open source arc.
 function thin(records,D){
   let bank=[];for(let a=0;a<labels.length;a++){
     let xs=records.filter(e=>e.a===a).sort((x,y)=>x.at-y.at),last=-D;
     for(let x of xs)if(x.at-last>=D){bank.push(x);last=x.at}
     ok(bank.filter(e=>e.a===a).length*D>=xs.length,"spacing retention");
   }return bank;
 }
 let spaced=thin(tips,S),cross=spaced.filter(e=>e.c>=0),bits=labels.map(()=>rnd(2));
 let colored=cross.filter(e=>bits[e.a]&&!bits[e.c]),A=Array.from({length:labels.length},()=>[]);
 function seg(z,u,v){let I=labels[z].P,a=I.indexOf(u),b=I.indexOf(v);ok(a>=0&&b>=0&&a!==b,"two real arc tips");return a<b?I.slice(a,b+1):I.slice(b,a+1).reverse()}
 function route(s,t){let Q=[s],pr=new Map([[s,null]]);for(let i=0;i<Q.length;i++){let u=Q[i];if(u===t){let X=[];for(let v=t;v!==s;){let [w,e]=pr.get(v);X.push([w,v,e]);v=w}return X.reverse()}
 for(let [v,e] of A[u])if(!pr.has(v)){pr.set(v,[u,e]);Q.push(v)}}return null}
 let closed=false;
 for(let e of colored){let B=route(e.c,e.a);if(B){
    let P=[[e.a,e.c,e],...B],turns=[],links=[];
    for(let [a,b,j] of P){let R=j.a===a?j.R:j.R.slice().reverse();links.push(R)}
    let joined=[];
    for(let i=0;i<P.length;i++){let l=links[i],nxt=links[(i+1)%P.length],p=seg(P[i][1],l.at(-1),nxt[0]);if(bits[P[i][1]])ok(p.length-1>=S,"long red arc");joined=joined.length?concat(joined,l,p):concat(l,p)}
    ok(joined[0]===joined.at(-1),"closed actual lift");joined.pop();ok(new Set(joined).size===joined.length&&joined.length>=L&&joined.every(v=>!W.has(v)),"simple long off-packing cycle");
    for(let j=0;j<joined.length;j++)ok(E.has(key(joined[j],joined[(j+1)%joined.length])),"cycle physical edge");
    closed=true;lifts++;break;
 } A[e.a].push([e.c,e]);A[e.c].push([e.a,e])
 }
 if(!closed){ok(colored.length<labels.length||labels.length===0,"forest edge cap");acyclic++}
 // Direct links have open supports missing ALL source arcs. Pair starts in order.
 let directs=spaced.filter(e=>e.c<0),earBank=[],mass=0;
 for(let a=0;a<labels.length;a++){
   let P=directs.filter(e=>e.a===a).sort((u,v)=>u.at-v.at),options=[];
   for(let parity=0;parity<2;parity++){
     let out=[],w=0;
     for(let j=parity;j+1<P.length;j+=2){let e=P[j],f=P[j+1],r=seg(a,e.R[0],f.R[0]);w+=r.length-1;out.push(concat(e.R.slice().reverse(),r,f.R))}
     options.push({out,w});
   }
   let win=options[0].w>=options[1].w?options[0]:options[1];
   if(P.length>=2)ok(2*win.w>=P.at(-1).at-P[0].at,"half donor span");
   earBank.push(...win.out);mass+=win.w;
 }
 let V=new Set;
 for(let R of earBank){
   ok(R.length-1>=S&&W.has(R[0])&&W.has(R.at(-1))&&!old.has(R[0])&&!old.has(R.at(-1)),"new physical return tips");
   for(let i=0;i<R.length;i++){let v=R[i];ok(!V.has(v),"global private");V.add(v);if(i>0&&i+1<R.length)ok(!W.has(v),"no target contact in interior");if(i+1<R.length)ok(E.has(key(v,R[i+1])),"physical return edge")}
 }
 ok(2*earBank.length>=directs.length-2*labels.length,"direct pairing charge");returns+=earBank.length;matchedSpan+=mass;
 // One two-price menu per donor, with old shared sites removed from target bins.
 let optionBank=[[],[]];
 for(let i=0;i<k;i++){let z=labels.findIndex((a,j)=>a.i===i&&directs.filter(e=>e.a===j).length>=4);if(z<0)continue;
   let B=directs.filter(e=>e.a===z).sort((a,b)=>a.at-b.at).slice(0,4),j=0;for(let h=1;h<3;h++)if(B[h+1].at-B[h].at<B[j+1].at-B[j].at)j=h;
   let e=B[j],f=B[j+1],u=e.R[0],v=f.R[0],C=Q[i],l=C.indexOf(u),r=C.indexOf(v);
   let a=[u],b=[u];while(a.at(-1)!==v)a.push(C[(C.indexOf(a.at(-1))+1)%C.length]);while(b.at(-1)!==v)b.push(C[(C.indexOf(b.at(-1))+C.length-1)%C.length]);
   ok(Math.min(a.length,b.length)-1>=S&&3*Math.abs(a.length-b.length)>=C.length,"two actual wide arc choices");
   for(let [j,P] of [a,b].entries())optionBank[j].push(concat(e.R.slice().reverse(),P,f.R));menus++;
 }
 for(let B of optionBank){let Z=new Set;for(let P of B)for(let [j,v] of P.entries()){ok(!Z.has(v),"simultaneous alternate menus private");Z.add(v);if(j>0&&j+1<P.length)ok(!W.has(v)||old.has(v),"only excluded overlaps");if(j+1<P.length)ok(E.has(key(v,P[j+1])),"alternate edge")}}
 if(paths.length)physical+=paths.length;fixtures++;
}
// Numerical cut/return thresholds, with arbitrary source counts and arc contact counts.
let arithmetic=0;
for(let t=0;t<5000;t++){
 let k=1+rnd(200),K=1+rnd(100),A=1+rnd(6),S=2+rnd(20),T=8*A*K*S*(8+rnd(30)),b=Math.floor(T/(4*A*K)),ell=Math.floor(b/S),
 x=rnd(1+Math.floor(k*T/(16*K))),B=rnd(1+Math.floor(k*ell/32));
 let unserved=Math.floor(2*K*(x+B)/T),served=k-unserved,direct=ell*served-4*B,ret=(direct-B)/2;
 ok(served>=3*k/4&&ret>=k*ell/4&&served-7*B/ell>=k/2,"amplified return and adjustable-menu floor");arithmetic++;
}
console.log("Physical free-arc fixtures "+fixtures+"; original private access paths "+physical+"; lifted colored projection circuits "+lifts+"; acyclic colors "+acyclic+".");
console.log("Direct return pairing "+returns+" paths, charged source span "+matchedSpan+"; wide two-price source menus "+menus+".");
console.log("Weighted quota/amplification numerical controls "+arithmetic+".");
