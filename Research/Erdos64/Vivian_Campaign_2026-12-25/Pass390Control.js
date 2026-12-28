// Pass 390: exact compression of bounded signed shifts, frequent
// increments and residue corrections. Node.js, no dependencies.
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b]}return a;}
const mod=(x,g)=>((x%g)+g)%g;
const assert=(v,msg)=>{if(!v)throw Error(msg)};
function localTypes(menus,chosen,H){
 return menus.map((A,i)=>new Set([...A].map(p=>p-chosen[i]).filter(d=>Math.abs(d)<=H)))
}
function windowSum(types,H,J){
 // All sums on the original bounded increment sites; no clipping of
 // intermediate partial sums. BigInt bitset rather than subset enumeration.
 const off=types.length*H+J;
 let bits=1n<<BigInt(off);
 for(const A of types){let b=0n;for(const x of A)b|=x>=0?bits<<BigInt(x):bits>>BigInt(-x);bits=b}
 const result=new Set();for(let d=-J;d<=J;d++)if(bits&(1n<<BigInt(off+d)))result.add(d);
 return result;
}
function compress(types,H,J){
 const K=2*Math.max(H,J),keep=new Set(),positions=new Map();
 types.forEach((A,i)=>{for(const x of A)if(x!==0){
   if(!positions.has(x))positions.set(x,[]);
   if(positions.get(x).length<K)positions.get(x).push(i);
 }});
 for(const list of positions.values())for(const i of list)keep.add(i);
 return {K,kept:[...keep],types:[...keep].map(i=>types[i])}
}
function compressByType(types,H,J){
 const K=2*Math.max(H,J),counts=new Map(),reduced=[];
 for(const A of types){const k=[...A].sort((x,y)=>x-y).join(","),n=counts.get(k)??0;
   if(n<K){counts.set(k,n+1);reduced.push(A)}}
 return reduced
}
// Direct constructive zero-sum elimination: order the nonzero shifts
// greedily, then delete any repeated-prefix section; repeat until no
// repeated prefix remains. Returned choices refer to original positions.
function zeroSumCompress(list,H,J){
 let a=list.map((x,i)=>({x,i})).filter(y=>y.x!==0),delta=a.reduce((s,y)=>s+y.x,0);
 assert(Math.abs(delta)<=J&&a.every(y=>Math.abs(y.x)<=H),"bad input");
 const K=Math.max(H,J);let steps=0;
 for(;;){
   const pool=a.slice(),order=[];let s=0;
   while(pool.length){
     let j=pool.findIndex(y=>s>0?y.x<0:y.x>0);if(j<0)j=0;
     const [v]=pool.splice(j,1);order.push(v);s+=v.x;
     assert(Math.abs(s)<=K,"prefix bound");
   }
   let pref=0,seen=new Map([[0,0]]),del=null;
   for(let j=0;j<order.length;j++){
     pref+=order[j].x;
     if(seen.has(pref)){del=[seen.get(pref),j+1];break}
     seen.set(pref,j+1);
   }
   if(!del){assert(order.length<=2*K,"support bound");return {delta,indices:order.map(y=>y.i),steps}}
   a=order.slice(0,del[0]).concat(order.slice(del[1]));steps++;
 }
}
// Frequent increments (not whole types). Reserve up to H-1 positions for
// an independently represented target residue, then greedily assign all
// compressed frequent shifts.
function classify(types,H,J){
 const K0=2*Math.max(H,J+H*(H-1)),L=K0+H-1,counts=new Map();
 for(const A of types)for(const x of A)if(x!==0)counts.set(x,(counts.get(x)??0)+1);
 const U=[...counts].filter(([x,n])=>n>=L).map(([x])=>x);
 const active=types.filter(A=>[...A].some(x=>x!==0)).length;
 if(!U.length)return {kind:"empty",K0,L,active,U};
 const g=U.reduce(gcd,0),pos=U.some(x=>x>0),neg=U.some(x=>x<0);
 let residues=new Set([0]),rarePositions=0,generativePositions=0;
 for(const A of types){
   const R=new Set([...A].map(x=>mod(x,g)));
   if(R.size>1){rarePositions++;if([...R].reduce((a,x)=>gcd(a,x),g)===1)generativePositions++;}
   residues=new Set([...residues].flatMap(r=>[...R].map(x=>mod(r+x,g))));
 }
 const h=Math.floor(H/g),conductor=g*h*(h-1);
 return {kind:pos&&neg?"mixed":pos?"positive":"negative",K0,L,active,U,g,residues,rarePositions,generativePositions,conductor};
}
function harmonicCeil(H,v){
 let n=0n,d=1n;
 function gc(a,b){while(b){[a,b]=[b,a%b]}return a}
 for(let a=1n;a<=BigInt(H);a++){n=n*a+d;d*=a;const g=gc(n,d);n/=g;d/=g}
 return Number((BigInt(v)*n+d-1n)/d)
}
// Reserve H-1 heterogeneous gcd-one normalized menus and choose one
// increment from every other menu. The repeated increment need not come
// from one repeated menu type.
function harmonicConstruct(menus,H,V){
 const bound=H-1+harmonicCeil(H,V);
 assert(menus.length>=bound,"too few unchanged menus");
 const reserve=menus.slice(0,H-1),rest=menus.slice(H-1),groups=new Map();
 for(let i=0;i<rest.length;i++){const a=[...rest[i]].find(x=>x>0);if(!groups.has(a))groups.set(a,[]);groups.get(a).push(i)}
 const [a,ids]=[...groups].sort((u,v)=>v[0]*v[1].length-u[0]*u[1].length)[0];
 assert(a*ids.length>=V,"harmonic pigeonhole");
 let reps=new Map([[0,0]]);
 for(const Q of reserve.slice(0,a-1)){
   const next=new Map(reps);
   for(const [r,sum] of reps)for(const x of Q){const rr=mod(r+x,a);if(!next.has(rr))next.set(rr,sum+x)}
   reps=next;
 }
 assert(reps.size===a,"residue coverage");
 let shifts=0;
 for(let d=Math.max(1,H*(H-1));d<=V;d++){
   const r=reps.get(d%a),other=(d-r)/a;
   assert(r<=H*(a-1)&&Number.isInteger(other)&&other>=0&&other<=ids.length,"harmonic representation");
   shifts++;
 }
 return {shifts,a,bound}
}
function check(){
 let seed=391,rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n};
 const eq=(a,b)=>a.size===b.size&&[...a].every(x=>b.has(x));
 let compressionRows=0,compressionReduced=0,typeRows=0,zeroRows=0,zeroRemovals=0,mixedRows=0,oneRows=0,emptyRows=0,residueTests=0,directionalTests=0,genTests=0,evenRows=0,oddRareRows=0,bankRows=0,harmonicRows=0,harmonicShifts=0;
 function verify(types,H,J){
   const direct=windowSum(types,H,J),c=compress(types,H,J),reduced=windowSum(c.types,H,J);
   assert(eq(direct,reduced)&&c.types.length<=2*H*c.K,"position compression");compressionRows++;if(c.types.length<types.length)compressionReduced++;
   const t=compressByType(types,H,J);assert(eq(direct,windowSum(t,H,J)),"type compression");typeRows++;
   const cls=classify(types,H,J);
   if(cls.kind==="empty"){
     assert(cls.active<=2*H*(cls.L-1),"empty frequent");emptyRows++;
   }else{
     assert(cls.rarePositions<=2*H*(cls.L-1),"rare positions");
     if(cls.kind==="mixed"){
       mixedRows++;
       for(let d=-J;d<=J;d++){assert(direct.has(d)===cls.residues.has(mod(d,cls.g)),"mixed residue exact");residueTests++}
       if(cls.generativePositions>=cls.g-1){assert(cls.residues.size===cls.g,"generative growth");genTests++;}
     }else{
       oneRows++;const threshold=cls.conductor+H*(cls.g-1);
       for(let d=1;d<=J;d++)if(d>=threshold){
         const q=cls.kind==="positive"?d:-d;
         if(cls.residues.has(mod(q,cls.g))){assert(direct.has(q),"one-sided residue sufficiency");directionalTests++}
       }
     }
   }
   return {direct,cls};
 }
 for(let it=0;it<1200;it++){
   const H=1+rand(8),J=1+rand(15),m=1+rand(150),types=[];
   const palette=Array.from({length:1+rand(6)},()=>{
     const D=new Set([0]);for(let x=-H;x<=H;x++)if(rand(4)===0)D.add(x);return D
   });
   for(let i=0;i<m;i++)types.push(palette[rand(palette.length)]);
   verify(types,H,J);
   const xs=types.map(A=>[...A][rand(A.size)]),delta=xs.reduce((s,x)=>s+x,0);
   const z=zeroSumCompress(xs,H,Math.max(J,Math.abs(delta)));
   assert(z.indices.reduce((s,i)=>s+xs[i],0)===delta,"zero-sum witness");
   zeroRows++;zeroRemovals+=z.steps;
 }
 // Force mixed saturation with nontrivial modulus and rare residues,
 // plus one-sided saturation. Vary real positions instead of whole types.
 for(let H=2;H<=8;H++)for(let g=2;g<=H;g++)for(let it=0;it<8;it++){
   const J=12,K0=2*Math.max(H,J+H*(H-1)),L=K0+H-1;
   const types=Array.from({length:L+3},()=>new Set([0,g]));
   if(it%2===0)types.push(...Array.from({length:L+3},()=>new Set([0,-g])));
   if(it%4>=2)types.push(new Set([0,1,-1]));
   if(it%4===3)types.push(new Set([0,2-g]));
   const {direct,cls}=verify(types,H,J);
   if(H===2&&it%4>=2){if(cls.U.length)assert(direct.has(cls.kind==="negative"?-1:1),"single odd correction");oddRareRows++}
 }
 // Exact H=2 even-gap direct count. If both forbidden shifts absent,
 // each of four possible nonzero increments has its own count limit.
 for(let it=0;it<500;it++){
   const d1=2*(1+rand(6)),d2=2*(1+rand(6)),m=rand(30),types=[];
   for(let i=0;i<m;i++){const A=new Set([0]);for(const x of [-2,-1,1,2])if(rand(5)===0)A.add(x);types.push(A)}
   const S=windowSum(types,2,Math.max(d1,d2));
   if(!S.has(d1)&&!S.has(-d2)){
     assert(types.filter(A=>A.size>1).length<=3*(d1+d2)/2-4,"even gap count");evenRows++;
   }
 }
 // Arbitrarily large individual changes may cancel locally in a real
 // disjoint group of two, or may require an unbounded number of changes.
 for(const N of [31,101,1001]){
   const H=2,J=5;
   const local=localTypes([[0,N],[0,N-1]],[0,N-1],H);
   assert(local.every(A=>A.size===1),"isolated individual");
   const group=new Set([0,N,1,-(N-1)].filter(x=>Math.abs(x)<=H));
   const types=Array.from({length:10},()=>group);
   assert(windowSum(types,H,J).has(5),"group bank");
   // +(2) repeated and one -N: target 1 needs (N+1)/2 positive
   // changes. No bound independent of magnitude exists for full shifts.
   assert(2*((N+1)/2)-N===1,"unbounded cancellation");
   const small=Array.from({length:(N+1)/2},()=>new Set([0,2]));small.push(new Set([0]));
   assert(!windowSum(small,H,1).has(1),"restricted signature not full");
   bankRows++;
 }
 // Harmonic reserve refinement, actual gcd-one menus with varied types.
 for(let it=0;it<500;it++){
   const H=2+rand(10),V=H*(H-1)+rand(36),bound=H-1+harmonicCeil(H,V),menus=[];
   for(let i=0;i<bound;i++){
     const D=new Set([0]);for(let x=1;x<=H;x++)if(rand(3)===0)D.add(x);
     if([...D].reduce(gcd,0)!==1)D.add(1);menus.push(D)
   }
   const r=harmonicConstruct(menus,H,V),S=windowSum(menus,H,V);
   for(let d=H*(H-1);d<=V;d++)assert(S.has(d),"harmonic exact sum");
   harmonicRows++;harmonicShifts+=r.shifts;
 }
 return {compressionRows,compressionReduced,typeRows,zeroRows,zeroRemovals,mixedRows,oneRows,emptyRows,residueTests,directionalTests,genTests,evenRows,oddRareRows,bankRows,harmonicRows,harmonicShifts}
}
if(typeof module!=="undefined"&&module.exports&&require.main!==module){
 module.exports={localTypes,windowSum,compress,compressByType,zeroSumCompress,classify,harmonicCeil,harmonicConstruct,check};
}else console.log(JSON.stringify(check(),null,2));
