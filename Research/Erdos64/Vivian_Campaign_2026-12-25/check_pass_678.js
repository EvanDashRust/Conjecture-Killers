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

// Pass 678 additions: exterior gap colours, constant Schur response and actual cut pairing.
function pairing(word,diag,changes,cuts){
 const n=word.length*2,par=Array.from({length:n},(_,i)=>i);function root(x){while(par[x]!==x){par[x]=par[par[x]];x=par[x]}return x}function join(a,b){a=root(a);b=root(b);if(a!==b)par[a]=b}
 let cutSet=new Set(cuts),ports=[];for(let i=0;i<word.length;i++){let j=(i+1)%word.length;if(cutSet.has(j)){ports.push([2*i+1,2*j])}else join(2*i+1,2*j)}
 for(const [u,[a,b]] of pos(word)){if(!changes.has(u)){join(2*a,2*a+1);join(2*b,2*b+1)}else if(diag.get(u)){join(2*a,2*b);join(2*a+1,2*b+1)}else{join(2*a,2*b+1);join(2*b,2*a+1)}}
 let groups=new Map(),names=ports.flat();for(let i=0;i<names.length;i++){let r=root(names[i]);if(!groups.has(r))groups.set(r,[]);groups.get(r).push(names[i])}
 A(groups.size===cuts.length&&Array.from(groups.values()).every(x=>x.length===2),"each cut component exactly two named ends");A(new Set(par.map((_,i)=>root(i))).size===cuts.length,"no extra circuit");
 return JSON.stringify(Array.from(groups.values(),v=>v.sort((a,b)=>a-b)).sort((a,b)=>a[0]-b[0]))
}
function external(word,diag,cuts){
 const h=cuts.length,p=pos(word),gapAt=[],gapType=new Map();let g=0;for(let i=0;i<word.length;i++){if(g+1<h&&cuts[g+1]===i)g++;gapAt[i]=g}for(const [v,[a,b]] of p){let x=gapAt[a],y=gapAt[b];gapType.set(v,x===y?"0":x+","+y)}
 let testIds=Array.from({length:2*(h-1)},(_,i)=>p.size+1000+i),ext=[],d=new Map(diag);
 for(let i=0;i<word.length;i++){let j=cuts.indexOf(i);if(j===0){for(let k=0;k<h-1;k++)ext.push(testIds[2*k]);for(let k=0;k<h-1;k++)ext.push(testIds[2*k+1])}else if(j>0)ext.push(testIds[2*(j-1)],testIds[2*(j-1)+1]);ext.push(word[i])}
 for(const x of testIds)d.set(x,1);let M=mat(ext,d),B=new Map();for(const v of p.keys()){let row=0n;for(let i=0;i<testIds.length;i++)if(M.get(v).get(testIds[i]))row|=1n<<BigInt(i);B.set(v,row)}
 let colors=new Map();for(const [v,c] of gapType){if(colors.has(c))A(colors.get(c)===B.get(v),"gap pair determines test row");else colors.set(c,B.get(v))}
 A(!colors.has("0")||colors.get("0")===0n,"same gap has no response row");return {B,gapType,testN:testIds.length}
}
function response(M,B,S,testN){
 let n=S.length;if(!n)return Array(testN).fill("0").join(",")||"0";let X=S.map(v=>S.reduce((x,w,i)=>x|(BigInt(M.get(v).get(w))<<BigInt(i)),0n)),Y=S.map(v=>B.get(v));
 for(let i=0;i<n;i++){let j=i;while(j<n&&!(X[j]>>BigInt(i)&1n))j++;A(j<n,"response pivot");[X[i],X[j]]=[X[j],X[i]];[Y[i],Y[j]]=[Y[j],Y[i]];for(let k=0;k<n;k++)if(k!==i&&(X[k]>>BigInt(i)&1n)){X[k]^=X[i];Y[k]^=Y[i]}}
 let ans=[];for(let j=0;j<testN;j++){let x=0n;for(let i=0;i<n;i++)if(B.get(S[i])>>BigInt(j)&1n)x^=Y[i];ans.push(x.toString(16))}return ans.join(",")||"0"
}
let cases=0,states=0,linearCases=0,linearStates=0,linearSentinel=0,linearPair=0,fixedCases=0,rankMax=0,groupMax=0,nestedCases=0,zeroBCases=0,tIdent=0,tFull=0,targetCases=0;
function run(word,diag,cuts,forceH=null,linear=false){
 const M=mat(word,diag),ids=Array.from(pos(word).keys()),S0=basis(M,ids),r=S0.length;if(!r)return;let {B,gapType,testN}=external(word,diag,cuts),BM=new Map(B),curM=M,S=S0.slice(),wrd=word.filter(v=>S.includes(v)),fixed=[],groups=[];
 let f=2*(1+cuts.length*(cuts.length-1)/2),classes=new Map();for(const v of S){const c=gapType.get(v)+"|"+(diag.get(v)||0);if(!classes.has(c))classes.set(c,[]);classes.get(c).push(v)}
 let same=forceH||Array.from(classes.values()).sort((a,b)=>b.length-a.length)[0];
 let {H,clique}=forceH?{H:forceH,clique:false}:homogeneous(wrd,same),d=diag.get(H[0])||0,b=BM.get(H[0]);A(H.every(v=>BM.get(v)===b&&(diag.get(v)||0)===d),"fixed initial colour");
 if((!clique&&d)||(clique&&!d)){for(let i=1;i<H.length;i+=2)groups.push([H[i-1],H[i]])}
 else{
  if(clique&&d){let x=H[0],[a,c]=pos(wrd).get(x),inside=wrd.slice(a+1,c);wrd=inside.reverse().concat(wrd.slice(c+1),wrd.slice(0,a));let D=new Map(diag),odd=new Set();for(const v of inside)if(odd.has(v))odd.delete(v);else odd.add(v);for(const v of odd)D.set(v,1-(D.get(v)||0));let newM=mat(wrd,D);
   S=S.filter(v=>v!==x);for(const v of S){if(M.get(v).get(x))BM.set(v,BM.get(v)^BM.get(x));for(const u of S)A(newM.get(v).get(u)===(M.get(v).get(u)^(M.get(v).get(x)&M.get(x).get(u))),"pivot current word")}
   fixed=[x];curM=newM;H=H.slice(1);b=0n;
  }
  if(H.length&&b===0n){A(H.every(v=>BM.get(v)===0n),"zero block rows to tests");groups=zeroPair(wrd,curM,H,S.filter(v=>!H.includes(v)));zeroBCases++}
  else if(H.length){
   nestedCases++;let p=pos(wrd);H.sort((a,b)=>p.get(a)[0]-p.get(b)[0]);for(let i=1;i<H.length;i++)A(p.get(H[i])[1]<p.get(H[i-1])[1],"common gap pair zero family is nested");
   let first=new Map(),last=new Map();for(const v of S)if(!H.includes(v)){let hit=[];for(let i=0;i<H.length;i++)if(curM.get(H[i]).get(v))hit.push(i);if(hit.length){A(hit.at(-1)-hit[0]+1===hit.length,"consecutive mask");first.set(hit[0],v);last.set(hit.at(-1),v)}}
   A(first.size+last.size>=H.length,"first last distinct row bound");
   let dir=first.size>=last.size?1:-1,which=dir===1?first:last,Ps=Array.from(which,([i,v])=>[H[i],v,i]).sort((a,b)=>dir*(a[2]-b[2]));
   let pc=new Map();for(const P of Ps){let key=BM.get(P[1]).toString()+","+(curM.get(P[1]).get(P[1])||0);if(!pc.has(key))pc.set(key,[]);pc.get(key).push(P)}
   Ps=Array.from(pc.values()).sort((a,b)=>b.length-a.length)[0];let end=[];
   for(let i=0;i<Ps.length;i++){let on=Array.from({length:Ps.length},(_,j)=>curM.get(Ps[j][0]).get(Ps[i][1]));A(on[i]===1&&!on.slice(0,i).some(Boolean),"triangular first nonzero");let e=on.lastIndexOf(1);A(on.slice(i,e+1).every(Boolean),"interval column");end.push(e)}
   let lastEnds=[],colors=[],clique=[];for(let i=0;i<Ps.length;i++){let k=lastEnds.findIndex(e=>e<i);if(k<0){k=colors.length;colors.push([]);lastEnds.push(-1)}colors[k].push(i);lastEnds[k]=end[i];let q=[];for(let j=0;j<=i;j++)if(end[j]>=i)q.push(j);if(q.length>clique.length)clique=q}
   let independent=colors.sort((a,b)=>b.length-a.length)[0];A(Math.max(clique.length,independent.length)+1e-9>=Math.sqrt(Ps.length),"interval clique or stable");
   if(linear){let F=[],V=[],reach=-1;for(let i=0;i<end.length;i++){if(i>reach){F.push(i);reach=end[i]}else V.push(i)}if(V.length>=F.length){linearSentinel++;for(const i of F)fixed.push(...Ps[i].slice(0,2));for(const i of V)groups.push(Ps[i].slice(0,2))}else{linearPair++;for(let j=1;j<F.length;j+=2)groups.push([...Ps[F[j-1]].slice(0,2),...Ps[F[j]].slice(0,2)])}}
   else if(clique.length>independent.length){tFull++;fixed.push(...Ps[clique[0]].slice(0,2));for(const j of clique.slice(1))groups.push(Ps[j].slice(0,2))}
   else{tIdent++;for(let i=1;i<independent.length;i+=2)groups.push([...Ps[independent[i-1]].slice(0,2),...Ps[independent[i]].slice(0,2)])}
  }
 }
 A(groups.every(g=>g.length<=4)&&(linear?fixed.length<=2*groups.length+1:fixed.length<=2),"support sizes");A(new Set([...fixed,...groups.flat()]).size===fixed.length+groups.flat().length,"private actual supports");
 let h=cuts.length,lower=linear?(Math.sqrt(r/(f**3*(1+Math.floor(Math.log2(r)))))/24)-2:(Math.pow(r/(f**3*(1+Math.floor(Math.log2(r)))),.25)/8)-2;A(groups.length+1e-9>=Math.max(0,lower),"conservative rank lower bound");
 let signature=pairing(word,diag,new Set(fixed),cuts),z=response(M,B,fixed,testN);if(fixed.length)fixedCases++;
 let trials=groups.length<=8?1<<groups.length:80;for(let i=0;i<trials;i++){let S=fixed.slice();for(let j=0;j<groups.length;j++)if(groups.length<=8?(i>>j&1):R(2))S.push(...groups[j]);A(rank(M,S)===S.length,"connected state");A(response(M,B,S,testN)===z,"constant test Schur response "+JSON.stringify({word,diag:[...diag],cuts,fixed,groups,S,response:response(M,B,S,testN),z}));A(pairing(word,diag,new Set(S),cuts)===signature,"actual constant named-port pairing");states++;if(linear)linearStates++}
 cases++;if(linear)linearCases++;rankMax=Math.max(rankMax,r);groupMax=Math.max(groupMax,groups.length)
}
function enumWords(n,fn){let w=[],counts=[];function rec(){if(w.length===2*n){fn(w.slice());return}for(let v=0;v<=counts.length&&v<n;v++){if(v===counts.length){counts.push(1);w.push(v);rec();w.pop();counts.pop();break}else if(counts[v]<2){counts[v]++;w.push(v);rec();w.pop();counts[v]--}}}rec()}
for(let n=1;n<=5;n++)enumWords(n,w=>{for(let mask=0;mask<1<<n;mask++){let d=new Map(Array.from({length:n},(_,i)=>[i,mask>>i&1])),cuts=[0];if(n>1)cuts.push(1+R(w.length-1));run(w,d,cuts);run(w,d,cuts,null,true)}});
for(let j=0;j<500;j++){let n=12+R(70),w=Array.from({length:2*n},(_,i)=>i%n);for(let i=w.length-1;i>0;i--){let k=R(i+1);[w[i],w[k]]=[w[k],w[i]]}let d=new Map(Array.from({length:n},(_,i)=>[i,R(2)])),cuts=new Set([0]),h=1+R(5);while(cuts.size<h)cuts.add(R(w.length));let cc=Array.from(cuts).sort((a,b)=>a-b);run(w,d,cc);run(w,d,cc,null,true)}
for(let j=0;j<160;j++){let k=10+R(60),w=[],H=Array.from({length:k},(_,i)=>i);
 if(j%2===0){for(let i=0;i<k;i++)w.push(k+i);for(let i=0;i<k;i++)w.push(i,k+i)}
 else{for(let i=0;i<k;i++)w.push(k+i,i,k+i)}
 let cut=w.length;w.push(...H.slice().reverse());let d=new Map(Array.from({length:2*k},(_,i)=>[i,i<k?0:1]));run(w,d,[0,cut],H);run(w,d,[0,cut],H,true);targetCases++;
}
console.log(JSON.stringify({cases,states,linearCases,linearStates,linearSentinel,linearPair,fixedCases,rankMax,groupMax,nestedCases,zeroBCases,tIdent,tFull,targetCases,scope:"finite binary states, constant Schur responses, actual cut-port pairing. No physical cycle supply or arithmetic power capture proved by controls"}));
// Short two-bank arithmetic: full bounded coprime grid after the Frobenius erosion.
function gcd(a,b){while(b){let t=a%b;a=b;b=t}return a}
let gridCases=0,gridValues=0,gridSeed=678;function RG(n){gridSeed=(Math.imul(gridSeed,1664525)+1013904223)>>>0;return gridSeed%n}
for(let p=1;p<=24;p++)for(let q=1;q<=24;q++)if(gcd(p,q)===1)for(let j=0;j<5;j++){
 let k=q-1+j+RG(7),l=p-1+j+RG(7),top=k*p+l*q,loss=(p-1)*(q-1),reach=new Uint8Array(top+1);
 for(let x=0;x<=k;x++)for(let y=0;y<=l;y++)reach[x*p+y*q]=1;
 for(let z=loss;z<=top-loss;z++){A(reach[z],"bounded two-bank central grid");gridValues++}gridCases++
}
console.log(JSON.stringify({gridCases,gridValues,scope:"two coprime repeated-step banks, actual integer subset counts; no physical residue supply asserted"}));
