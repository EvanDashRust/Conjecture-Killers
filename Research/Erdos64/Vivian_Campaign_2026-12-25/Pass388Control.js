// Pass 388: exact external context menus and weak-singleton-preserving
// replacement masks. Node.js, no dependencies. Synthetic verification only;
// exported screen tests a supplied extracted parent context.
const fset=x=>new Set(x), uni=(...xs)=>new Set(xs.flatMap(x=>[...x]));
const sums=(A,B)=>new Set([...A].flatMap(a=>[...B].map(b=>a+b)));
const le=(A,B)=>[...A].every(x=>B.has(x)), eq=(A,B)=>A.size===B.size&&le(A,B);
const sorted=A=>[...A].sort((x,y)=>x-y);
const dyadic=x=>x>=4&&((BigInt(x)&(BigInt(x)-1n))===0n);
function graph(n,edges){
 const a=Array.from({length:n},()=>new Set());
 for(const [u,v] of edges){if(u===v||u<0||v<0||u>=n||v>=n)throw Error("invalid edge");if(a[u].has(v))throw Error("duplicate edge");a[u].add(v);a[v].add(u)}
 return a;
}
const edges=a=>a.flatMap((r,i)=>[...r].filter(j=>i<j).map(j=>[i,j]));
function* paths(a,s,t){
 const used=new Set([s]),p=[s];
 function* go(v){if(v===t){yield p.slice();return}
   for(const w of a[v])if(!used.has(w)){p.push(w);used.add(w);yield* go(w);used.delete(w);p.pop()}}
 yield* go(s)
}
function* cycles(a){
 for(let s=0;s<a.length;s++){
   const p=[s],used=new Set([s]);
   function* go(v){if(p.length>=3&&a[v].has(s)&&p[1]<v)yield p.slice();
     for(const w of a[v])if(w>s&&!used.has(w)){used.add(w);p.push(w);yield* go(w);p.pop();used.delete(w)}}
   yield* go(s)
 }
}
const menu=(a,s,t)=>new Set([...paths(a,s,t)].map(p=>p.length-1));
const cycleMenu=a=>new Set([...cycles(a)].map(p=>p.length));
function flankSums(a,s,t,u,v){
 const out=new Set();
 for(const [x,y] of [[u,v],[v,u]]){
   const L=[...paths(a,s,x)],R=[...paths(a,t,y)];
   for(const p of L){const used=new Set(p);for(const q of R)if(q.every(w=>!used.has(w)))out.add(p.length+q.length-2)}
 }
 return out
}
function context(exterior,s,t,u,v){
 return {C:menu(exterior,u,v),T:flankSums(exterior,s,t,u,v),L0:menu(exterior,s,t)}
}
function descend(parent,insideExterior,p,q,u,v){
 const R=menu(insideExterior,u,v),S=flankSums(insideExterior,p,q,u,v),Lavoids=menu(insideExterior,p,q);
 return {C:uni(R,sums(parent.C,S)),T:sums(parent.T,S),L0:uni(parent.L0,sums(parent.T,Lavoids))}
}
function terminalMenu(ctx,B){return uni(ctx.L0,sums(ctx.T,B))}
function crossingCycles(ctx,B){return sums(ctx.C,B)}
function passesW(A){
 const max=Math.max(0,...A);for(let l=1;2*l+3<=max;l++){
   let good=true;for(let q=l;q<=2*l+3;q++)if(!A.has(q)){good=false;break}
   if(good)return true;
 }
 return false
}
// A supplied positive price maximum bmax makes the mask finite even if T
// is empty in an artificial fixture. Actual proper occurrences have T nonempty.
function rawMask(ctx,L,bmax){
 const K=new Set();
 for(let b=1;b<=bmax;b++)if([...ctx.C].every(c=>!dyadic(b+c))&&[...ctx.T].every(t=>L.has(b+t)))K.add(b);
 return K
}
function weakMask(ctx,bmax){
 const K=new Set();for(let b=1;b<=bmax;b++)if([...ctx.C].every(c=>!dyadic(b+c)))K.add(b);
 const top=terminalMenu(ctx,K),max=Math.max(0,...top),requirements=[];
 for(let l=1;2*l+3<=max;l++){
   const opts=[];
   for(let q=l;q<=2*l+3;q++)if(!ctx.L0.has(q)){
     const blockers=new Set([...ctx.T].map(t=>q-t).filter(b=>K.has(b)));
     opts.push({q,blockers});
   }
   if(opts.some(o=>o.blockers.size===0))continue; // interval already has permanent hole
   requirements.push({l,options:opts}); // empty options = L0 already passes W
 }
 return {K,requirements}
}
function weakAccept(model,B){
 return le(B,model.K)&&model.requirements.every(r=>r.options.some(o=>[...o.blockers].every(b=>!B.has(b))))
}
function shadow(A,J){return new Set([...A].flatMap(a=>Array.from({length:J+1},(_,j)=>a-j).filter(x=>x>0)))}
function rank(rows){
 const basis=new Map();
 for(let x of rows){while(x){const p=x.toString(2).length-1;if(basis.has(p))x^=basis.get(p);else{basis.set(p,x);break}}}
 return basis.size
}
function check(){
 const assert=(v,msg)=>{if(!v)throw Error(msg)};
 let seed=411,rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>9)%n;};
 let nested=0,terminalRows=0,cycleRows=0,rawRows=0,weakRows=0,strictRaw=0,strictWeak=0,
    oldFailRows=0,wholeSafeRows=0,weakRootReplacements=0,activeStrictRaw=0,activeStrictWeak=0,strictRawBothSafe=0,strictWeakBothSafe=0;
 let enlargementExample=null,weakExample=null,bothSafeExample=null;
 // Root exterior on p,q plus s,t and a few sites, parent complement
 // on p,q plus child contacts u,v and a few sites. The two boundaries
 // may genuinely share root/parent contacts (identification).
 function randomEdges(V,rate){const E=[];for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++)if(rand(100)<rate)E.push([V[i],V[j]]);return E}
 const key=([x,y])=>Math.min(x,y)+","+Math.max(x,y);
 for(let rep=0;rep<1800;rep++){
   const p=0,q=1,rootExtras=[2,3,4],rootSites=[p,q,...rootExtras];
   const s=rand(3)===0?p:2,t=rand(3)===0?q:3;
   const u=rand(4)===0?p:5,v=rand(4)===0?q:6;
   const midSites=[...new Set([p,q,u,v,7,8])],inner=[u,v,9,10];
   let Eout=randomEdges(rootSites,40),Em=randomEdges(midSites,42),Ei=randomEdges(inner,55);
   const used=new Set(Eout.map(key));Em=Em.filter(e=>!used.has(key(e)));Em.forEach(e=>used.add(key(e)));Ei=Ei.filter(e=>!used.has(key(e)));
   // Always give a genuine old inner terminal path; if the random
   // interior has none, add u-9-v using private internal vertex 9.
   let gI=graph(11,Ei);if(!menu(gI,u,v).size){
     for(const e of [[u,9],[v,9]])if(!Ei.some(x=>key(x)===key(e)))Ei.push(e);
     gI=graph(11,Ei);
   }
   const gOut=graph(11,Eout),gMid=graph(11,Em),gExt=graph(11,Eout.concat(Em)),X=graph(11,Eout.concat(Em,Ei));
   const L=menu(X,s,t);if(!L.size)continue;
   const pc=context(gOut,s,t,p,q),direct=context(gExt,s,t,u,v),rec=descend(pc,gMid,p,q,u,v);
   assert(eq(direct.C,rec.C)&&eq(direct.T,rec.T)&&eq(direct.L0,rec.L0),"nested context identity");nested++;
   const A=menu(gI,u,v);
   assert(eq(L,terminalMenu(direct,A)),"old terminal union");terminalRows++;
   assert(eq(cycleMenu(X),uni(cycleMenu(gExt),cycleMenu(gI),crossingCycles(direct,A))),"old cycle decomposition");cycleRows++;
   if(!passesW(L))oldFailRows++;
   // Candidate piece has different private sites; exact context tested
   // by direct actual substitution. Avoid duplicate exterior direct edge.
   for(let j=0;j<3;j++){
     let Enew=randomEdges([u,v,11,12],40).filter(e=>!used.has(key(e)));
     const gZ=graph(13,Enew),B=menu(gZ,u,v);if(!B.size)continue;
     const Xn=graph(13,Eout.concat(Em,Enew)),Ln=menu(Xn,s,t);
     assert(eq(Ln,terminalMenu(direct,B)),"new terminal union");terminalRows++;
     assert(eq(cycleMenu(Xn),uni(cycleMenu(gExt),cycleMenu(gZ),crossingCycles(direct,B))),"new cycle decomposition");cycleRows++;
     const rm=rawMask(direct,L,12),cycleSafe=![...crossingCycles(direct,B)].some(dyadic);
     assert(le(B,rm)===(le(Ln,L)&&cycleSafe),"raw mask equivalence");rawRows++;
     const wm=weakMask(direct,12);assert(weakAccept(wm,B)===(!passesW(Ln)&&cycleSafe),"W mask equivalence");weakRows++;
     if(!le(B,A)&&le(B,rm)){strictRaw++;if(direct.T.size&&direct.C.size){activeStrictRaw++;if(![...cycleMenu(X)].some(dyadic)&&![...cycleMenu(Xn)].some(dyadic)){strictRawBothSafe++;if(!bothSafeExample)bothSafeExample={A:sorted(A),B:sorted(B),C:sorted(direct.C),T:sorted(direct.T),L0:sorted(direct.L0),old:sorted(L),new:sorted(Ln)};}}if(direct.T.size&&direct.C.size&&!enlargementExample)enlargementExample={A:sorted(A),B:sorted(B),C:sorted(direct.C),T:sorted(direct.T),L0:sorted(direct.L0),old:sorted(L),new:sorted(Ln)};}
     if(!passesW(L)&&weakAccept(wm,B)&&!le(B,rm)){strictWeak++;if(direct.T.size&&direct.C.size){activeStrictWeak++;if(![...cycleMenu(X)].some(dyadic)&&![...cycleMenu(Xn)].some(dyadic))strictWeakBothSafe++;}if(direct.T.size&&direct.C.size&&!weakExample)weakExample={A:sorted(A),B:sorted(B),C:sorted(direct.C),T:sorted(direct.T),L0:sorted(direct.L0),old:sorted(L),new:sorted(Ln)};}
     if(![...cycleMenu(gExt)].some(dyadic)&&![...cycleMenu(gZ)].some(dyadic)){
       assert(cycleSafe===![...cycleMenu(Xn)].some(dyadic),"whole dyadic equivalence");wholeSafeRows++;
       if(!passesW(L)&&weakAccept(wm,B))weakRootReplacements++;
     }
   }
 }
 // Exact hole conditions independently compared with every B subset
 // on 2,000 synthetic finite numerical contexts.
 let allMasks=0,permissive=0,shadowRows=0,shadowCycleWitnesses=0,shadowTermWitnesses=0;
 for(let rep=0;rep<2000;rep++){
   const ctx={C:new Set(),T:new Set(),L0:new Set()},A=new Set();
   for(let i=1;i<=12;i++){if(rand(4)===0)ctx.C.add(i);if(rand(4)===0)ctx.T.add(i);if(rand(5)===0)ctx.L0.add(i);if(i<=8&&rand(3)===0)A.add(i)}
   if(!A.size)A.add(3);
   const L=terminalMenu(ctx,A),raw=rawMask(ctx,L,8),weak=weakMask(ctx,8);
   for(let m=1;m<256;m++){
     const B=new Set(Array.from({length:8},(_,i)=>i+1).filter((_,i)=>(m>>i)&1));
     const Ln=terminalMenu(ctx,B),cyc=![...crossingCycles(ctx,B)].some(dyadic);
     assert(le(B,raw)===(le(Ln,L)&&cyc),"numerical raw");
     assert(weakAccept(weak,B)===(!passesW(Ln)&&cyc),"numerical weak");
     if(weakAccept(weak,B)&&!le(B,raw))permissive++;
     allMasks++;
   }
   const J=1+rand(4),B=new Set([...shadow(A,J)].filter(()=>rand(2)===0));
   if(!B.size)continue;
   const Ln=terminalMenu(ctx,B);
   assert(le(Ln,shadow(L,J)),"shadow containment");shadowRows++;
   if(![...crossingCycles(ctx,A)].some(dyadic)){
     for(const b of B)for(const c of ctx.C)if(dyadic(b+c)){
       const a=[...A].find(a=>a>b&&a-b<=J);
       assert(a!==undefined&&a+c>b+c&&a+c<=b+c+J,"near-cycle witness");shadowCycleWitnesses++;
     }
   }
   for(const r of Ln)if(!L.has(r)){
     assert([...L].some(a=>a>r&&a-r<=J),"missing terminal lower witness");shadowTermWitnesses++;
   }
 }
 // Exact maximum-gap thickness and one-sided slack tests.
 let thickRows=0,thickSafe=0,thinCycle=0,thinTerminal=0,resilientShadow=0;
 const interval=(l,w)=>Array.from({length:w+1},(_,i)=>l+i);
 const slack=(S,p)=>{let r=0,s=0;while(S.has(p-r-1))r++;while(S.has(p+s+1))s++;return {r,s}};
 for(let rep=0;rep<12000;rep++){
   const A=new Set();for(let a=1;a<=15;a++)if(rand(4)===0)A.add(a);
   if(A.size<2)continue;const aa=sorted(A),g=Math.max(...aa.slice(1).map((x,i)=>x-aa[i]));
   const U=new Set(interval(aa[0],aa.at(-1)-aa[0]));
   // All values in these two menus lie in intervals of width >=g-1.
   const C=new Set(interval(20+rand(60),g-1+rand(5)).concat(interval(150+rand(60),g-1+rand(5))));
   const T=new Set(interval(1+rand(20),g-1+rand(5)).concat(interval(40+rand(20),g-1+rand(5))));
   assert(le(sums(U,T),sums(A,T)),"thick terminal hull");thickRows++;
   if(![...sums(A,C)].some(dyadic)){assert(![...sums(U,C)].some(dyadic),"thick cycle hull");thickSafe++}
   const C2=new Set(),T2=new Set();for(let q=1;q<=80;q++){if(rand(5)===0)C2.add(q);if(rand(5)===0)T2.add(q)}
   const AT=sums(A,T2),acyc=![...sums(A,C2)].some(dyadic);
   for(let i=0;i+1<aa.length;i++)for(let b=aa[i]+1;b<aa[i+1];b++){
     const dl=b-aa[i],du=aa[i+1]-b;
     if(acyc)for(const c of C2)if(dyadic(b+c)){
       const {r,s}=slack(C2,c);assert(r<du&&s<dl&&r+s<=aa[i+1]-aa[i]-2,"thin cycle slack");
       assert(A.has(aa[i])&&A.has(aa[i+1])&&!dyadic(aa[i]+c)&&!dyadic(aa[i+1]+c),"dyadic sandwich");thinCycle++;
     }
     for(const t of T2)if(!AT.has(b+t)){
       const {r,s}=slack(T2,t);assert(r<du&&s<dl&&r+s<=aa[i+1]-aa[i]-2,"thin terminal slack");thinTerminal++;
     }
   }
   const J=rand(5),sh=shadow(A,J),m=Math.max(...sh),fails=!passesW(sh);
   let direct=true;for(let l=1;2*l+3<=m;l++){
     let hasHole=false;for(let q=l;q<=2*l+3;q++)if(interval(q,J).every(x=>!A.has(x))){hasHole=true;break}
     if(!hasHole)direct=false;
   }
   assert(fails===direct,"shadow hole criterion");resilientShadow++;
 }
 let rankRows=0;for(let m=1;m<=80;m++)for(let d=1;d<=Math.min(9,m);d++)for(let rep=0;rep<4;rep++){
   const rows=[];for(let i=0;i<m;i++){
     let x=1n<<BigInt(i);for(let j=1;j<d;j++)x|=1n<<BigInt(rand(m));rows.push(x)
   }
   assert(rank(rows)>=Math.ceil(m/d),"diagonal bounded row support rank");rankRows++;
 }
 return {nested,terminalRows,cycleRows,rawRows,weakRows,oldFailRows,strictRaw,strictWeak,activeStrictRaw,activeStrictWeak,strictRawBothSafe,strictWeakBothSafe,wholeSafeRows,weakRootReplacements,allMasks,permissive,shadowRows,shadowCycleWitnesses,shadowTermWitnesses,thickRows,thickSafe,thinCycle,thinTerminal,resilientShadow,rankRows,enlargementExample,weakExample,bothSafeExample}
}
if(typeof module!=="undefined"&&module.exports&&require.main!==module){
 module.exports={graph,menu,cycleMenu,flankSums,context,descend,terminalMenu,crossingCycles,rawMask,weakMask,weakAccept,passesW,shadow,rank,check};
}else console.log(JSON.stringify(check(),null,2));
