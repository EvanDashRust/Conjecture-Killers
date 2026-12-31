// Pass 677: rank-selected circle-word groups, laminar forest pairing, and equal-step arithmetic.
// All checks are finite algebraic/physical-port combinatorics, not an end-to-end graph proof.
let seed=677;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}function A(b,m){if(!b)throw Error(m)}
function pos(word){let p=new Map();for(let i=0;i<word.length;i++){if(!p.has(word[i]))p.set(word[i],[]);p.get(word[i]).push(i)}return p}
function mat(word,diag){let p=pos(word),ids=Array.from(p.keys()),M=new Map();for(const u of ids){let a=new Map(),[l,r]=p.get(u);for(const v of ids){let [x,y]=p.get(v);a.set(v,u===v?(diag.get(u)||0):Number((l<x&&x<r)!==(l<y&&y<r)))}M.set(u,a)}return M}
function basis(M,ids){let piv=new Map(),out=[];for(const u of ids){let x=0n;for(let i=0;i<ids.length;i++)if(M.get(u).get(ids[i]))x|=1n<<BigInt(i);while(x){let j=x.toString(2).length-1;if(!piv.has(j)){piv.set(j,x);out.push(u);break}x^=piv.get(j)}}return out}
function rank(M,ids){return basis(M,ids).length}
function circuits(word,diag,changes){
 let n=word.length*2,par=Array.from({length:n},(_,i)=>i);function find(x){while(par[x]!==x){par[x]=par[par[x]];x=par[x]}return x}function join(a,b){a=find(a);b=find(b);if(a!==b)par[a]=b}
 for(let i=0;i<word.length;i++)join(2*i+1,2*((i+1)%word.length));for(const [u,[a,b]] of pos(word)){
  if(!changes.has(u)){join(2*a,2*a+1);join(2*b,2*b+1)}else if(diag.get(u)){join(2*a,2*b);join(2*a+1,2*b+1)}else{join(2*a,2*b+1);join(2*b,2*a+1)}
 }return new Set(par.map((_,i)=>find(i))).size
}
function homogeneous(word,ids){
 const p=pos(word),colors=new Map();let clique=[],depthMax=0;
 function walk(list,depth){if(!list.length)return;depthMax=Math.max(depthMax,depth);
  let ends=list.flatMap(v=>p.get(v)).sort((a,b)=>a-b),pivot=(ends[list.length-1]+ends[list.length])/2;
  let left=[],right=[],cross=[];for(const u of list){let [l,r]=p.get(u);if(r<pivot)left.push(u);else if(l>pivot)right.push(u);else cross.push(u)}
  cross.sort((a,b)=>p.get(a)[0]-p.get(b)[0]);let len=[],pred=[];
  for(let i=0;i<cross.length;i++){len[i]=1;pred[i]=-1;for(let j=0;j<i;j++)if(p.get(cross[j])[1]<p.get(cross[i])[1]&&len[j]+1>len[i]){len[i]=len[j]+1;pred[i]=j}
   if(len[i]>clique.length){let q=[];for(let j=i;j!==-1;j=pred[j])q.push(cross[j]);clique=q.reverse()}
   let key=depth+","+len[i];if(!colors.has(key))colors.set(key,[]);colors.get(key).push(cross[i])
  }A(left.length<=Math.floor(list.length/2)&&right.length<=Math.floor(list.length/2),"balanced recursion");walk(left,depth+1);walk(right,depth+1)
 }
 walk(ids,0);let independent=Array.from(colors.values()).sort((a,b)=>b.length-a.length)[0]||[];
 A(Math.max(clique.length,independent.length)+1e-9>=Math.sqrt(ids.length/(1+Math.floor(Math.log2(ids.length)))),"homogeneous bound");
 return clique.length>independent.length?{H:clique,clique:true}:{H:independent,clique:false}
}
let zeroCalls=0,zeroRows=0,zeroGroups=0,unaryWitness=0,leafWitness=0,laminarFixture=0;
function zeroPair(word,M,H,rest){
 const p=pos(word),root=-1,parent=new Map(),children=new Map([[root,[]]]);for(const u of H)children.set(u,[]);
 for(const u of H){let [l,r]=p.get(u),keep=root,span=Infinity;for(const v of H)if(v!==u){let [x,y]=p.get(v);if(x<l&&r<y&&y-x<span){keep=v;span=y-x}}parent.set(u,keep);children.get(keep).push(u)}
 for(const c of children.values())c.sort((a,b)=>p.get(a)[0]-p.get(b)[0]);
 let pre=[],post=[],mirror=[];function visit(v,rev,pre0,post0){if(v!==root)pre0.push(v);let c=children.get(v);if(rev)c=c.slice().reverse();for(const w of c)visit(w,rev,pre0,post0);if(v!==root)post0.push(v)}visit(root,false,pre,post);visit(root,true,[],mirror);
 const orders=[pre,post,mirror],witnesses=new Map();let eligible=0;
 for(const v of H){
  A(H.every(w=>!M.get(v).get(w)),"zero principal block");const cs=children.get(v);if(cs.length>1)continue;eligible++;
  let col,row;if(!cs.length){col=rest.find(w=>M.get(v).get(w));row=v;leafWitness++}
  else{let c=cs[0];col=rest.find(w=>M.get(v).get(w)!==M.get(c).get(w));A(col!==undefined,"distinct adjacent rows");row=M.get(v).get(col)?v:c;unaryWitness++}
  A(col!==undefined,"nonzero leaf row");let found=orders.findIndex(order=>order.find(u=>M.get(u).get(col))===row);A(found>=0,"one of three tree orders witnesses endpoint");
  if(!witnesses.has(row))witnesses.set(row,{row,col,found})
 }
 A(eligible>=H.length/2&&witnesses.size>=eligible/2,"leaf/unary and distinct row quota");
 let classes=[[],[],[]];for(const w of witnesses.values())classes[w.found].push(w);
 let picked=classes.sort((a,b)=>b.length-a.length)[0],groups=picked.map(w=>[w.row,w.col]);
 A(groups.length+1e-9>=H.length/12,"laminar group bound");A(new Set(groups.flat()).size===groups.length*2,"private pairs");
 zeroCalls++;zeroRows+=H.length;zeroGroups+=groups.length;return groups
}
let tests=0,states=0,heldCases=0,maxGroups=0,maxRank=0,largeCases=0;
function test(word,diag,forceH=null){
 let M=mat(word,diag),ids=Array.from(pos(word).keys()),S=basis(M,ids),r=S.length;if(!r)return;A(rank(M,S)===r,"nonsingular principal basis");let wrd=word.filter(v=>S.includes(v)),cur=new Map(diag),curM=mat(wrd,cur),fixed=[],groups=[];
 if(forceH){A(forceH.every(x=>S.includes(x)),"forced H in block");groups=zeroPair(wrd,curM,forceH,S.filter(v=>!forceH.includes(v)))}
 else{
  let zeros=S.filter(v=>!diag.get(v)),ones=S.filter(v=>diag.get(v)),D=ones.length>=zeros.length?ones:zeros;
  let {H,clique}=homogeneous(wrd,D),d=diag.get(H[0])||0;
  for(const u of H)for(const v of H)if(u!==v)A(curM.get(u).get(v)===(clique?1:0),"homogeneous actual matrix");
  if(!clique&&d){groups=H.map(u=>[u])}
  else if(clique&&!d){for(let i=1;i<H.length;i+=2)groups.push([H[i-1],H[i]])}
  else{
   if(clique&&d){
    let x=H[0],[a,b]=pos(wrd).get(x);fixed=[x];heldCases++;
    let inside=wrd.slice(a+1,b),outside=wrd.slice(b+1).concat(wrd.slice(0,a));wrd=inside.slice().reverse().concat(outside);
    let counts=new Map();for(const v of inside)counts.set(v,(counts.get(v)||0)+1);for(const [v,k] of counts)if(k===1)cur.set(v,1-(cur.get(v)||0));
    let next=mat(wrd,cur);S=S.filter(v=>v!==x);
    for(const u of S)for(const v of S)A(next.get(u).get(v)===(curM.get(u).get(v)^(curM.get(u).get(x)&curM.get(x).get(v))),"pivot word Schur");
    A(rank(next,S)===S.length,"Schur nonsingular");curM=next;H=H.slice(1);
   }
   if(H.length)groups=zeroPair(wrd,curM,H,S.filter(v=>!H.includes(v)))
  }
  A(groups.length+1e-9>=Math.max(0,(Math.sqrt(r/(2*(1+Math.floor(Math.log2(r)))))-1)/12),"rank saving bound")
 }
 A(new Set([...groups.flat(),...fixed]).size===groups.flat().length+fixed.length,"all group supports disjoint");maxGroups=Math.max(maxGroups,groups.length);maxRank=Math.max(maxRank,r);
 let trials=groups.length<=8?1<<groups.length:80;
 for(let j=0;j<trials;j++){let selected=fixed.slice();for(let i=0;i<groups.length;i++)if(groups.length<=8?(j>>i&1):R(2))selected.push(...groups[i]);A(rank(M,selected)===selected.length,"every selected principal test");A(circuits(word,diag,new Set(selected))===1,"one actual circuit");states++}
 tests++
}
function enumWords(n,fn){let w=[],counts=[];function rec(){if(w.length===2*n){fn(w.slice());return}for(let v=0;v<=counts.length&&v<n;v++){if(v===counts.length){counts.push(1);w.push(v);rec();w.pop();counts.pop();break}else if(counts[v]<2){counts[v]++;w.push(v);rec();w.pop();counts[v]--}}}rec()}
for(let n=1;n<=5;n++)enumWords(n,w=>{for(let mask=0;mask<1<<n;mask++){let d=new Map(Array.from({length:n},(_,i)=>[i,mask>>i&1]));test(w,d)}});
for(let i=0;i<500;i++){let n=8+R(72),w=Array.from({length:2*n},(_,j)=>j%n);for(let j=w.length-1;j>0;j--){let h=R(j+1);[w[h],w[j]]=[w[j],w[h]]}let d=new Map(Array.from({length:n},(_,i)=>[i,R(2)]));test(w,d);largeCases++}
// Construct arbitrary branched laminar families, with dual columns ending at each node and at the artificial root.
for(let j=0;j<160;j++){
 let k=8+R(65),cs=Array.from({length:k+1},()=>[]),root=k;for(let v=0;v<k;v++){let p=v===0||R(5)===0?root:R(v);cs[p].push(v)}
 let w=Array.from({length:k},(_,v)=>k+v);function visit(v){w.push(v,k+v);for(const c of cs[v])visit(c);w.push(v)}for(const c of cs[root])visit(c);
 let d=new Map(Array.from({length:2*k},(_,i)=>[i,i<k?0:R(2)]));test(w,d,Array.from({length:k},(_,v)=>v));laminarFixture++
}
console.log(JSON.stringify({tests,states,heldCases,maxGroups,maxRank,largeCases,zeroCalls,zeroRows,zeroGroups,unaryWitness,leafWitness,laminarFixture,scope:"exact finite binary circuit and tree-order controls"}));
// Differencing independent binary groups: keep supports and exact numeric alternatives explicitly.
let arithCases=0,progressionCases=0,rounds=0,maxDepth=0,progressionStates=0;
for(let j=0;j<300;j++){
 let n=80+R(180),a=Array.from({length:n},(_,i)=>j%3===0?10+7*i:j%3===1?1+R(200):1+R(50000));let groups=a.map((v,i)=>({lo:[],hi:[i],d:v})),fixed=[],threshold=3+R(5);
 function sum(I){return I.reduce((s,i)=>s+a[i],0)}let depth=0;
 while(groups.length>1){
  let freq=new Map();for(const g of groups){if(!freq.has(g.d))freq.set(g.d,[]);freq.get(g.d).push(g)}let bank=Array.from(freq.values()).sort((a,b)=>b.length-a.length)[0];
  if(bank.length>=threshold){let d=bank[0].d,used=new Set(bank),base=[...fixed,...groups.filter(g=>!used.has(g)).flatMap(g=>g.lo)];for(let k=0;k<=bank.length;k++){let state=[...base,...bank.flatMap((g,i)=>i<k?g.hi:g.lo)];A(new Set(state).size===state.length,"private subset");A(sum(state)===sum([...base,...bank.flatMap(g=>g.lo)])+k*d,"exact progression");progressionStates++}progressionCases++;break}
  let distinct=[];for(const L of freq.values()){distinct.push(L[0]);fixed.push(...L.slice(1).flatMap(g=>g.lo))}distinct.sort((a,b)=>a.d-b.d);
  let H=distinct.at(-1).d,D=distinct.length,next=[],gapSum=0;
  for(let i=1;i<D;i+=2){let a0=distinct[i-1],b=distinct[i],dif=b.d-a0.d;A(dif>0,"strict positive difference");gapSum+=dif;
   if(dif*D>4*H){fixed.push(...a0.lo,...b.lo);continue}
   let g={lo:[...a0.hi,...b.lo],hi:[...a0.lo,...b.hi],d:dif};A(sum(g.hi)-sum(g.lo)===g.d,"exact grouped difference");next.push(g)
  }
  if(D%2)fixed.push(...distinct.at(-1).lo);A(gapSum<=H,"telescoping adjacent gap sum");
  let all=[...fixed,...next.flatMap(g=>[...new Set([...g.lo,...g.hi])])];A(new Set(all).size===all.length,"private grouped supports");
  groups=next;depth++;rounds++;
 }
 arithCases++;maxDepth=Math.max(maxDepth,depth)
}
console.log(JSON.stringify({arithCases,progressionCases,rounds,maxDepth,progressionStates,scope:"exact finite subset choices, not asymptotic thresholds or dyadic capture"}));
